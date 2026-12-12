const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs'),
  path = require('node:path');
const window = {};
require('node:vm').runInNewContext(fs.readFileSync(path.resolve(__dirname, '../data/evidence.js'), 'utf8'), {
  window,
});
const { paths, studies, gaps } = window.EVIDENCE;
require('node:vm').runInNewContext(
  fs.readFileSync(path.resolve(__dirname, '../data/comparison.js'), 'utf8'),
  { window },
);
test('Comparison matrix links to in-scope observations and never implies matched performance', () => {
  const { columns, rows, categories } = window.COMPARISON;
  assert.equal(columns.length, 6);
  for (const path of paths) {
    assert.equal(Object.keys(rows[path.id]).length, columns.length);
    for (const col of columns) {
      assert.ok(path.gaps.includes(col.gap));
      const [type, label, id, description] = rows[path.id][col.key];
      assert.ok(categories[type] && label && description);
      if (id) assert.ok(path.observations.some((o) => o.id === id));
      if (['direct', 'related', 'exceeds'].includes(type)) assert.ok(id);
      if (col.key === 'matched') assert.ok(['open', 'separate'].includes(type));
    }
  }
});
test('Scope is explicit for the high-rate liquids and indirect solar conversion', () => {
  const { rows } = window.COMPARISON;
  const ref = require('../../data/reference.json');
  const fluids = paths.find(p => p.id === 'dhfl').observations.find(o => o.id === 'fluids');
  assert.equal(fluids.value, 9 + 36);
  assert.equal(fluids.unit, 'mL');
  assert.ok(fluids.value > ref.bounding_volume_cm3);
  assert.equal(rows.dhfl.volume[0], 'exceeds');
  assert.equal(rows.dhfl.volume[2], fluids.id);
  assert.equal(rows.solar.discharge[0], 'related');
  assert.equal(rows.solar.discharge[2], 'thermal');
});
test('Each question and each study is reachable, all observations have a source and a limit', () => {
  const seen = new Set(),
    questions = new Set(),
    observations = new Set();
  assert.equal(paths.length, 4);
  assert.equal(new Set(paths.map((p) => p.id)).size, 4);
  for (const p of paths) {
    assert.ok(p.name && p.model && p.analogy && p.next && p.service);
    assert.equal(new Set(p.gaps).size, p.gaps.length);
    for (const issue of p.gaps) {
      const gap = gaps[issue];
      assert.ok(gap.question && gap.close && gap.unit);
      questions.add(issue);
    }
    for (const item of p.observations) {
      const study = studies[item.study];
      assert.ok(study.title && study.level);
      if (study.url.startsWith('../')) assert.ok(fs.existsSync(path.resolve(__dirname, '..', study.url)));
      else assert.equal(new URL(study.url).protocol, 'https:');
      assert.ok(item.detail && item.limit && item.type && item.boundary);
      assert.ok(!observations.has(item.id));
      observations.add(item.id);
      if (item.value !== undefined) assert.ok(Number.isFinite(item.value) && item.metric && item.unit);
      seen.add(item.study);
    }
  }
  assert.deepEqual(seen, new Set(Object.keys(studies)));
  assert.deepEqual(questions, new Set(Object.keys(gaps)));
});
