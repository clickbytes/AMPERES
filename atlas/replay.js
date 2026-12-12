'use strict';
(() => {
  const $ = (id) => document.getElementById(id);
  const lessons = {
    1: [
      'Retrospective',
      'Can a voltage curve help?',
      'The fixed voltage map had the smallest average error. All nine estimates still ran long. The measured times were known before this comparison.',
      'The first two rules use RW17 as a reference. The second scales its runtime by a separate charge measurement. The third uses the voltage curve and a fixed resistance.',
    ],
    6: [
      'Prediction met',
      'Does it work later in life?',
      'The voltage map beat the two main baselines by more than five seconds on average. Charge scaling was closer on RW18. All three voltage predictions ran long.',
      'The first two rules start with the same cell’s first discharge time. The map uses previously fixed settings. RW17 is a historical comparison.',
    ],
    7: [
      'Prediction failed',
      'Can refitting make things worse?',
      'Yes. Adjusting the model on the previous cycle made its next forecast worse on average. Scaling the previous runtime by charge gave the smallest average error here.',
      'The first two rules compare a resistance fitted on cycle six with a fixed value. The other rules reuse cycle six duration, directly or scaled by a charge ratio.',
    ],
  };
  function render() {
    const run = window.REPLAYS.find((r) => r.cycle === Number($('cycle').value));
    const cell = run.cells.find((c) => c.name === $('specimen').value);
    const minutes = Math.floor(cell.observed / 60);
    $('observed').innerHTML =
      '<div class="overline">Measured · ' +
      cell.name +
      '</div><strong>' +
      minutes +
      ' min ' +
      (cell.observed - minutes * 60).toFixed(2) +
      ' s</strong>';
    const maximum = 500;
    const container = $('errors');
    container.innerHTML =
      run.models
        .map((name, i) => {
          const error = cell.predicted[i] - cell.observed;
          const left = 50 + (Math.min(error, 0) / maximum) * 50;
          const width = (Math.abs(error) / maximum) * 50;
          const sign = error < 0 ? '−' : '+';
          return (
            '<div class="error-row"><div><span>' +
            name +
            '</span><strong>' +
            sign +
            Math.abs(error).toFixed(2) +
            ' s</strong></div>' +
            '<div class="track" aria-hidden="true"><div class="' +
            (error < 0 ? 'early' : 'late') +
            '" style="left:' +
            left +
            '%;width:' +
            width +
            '%"></div></div></div>'
          );
        })
        .join('') + '<div class="error-axis"><span>−500 s</span><span>0</span><span>+500 s</span></div>';
    const [badge, title, finding, model] = lessons[run.cycle];
    const path = '../experiments/R03/' + run.id + '/';
    $('lesson').innerHTML =
      '<div class="overline">' +
      badge +
      '</div><h2>' +
      title +
      '</h2><p>' +
      finding +
      '</p><p>' +
      model +
      '</p><div class="cite">' +
      run.id +
      ' · <a href="' +
      path +
      'PROTOCOL.md">Protocol</a> · <a href="' +
      path +
      'RESULT.md">Result</a> · <a href="' +
      path +
      'runs/primary.stdout">Log</a></div>';
    const body = $('forecastTable').querySelector('tbody');
    const row = (name, values, last) =>
      '<tr><th scope="row">' +
      name +
      '</th>' +
      values.map((v) => '<td>' + v.toFixed(2) + '</td>').join('') +
      '<td>' +
      last +
      '</td></tr>';
    body.innerHTML =
      row(
        'Measured',
        run.cells.map((c) => c.observed),
        '—',
      ) +
      run.models
        .map((name, i) =>
          row(
            name,
            run.cells.map((c) => c.predicted[i]),
            run.meanAbsoluteError[i].toFixed(2),
          ),
        )
        .join('');
  }
  $('cycle').onchange = render;
  $('specimen').onchange = render;
  render();
  const { table, target } = window.SPLITS;
  const decisions = {
    robust: ['✓', 'Target guaranteed'],
    conditionally_feasible: ['◐', 'No guarantee · possible in some cases'],
    infeasible: ['×', 'Below target even in the best case'],
    unresolved: ['?', 'Numerically unresolved'],
  };
  const notes = [
    'Up to 2% hardware volume, at least 99% conversion efficiency and at most 0.002 auxiliary draw.',
    'Up to 5% hardware volume, at least 95% conversion efficiency and at most 0.01 auxiliary draw.',
    'Conversion efficiency rises from 96% to 100% as hardware grows from 0% to 2% of the space. Auxiliary draw reaches 0.002.',
    'The same ranges as the linked case, but now 96% efficiency can coincide with 2% hardware. Auxiliary draw reaches 0.002.',
  ];
  table.forEach(({ fraction }, i) => $('mix').add(new Option(fraction * 100 + '%', i)));
  $('mix').value = '3';
  function showSplit() {
    const index = Number($('mix').value),
      criterion = Number($('scenario').value);
    const selected = table[index],
      value = selected.values[criterion];
    const outcome = selected.decisions[criterion];
    const verdict = decisions[outcome][1];
    const heading = Array.from(
      $('scenario').options,
      (option) => '<th scope="col">' + option.text + '</th>',
    ).join('');
    $('mixResult').innerHTML =
      '<div class="outcome ' +
      (outcome === 'robust' ? '' : 'miss') +
      '"><strong>' +
      verdict +
      ' · ' +
      value.toFixed(6) +
      ' against ' +
      target.toFixed(3) +
      '</strong><div>' +
      notes[criterion] +
      '</div></div>';
    $('dutyGrid').innerHTML =
      '<table><thead><tr><th>Share</th>' +
      heading +
      '</tr></thead><tbody>' +
      table
        .map(
          (row, i) =>
            '<tr><th scope="row">' +
            row.fraction * 100 +
            '%</th>' +
            row.values
              .map(
                (v, j) =>
                  '<td class="' +
                  (row.decisions[j] === 'robust' ? 'met' : '') +
                  (i === index && j === criterion ? ' marked' : '') +
                  '" aria-label="' + decisions[row.decisions[j]][1] + ' · ' + v.toFixed(6) + '">' +
                  decisions[row.decisions[j]][0] + ' ' +
                  v.toFixed(6) +
                  '</td>',
              )
              .join('') +
            '</tr>',
        )
        .join('') +
      '</tbody></table>';
  }
  $('mix').onchange = showSplit;
  $('scenario').onchange = showSplit;
  showSplit();
})();
