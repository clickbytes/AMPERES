'use strict';
// Render only repository-owned evidence. The output is a static, script-free reader.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.join(__dirname, '..');
const window = {};
for (const name of ['evidence', 'comparison']) {
  vm.runInNewContext(fs.readFileSync(path.join(root, 'data', name + '.js'), 'utf8'), { window });
}
const { revision, paths, gaps, studies } = window.EVIDENCE;
const { columns, rows, categories } = window.COMPARISON;
const escape = (s) =>
  String(s)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;');
const join = (list, format) => list.map(format).join('\n');
const link = (href, label) => `<a href="${escape(href)}">${escape(label)}</a>`;
const keys = Object.keys(studies);
function heading(n, label) {
  return `<header>AMPERES &nbsp; / &nbsp; ${label}<span>${revision} &nbsp; · &nbsp; 0${n}</span></header>`;
}
function observation(item) {
  const context = item.metric ? item.type + ' · ' + item.boundary : item.boundary;
  const number = keys.indexOf(item.study) + 1;
  const measure = item.metric
    ? [item.metric, '·', item.qualifier, item.value, item.unit].filter((x) => x !== undefined).join(' ')
    : item.type;
  return `<article id="obs-${item.id}"><div><strong>${escape(measure)}</strong><small>${escape(context)} · ${link('#ref-' + number, '[' + number + ']')}</small></div>
 <div>${escape(item.detail)} <span class="limit">${escape(item.limit)}</span></div></article>`;
}
function chapter(p, i) {
  return `<section id="${p.id}" class="${p.observations.length > 5 ? 'dense' : 'standard'}">
 ${heading(i + 2, escape(p.kind))}
 <h1>${escape(p.name)}</h1>
 <p class="lead">${escape(p.analogy)}</p>
 <h2>What could we model?</h2><p>${escape(p.model)}</p>
 <h2>What has been reported?</h2>
 ${join(p.observations, observation)}
 ${p.observations.length === 1 ? '<h2>What would a complete cell need to show?</h2>' + join(columns.slice(1, 5), (col) => '<article><b>' + escape(col.title) + '</b><div>' + escape(rows[p.id][col.key][3]) + '</div></article>') : ''}
 <aside><b>Next question</b><p>${escape(p.next)}</p></aside>
 <p class="issues">Open measurements &nbsp; ${join(p.gaps, (k) => link('#gap-' + k, gaps[k].name)).replaceAll('\n', ' · ')}</p>
 <footer>${link('#overview', 'Return to comparison')} · ${link('#sources', 'Source register')}</footer>
 </section>`;
}
function matrixRow(col) {
  return `<tr><th scope="row">${escape(col.title)}</th>${join(paths, (p) => {
    const [category, label, id, description] = rows[p.id][col.key];
    return `<td class="${category}" title="${escape(description)}">${link('#' + (id ? 'obs-' + id : p.id), label)}<small>${escape(categories[category])}</small></td>`;
  })}</tr>`;
}
const html = `<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Four routes to energy storage · AMPERES</title>
<style>
${fs.readFileSync(path.join(__dirname, 'report.css'), 'utf8').replaceAll('\r\n', '\n')}
</style>
<main>
<section id="overview">
${heading(1, 'Evidence review')}
<h1>Four routes to energy storage</h1>
<p class="lead">Can any of these systems keep a 2.16 W load running longer than a reference cell in the same space at 25 °C? The studies below cannot yet answer that question.</p>
<h2>How far does the evidence reach?</h2>
<div class="scroll" tabindex="0" role="region" aria-label="Comparison of four research directions"><table>
<thead><tr><th scope="col">Question</th>${join(paths, (p) => '<th scope="col">' + link('#' + p.id, p.name) + '</th>')}</tr></thead>
<tbody>${join(columns, matrixRow)}</tbody></table></div>
<p>Direct observations apply only to the reported test. Related evidence covers part of the question. Missing here means no matching result in this review. The volume exclusion applies only to the high-rate setup in S11b–c. Solar input defines a different service. These categories cannot be added into a score.</p>
<aside><b>Where to start</b><p>First obtain comparable discharge records for the P30B, a high-energy control and an alternative. Think of comparing cars on the same road, with the same load, from a full tank to the same stopping rule.</p></aside>
<p>The 494 molecular records in the Atlas describe a separate dataset. The four paths here come from a review of published work and project records.</p>
<footer>${link('#questions', 'Seven missing measurements')} · ${link('#sources', 'Source register')} · ${link('index.html', 'Interactive Atlas')}</footer>
</section>
${join(paths, chapter)}
<section id="questions">
${heading(6, 'Research priorities')}
<h1>Seven missing measurements</h1>
<p class="lead">A fair comparison follows the entire system from its starting state through delivery and back to the start.</p>
${join(
  Object.entries(gaps),
  ([k, g]) =>
    `<article id="gap-${k}"><div><strong>${escape(g.name)}</strong><small>${escape(g.unit)}</small></div><div><b>${escape(g.question)}</b><p>${escape(g.close)}</p><small>${join(
      paths.filter((p) => p.gaps.includes(k)),
      (p) => link('#' + p.id, p.name),
    ).replaceAll('\n', ' · ')}</small></div></article>`,
)}
<footer>${link('#overview', 'Return to comparison')} · ${link('#sources', 'Source register')}</footer>
</section>
<section id="sources">
${heading(7, 'Reading notes')}
<h1>Source register</h1>
<p>Reading depth varies by source. Repeated references to one article describe different results from that article. The project record is included in the offline copy. External links require a connection.</p>
${join(keys, (k, i) => {
  const s = studies[k];
  return `<article id="ref-${i + 1}"><div>[${i + 1}] ${s.year || ''}</div><div>${link(s.url, s.title)}<small>${escape(s.level)}</small></div></article>`;
})}
<footer>${link('#overview', 'Return to comparison')} · ${link('index.html', 'Interactive Atlas')}</footer>
</section>
</main></html>
`.replace(/[ \t]+$/gm, '');
const target = path.join(root, 'review.html');
if (process.argv.includes('--check')) {
  if (fs.readFileSync(target, 'utf8') !== html)
    throw Error('Review differs from sources. Run node atlas/tools/report.cjs');
  console.log('Verified static evidence review.');
} else fs.writeFileSync(target, html);
