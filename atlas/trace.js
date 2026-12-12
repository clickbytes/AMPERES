'use strict';
(() => {
  const $ = (id) => document.getElementById(id);
  const plot = $('tracePlot'),
    cursor = $('traceRow'),
    limit = $('traceLimit');
  let sample = null,
    result = null,
    generation = 0,
    coords;
  const fmt = (n) => String(Number(n.toPrecision(7)));
  const status = (text) => {
    $('traceStatus').textContent = text;
  };
  function clearResult() {
    result = null;
    $('traceOutput').hidden = true;
    $('traceEmpty').hidden = false;
    $('traceEmpty').firstElementChild.textContent =
      'Select a local trace and a positive maximum interval to see the summary.';
    $('traceSummary').replaceChildren();
    $('tracePoint').replaceChildren();
    $('gapDescription').textContent = '';
    $('traceGaps').hidden = true;
    plot.replaceChildren();
    plot.removeAttribute('aria-label');
  }
  function forget() {
    generation++;
    sample = null;
    clearResult();
    $('digest').textContent = '';
    $('traceFile').value = '';
    cursor.value = '0';
    status('');
  }
  function point() {
    if (!sample || !result) return;
    const i = Number(cursor.value),
      p = sample.points[i];
    $('tracePos').value = i + 1 + ' / ' + sample.points.length;
    const location = p.sources
      .map((r) => 'Line ' + r.line + ' · ' + r.locator + (r.reason ? ' (' + r.reason + ')' : ''))
      .join(' / ');
    const values = p.t + ' s · ' + (p.watts === null ? 'Missing' : fmt(p.watts) + ' W');
    $('tracePoint').textContent = values + ' · ' + location;
    const gap = result.gaps.findIndex((g) => g.end === i);
    if (gap < 0) $('gapDescription').textContent = '';
    else {
      const causes = {
        missing: 'Missing reading',
        sequence: 'Skipped sequence number',
        interval: 'Above the time limit',
      };
      $('gapDescription').textContent =
        'Excluded ' +
        (gap + 1) +
        ' of ' +
        result.gaps.length +
        ' · ' +
        sample.points[i - 1].t +
        ' to ' +
        p.t +
        ' s · ' +
        causes[result.gaps[gap].reason];
    }
    cursor.setAttribute('aria-valuetext', values);
    if ($('traceMark')) {
      const { x, y, h } = coords;
      const a = x(p.t);
      $('traceMark').innerHTML =
        '<path d="M' +
        a +
        ' 18V' +
        (h - 50) +
        '" stroke="#132b30" stroke-dasharray="3 4"/>' +
        (p.watts === null
          ? ''
          : '<circle fill="#163a5a" stroke="white" stroke-width="2" r="6" cx="' +
            a +
            '" cy="' +
            y(p.watts) +
            '"/>');
    }
  }
  function draw() {
    const w = plot.clientWidth,
      h = plot.clientHeight;
    if (!w || !h || !result) return;
    const { points } = sample;
    const left = 74,
      right = w - 20,
      bottom = h - 50,
      top = 18;
    let min = 2.16,
      max = 2.16;
    for (const { watts } of points)
      if (watts !== null) {
        min = Math.min(min, watts);
        max = Math.max(max, watts);
      }
    const span = max - min || 0.1;
    const x = (t) => left + (right - left) * ((t - points[0].t) / result.span);
    const y = (n) => bottom - (bottom - top) * (((n - min) / span + 0.08) / 1.16);
    coords = { x, y, h };
    const skip = new Set(result.gaps.map((g) => g.end));
    const label = (a, b, t, align = 'middle') =>
      '<text x="' + a + '" y="' + b + '" text-anchor="' + align + '" fill="currentColor">' + t + '</text>';
    let html = label(left, 12, 'W', 'start') + label((left + right) / 2, h - 6, 'Seconds from first sample');
    const ticks = w < 450 ? 2 : 4;
    for (let i = 0; i <= (max === min ? 0 : 4); i++) {
      const n = min + (max - min) * (i / 4);
      html +=
        '<path d="M' +
        left +
        ' ' +
        y(n) +
        'H' +
        right +
        '" stroke="#dce4df"/>' +
        label(left - 8, y(n) + 4, Number(n.toPrecision(4)), 'end');
    }
    for (let i = 0; i <= ticks; i++) {
      html += label(
        left + ((right - left) * i) / ticks,
        bottom + 20,
        Number((result.span * (i / ticks)).toPrecision(4)),
        i === 0 ? 'start' : i === ticks ? 'end' : 'middle',
      );
    }
    let curve = '',
      gaps = '',
      isolated = '';
    for (let i = 0; i < points.length; i++) {
      const p = points[i],
        a = x(p.t);
      if (skip.has(i))
        gaps +=
          'M' + x(points[i - 1].t) + ' ' + top + 'H' + a + 'V' + bottom + 'H' + x(points[i - 1].t) + 'Z';
      if (p.watts === null) continue;
      const b = y(p.watts);
      const start = i === 0 || skip.has(i);
      if (start && (i === points.length - 1 || skip.has(i + 1))) {
        isolated += 'M' + (a - 2) + ' ' + b + 'h4';
      }
      curve += (start ? 'M' : 'L') + a.toFixed(3) + ' ' + b.toFixed(3);
    }
    html +=
      '<path fill="#fbe8cd" d="' +
      gaps +
      '"/>' +
      '<path stroke="#7b5832" stroke-dasharray="5 4" d="M' +
      left +
      ' ' +
      y(2.16) +
      'H' +
      right +
      '"/>' +
      '<path stroke="#087666" stroke-width="2" fill="none" d="' +
      curve +
      '"/>' +
      '<path stroke="#087666" stroke-width="4" fill="none" d="' +
      isolated +
      '"/><g id="traceMark"></g>';
    plot.innerHTML = html;
    plot.setAttribute(
      'aria-label',
      points.length +
        ' timestamps and ' +
        result.gaps.length +
        ' excluded intervals. Use the sample slider to inspect each value.',
    );
    point();
  }
  function show() {
    clearResult();
    if (!sample) return;
    try {
      result = TracePreview.inspect(sample, limit.valueAsNumber);
      $('traceOutput').hidden = false;
      $('traceGaps').hidden = !result.gaps.length;
      $('traceEmpty').hidden = true;
      const summary = [
        ['Timestamps', sample.points.length],
        ['Observed span', fmt(result.span) + ' s'],
        ['Included time', fmt(result.seconds) + ' s'],
        ['Covered energy', result.energyWh === null ? 'Unknown' : fmt(result.energyWh) + ' Wh'],
        ['Included intervals', result.count],
        ['Excluded intervals', result.gaps.length],
        ['Missing endpoints', result.excluded.missing],
        ['Skipped sequence', result.excluded.sequence],
        ['Too long', result.excluded.interval],
      ];
      for (const [name, v] of summary) {
        const div = document.createElement('div');
        const dt = document.createElement('dt'),
          dd = document.createElement('dd');
        dt.textContent = name;
        dd.textContent = v;
        div.append(dt, dd);
        $('traceSummary').append(div);
      }
      status(
        sample.id +
          ' · ' +
          (sample.direct ? 'Reported power' : 'Power calculated from synchronized voltage and current') +
          (result.gaps.length ? ' · Partial coverage' : ' · No gaps flagged at this setting'),
      );
      draw();
    } catch (error) {
      clearResult();
      status(error.message);
    }
  }
  $('chooseTrace').onclick = () => $('traceFile').click();
  $('clearTrace').onclick = forget;
  $('nextGap').onclick = () => {
    if (!result?.gaps.length) return;
    const next = result.gaps.find((g) => g.end > Number(cursor.value)) || result.gaps[0];
    cursor.value = String(next.end);
    point();
  };
  $('traceFile').onchange = (e) => openTrace(e.target.files[0]);
  $('exampleTrace').disabled = typeof window.TRACE_EXAMPLE !== 'string';
  $('exampleTrace').onclick = () => {
    limit.value = '1';
    openTrace(new Blob([window.TRACE_EXAMPLE], { type: 'text/csv' }));
  };
  async function openTrace(f) {
    if (!f) return;
    forget();
    const ticket = generation;
    status('Reading local file…');
    try {
      if (f.size > 5000000) throw new Error('Use a CSV no larger than 5 MB.');
      const bytes = await f.arrayBuffer();
      if (ticket !== generation) return;
      const parsed = TracePreview.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
      let sha = 'Digest unavailable in this browser context.';
      if (window.crypto?.subtle) {
        const hash = await window.crypto.subtle.digest('SHA-256', bytes);
        sha = Array.from(new Uint8Array(hash), (n) => n.toString(16).padStart(2, '0')).join('');
      }
      if (ticket !== generation) return;
      sample = parsed;
      $('digest').textContent = sha;
      cursor.max = String(sample.points.length - 1);
      cursor.value = '0';
      show();
    } catch (error) {
      if (ticket !== generation) return;
      forget();
      status(error.message);
    }
  }
  limit.oninput = show;
  cursor.oninput = point;
  new ResizeObserver(draw).observe(plot);
})();
