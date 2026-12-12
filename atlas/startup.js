'use strict';
// File URLs often produce opaque script errors. Track missing assets separately
// so a partially extracted archive gives an actionable message.
(() => {
  const failed = new Set();
  const affected = new Set();
  const dependencies = {
    explore: [
      'catalog.js',
      'explore.js',
      'model.js',
      'geometry.js',
      'glossary.js',
      'profiles.js',
      'coverage.js',
    ],
    evidence: ['evidence.js', 'comparison.js'],
    design: ['design.js', 'design-model.js'],
    replay: ['replay.js', 'replays.js'],
    rest: ['rest.js', 'curves.js'],
    trace: ['trace.js', 'trace-model.js'],
  };
  function display() {
    const alert = document.getElementById('loadProblem');
    if (!alert || !failed.size) return;
    alert.hidden = false;
    const names = Array.from(failed).join(', ');
    alert.textContent =
      'Atlas could not load ' +
      names +
      '. Extract the full ZIP, keep the folders together and reopen atlas/index.html. Other views may still work.';
    for (const id of affected) {
      const section = document.getElementById(id);
      if (section && !section.dataset.unavailable) {
        section.dataset.unavailable = 'true';
        const title = document.createElement('h1');
        title.textContent = 'This view is unavailable';
        const hint = document.createElement('p');
        hint.textContent = 'Check the files listed above. You can continue in another workspace page.';
        section.replaceChildren(title, hint);
      }
    }
  }
  window.addEventListener(
    'error',
    (event) => {
      if (event.target instanceof HTMLScriptElement || event.target instanceof HTMLLinkElement) {
        const name = (event.target.src || event.target.href).split('/').pop();
        failed.add(name);
        for (const [id, names] of Object.entries(dependencies)) if (names.includes(name)) affected.add(id);
      } else if (event instanceof ErrorEvent) {
        if (!failed.size) failed.add('a workspace script');
      }
      if (document.readyState === 'complete') display();
    },
    true,
  );
  document.addEventListener('DOMContentLoaded', display);
})();
