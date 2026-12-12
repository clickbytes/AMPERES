'use strict';
function profileView(library, onPick) {
  const { fields, rows } = library;
  const $ = (id) => document.getElementById(id);
  const plot = $('profiles'),
    key = $('profileKey'),
    controls = $('dimensions');
  const defaults = ['MW', 'nRing', 'nN', 'nRotBt', 'deltaE_V'];
  let axes = defaults.slice(),
    visible = [],
    selected,
    pinned;
  const extents = {};
  for (const k of Object.keys(fields)) {
    const vals = rows.map((r) => r[k]);
    extents[k] = [Math.min(...vals), Math.max(...vals)];
  }
  const selects = defaults.map((field, i) => {
    const label = document.createElement('label');
    label.textContent = 'Scale ' + (i + 1);
    const select = document.createElement('select');
    for (const { key, label, unit } of Object.values(fields))
      select.add(new Option(label + ' (' + unit + ')', key));
    select.value = field;
    select.onchange = () => {
      const j = axes.indexOf(select.value);
      if (j >= 0) axes[j] = axes[i];
      axes[i] = select.value;
      draw();
    };
    label.append(select);
    controls.append(label);
    return select;
  });
  const fmt = (n) => String(Number(n.toFixed(4)));
  function draw() {
    const width = plot.clientWidth,
      height = plot.clientHeight;
    if (!width || !height) return;
    const narrow = width < 640;
    const start = narrow ? 16 : 225,
      end = width - 18;
    const at = (i) => 40 + (i * (height - 70)) / 4;
    const point = (k, value) => {
      const [min, max] = extents[k];
      return start + ((end - start) * (value - min)) / (max - min || 1);
    };
    const position = (row, k, i) => point(k, row[k]) + ',' + at(i);
    const line = (row, style) =>
      '<polyline data-id="' +
      row.id +
      '" class="' +
      style +
      '" points="' +
      axes.map((k, i) => position(row, k, i)).join(' ') +
      '"/>';
    const marks = (row, style) =>
      axes
        .map(
          (k, i) => '<circle cx="' + point(k, row[k]) + '" cy="' + at(i) + '" r="5" class="' + style + '"/>',
        )
        .join('');
    const threshold = visible.length > 100 ? 'faint' : 'few';
    let html = visible
      .filter((r) => r !== pinned && r !== selected)
      .map((r) => line(r, threshold))
      .join('');
    if (pinned && pinned !== selected) html += line(pinned, 'pinned');
    if (selected) html += line(selected, 'picked');
    axes.forEach((k, i) => {
      const y = at(i),
        [lo, hi] = extents[k];
      selects[i].value = k;
      const name = i + 1 + ' · ' + fields[k].label;
      const labelX = narrow ? 0 : 4,
        labelY = narrow ? y - 20 : y + 4;
      html +=
        '<line x1="' +
        start +
        '" y1="' +
        y +
        '" x2="' +
        end +
        '" y2="' +
        y +
        '" stroke="#8da9a0"/>' +
        '<text x="' +
        labelX +
        '" y="' +
        labelY +
        '" class="profile-axis">' +
        name +
        '</text>' +
        '<text x="' +
        start +
        '" y="' +
        (y + 19) +
        '" text-anchor="start">' +
        fmt(lo) +
        '</text>' +
        '<text x="' +
        end +
        '" y="' +
        (y + 19) +
        '" text-anchor="end">' +
        fmt(hi) +
        '</text>';
      if (selected && !narrow) {
        const x = point(k, selected[k]);
        const anchor = x > width - 105 ? 'end' : 'start';
        html +=
          '<text x="' +
          x +
          '" y="' +
          (y - 12) +
          '" text-anchor="' +
          anchor +
          '" class="profile-axis">' +
          fmt(selected[k]) +
          '</text>';
      }
    });
    if (pinned && pinned !== selected) html += marks(pinned, 'pinned');
    if (selected) html += marks(selected, 'picked');
    plot.innerHTML = html;
    plot.setAttribute(
      'aria-label',
      'Parallel coordinates for ' +
        visible.length +
        ' records. ' +
        axes
          .map((k) => fields[k].label + (selected ? ' ' + fmt(selected[k]) : '') + ' ' + fields[k].unit)
          .join(', '),
    );
    key.innerHTML =
      (selected ? '<span>Selected · ' + selected.id + '</span>' : '<span>No selection</span>') +
      (pinned && pinned !== selected
        ? '<span>Pinned · ' + pinned.id + (visible.includes(pinned) ? '' : ' (outside filter)') + '</span>'
        : '');
    $('profileCount').textContent = visible.length + ' in view';
  }
  plot.onclick = (e) => {
    const id = e.target.dataset.id;
    if (id && visible.some((r) => r.id === id)) onPick(id);
  };
  function reset() {
    axes = defaults.slice();
    draw();
  }
  $('defaultProfile').onclick = reset;
  new ResizeObserver(draw).observe(plot);
  return {
    reset,
    getAxes() {
      return axes.slice();
    },
    setAxes(next) {
      axes = next.slice();
      draw();
    },
    update(list, active, comparison) {
      visible = list;
      selected = active;
      pinned = comparison;
      draw();
    },
  };
}
