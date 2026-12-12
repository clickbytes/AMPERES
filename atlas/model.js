'use strict';
// Reshape the raw numeric vectors once. All selection uses source names.
function makeLibrary(catalog) {
  const fields = Object.fromEntries(catalog.fields.map(([key, label, unit]) => [key, { key, label, unit }]));
  const rows = catalog.points.map(([id, ...values], i) => {
    const row = { id, line: i + 2, geometry: catalog.geometry[id] };
    catalog.fields.forEach(([key], n) => {
      row[key] = values[n];
    });
    row.flags = [];
    if (row.deltaE_V < 0.3 || row.deltaE_V > 2.8) {
      row.flags.push('The paper describes a range of 0.3–2.8 V. This source value falls outside that range.');
    }
    if (row.geometry.mismatch) {
      row.flags.push(
        'The CSV lists 14 atoms and the initial XYZ file lists 10. Treat the identity as unresolved.',
      );
    }
    return row;
  });
  const byID = new Map(rows.map((row) => [row.id, row]));
  function scale(key, start, end, count) {
    const values = rows.map((r) => r[key]);
    const lo = Math.min(...values),
      hi = Math.max(...values);
    const raw = (hi - lo || 1) / count;
    const power = 10 ** Math.floor(Math.log10(raw));
    const nice = [1, 2, 2.5, 5, 10].find((n) => n * power >= raw) * power;
    const step = ['count', 'bonds'].includes(fields[key].unit) ? Math.max(1, Math.ceil(nice)) : nice;
    const first = Math.floor(lo / step),
      last = Math.ceil(hi / step);
    const ticks = Array.from({ length: last - first + 1 }, (_, i) =>
      Number(((first + i) * step).toPrecision(8)),
    );
    const pad = (hi - lo || 1) * 0.06;
    return {
      ticks,
      at: (value) =>
        start + ((end - start) * (value - first * step + pad)) / ((last - first) * step + 2 * pad),
    };
  }
  function filter(ranges, enabled, term, flagged) {
    for (const { key, low, high } of ranges) {
      if (!Object.hasOwn(fields, key)) throw new Error('Unknown field');
      if ((low !== null && !Number.isFinite(low)) || (high !== null && !Number.isFinite(high)))
        throw new Error('Invalid number');
      if (low !== null && high !== null && low > high) throw new Error('Lower limit exceeds upper limit');
    }
    return rows.filter(
      (r) =>
        enabled.has(r.nN) &&
        r.id.includes(term.toLowerCase().trim()) &&
        (!flagged || r.flags.length > 0) &&
        ranges.every(
          ({ key, low, high }) => (low === null || r[key] >= low) && (high === null || r[key] <= high),
        ),
    );
  }
  function bins(key, requested) {
    if (!Object.hasOwn(fields, key) || !Number.isInteger(requested) || requested < 1 || requested > 20) {
      throw new Error('Unsupported bin definition');
    }
    const values = rows.map((row) => row[key]);
    const min = Math.min(...values),
      max = Math.max(...values);
    const discrete = ['bonds', 'count'].includes(fields[key].unit);
    // Both extremes belong to the domain. For counts, end one integer past max.
    const last = discrete ? max + 1 : max;
    const count = Math.max(1, Math.min(requested, discrete ? last - min : max === min ? 1 : requested));
    const edges = Array.from({ length: count + 1 }, (_, i) => {
      if (i === count) return last;
      const offset = ((last - min) * i) / count;
      return min + (discrete ? Math.floor(offset) : offset);
    });
    const index = (value) => {
      if (!Number.isFinite(value) || value < min || value > max)
        throw new Error('Value outside source range');
      const next = edges.findIndex((edge) => edge > value);
      return next === -1 ? count - 1 : next - 1;
    };
    const ranges = edges.slice(0, -1).map((lo, i) => ({
      lo,
      hi: edges[i + 1] - (discrete ? 1 : 0),
      closed: discrete || i === count - 1,
    }));
    return { key, min, max, count, ranges, index };
  }
  function occupancy(x, y, requested, visible) {
    const a = bins(x, requested),
      b = bins(y, requested);
    const cells = Array.from({ length: a.count * b.count }, (_, i) => ({
      col: i % a.count,
      row: Math.floor(i / a.count),
      all: [],
      shown: [],
    }));
    const subset = new Set(visible);
    for (const r of rows) {
      const item = cells[a.index(r[x]) + b.index(r[y]) * a.count];
      item.all.push(r);
      if (subset.has(r)) item.shown.push(r);
    }
    return { a, b, cells };
  }
  function parseView(text) {
    if (typeof text !== 'string' || text.length > 16000)
      throw new Error('Use an Atlas map file up to 16 KB.');
    const v = JSON.parse(text);
    if (v?.schema !== 'amperes-atlas/map/1' || v.dataset !== 'quinones-bcfffd2871d7')
      throw new Error('Expected an Atlas map for this quinone dataset.');
    const check = (condition, what) => {
      if (!condition) throw new Error('Invalid map ' + what + '.');
    };
    const field = (k) => typeof k === 'string' && Object.hasOwn(fields, k);
    check(field(v.x) && field(v.y) && v.x !== v.y, 'axes');
    check(
      Array.isArray(v.axes) && v.axes.length === 5 && new Set(v.axes).size === 5 && v.axes.every(field),
      'profile axes',
    );
    check(
      Array.isArray(v.nitrogen) &&
        v.nitrogen.every((i) => [0, 1, 2, 3].includes(i)) &&
        new Set(v.nitrogen).size === v.nitrogen.length,
      'nitrogen groups',
    );
    check(
      typeof v.term === 'string' &&
        v.term.length <= 128 &&
        !/[\x00-\x1f]/.test(v.term) &&
        typeof v.flagged === 'boolean',
      'filters',
    );
    check(['start', 'reduced'].includes(v.state), 'molecular state');
    check(v.pin === null || byID.has(v.pin), 'pin');
    check(
      Array.isArray(v.ranges) && v.ranges.length <= 5 && v.ranges.every((r) => r && field(r.key)),
      'ranges',
    );
    const matches = filter(v.ranges, new Set(v.nitrogen), v.term, v.flagged);
    check(matches.length ? matches.some((r) => r.id === v.selection) : v.selection === null, 'selection');
    check([4, 6, 8].includes(v.bands) && typeof v.coverage === 'boolean', 'coverage');
    if (v.coverage) {
      const { cells } = occupancy(v.x, v.y, v.bands, matches);
      check(Number.isInteger(v.region) && !!cells[v.region], 'region');
    }
    return v;
  }
  return { fields, rows, byID, scale, filter, bins, occupancy, parseView };
}
if (typeof module !== 'undefined') module.exports = makeLibrary;
