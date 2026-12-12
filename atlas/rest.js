'use strict';
(() => {
  const $ = (id) => document.getElementById(id);
  const cells = window.REST_DATA;
  const selector = $('restCell'),
    level = $('restLevel'),
    metric = $('restMetric'),
    span = $('restWindow');
  const chart = $('restChart'),
    minute = $('minute');
  const kinds = [
    { key: 'charge', label: 'After charge', color: '#107765' },
    { key: 'discharge', label: 'After discharge', color: '#a75619' },
  ];
  const pair = (a, b) => '<div><dt>' + a + '</dt><dd>' + b + '</dd></div>';
  const duration = (m) => Math.floor(m / 60) + ' h ' + (m % 60) + ' min';
  const voltage = (v) => Number(v.toFixed(7)) + ' V';
  const difference = (v, v0) => Number(((v - v0) * 1000).toFixed(4)) + ' mV';
  const value = (t, i) => (metric.value === 'volts' ? t.volts[i] : (t.volts[i] - t.volts[0]) * 1000);
  let traces = [],
    x,
    y;
  for (const c of cells) selector.add(new Option(c.maker + ' · ' + c.chemistry, c.code));
  function selectCell() {
    const cell = cells[selector.selectedIndex],
      previous = Number(level.value || 50);
    const all = [...new Set([...cell.charge, ...cell.discharge].map((t) => t.target))].sort((a, b) => a - b);
    level.replaceChildren(...all.map((n) => new Option(n + '%', n)));
    level.value = String(all.includes(previous) ? previous : all.includes(50) ? 50 : 100);
    $('specimenName').textContent = cell.maker + ' · ' + cell.code;
    $('metadata').innerHTML =
      pair('Source ID', cell.id) +
      pair('Chemistry label', cell.chemistry) +
      pair('Cell format', cell.format) +
      pair('Nominal capacity', cell.capacity + ' mAh') +
      pair('Nominal voltage', cell.nominal + ' V') +
      pair('Ambient', '23 ± 2 °C') +
      pair('Humidity', '65 ± 20% RH') +
      pair('External load', 'Disconnected');
    selectLevel();
  }
  function selectLevel() {
    const cell = cells[selector.selectedIndex];
    traces = kinds.flatMap((k) =>
      cell[k.key].filter((t) => t.target === Number(level.value)).map((t) => ({ ...k, ...t })),
    );
    $('restKey').innerHTML = traces.map((t) => '<span class="' + t.key + '">' + t.label + '</span>').join('');
    $('restScope').textContent =
      traces.length === 2
        ? 'One specimen, two paths to the same target. The target is a conditioning label. Actual stored energy may differ.'
        : 'Only one history was recorded for this target. Choose Lithium Werks at 50% to see two paths to the same target.';
    $('downloads').innerHTML = traces
      .map(
        (t) =>
          '<div><a download href="data/rest/' +
          t.source +
          '">' +
          t.label +
          ' · CSV ↓</a><div class="boundary">' +
          t.column +
          '</div></div>',
      )
      .join('');
    draw();
  }
  function draw() {
    const w = chart.clientWidth,
      h = chart.clientHeight,
      end = Number(span.value);
    minute.max = String(end);
    if (!w || !h || !traces.length) return;
    const left = 65,
      right = w - 12,
      top = 20,
      bottom = h - 46;
    const samples = traces.flatMap((t) => t.volts.slice(0, end + 1).map((_, i) => value(t, i)));
    const lo = Math.min(...samples),
      hi = Math.max(...samples);
    const base = (hi - lo || 0.001) / 5;
    const unit = 10 ** Math.floor(Math.log10(base));
    const step = [1, 2, 2.5, 5, 10].find((i) => unit * i >= base) * unit;
    const first = Math.floor(lo / step),
      last = Math.max(first + 1, Math.ceil(hi / step));
    const pad = (last - first) * step * 0.04;
    y = (n) => bottom - ((n - first * step + pad) * (bottom - top)) / ((last - first) * step + 2 * pad);
    x = (i) => left + (i * (right - left)) / end;
    const label = (a, b, s, align = 'middle') =>
      '<text x="' + a + '" y="' + b + '" text-anchor="' + align + '" fill="currentColor">' + s + '</text>';
    let html = label(left, 12, metric.value === 'volts' ? 'V' : 'mV', 'start');
    for (let i = first; i <= last; i++) {
      const n = i * step;
      html +=
        '<path d="M' +
        left +
        ' ' +
        y(n) +
        'H' +
        right +
        '" stroke="#dce4df"/>' +
        label(left - 8, y(n) + 4, Number(n.toPrecision(7)), 'end');
    }
    const divisions = end === 15 ? 3 : w < 420 ? 4 : 6;
    for (let i = 0; i <= divisions; i++) {
      const n = (end * i) / divisions;
      html += label(x(n), bottom + 18, end >= 360 ? n / 60 : n);
    }
    html += label((left + right) / 2, h - 4, end >= 360 ? 'Hours' : 'Minutes');
    for (const t of traces) {
      let d = '';
      for (let i = 0; i <= end; i++) d += (i ? 'L' : 'M') + x(i).toFixed(3) + ' ' + y(value(t, i)).toFixed(3);
      html +=
        '<path class="trace" fill="none" stroke="' +
        t.color +
        '" stroke-width="2" ' +
        (t.key === 'discharge' ? 'stroke-dasharray="6 3" ' : '') +
        'd="' +
        d +
        '"/>';
    }
    chart.innerHTML = html + '<g id="crosshair"></g>';
    chart.setAttribute(
      'aria-label',
      selector.selectedOptions[0].text +
        ' at ' +
        level.value +
        '% target. ' +
        traces
          .map((t) => t.label + ' from ' + voltage(t.volts[0]) + ' to ' + voltage(t.volts[end]))
          .join('. ') +
        ' over ' +
        duration(end) +
        '. Values available in the table using the time slider.',
    );
    cursor();
  }
  function cursor() {
    const i = Number(minute.value),
      cross = $('crosshair');
    $('timeLabel').value = duration(i);
    minute.setAttribute('aria-valuetext', duration(i));
    if (cross) {
      cross.innerHTML =
        '<path d="M' +
        x(i) +
        ' 20V' +
        (chart.clientHeight - 46) +
        '" stroke="#647573" stroke-dasharray="3 3"/>' +
        traces
          .map(
            (t) =>
              '<circle r="5" cx="' +
              x(i) +
              '" cy="' +
              y(value(t, i)) +
              '" fill="' +
              t.color +
              '" stroke="white" stroke-width="2"/>',
          )
          .join('');
    }
    $('readings').querySelector('tbody').innerHTML = traces
      .map(
        (t) =>
          '<tr><th scope="row">' +
          t.label +
          '</th><td>' +
          voltage(t.volts[0]) +
          '</td><td>' +
          voltage(t.volts[i]) +
          '</td><td>' +
          difference(t.volts[i], t.volts[0]) +
          '</td></tr>',
      )
      .join('');
  }
  chart.onclick = (e) => {
    const rect = chart.getBoundingClientRect();
    minute.value = String(
      Math.round(((e.clientX - rect.left - 65) / (rect.width - 77)) * Number(span.value)),
    );
    cursor();
  };
  minute.oninput = cursor;
  selector.onchange = selectCell;
  level.onchange = selectLevel;
  metric.onchange = draw;
  span.onchange = draw;
  selectCell();
  new ResizeObserver(draw).observe(chart);
})();
