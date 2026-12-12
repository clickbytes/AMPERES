'use strict';
// This is a requirements calculator, not a measured cell curve.
// Volume is in litres, power in watts and energy in watt-hours.
const DesignModel = (() => {
  const limits = {
    hours: ['Target runtime', 'h', 1, 12, 0.25, 5],
    overhead: ['Space for hardware', '%', 0, 75, 1, 10],
    efficiency: ['Output efficiency', '%', 50, 100, 1, 90],
    retention: ['Energy left after storage', '%', 10, 100, 1, 100],
    auxiliary: ['Internal overhead', 'mW', 0, 500, 5, 0],
    density: ['Available energy density', 'Wh/L', 100, 3000, 10, 800],
    power: ['Sustained power density', 'W/L', 10, 2000, 5, 250],
  };
  const defaults = Object.fromEntries(Object.entries(limits).map(([k, a]) => [k, a[5]]));
  const service = { outputW: 2.16, diameterMm: 18.6, heightMm: 65.2, ambientC: 25, nominalWh: 10.8 };
  const volume = (Math.PI * (service.diameterMm / 2) ** 2 * service.heightMm) / 1e6;
  function validate(s) {
    if (!s || typeof s !== 'object' || Array.isArray(s)) throw new Error('Expected a set of design inputs.');
    if (Object.keys(s).some((k) => !Object.hasOwn(limits, k))) throw new Error('Unknown design input.');
    for (const [k, [label, unit, min, max, step]] of Object.entries(limits)) {
      const v = s[k];
      if (!Number.isFinite(v) || v < min || v > max || !Number.isInteger((v - min) / step)) {
        throw new Error(label + ' must be ' + min + '–' + max + ' ' + unit + ' in steps of ' + step + '.');
      }
    }
  }
  function calculate(s) {
    validate(s);
    const rate = s.retention / 100;
    const space = volume * (1 - s.overhead / 100);
    const load = service.outputW / (s.efficiency / 100) + s.auxiliary / 1000;
    const powerNeeded = load / space;
    const densityNeeded = (powerNeeded * s.hours) / rate;
    const capacity = s.density * space;
    const usable = capacity * rate;
    const output = service.outputW * s.hours;
    const availablePower = space * s.power;
    const duration = usable / load;
    const spaceForEnergy = (load * s.hours) / (rate * s.density);
    const spaceForPower = load / s.power;
    const requiredVolume = Math.max(spaceForEnergy, spaceForPower);
    const maxOverhead = 100 * (1 - requiredVolume / volume);
    const energyOK = duration + 1e-10 >= s.hours;
    const powerOK = availablePower + 1e-10 >= load;
    return {
      space,
      load,
      powerNeeded,
      densityNeeded,
      capacity,
      usable,
      output,
      availablePower,
      duration,
      requiredVolume,
      maxOverhead,
      energyOK,
      powerOK,
      status: energyOK ? (powerOK ? 'passes' : 'power') : powerOK ? 'energy' : 'both',
      storageLoss: capacity - usable,
      auxiliaryWh: (s.auxiliary / 1000) * s.hours,
      conversionWh: output * (100 / s.efficiency - 1),
      energyMargin: usable - load * s.hours,
    };
  }
  // Search from the least to the most favorable setting on one slider.
  // Only a validated value on the actual slider grid may be returned.
  function boundaries(s) {
    validate(s);
    return Object.entries(limits).map(([key, [label, unit, min, max, step]]) => {
      const higher = ['density', 'power', 'retention', 'efficiency'].includes(key);
      const n = (max - min) / step;
      const setting = (i) => (higher ? min + i * step : max - i * step);
      let lo = 0,
        hi = n + 1;
      while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        const test = { ...s, [key]: setting(mid) };
        if (calculate(test).status === 'passes') hi = mid;
        else lo = mid + 1;
      }
      return { key, label, unit, higher, at: lo <= n ? setting(lo) : null, all: lo === 0 };
    });
  }
  function encode(list) {
    return JSON.stringify({ schema: 'amperes-atlas/designs/1', designs: list }, null, 2);
  }
  function decode(text) {
    if (text.length > 50000) throw new Error('Use a design file smaller than 50 KB.');
    const data = JSON.parse(text);
    if (
      data?.schema !== 'amperes-atlas/designs/1' ||
      !Array.isArray(data.designs) ||
      data.designs.length > 10
    )
      throw new Error('Expected an Atlas v1 file with up to ten designs.');
    return data.designs.map((entry) => {
      if (typeof entry?.name !== 'string' || !entry.name.trim() || entry.name.length > 48)
        throw new Error('Each design needs a name up to 48 characters long.');
      validate(entry.inputs);
      return { name: entry.name.trim(), inputs: { ...entry.inputs } };
    });
  }
  return { limits, defaults, service, volume, calculate, boundaries, encode, decode };
})();
if (typeof module !== 'undefined') module.exports = DesignModel;
