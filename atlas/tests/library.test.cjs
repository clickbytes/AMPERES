const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const makeLibrary = require('../model.js');
const window = {};
vm.runInNewContext(fs.readFileSync(path.resolve(__dirname, '../data/quinones/catalog.js'), 'utf8'), {
  window,
});
const { fields, rows, scale, byID } = makeLibrary(window.QUINONES);
test('Saved views require compatible source, fields, ranges and visible selection', () => {
  const { parseView } = makeLibrary(window.QUINONES);
  const axes = Object.keys(fields).slice(0, 5);
  const view = {
    schema: 'amperes-atlas/map/1',
    dataset: 'quinones-bcfffd2871d7',
    axes,
    x: axes[0],
    y: axes[1],
    nitrogen: [0, 1, 2, 3],
    flagged: false,
    term: '',
    state: 'reduced',
    selection: rows[0].id,
    pin: rows[1].id,
    ranges: [],
    coverage: true,
    bands: 6,
    region: 0,
  };
  const open = (changes) => parseView(JSON.stringify({ ...view, ...changes }));
  assert.deepEqual(open({}), view);
  assert.equal(open({ nitrogen: [], selection: null }).pin, rows[1].id);
  for (const invalid of [
    { dataset: 'other' },
    { x: '__proto__' },
    { axes: Array(5).fill(axes[0]) },
    { nitrogen: [] },
    { selection: 'unknown' },
    { region: -1 },
    { ranges: [{ key: axes[0], low: 2, high: 1 }] },
    { ranges: [{ key: axes[0], low: '2', high: null }] },
  ])
    assert.throws(() => open(invalid));
  assert.throws(() => parseView(' '.repeat(16001)), /16 KB/);
});
test('Multidimensional filters intersect conditions and preserve exact endpoints', () => {
  const { filter } = makeLibrary(window.QUINONES);
  const ns = new Set([0, 1, 2, 3]);
  const first = rows[0];
  const conditions = Object.keys(fields).map((key) => ({ key, low: first[key], high: first[key] }));
  assert.ok(filter(conditions, ns, '', false).some((r) => r.id === first.id));
  assert.equal(filter([], ns, '138558_B3LYP', true).length, 1);
  assert.throws(() => filter([{ key: 'MW', low: 300, high: 200 }], ns, '', false));
  assert.throws(() => filter([{ key: 'invalid', low: 1, high: null }], ns, '', false));
  assert.equal(filter([{ key: 'deltaE_V', low: null, high: 0 }], ns, '', false).length, 1);
});

test('Full dataset, one source key per row and 22 named dimensions', () => {
  assert.equal(Object.keys(fields).length, 22);
  assert.equal(rows.length, 494);
  assert.equal(byID.size, rows.length);
  for (const [i, row] of rows.entries()) {
    assert.equal(row.line, i + 2);
    for (const key of Object.keys(fields)) assert.ok(Number.isFinite(row[key]));
  }
});
test('Every dimension projects inside the chart at desktop and mobile widths', () => {
  for (const key of Object.keys(fields)) {
    for (const [start, end, count] of [
      [64, 245, 4],
      [64, 870, 8],
      [290, 18, 6],
    ]) {
      const { ticks, at } = scale(key, start, end, count);
      assert.ok(ticks.length >= 2);
      for (const value of [...ticks, ...rows.map((row) => row[key])]) {
        assert.ok(at(value) >= Math.min(start, end) && at(value) <= Math.max(start, end), key);
      }
    }
  }
});
test('Known issues remain visible in their original records', () => {
  assert.equal(rows.filter((row) => row.flags.length).length, 2);
  assert.equal(byID.get('138558_b3lyp').deltaE_V, -0.11);
  assert.equal(byID.get('138558_b3lyp').flags.length, 1);
  const mismatch = byID.get('68487052_b3lyp');
  assert.equal(mismatch.nAtom, 14);
  assert.equal(mismatch.geometry.start.length, 10);
  assert.equal(mismatch.flags.length, 1);
});
test('Coverage uses every record exactly once across all 462 ordered axis pairs', () => {
  const lib = makeLibrary(window.QUINONES);
  const subset = lib.rows.filter((r) => r.nN === 0);
  const keys = Object.keys(lib.fields);
  for (const x of keys)
    for (const y of keys) {
      if (x === y) continue;
      const { cells, a, b } = lib.occupancy(x, y, 6, subset);
      assert.equal(new Set(cells.flatMap((c) => c.all)).size, 494);
      assert.equal(
        cells.reduce((sum, c) => sum + c.all.length, 0),
        494,
      );
      assert.equal(
        cells.reduce((sum, c) => sum + c.shown.length, 0),
        subset.length,
      );
      for (const dim of [a, b]) {
        assert.equal(dim.index(dim.min), 0);
        assert.equal(dim.index(dim.max), dim.count - 1);
        dim.ranges.forEach((range, i) => assert.equal(dim.index(range.lo), i));
      }
      for (const item of cells) {
        for (const row of item.all) {
          for (const [k, range] of [
            [x, a.ranges[item.col]],
            [y, b.ranges[item.row]],
          ]) {
            assert.ok(row[k] >= range.lo && (range.closed ? row[k] <= range.hi : row[k] < range.hi));
          }
        }
        assert.ok(item.shown.every((r) => r.nN === 0));
      }
    }
});
test('Both coordinate sets exist for each source and preserve all non-Li atoms', () => {
  const counts = (points) =>
    points
      .map((a) => a[0])
      .filter((a) => a !== 'Li')
      .sort()
      .join(';');
  const files = new Set();
  for (const { geometry: g } of rows) {
    assert.ok(g.reduced.some((a) => a[0] === 'Li'));
    assert.equal(counts(g.start), counts(g.reduced));
    files.add(g.file);
  }
  assert.equal(files.size, 494);
});
