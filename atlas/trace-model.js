'use strict';
const TracePreview = (() => {
  const header = 'trace_id,seq,t_s,channel,value,unit,quality,missing_reason,raw_locator';
  const unit = { power: 'W', voltage: 'V', current: 'A' };
  function parseLine(line, number) {
    const row = [];
    let i = 0;
    while (true) {
      let field = '';
      if (line[i] === '"') {
        i++;
        while (true) {
          if (i >= line.length) throw new Error('Unclosed quote at line ' + number + '.');
          if (line[i] !== '"') {
            field += line[i++];
            continue;
          }
          i++;
          if (line[i] !== '"') break;
          field += '"';
          i++;
        }
        if (i !== line.length && line[i] !== ',')
          throw new Error('Unexpected text after quote on line ' + number + '.');
      } else {
        while (i < line.length && line[i] !== ',') {
          if (line[i] === '"') throw new Error('Unexpected quote at line ' + number + '.');
          field += line[i++];
        }
      }
      row.push(field);
      if (i === line.length) break;
      if (row.length >= 9) throw new Error('Extra column at line ' + number + '.');
      i++;
    }
    if (row.length !== 9) throw new Error('Expected nine columns at line ' + number + '.');
    return row;
  }
  function decimal(text, line) {
    if (!/^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?$/.test(text) || !Number.isFinite(Number(text)))
      throw new Error('Expected a finite decimal value on line ' + line + '.');
    const n = Number(text);
    if (n === 0 && /[1-9]/.test(text.split(/[eE]/)[0]))
      throw new Error('Number is too small on line ' + line + '.');
    return n;
  }
  function parse(text) {
    if (typeof text !== 'string' || text.length > 5000000) throw new Error('Use a CSV no larger than 5 MB.');
    if (/[\x00-\x09\x0b\x0c\x0e-\x1f\x7f]/.test(text)) throw new Error('Unsupported control character.');
    const lines = text
      .replace(/^\uFEFF/, '')
      .replace(/\r\n/g, '\n')
      .replace(/\n$/, '')
      .split('\n');
    if (lines.length > 50001) throw new Error('Use at most 50,000 data rows.');
    if (lines[0] !== header) throw new Error('Unexpected header. Compare the file with the example.');
    if (/\r/.test(lines.join(''))) throw new Error('Use LF or CRLF line endings.');
    const channels = { power: [], voltage: [], current: [] };
    let id;
    for (let i = 1; i < lines.length; i++) {
      const n = i + 1;
      if (lines[i].length > 4096) throw new Error('Line ' + n + ' exceeds 4096 characters.');
      const [name, index, time, k, raw, u, quality, reason, locator] = parseLine(lines[i], n);
      if (!name.trim() || !locator.trim())
        throw new Error('Missing trace ID or raw locator on line ' + n + '.');
      if (id === undefined) id = name;
      if (id !== name) throw new Error('Mixed trace IDs at line ' + n + '.');
      if (!Object.hasOwn(unit, k) || u !== unit[k])
        throw new Error('Unsupported channel or unit on line ' + n + '.');
      if (!/^\d+$/.test(index) || !Number.isSafeInteger(Number(index)))
        throw new Error('Invalid sequence on line ' + n + '.');
      const seq = Number(index),
        t = decimal(time, n);
      const previous = channels[k].at(-1);
      if (t < 0 || (previous && (t <= previous.t || seq <= previous.seq)))
        throw new Error('Sequence and time must increase within each channel. Line ' + n + '.');
      let v = null;
      if (quality === 'ok' && !reason) {
        v = decimal(raw, n);
        if (v < 0 || (k === 'voltage' && v === 0))
          throw new Error('Outside discharge-only input scope at line ' + n + '.');
      } else if (quality !== 'missing' || raw !== '' || !reason.trim()) {
        throw new Error('Invalid quality, value or missing reason on line ' + n + '.');
      }
      channels[k].push({ t, seq, v, reason, locator, line: n });
    }
    const { power, voltage, current } = channels;
    if (power.length && (voltage.length || current.length))
      throw new Error('Keep measured power separate from voltage and current.');
    const direct = power.length > 0;
    if (!direct && voltage.length !== current.length)
      throw new Error('Supply synchronized voltage and current.');
    const primary = direct ? power : voltage;
    if (primary.length < 2) throw new Error('At least two timestamps are required.');
    const points = primary.map((a, i) => {
      const b = direct ? null : current[i];
      if (b && a.t !== b.t)
        throw new Error(
          'Voltage and current clocks differ at source lines ' + a.line + ' and ' + b.line + '.',
        );
      const watts = b ? (a.v === null || b.v === null ? null : a.v * b.v) : a.v;
      if (watts !== null && (!Number.isFinite(watts) || (b && b.v > 0 && watts === 0)))
        throw new Error('Power product out of range.');
      const skip = i > 0 && (a.seq !== primary[i - 1].seq + 1 || (b && b.seq !== current[i - 1].seq + 1));
      return { t: a.t, watts, skip: Boolean(skip), sources: b ? [a, b] : [a] };
    });
    return { id, direct, points };
  }
  // Decimal timestamps can straddle the inclusive limit after binary subtraction.
  // Only for close calls, compare the round-trippable decimals at a common scale.
  function exceeds(start, end, limit) {
    const difference = end - start - limit;
    if (Math.abs(difference) > 4 * Number.EPSILON * Math.max(end, limit)) return difference > 0;
    const parts = [start, end, limit].map((n) => {
      const [base, exponent = '0'] = n.toString().split('e');
      const [whole, fraction = ''] = base.split('.');
      return { digits: BigInt(whole + fraction), power: Number(exponent) - fraction.length };
    });
    const common = Math.min(...parts.map((p) => p.power));
    const [a, b, max] = parts.map((p) => p.digits * 10n ** BigInt(p.power - common));
    return b - a > max;
  }
  function inspect(trace, maxSeconds) {
    if (!Number.isFinite(maxSeconds) || maxSeconds <= 0)
      throw new Error('Enter a positive maximum interval in seconds.');
    const { points } = trace;
    const excluded = { missing: 0, sequence: 0, interval: 0 };
    const gaps = [];
    let seconds = 0,
      joules = 0,
      count = 0;
    for (let i = 1; i < points.length; i++) {
      const a = points[i - 1],
        b = points[i],
        dt = b.t - a.t;
      const reason =
        a.watts === null || b.watts === null
          ? 'missing'
          : b.skip
            ? 'sequence'
            : exceeds(a.t, b.t, maxSeconds)
              ? 'interval'
              : null;
      if (reason) {
        excluded[reason]++;
        gaps.push({ end: i, reason });
        continue;
      }
      const area = dt * (a.watts / 2 + b.watts / 2);
      if (area === 0 && (a.watts > 0 || b.watts > 0)) throw new Error('Interval energy below numeric range.');
      seconds += dt;
      joules += area;
      count++;
    }
    if (!Number.isFinite(joules) || !Number.isFinite(seconds) || (joules > 0 && joules / 3600 === 0))
      throw new Error('Energy or time outside numeric range.');
    return {
      seconds,
      energyWh: count ? joules / 3600 : null,
      count,
      excluded,
      gaps,
      span: points.at(-1).t - points[0].t,
    };
  }
  return { parse, inspect, header };
})();
if (typeof module !== 'undefined') module.exports = TracePreview;
