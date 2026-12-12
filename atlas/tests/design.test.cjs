const { test } = require('node:test');
const assert = require('node:assert/strict');
const model = require('../design-model.js');
const ref = require('../../data/reference.json');
function near(a, b) {
  assert.ok(Math.abs(a - b) < 1e-9, JSON.stringify({ a, b }));
}
test('Geometry and nominal anchor agree with the reference file', () => {
  near(model.volume * 1000, ref.bounding_volume_cm3);
  near(model.service.nominalWh, ref.nominal_energy_Wh);
  near(model.service.diameterMm, ref.max_diameter_mm);
  near(model.service.heightMm, ref.max_height_mm);
  near(model.calculate(model.defaults).output, ref.nominal_energy_Wh);
  assert.equal(ref.matched_delivered_Wh, null);
});
test('Guide walkthrough crosses the hardware limit between 15% and 16%', () => {
  const baseline = model.calculate(model.defaults);
  near(baseline.load * model.defaults.hours, 12);
  assert.equal(baseline.maxOverhead.toFixed(2), '15.33');
  for (const overhead of [10, 15, 16, 20]) {
    const r = model.calculate({ ...model.defaults, overhead });
    assert.equal(r.energyOK, overhead <= 15);
    assert.ok(r.powerOK);
  }
});
test('Both independent checks can fail or pass separately', () => {
  for (const [density, power, status] of [
    [100, 10, 'both'],
    [800, 10, 'power'],
    [100, 250, 'energy'],
    [800, 250, 'passes'],
  ]) {
    assert.equal(model.calculate({ ...model.defaults, density, power }).status, status);
  }
});
test('Independent energy ledger in joules closes at slider endpoints and midpoints', () => {
  const units = ref.bounding_volume_cm3 / 1000;
  let checked = 0;
  function verify(s) {
    const r = model.calculate(s);
    const total = ((units * (100 - s.overhead)) / 100) * s.density * 3600;
    const retained = (total * s.retention) / 100;
    const during = ((2160 * 100) / s.efficiency + s.auxiliary) * s.hours * 3.6;
    near(r.energyMargin * 3600, retained - during);
    near((r.output + r.conversionWh + r.auxiliaryWh + r.storageLoss + r.energyMargin) * 3600, total);
    near(((r.densityNeeded * units * (1 - s.overhead / 100) * s.retention) / 100) * 3600, during);
    near(r.powerNeeded * units * (1 - s.overhead / 100) * s.hours * 3600, during);
    assert.equal(r.energyOK, retained >= during);
    assert.equal(
      r.powerOK,
      ((((units * (100 - s.overhead)) / 100) * s.power - s.auxiliary / 1000) * s.efficiency) / 100 >= 2.16,
    );
    assert.equal(r.status === 'passes', s.overhead <= r.maxOverhead);
    checked++;
  }
  function visit(s, keys) {
    if (!keys.length) return verify(s);
    const [key, ...rest] = keys;
    const [, , min, max, step] = model.limits[key];
    for (const value of [min, min + step * Math.floor((max - min) / (2 * step)), max])
      visit({ ...s, [key]: value }, rest);
  }
  visit({}, Object.keys(model.limits));
  assert.equal(checked, 2187);
});
test('Versioned design exchange rejects incomplete or impossible inputs', () => {
  const valid = { name: 'Trial A', inputs: { ...model.defaults } };
  assert.deepEqual(model.decode(model.encode([valid])), [valid]);
  for (const inputs of [
    null,
    {},
    [],
    { ...valid.inputs, efficiency: 0 },
    { ...valid.inputs, retention: -10 },
    { ...valid.inputs, hours: 5.1 },
    { ...valid.inputs, unknown: 1 },
    { ...valid.inputs, power: '100' },
  ]) {
    assert.throws(() => model.decode(model.encode([{ name: 'Trial', inputs }])));
  }
  assert.throws(() => model.decode(model.encode(Array(11).fill(valid))));
  assert.throws(() => model.decode('x'.repeat(50001)));
  assert.throws(() => model.decode('{}'));
});
test('Single-input limits match exhaustive checks in joules on the slider grid', () => {
  const extreme = (which) => Object.fromEntries(Object.entries(model.limits).map(([k, a]) => [k, a[which]]));
  const examples = [
    model.defaults,
    { ...model.defaults, density: 300 },
    { ...model.defaults, power: 60 },
    { ...model.defaults, density: 300, power: 60 },
    extreme(2),
    extreme(3),
    {
      ...model.defaults,
      hours: 12,
      overhead: 75,
      efficiency: 50,
      retention: 10,
      power: 10,
      density: 100,
      auxiliary: 500,
    },
    { ...model.defaults, hours: 1, overhead: 0, efficiency: 100, retention: 100, power: 2000, density: 3000 },
  ];
  for (const s of examples) {
    for (const b of model.boundaries(s)) {
      const [, , min, max, step] = model.limits[b.key];
      const ok = [];
      for (let value = min; value <= max; value += step) {
        const f = { ...s, [b.key]: value };
        const litres = ((ref.bounding_volume_cm3 / 1000) * (100 - f.overhead)) / 100;
        const supply = (f.density * litres * 3600 * f.retention) / 100;
        const avg = supply / (3600 * f.hours);
        const watts = ((Math.min(avg, f.power * litres) - f.auxiliary / 1000) * f.efficiency) / 100;
        if (watts >= 2.16) ok.push(value);
      }
      const needHigher = ['efficiency', 'retention', 'density', 'power'].includes(b.key);
      assert.equal(b.at, ok.length ? ok.at(needHigher ? 0 : -1) : null);
      assert.equal(b.all, ok.length === (max - min) / step + 1);
    }
  }
});
