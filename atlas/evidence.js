'use strict';
(() => {
  const { studies, paths, gaps } = window.EVIDENCE;
  const { categories, columns, rows } = window.COMPARISON;
  const $ = (id) => document.getElementById(id);
  const candidates = $('candidates'),
    questions = $('questions'),
    edges = $('edges');
  let active = paths[0],
    issue = active.gaps[0];
  let column = columns[0];
  const buttons = new Map();
  function node(parent, key, heading, detail, click) {
    const button = document.createElement('button');
    button.innerHTML = '<strong>' + heading + '</strong><span>' + detail + '</span>';
    button.onclick = click;
    buttons.set(key, button);
    parent.append(button);
  }
  for (const path of paths) {
    node(candidates, path.id, path.name, path.mechanism, () => {
      active = path;
      if (!active.gaps.includes(issue)) issue = active.gaps[0];
      update();
    });
  }
  for (const [key, gap] of Object.entries(gaps)) {
    node(questions, key, gap.name, gap.unit, () => {
      issue = key;
      if (!active.gaps.includes(issue)) active = paths.find((p) => p.gaps.includes(issue));
      update();
    });
  }
  function draw() {
    const rect = edges.getBoundingClientRect();
    if (!rect.width) return;
    const linework = [];
    for (const path of paths) {
      const a = buttons.get(path.id).getBoundingClientRect();
      for (const key of path.gaps) {
        const b = buttons.get(key).getBoundingClientRect();
        const x1 = a.right - rect.left,
          x2 = b.left - rect.left;
        const y1 = a.top + a.height / 2 - rect.top,
          y2 = b.top + b.height / 2 - rect.top;
        const mid = (x1 + x2) / 2;
        const depth = (path === active ? 1 : 0) + (key === issue ? 2 : 0);
        linework.push({
          depth,
          html:
            '<path class="wire d' +
            depth +
            '" d="M' +
            x1 +
            ' ' +
            y1 +
            ' C' +
            mid +
            ' ' +
            y1 +
            ' ' +
            mid +
            ' ' +
            y2 +
            ' ' +
            x2 +
            ' ' +
            y2 +
            '"/>',
        });
      }
    }
    edges.innerHTML = linework
      .sort((a, b) => a.depth - b.depth)
      .map((e) => e.html)
      .join('');
  }
  function finding(item) {
    const study = studies[item.study];
    const value =
      item.value == null
        ? ''
        : '<div class="observation">' +
          (item.qualifier || '') +
          ' ' +
          item.value +
          (item.unit === '%' ? '' : ' ') +
          item.unit +
          '</div>';
    return (
      '<article class="panel study"><div class="overline">' +
      item.type +
      '</div>' +
      value +
      '<h3>' +
      (item.metric || item.boundary) +
      '</h3>' +
      (item.metric ? '<div class="boundary">' + item.boundary + '</div>' : '') +
      '<p>' +
      item.detail +
      '</p><p><strong>Limit</strong> · ' +
      item.limit +
      '</p>' +
      '<div class="cite"><a href="' +
      study.url +
      '" target="_blank" rel="noopener">' +
      study.title +
      ' ↗</a>' +
      '<div>' +
      (study.year || 'Manufacturer') +
      ' · ' +
      study.level +
      '</div></div></article>'
    );
  }
  const marks = { direct: '●', related: '◐', exceeds: '×', open: '?', separate: '↗' };
  $('matrixKey').innerHTML = Object.entries(categories)
    .map(([k, label]) => '<span>' + marks[k] + ' ' + label + '</span>')
    .join('');
  const matrix = $('evidenceMatrix');
  const chooser = $('matrixColumn');
  for (const col of columns) chooser.add(new Option(col.title, col.key));
  chooser.onchange = () => {
    column = columns.find((c) => c.key === chooser.value);
    issue = column.gap;
    update();
  };
  matrix.innerHTML =
    '<thead><tr><th scope="col">Direction</th>' +
    columns.map((col) => '<th scope="col">' + col.title + '</th>').join('') +
    '</tr></thead><tbody></tbody>';
  const matrixButtons = [];
  for (const path of paths) {
    const tr = matrix.querySelector('tbody').insertRow();
    const title = document.createElement('th');
    title.scope = 'row';
    title.textContent = path.name;
    tr.append(title);
    for (const col of columns) {
      const [type, short] = rows[path.id][col.key];
      const btn = document.createElement('button');
      btn.textContent = marks[type] + ' ' + short;
      btn.className = type;
      btn.setAttribute('aria-label', [path.name, col.title, categories[type], short].join(', '));
      btn.onclick = () => {
        active = path;
        column = col;
        issue = col.gap;
        update();
      };
      tr.insertCell().append(btn);
      matrixButtons.push({ path, col, btn });
    }
  }
  function updateMatrix() {
    chooser.value = column.key;
    for (const tr of matrix.rows) {
      for (let i = 1; i < tr.cells.length; i++) {
        tr.cells[i].classList.toggle('inactiveColumn', columns[i - 1] !== column);
      }
    }
    for (const { path, col, btn } of matrixButtons) {
      btn.setAttribute('aria-pressed', String(path === active && col === column));
    }
    const [type, , id, scope] = rows[active.id][column.key];
    const source = active.observations.find((o) => o.id === id);
    const study = source && studies[source.study];
    const link = study
      ? '<a target="_blank" rel="noopener" href="' + study.url + '">' + study.title + ' ↗</a>'
      : '<a href="../docs/CANDIDATE_EVIDENCE.md">Coverage of this review</a>';
    $('matrixDetail').innerHTML =
      '<div class="overline">' +
      active.name +
      ' · ' +
      categories[type] +
      '</div><h3>' +
      column.question +
      '</h3><p>' +
      scope +
      '</p>' +
      link;
  }
  function update() {
    for (const [key, b] of buttons) {
      const linked = active.gaps.includes(key) || paths.some((p) => p.id === key && p.gaps.includes(issue));
      b.classList.toggle('linked', linked);
      b.setAttribute('aria-pressed', String(key === active.id || key === issue));
    }
    const gap = gaps[issue];
    const related = paths.filter((p) => p.gaps.includes(issue)).map((p) => p.name);
    $('gap').innerHTML =
      '<div class="question"><h2>' +
      gap.question +
      '</h2><p>' +
      gap.close +
      '</p></div>' +
      '<div><div class="overline">Needed for</div>' +
      related.join(' · ') +
      '</div>';
    const nStudies = new Set(active.observations.map((o) => o.study)).size;
    $('trail').innerHTML =
      '<div class="intro"><div><div class="overline">' +
      active.kind +
      ' / ' +
      active.service +
      '</div><h2 class="section-title">' +
      active.name +
      '</h2><p>' +
      active.analogy +
      '</p></div></div>' +
      '<div class="two-col"><div><h3>What we can model</h3><p>' +
      active.model +
      '</p></div><div><h3>Most useful next step</h3><p>' +
      active.next +
      '</p></div></div>' +
      '<div class="panel-title"><h2>Evidence trail</h2><span class="tag">' +
      nStudies +
      (nStudies === 1 ? ' source' : ' sources') +
      '</span></div><div class="studies">' +
      active.observations.map(finding).join('') +
      '</div>';
    updateMatrix();
    draw();
  }
  new ResizeObserver(draw).observe(edges.parentElement);
  update();
})();
