/* Inspect only locally served app files. The temporary server is bound to loopback. */
const { chromium } = require('../../outputs/local/atlas-tests/node_modules/playwright-core');
const axe = require.resolve('../../outputs/local/atlas-tests/node_modules/axe-core/axe.min.js');
const path = require('node:path');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const http = require('node:http');
const base = path.resolve(__dirname, '..');
const types = {
  '.html': 'text/html;charset=utf-8',
  '.css': 'text/css',
  '.js': 'text/javascript',
  '.svg': 'image/svg+xml',
};
const server = http.createServer(async (req, res) => {
  const name = path.resolve(base, '.' + req.url);
  const type = types[path.extname(name)];
  if (req.method !== 'GET' || !type || !name.startsWith(base + path.sep)) {
    res.writeHead(404);
    res.end();
    return;
  }
  try {
    if ((await fs.realpath(name)) !== name) throw Error('Non-canonical path');
    const data = await fs.readFile(name);
    res.writeHead(200, { 'Content-Type': type });
    res.end(data);
  } catch {
    res.writeHead(404);
    res.end();
  }
});
async function scan(page, label) {
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  const issues = await page.evaluate(async () => {
    const result = await window.axe.run(document, {
      runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] },
    });
    return result.violations.map((v) => [
      v.id,
      v.nodes.slice(0, 3).map((n) => n.target[0]),
      v.nodes[0].failureSummary,
    ]);
  });
  assert.deepEqual(issues, [], label + ' ' + JSON.stringify(issues));
}
(async () => {
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const url = 'http://127.0.0.1:' + server.address().port + '/index.html';
  const browser = await chromium.launch({ channel: process.env.ATLAS_BROWSER || 'chrome', headless: true });
  try {
    const p = await browser.newPage();
    p.setDefaultTimeout(5000);
    await p.goto(url);
    await p.addScriptTag({ path: axe });
    for (const width of [1440, 375]) {
      await p.setViewportSize({ width, height: 900 });
      for (const id of ['explore', 'evidence', 'design', 'replay', 'rest', 'trace', 'guide']) {
        if (width < 760) await p.selectOption('#mobileNav', '#' + id);
        else await p.click('nav a[href="#' + id + '"]');
        await p.locator('#' + id).waitFor();
        await scan(p, id + ' at ' + width);
      }
    }
    await p.setViewportSize({ width: 1280, height: 850 });
    await p.click('nav a[href="#explore"]');
    await p.click('#tiles');
    await p.click('#ruleSummary');
    await p.click('#addRule');
    await scan(p, 'Range filters and coverage');
    await p.click('nav a[href="#trace"]');
    await p.setInputFiles('#traceFile', path.join(base, 'data/example-trace.csv'));
    await p.waitForSelector('#traceOutput');
    await scan(p, 'CSV upload');
    await p.route('**/data/rest/curves.js', (route) => route.abort());
    await p.goto(url + '#rest');
    await p.reload();
    await p.waitForSelector('#loadProblem');
    assert.match(await p.textContent('#loadProblem'), /curves\.js/);
    assert.ok(await p.isVisible('#rest[data-unavailable]'));
    await p.click('nav a[href="#design"]');
    assert.match(await p.innerText('#outcome'), /Both bounds met/);
    await p.goto(url.replace('index.html', 'review.html'));
    await p.addScriptTag({ path: axe });
    for (const width of [1440, 375]) {
      await p.setViewportSize({ width, height: 900 });
      await scan(p, 'Static report ' + width);
    }
    await p.goto(url.replace('index.html', 'research.html'));
    await p.addScriptTag({ path: axe });
    for (const width of [1440, 375]) {
      await p.setViewportSize({ width, height: 900 });
      await scan(p, 'Research decisions ' + width);
    }
    console.log('20 automated accessibility scans and isolated missing data check passed.');
  } finally {
    await browser.close();
  }
})()
  .catch((err) => {
    console.error(err);
    process.exitCode = 1;
  })
  .finally(() => server.close());
