'use strict';
(() => {
  const $ = (id) => document.getElementById(id);
  const model = DesignModel,
    saved = [];
  const status = {
    passes: 'Both bounds met',
    power: 'Power shortfall',
    energy: 'Energy shortfall',
    both: 'Both fall short',
  };
  let inputs = { ...model.defaults };
  let prior = null;
  const plot = $('frontier');
  const label = (title, value) => '<div><dt>' + title + '</dt><dd>' + value + '</dd></div>';
  for (const [key, [title, unit, min, max, step]] of Object.entries(model.limits)) {
    const row = document.createElement('label');
    row.htmlFor = 'slider-' + key;
    row.innerHTML =
      '<span>' +
      title +
      '</span><output id="out-' +
      key +
      '" for="slider-' +
      key +
      '"></output>' +
      '<input type="range" min="' +
      min +
      '" max="' +
      max +
      '" step="' +
      step +
      '" id="slider-' +
      key +
      '">';
    const slider = row.querySelector('input');
    slider.oninput = () => {
      clearUndo();
      inputs[key] = Number(slider.value);
      render();
    };
    $('sliders').append(row);
  }
  function chart(result) {
    const w = plot.clientWidth,
      h = plot.clientHeight;
    if (!w || !h) return;
    const left = 64,
      right = w - 15,
      top = 24,
      bottom = h - 46;
    const max = Math.max(result.densityNeeded, inputs.density) * 1.15;
    const scale = 10 ** Math.floor(Math.log10(max / 4));
    const step = [1, 2, 2.5, 5, 10].find((a) => a * scale >= max / 4) * scale;
    const ceiling = Math.ceil(max / step) * step;
    const x = (p) => left + ((right - left) * p) / 75;
    const y = (n) => bottom - ((bottom - top) * n) / ceiling;
    const powerLimit = Math.min(75, Math.max(0, 100 * (1 - result.load / (model.volume * inputs.power))));
    const lower = (result.load * inputs.hours) / ((model.volume * inputs.retention) / 100);
    const minimum = (p) => lower / (1 - p / 100);
    const text = (x, y, t, align = 'middle') =>
      '<text x="' + x + '" y="' + y + '" text-anchor="' + align + '" fill="currentColor">' + t + '</text>';
    let html =
      '<defs><clipPath id="window"><rect x="' +
      left +
      '" y="' +
      top +
      '" width="' +
      (right - left) +
      '" height="' +
      (bottom - top) +
      '"/></clipPath></defs>';
    const path = Array.from(
      { length: 151 },
      (_, i) => (i ? 'L' : 'M') + x(i / 2) + ' ' + y(minimum(i / 2)),
    ).join(' ');
    const cap = x(powerLimit);
    const shade = Array.from({ length: 151 }, (_, i) => {
      const p = (powerLimit * i) / 150;
      return 'L' + x(p) + ' ' + y(minimum(p));
    }).join(' ');
    html +=
      '<g clip-path="url(#window)"><path fill="#d9f3e7" d="M' +
      left +
      ' ' +
      top +
      shade +
      ' L' +
      cap +
      ' ' +
      top +
      ' Z"/>' +
      '<rect fill="#fff0d9" x="' +
      cap +
      '" y="' +
      top +
      '" width="' +
      (right - cap) +
      '" height="' +
      (bottom - top) +
      '"/></g>';
    for (let i = 0; i <= Math.round(ceiling / step); i++) {
      const n = i * step;
      html +=
        '<path d="M' +
        left +
        ' ' +
        y(n) +
        'H' +
        right +
        '" stroke="#d7e2dd"/>' +
        text(left - 8, y(n) + 4, n, 'end');
    }
    for (const n of w < 420 ? [0, 25, 50, 75] : [0, 15, 30, 45, 60, 75]) {
      html += text(x(n), bottom + 18, n + '%');
    }
    html += text(left, 13, 'Wh/L', 'start') + text((left + right) / 2, h - 5, 'Space for hardware');
    html +=
      '<path clip-path="url(#window)" fill="none" stroke="#0a715f" stroke-width="2.5" d="' + path + '"/>';
    if (powerLimit > 0 && powerLimit < 75)
      html +=
        '<path d="M' +
        cap +
        ' ' +
        top +
        'V' +
        bottom +
        '" stroke="#b87722" stroke-width="2" stroke-dasharray="4 3"/>';
    const mx = x(inputs.overhead),
      my = y(inputs.density);
    html +=
      '<path d="M' +
      mx +
      ' ' +
      bottom +
      'V' +
      my +
      'H' +
      left +
      '" fill="none" stroke="#274998" stroke-dasharray="3 4"/>' +
      '<circle cx="' +
      mx +
      '" cy="' +
      my +
      '" r="7" stroke="white" stroke-width="2" fill="#274998"/>';
    plot.innerHTML = html;
    plot.setAttribute(
      'aria-label',
      'Energy density required as hardware volume increases. ' +
        status[result.status] +
        '. Required ' +
        result.densityNeeded.toFixed(2) +
        ' Wh/L and ' +
        result.powerNeeded.toFixed(2) +
        ' W/L.',
    );
  }
  function clearUndo() {
    prior = null;
    $('inverseStatus').textContent = '';
    $('undoSetting').disabled = true;
  }
  $('undoSetting').onclick = () => {
    if (!prior) return;
    const key = prior.key;
    inputs = prior.inputs;
    clearUndo();
    render();
    $('try-' + key)?.focus({ preventScroll: true });
  };
  function inverse(r) {
    const view = $('inverse');
    const pass = r.status === 'passes';
    const boundaries = model.boundaries(inputs);
    const repair = boundaries.filter((b) => b.at !== null && b.key !== 'hours');
    $('inverseHelp').textContent = pass
      ? 'These are the limits on each slider before the current design falls short. Try a boundary to see how much room you have.'
      : repair.length
        ? 'These settings can restore both requirements within the model. Try one change and use Undo to return.'
        : 'No single hardware or storage setting meets the current target. Change more than one assumption or revisit the service.';
    view.replaceChildren();
    for (const { key, label, unit, higher, at, all } of boundaries) {
      const box = document.createElement('div');
      const now = inputs[key];
      const suffix = unit === '%' ? '%' : ' ' + unit;
      const title = document.createElement('span');
      title.textContent = label;
      const current = document.createElement('span');
      current.className = 'boundary';
      current.textContent = 'Now ' + now + suffix;
      const answer = document.createElement('strong');
      answer.textContent =
        at === null
          ? 'No solution in range'
          : all
            ? 'All slider values'
            : (higher ? 'At least ' : 'At most ') + at + suffix;
      box.append(title, current, answer);
      if (at !== null && at !== now) {
        const button = document.createElement('button');
        button.textContent = (key === 'hours' ? 'Set target to ' : 'Try ') + at + suffix;
        button.id = 'try-' + key;
        button.setAttribute('aria-label', label + ' · ' + button.textContent);
        button.onclick = () => {
          prior = { inputs: { ...inputs }, key };
          inputs[key] = at;
          render();
          $('undoSetting').disabled = false;
          $('inverseStatus').textContent =
            label +
            ' changed from ' +
            now +
            suffix +
            ' to ' +
            at +
            suffix +
            '. ' +
            status[model.calculate(inputs).status] +
            '.';
          $('undoSetting').focus({ preventScroll: true });
        };
        box.append(button);
      } else if (now === at) {
        const text = document.createElement('span');
        text.className = 'boundary';
        text.textContent = 'At limit';
        box.append(text);
      }
      view.append(box);
    }
  }
  function render() {
    for (const [key, [, unit]] of Object.entries(model.limits)) {
      $('slider-' + key).value = inputs[key];
      const text = inputs[key] + (unit === '%' ? '' : ' ') + unit;
      $('slider-' + key).setAttribute('aria-valuetext', text);
      $('out-' + key).value = text;
    }
    const r = model.calculate(inputs);
    const hardware =
      r.maxOverhead < -1e-8
        ? 'Even a full cylinder of storage falls short.'
        : 'Hardware can occupy at most ' +
          (Math.floor(Math.max(0, r.maxOverhead) * 100) / 100).toFixed(2) +
          '% at these densities.';
    const duration = r.powerOK
      ? 'Energy budget · ' + r.duration.toFixed(2) + ' h'
      : 'Power limit is below the required load.';
    $('outcome').classList.toggle('miss', r.status !== 'passes');
    $('outcome').innerHTML =
      '<strong>' + status[r.status] + '</strong><div>' + hardware + '</div><div>' + duration + '</div>';
    $('balance').innerHTML =
      label('Storage volume', (r.space * 1000).toFixed(3) + ' cm³') +
      label('Minimum energy density', r.densityNeeded.toFixed(2) + ' Wh/L') +
      label('Minimum sustained power', r.powerNeeded.toFixed(2) + ' W/L') +
      label('Energy needed at output', r.output.toFixed(2) + ' Wh');
    $('ledger').innerHTML =
      label('Before storage', r.capacity.toFixed(3) + ' Wh') +
      label('Lost during storage', r.storageLoss.toFixed(3) + ' Wh') +
      label('After storage', r.usable.toFixed(3) + ' Wh') +
      label('Internal load', r.load.toFixed(3) + ' W') +
      label('Available sustained power', r.availablePower.toFixed(3) + ' W') +
      label('Conversion cost for target', r.conversionWh.toFixed(3) + ' Wh') +
      label('Internal overhead for target', r.auxiliaryWh.toFixed(3) + ' Wh') +
      label('Energy left or missing at target', r.energyMargin.toFixed(3) + ' Wh');
    inverse(r);
    chart(r);
  }
  function report(message) {
    $('designMessage').textContent = message;
  }
  function table() {
    $('savedCount').textContent = saved.length + ' / 10';
    $('downloadDesign').disabled = !saved.length;
    $('savedTable').hidden = !saved.length;
    const body = $('savedTable').querySelector('tbody');
    body.replaceChildren();
    saved.forEach(({ name, inputs: config }, i) => {
      const r = model.calculate(config);
      const row = body.insertRow();
      for (const value of [
        name,
        config.hours + ' h',
        config.overhead + '%',
        r.densityNeeded.toFixed(2) + ' Wh/L',
        r.powerNeeded.toFixed(2) + ' W/L',
        status[r.status],
      ]) {
        row.insertCell().textContent = value;
      }
      const actions = row.insertCell();
      const load = document.createElement('button'),
        remove = document.createElement('button');
      load.textContent = 'Load';
      remove.textContent = 'Remove';
      load.setAttribute('aria-label', 'Load ' + name);
      remove.setAttribute('aria-label', 'Remove ' + name);
      load.onclick = () => {
        inputs = { ...config };
        clearUndo();
        render();
        report('Loaded ' + name + '.');
        $('slider-hours').focus();
      };
      remove.onclick = () => {
        saved.splice(i, 1);
        table();
        report('Removed ' + name + '.');
      };
      actions.append(load, remove);
    });
  }
  $('designReset').onclick = () => {
    inputs = { ...model.defaults };
    clearUndo();
    render();
  };
  $('saveDesign').onsubmit = (e) => {
    e.preventDefault();
    const name = $('designName').value.trim();
    if (!name) return report('Enter a design name.');
    if (saved.some((d) => d.name === name)) return report('Choose a different name for this design.');
    if (saved.length >= 10) return report('Remove a design before adding another.');
    saved.push({ name, inputs: { ...inputs } });
    $('designName').value = '';
    table();
    report('Added ' + name + '.');
  };
  $('downloadDesign').onclick = () => {
    const link = document.createElement('a');
    link.download = 'amperes-designs.json';
    const url = URL.createObjectURL(new Blob([model.encode(saved)], { type: 'application/json' }));
    link.href = url;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
  };
  $('uploadDesign').onclick = () => $('designFile').click();
  $('designFile').onchange = async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    e.target.value = '';
    try {
      if (file.size > 50000) throw new Error('Use a design file smaller than 50 KB.');
      const incoming = model.decode(await file.text());
      if (incoming.length + saved.length > 10) throw new Error('The combined list would exceed ten designs.');
      const names = new Set([...saved, ...incoming].map((d) => d.name));
      if (names.size !== incoming.length + saved.length)
        throw new Error('Duplicate name. Keep each design name unique.');
      saved.push(...incoming);
      table();
      report('Imported ' + incoming.length + ' designs.');
    } catch (error) {
      report(error instanceof SyntaxError ? 'Invalid JSON file.' : error.message);
    }
  };
  new ResizeObserver(() => chart(model.calculate(inputs))).observe(plot);
  render();
  table();
})();
