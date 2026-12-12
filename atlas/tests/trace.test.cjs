const { test } = require('node:test');
const assert = require('node:assert/strict');
const { parse, inspect, header } = require('../trace-model.js');
const csv = (...rows) => [header, ...rows].join('\n');
const first = 'demo,0,0,power,2.16,W,ok,,a';
const last = 'demo,1,60,power,2.16,W,ok,,b';
test('Inclusive decimal interval limits remain stable for fractional samples', () => {
  for (const [start, end, limit, count] of [
    ['0.3', '0.4', 0.1, 1],
    ['10000.3', '10000.4000001', 0.1, 0],
    ['3e-8', '4e-8', 1e-8, 1],
    ['0.3', '0.4000000000000001', 0.1, 0],
  ]) {
    const input = csv(first.replace(',0,power', ',' + start + ',power'), last.replace('60', end));
    assert.equal(inspect(parse(input), limit).count, count);
  }
});
test('Measured power, exact VI pairs, seconds to Wh and independent ramp area', () => {
  const direct = parse(csv(first, last));
  const equivalent = parse(
    csv(
      'demo,0,0,current,0.6,A,ok,,a',
      'demo,0,0,voltage,3.6,V,ok,,b',
      'demo,1,60,current,0.6,A,ok,,c',
      'demo,1,60,voltage,3.6,V,ok,,d',
    ),
  );
  for (const sample of [direct, equivalent])
    assert.ok(Math.abs(inspect(sample, 60).energyWh - 0.036) < 1e-12);
  const ramp = parse(csv('demo,0,2,power,1,W,ok,,a', 'demo,1,12,power,3,W,ok,,b'));
  assert.ok(Math.abs(inspect(ramp, 10).energyWh - 20 / 3600) < 1e-12);
});
test('Reject time reversal, bad units, missing locators, non-finite values and mixed clocks', () => {
  for (const row of [
    'demo,1,0,power,2.16,W,ok,,b',
    'demo,0,60,power,2.16,W,ok,,b',
    'other,1,60,power,2.16,W,ok,,b',
    'demo,1,60,power,-1,W,ok,,b',
    'demo,1,60,power,2.16,V,ok,,b',
    'demo,1,60,power,2.16,W,ok,,',
    'demo,1,60,power,NaN,W,ok,,b',
    'demo,1,60,power,1e999,W,ok,,b',
    'demo,1,60,power,,W,ok,,b',
    'demo,1,60,power,,W,missing,,b',
    'demo,1,60,power,1,W,missing,gap,b',
    'demo,1,60,voltage,2.16,V,ok,,b',
    'demo,1,60,power,2.16,W,ok,,"broken',
    'demo,1,60,power,2.16,W,ok,,a,b',
    'demo,1,60,power,2.16,W,ok,,b\u0000',
  ]) {
    assert.throws(() => parse(csv(first, row)), row);
  }
  assert.throws(
    () =>
      parse(
        csv(
          'demo,0,0,current,1,A,ok,,a',
          'demo,0,0,voltage,2,V,ok,,b',
          'demo,1,60,current,1,A,ok,,c',
          'demo,1,61,voltage,2,V,ok,,d',
        ),
      ),
    /clocks/,
  );
});
test('Upper input limit preserves a nonzero first timestamp and rejects one excess row', () => {
  const records = Array.from({ length: 50001 }, (_, i) =>
    ['test', i, 100 + i, 'power', 1, 'W', 'ok', '', i].join(','),
  );
  const full = parse([header, ...records.slice(0, 50000)].join('\r\n'));
  const report = inspect(full, 1);
  assert.equal(full.points[0].t, 100);
  assert.equal(report.count, 49999);
  assert.equal(report.seconds, 49999);
  assert.equal(report.energyWh, 49999 / 3600);
  assert.throws(() => parse([header, ...records].join('\n')), /50,000/);
});
test('No hidden interpolation and no zero substituted for an unknown reading', () => {
  const quoted = parse(
    csv(first, 'demo,1,1,power,,W,missing,"a, ""quoted"" gap",b', 'demo,2,2,power,0,W,ok,,c'),
  );
  assert.equal(quoted.points[1].sources[0].reason, 'a, "quoted" gap');
  assert.equal(inspect(quoted, 60).energyWh, null);
  assert.equal(inspect(quoted, 60).excluded.missing, 2);
  assert.equal(inspect(parse(csv(first, last)), 59).excluded.interval, 1);
  assert.equal(inspect(parse(csv(first, last.replace(',1,', ',2,'))), 60).excluded.sequence, 1);
  const zero = parse(csv('demo,0,1,power,0,W,ok,,a', 'demo,1,2,power,0,W,ok,,b'));
  assert.equal(inspect(zero, 1).energyWh, 0);
  assert.throws(() => inspect(quoted, 0));
});
