'use strict';
(() => {
  const $ = (id) => document.getElementById(id);
  const library = makeLibrary(window.QUINONES);
  const { fields, rows, byID } = library;
  const colors = ['#12816d', '#476fce', '#b76a1b', '#9c529e'];
  const shortLabel = (k) =>
    ({
      deltaE_V: 'Potential',
      MW: 'Mass',
      nAtom: 'Atoms',
      nRing: 'Rings',
      nC: 'Carbon',
      nH: 'Hydrogen',
      nN: 'Nitrogen',
      nHeavyAtom: 'Heavy atoms',
    })[k] || k;
  const source =
    'https://github.com/carim2020/org-redox-dataset/blob/bcfffd2871d754d36913b6821587f1e62e80e623/';
  const setStructure = structureViewer($('molecule'), $('home'), $('elements'));
  const profiles = profileView(library, (id) => {
    selected = byID.get(id);
    inspect();
    draw();
  });
  const axisTitle = (k) => fields[k].label + ' (' + fields[k].unit + ')';
  const display = (r, k) =>
    Number(r[k].toFixed(5)) +
    ' ' +
    (['count', 'index', 'ratio'].includes(fields[k].unit) ? '' : fields[k].unit);
  let selected = rows[0],
    state = 'start',
    visible = rows,
    groups = [],
    enabled = new Set([0, 1, 2, 3]);
  const x = $('axisX'),
    y = $('axisY'),
    record = $('record'),
    svg = $('scatter'),
    tip = $('tip');
  $('mapOptions').onclick = () => {
    const btn = $('mapOptions');
    btn.setAttribute('aria-expanded', String(btn.getAttribute('aria-expanded') !== 'true'));
  };
  $('jumpInspector').onclick = () => {
    document.querySelector('.inspector').scrollIntoView();
    record.focus({ preventScroll: true });
  };
  $('jumpPlot').onclick = () => {
    $('explore').scrollIntoView();
    $('dots').focus({ preventScroll: true });
  };
  const coverage = makeCoverage(library, (id) => {
    selected = byID.get(id);
    inspect();
    draw();
    record.focus();
  });
  function showCoverage(show) {
    $('dots').setAttribute('aria-pressed', String(!show));
    $('tiles').setAttribute('aria-pressed', String(show));
    $('coverage').hidden = !show;
    $('plot').hidden = show;
    if (show) {
      coverage.show(x.value, y.value, visible, selected);
      $('overlap').textContent =
        'Coverage refers only to the 494 source rows. Empty regions do not prove impossibility.';
    } else draw();
  }
  $('dots').onclick = () => showCoverage(false);
  $('tiles').onclick = () => showCoverage(true);
  let pinned;
  const search = $('find'),
    flagged = $('flagged');
  const rules = $('rules');
  function addRule(key, previous) {
    const row = document.createElement('div');
    row.className = 'rule';
    row.innerHTML =
      '<label>Property<select></select></label>' +
      '<label>At least<input type="number" step="any" placeholder="Min"></label>' +
      '<label>At most<input type="number" step="any" placeholder="Max"></label>' +
      '<button aria-label="Remove this range">Remove</button>';
    const select = row.querySelector('select');
    for (const k of Object.keys(fields)) select.add(new Option(axisTitle(k), k));
    select.value = key;
    select.onchange = () => {
      for (const field of row.querySelectorAll('input')) field.value = '';
      refresh();
    };
    for (const field of row.querySelectorAll('input')) field.oninput = refresh;
    row.querySelector('button').onclick = () => {
      row.remove();
      refresh();
      $('addRule').focus();
    };
    rules.append(row);
    if (previous) {
      const inputs = row.querySelectorAll('input');
      inputs[0].value = previous.low ?? '';
      inputs[1].value = previous.high ?? '';
      return;
    }
    refresh();
    select.focus();
  }
  $('addRule').onclick = () => addRule(rules.childElementCount === 0 ? y.value : x.value);
  $('clearRules').onclick = () => {
    rules.replaceChildren();
    refresh();
  };
  function readRules() {
    return Array.from(rules.children, (row) => {
      const [low, high] = Array.from(row.querySelectorAll('input'), (input) => {
        if (input.validity.badInput) throw new Error('Finish entering the number to update the map.');
        return input.value === '' ? null : input.valueAsNumber;
      });
      return { key: row.querySelector('select').value, low, high };
    });
  }
  search.oninput = refresh;
  flagged.onchange = refresh;
  $('export').onclick = () => {
    const keys = Object.keys(fields);
    const data = [
      ['Name', 'source_csv_line', 'evidence', 'doi', 'review_flag', ...keys],
      ...visible.map((r) => [
        r.id,
        r.line,
        'calculated',
        '10.3390/ma16206687',
        r.flags.length ? 'check source' : '',
        ...keys.map((k) => r[k]),
      ]),
    ];
    const link = document.createElement('a');
    const url = URL.createObjectURL(
      new Blob([data.map((a) => a.join(',')).join('\r\n') + '\r\n'], { type: 'text/csv;charset=utf-8' }),
    );
    link.href = url;
    link.download = 'amperes-quinones-' + visible.length + '.csv';
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
  };
  $('pin').onclick = () => {
    pinned = selected;
    compare();
    draw();
  };
  $('clearPin').onclick = () => {
    pinned = null;
    compare();
    draw();
  };
  function compare() {
    profiles.update(visible, selected, pinned);
    $('pin').disabled = !selected || pinned === selected;
    $('pin').textContent = !pinned
      ? 'Pin for comparison'
      : pinned === selected
        ? 'Pinned · select a second point'
        : 'Replace pinned molecule';
    $('comparison').hidden = !pinned;
    if (!pinned) return;
    const show = !!selected && selected !== pinned;
    $('contrast').hidden = !show;
    $('pairing').textContent =
      'Pinned · ' +
      pinned.id +
      (visible.includes(pinned) ? '' : ' (outside current filter)') +
      (show ? '    →    Selected · ' + selected.id : '    ·    Select another point or ID to compare.');
    if (!show) return;
    const warnings = [pinned, selected].flatMap((r) => r.flags.map((flag) => r.id + ' · ' + flag));
    for (const text of warnings) {
      const notice = document.createElement('div');
      notice.className = 'notice';
      notice.textContent = text;
      $('pairing').append(notice);
    }
    const ordered = new Set([x.value, y.value, ...Object.keys(fields)]);
    $('contrast').querySelector('tbody').innerHTML = Array.from(ordered, (k) => {
      const delta = Number((selected[k] - pinned[k]).toFixed(5));
      const values = [pinned, selected].map((r) => '<td>' + Number(r[k].toFixed(5)) + '</td>').join('');
      return (
        '<tr><th scope="row">' +
        axisTitle(k) +
        '</th>' +
        values +
        '<td>' +
        (delta > 0 ? '+' : '') +
        delta +
        '</td></tr>'
      );
    }).join('');
  }
  for (const select of [x, y]) {
    for (const k of Object.keys(fields)) select.add(new Option(axisTitle(k), k));
    select.addEventListener('change', () => {
      if (x.value === y.value) {
        const other = select === x ? y : x;
        other.value = select.value === 'MW' ? 'deltaE_V' : 'MW';
      }
      refresh();
    });
  }
  $('swap').onclick = () => {
    [x.value, y.value] = [y.value, x.value];
    refresh();
  };
  $('nitrogen').innerHTML =
    '<span>Nitrogen atoms</span>' +
    colors
      .map(
        (c, i) =>
          '<button data-n="' +
          i +
          '" aria-pressed="true"><i style="--dot:' +
          c +
          '"></i>' +
          i +
          ' N</button>',
      )
      .join('');
  $('nitrogen').onclick = (e) => {
    const button = e.target.closest('button');
    if (!button) return;
    const n = Number(button.dataset.n);
    if (enabled.has(n)) enabled.delete(n);
    else enabled.add(n);
    refresh();
  };
  function inspect() {
    compare();
    record.value = selected.id;
    $('jumpInspector').textContent = 'Inspect ' + selected.id + ' ↓';
    for (const k of ['start', 'reduced']) $(k).setAttribute('aria-pressed', String(state === k));
    setStructure(selected.geometry[state]);
    $('exception').hidden = !selected.flags.length;
    $('exception').textContent = selected.flags.join(' ');
    const pair = (label, value) => '<div><dt>' + label + '</dt><dd>' + value + '</dd></div>';
    $('readout').innerHTML =
      [...new Set([x.value, y.value, 'deltaE_V', 'MW'])]
        .map((k) => pair(fields[k].label, display(selected, k)))
        .join('') + pair('CSV row', selected.line);
    $('fields').innerHTML = Object.keys(fields)
      .map((k) => pair(fields[k].label + ' · ' + k, display(selected, k)))
      .join('');
    const path =
      state === 'start' ? 'reducible_molecules_geom/' + selected.id + '.xyz' : selected.geometry.file;
    $('origin').innerHTML =
      '<p>Properties belong to the CSV row. Changing the geometry only changes the structure view. Lines mark close atoms and omit lithium contacts. Drag the structure or use arrow keys to rotate.</p>' +
      '<p><a target="_blank" rel="noopener" href="' +
      source +
      'datasets/DatasetQuinonesFiltered.csv#L' +
      selected.line +
      '">Source row ' +
      selected.line +
      ' ↗</a> · ' +
      '<a target="_blank" rel="noopener" href="' +
      source +
      'molecule_geometries/' +
      path +
      '">Original XYZ ↗</a></p>';
  }
  function draw() {
    if (!$('coverage').hidden) return;
    const w = svg.clientWidth,
      h = svg.clientHeight;
    if (!w || !h) return;
    const left = 64,
      right = w - 20,
      top = 18,
      bottom = h - 55;
    const ax = library.scale(x.value, left, right, w < 450 ? 4 : 8),
      ay = library.scale(y.value, bottom, top, 6);
    const line = (x1, y1, x2, y2) =>
      '<line stroke="#e5ebe8" x1="' + x1 + '" x2="' + x2 + '" y1="' + y1 + '" y2="' + y2 + '"/>';
    const label = (a, b, t, anchor = 'middle') =>
      '<text text-anchor="' + anchor + '" fill="currentColor" x="' + a + '" y="' + b + '">' + t + '</text>';
    let html = ax.ticks
      .map((t) => line(ax.at(t), top, ax.at(t), bottom) + label(ax.at(t), bottom + 20, t))
      .join('');
    html += ay.ticks
      .map((t) => line(left, ay.at(t), right, ay.at(t)) + label(left - 9, ay.at(t) + 4, t, 'end'))
      .join('');
    const title = (k) => (w < 430 ? shortLabel(k) + ' (' + fields[k].unit + ')' : axisTitle(k));
    html +=
      label((left + right) / 2, h - 9, title(x.value)) +
      '<g transform="translate(13 ' +
      (top + bottom) / 2 +
      ') rotate(-90)">' +
      label(0, 0, title(y.value)) +
      '</g>';
    const grouped = new Map();
    for (const r of visible) {
      const a = ax.at(r[x.value]),
        b = ay.at(r[y.value]);
      const key = a + ',' + b;
      if (!grouped.has(key)) grouped.set(key, { a, b, rows: [] });
      grouped.get(key).rows.push(r);
    }
    groups = [...grouped.values()];
    const stacked = groups.filter((g) => g.rows.length > 1).length;
    $('overlap').textContent = stacked
      ? stacked + ' stacked positions · select again to cycle. Grey indicates mixed nitrogen counts.'
      : 'Select a point to inspect it.';
    groups.forEach(({ a, b, rows: list }, i) => {
      const r = list.includes(selected) ? selected : list[0];
      const radius = Math.min(9, 4 + Math.log2(list.length));
      const color = list.some((p) => p.nN !== r.nN) ? '#546469' : colors[r.nN];
      html +=
        '<circle data-row="' +
        i +
        '" cx="' +
        a +
        '" cy="' +
        b +
        '" r="' +
        radius +
        '" fill="' +
        color +
        '" opacity=".77" stroke="white" stroke-width=".7"/>';
    });
    if (pinned && visible.includes(pinned)) {
      html +=
        '<rect pointer-events="none" x="' +
        (ax.at(pinned[x.value]) - 12) +
        '" y="' +
        (ay.at(pinned[y.value]) - 12) +
        '" width="24" height="24" fill="none" stroke="#142f33" stroke-width="1.8" stroke-dasharray="4 2"/>';
    }
    if (selected) {
      const a = ax.at(selected[x.value]),
        b = ay.at(selected[y.value]);
      html +=
        '<g pointer-events="none"><circle cx="' +
        a +
        '" cy="' +
        b +
        '" r="10" stroke="#142f33" stroke-width="2" fill="none"/><circle cx="' +
        a +
        '" cy="' +
        b +
        '" r="5" stroke="white" fill="' +
        colors[selected.nN] +
        '"/></g>';
    } else html += label((left + right) / 2, h / 2, 'No molecules in view');
    svg.innerHTML = html;
    svg.setAttribute(
      'aria-label',
      visible.length + ' molecules. ' + axisTitle(x.value) + ' versus ' + axisTitle(y.value),
    );
    tip.hidden = true;
  }
  function target(e) {
    if (e.target.dataset.row !== undefined) return groups[Number(e.target.dataset.row)];
    const rect = svg.getBoundingClientRect();
    let closest,
      dist = e.pointerType === 'touch' ? 18 : 8;
    for (const group of groups) {
      const d = Math.hypot(e.clientX - rect.left - group.a, e.clientY - rect.top - group.b);
      if (d < dist) {
        dist = d;
        closest = group;
      }
    }
    return closest;
  }
  svg.onpointermove = (e) => {
    const g = target(e);
    if (!g) {
      tip.hidden = true;
      return;
    }
    const r = g.rows.includes(selected) ? selected : g.rows[0];
    tip.textContent = [
      r.id,
      fields[x.value].label + ' · ' + display(r, x.value),
      fields[y.value].label + ' · ' + display(r, y.value),
      g.rows.length > 1 ? g.rows.length + ' overlapping · click to cycle' : '',
    ]
      .filter(Boolean)
      .join('\n');
    tip.hidden = false;
    tip.style.left = Math.max(0, Math.min(svg.clientWidth - tip.offsetWidth, g.a + 14)) + 'px';
    tip.style.top = Math.max(0, g.b - tip.offsetHeight - 12) + 'px';
  };
  svg.onpointerleave = () => {
    tip.hidden = true;
  };
  svg.onclick = (e) => {
    const g = target(e);
    if (g) {
      selected = g.rows[(g.rows.indexOf(selected) + 1) % g.rows.length];
      inspect();
      draw();
    }
  };
  record.onchange = () => {
    selected = byID.get(record.value);
    inspect();
    draw();
    if (!$('coverage').hidden) coverage.show(x.value, y.value, visible, selected);
  };
  for (const k of ['start', 'reduced'])
    $(k).onclick = () => {
      state = k;
      inspect();
    };
  function refresh() {
    $('axisNotes').innerHTML = [x.value, y.value]
      .map((k) => {
        const [meaning, limit] = window.FIELD_GUIDE[k];
        return '<div><strong>' + axisTitle(k) + '</strong><p>' + meaning + ' ' + limit + '</p></div>';
      })
      .join('');
    $('ruleSummary').textContent =
      'Property filters' + (rules.childElementCount ? ' · ' + rules.childElementCount + ' ranges' : '');
    $('clearRules').hidden = !rules.childElementCount;
    $('addRule').disabled = rules.childElementCount >= 5;
    $('ruleStatus').textContent = '';
    try {
      visible = library.filter(readRules(), enabled, search.value, flagged.checked);
    } catch (error) {
      visible = [];
      $('ruleStatus').textContent = error.message;
    }
    $('export').disabled = !visible.length;
    if (!visible.includes(selected)) selected = visible[0];
    $('visible').textContent = visible.length + ' / ' + rows.length;
    for (const button of $('nitrogen').querySelectorAll('button')) {
      button.setAttribute('aria-pressed', String(enabled.has(Number(button.dataset.n))));
    }
    record.replaceChildren(...visible.map((r) => new Option(r.id + (r.flags.length ? ' *' : ''), r.id)));
    record.disabled = !selected;
    $('jumpInspector').hidden = !selected;
    $('mapOptions').textContent =
      'Axes and filters · ' +
      shortLabel(x.value) +
      ' / ' +
      shortLabel(y.value) +
      (visible.length !== rows.length ? ' · filtered' : '');
    $('mobileKey').innerHTML = colors
      .map((c, i) => (enabled.has(i) ? '<span><i style="--dot:' + c + '"></i>' + i + ' N</span>' : ''))
      .join('');
    if ($('ruleStatus').textContent) $('mapOptions').setAttribute('aria-expanded', 'true');
    for (const node of document.querySelectorAll(
      '.inspector > :is(.segment,.viewer,.legend,dl,details,.notice)',
    ))
      node.hidden = !selected;
    if (selected) inspect();
    else {
      record.add(new Option('No molecules in view', ''));
      compare();
    }
    if (!$('coverage').hidden) coverage.show(x.value, y.value, visible);
    draw();
  }
  function reset() {
    search.value = '';
    flagged.checked = false;
    pinned = null;
    rules.replaceChildren();
    $('rulePanel').open = false;
    $('mapOptions').setAttribute('aria-expanded', 'false');
    coverage.reset();
    showCoverage(false);
    enabled = new Set([0, 1, 2, 3]);
    selected = rows[0];
    state = 'start';
    profiles.reset();
    x.value = 'MW';
    y.value = 'deltaE_V';
    refresh();
  }
  const message = $('viewMessage');
  $('saveView').onclick = () => {
    try {
      const view = {
        schema: 'amperes-atlas/map/1',
        dataset: 'quinones-bcfffd2871d7',
        x: x.value,
        y: y.value,
        nitrogen: [...enabled],
        term: search.value,
        flagged: flagged.checked,
        selection: selected?.id ?? null,
        pin: pinned?.id ?? null,
        state,
        ranges: readRules(),
        axes: profiles.getAxes(),
        bands: Number($('bands').value),
        coverage: !$('coverage').hidden,
        region: coverage.current(),
      };
      const json = JSON.stringify(view, null, 2);
      library.parseView(json);
      const file = new Blob([json], { type: 'application/json' });
      const url = URL.createObjectURL(file);
      const link = document.createElement('a');
      link.href = url;
      link.download = 'amperes-map.json';
      link.click();
      setTimeout(() => URL.revokeObjectURL(url), 2000);
      message.textContent = 'Map snapshot prepared for download.';
    } catch (error) {
      message.textContent = error.message;
    }
  };
  $('loadView').onclick = () => $('viewFile').click();
  $('viewFile').onchange = async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    e.target.value = '';
    try {
      if (file.size > 16000) throw new Error('Use an Atlas map file up to 16 KB.');
      const v = library.parseView(await file.text());
      $('coverage').hidden = true;
      rules.replaceChildren();
      for (const range of v.ranges) addRule(range.key, range);
      $('rulePanel').open = !!v.ranges.length;
      search.value = v.term;
      flagged.checked = v.flagged;
      enabled = new Set(v.nitrogen);
      state = v.state;
      selected = byID.get(v.selection);
      pinned = byID.get(v.pin);
      x.value = v.x;
      y.value = v.y;
      $('bands').value = v.bands;
      profiles.setAxes(v.axes);
      refresh();
      showCoverage(v.coverage);
      if (v.coverage) coverage.restore(v.region);
      message.textContent = 'Map loaded · ' + visible.length + ' visible records.';
    } catch (error) {
      message.textContent = error instanceof SyntaxError ? 'Invalid JSON file.' : error.message;
    }
  };
  $('reset').onclick = () => {
    reset();
    message.textContent = '';
  };
  new ResizeObserver(draw).observe(svg);
  reset();
})();
