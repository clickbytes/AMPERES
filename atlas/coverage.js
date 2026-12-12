'use strict';
function makeCoverage(library, pick) {
  const $ = (id) => document.getElementById(id);
  const container = $('coverageGrid'),
    details = $('coverageInfo'),
    levels = $('bands'),
    list = $('regionSelect');
  let active = 0,
    previous = '',
    data,
    subset;
  const number = (value) => Number(value.toPrecision(5));
  function bounds(range) {
    if (range.lo === range.hi) return String(number(range.lo));
    return number(range.lo) + (range.closed ? ' to ' : ' to < ') + number(range.hi);
  }
  function title(dim) {
    const f = library.fields[dim.key];
    return f.label + ' (' + f.unit + ')';
  }
  function describe(item) {
    return (
      title(data.a) +
      ' · ' +
      bounds(data.a.ranges[item.col]) +
      ', ' +
      title(data.b) +
      ' · ' +
      bounds(data.b.ranges[item.row])
    );
  }
  function select(index, selected) {
    active = index;
    const item = data.cells[index],
      shown = item.shown.length,
      total = item.all.length;
    const summary = !total
      ? 'No source molecule here. The dataset may simply omit this combination.'
      : !shown
        ? 'All ' + total + ' source records here are hidden by the current filters.'
        : shown + ' visible out of ' + total + ' source records in this region.';
    details.replaceChildren();
    const line = document.createElement('strong');
    line.textContent = summary;
    const range = document.createElement('div');
    range.textContent = 'Approximate band limits · ' + describe(item);
    details.append(line, range);
    for (const button of container.querySelectorAll('button')) {
      button.setAttribute('aria-pressed', String(Number(button.dataset.index) === active));
    }
    list.replaceChildren(...item.shown.map((r) => new Option(r.id + (r.flags.length ? ' *' : ''), r.id)));
    if (selected && item.shown.includes(selected)) list.value = selected.id;
    if (!shown) list.add(new Option('No visible records', ''));
    list.disabled = $('openRegion').disabled = !shown;
  }
  function show(x, y, visible, selected) {
    subset = visible;
    data = library.occupancy(x, y, Number(levels.value), visible);
    const { a, b, cells } = data;
    const stamp = [x, y, levels.value].join('-');
    if (stamp !== previous || selected) {
      active = selected
        ? a.index(selected[x]) + a.count * b.index(selected[y])
        : cells.reduce((best, item, i) => (item.shown.length > cells[best].shown.length ? i : best), 0);
    }
    previous = stamp;
    const empty = cells.filter((c) => !c.all.length).length;
    $('emptyCount').textContent = empty + ' / ' + cells.length + ' regions without records';
    const max = Math.max(1, ...cells.map((c) => c.shown.length));
    const grid = document.createElement('div');
    grid.className = 'occupancy';
    grid.style.setProperty('--cols', a.count);
    const fmt = (v) => String(Number(v.toPrecision(4)));
    function caption(text, classes) {
      const label = document.createElement('span');
      label.className = classes;
      label.textContent = text;
      grid.append(label);
    }
    caption('↑ ' + title(b), 'full');
    for (let row = b.count - 1; row >= 0; row--) {
      caption(fmt(b.ranges[row].lo), 'tick');
      for (let col = 0; col < a.count; col++) {
        const i = row * a.count + col;
        const cell = cells[i],
          n = cell.shown.length;
        const button = document.createElement('button');
        button.type = 'button';
        button.dataset.index = i;
        button.textContent = n || (cell.all.length ? '×' : '·');
        button.className = n ? 'populated' : cell.all.length ? 'removed' : 'vacant';
        if (n) button.style.setProperty('--strength', 12 + 42 * Math.sqrt(n / max) + '%');
        button.setAttribute(
          'aria-label',
          describe(cell) + ' · ' + n + ' visible, ' + cell.all.length + ' in source',
        );
        button.onclick = () => select(i);
        grid.append(button);
      }
    }
    caption('', 'tick');
    for (const range of a.ranges) caption(fmt(range.lo), 'tick lower');
    caption(title(a) + ' →', 'full');
    container.replaceChildren(grid);
    select(active, selected);
  }
  levels.onchange = () => show(data.a.key, data.b.key, subset);
  $('openRegion').onclick = () => {
    if (list.value) pick(list.value);
  };
  return {
    show,
    current() {
      return active;
    },
    restore(index) {
      select(index);
    },
    reset() {
      levels.value = '6';
      previous = '';
      active = 0;
    },
  };
}
