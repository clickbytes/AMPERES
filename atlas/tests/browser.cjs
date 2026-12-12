/* Run from repository root with the optional test dependency described in README. */
const { chromium } = require('../../outputs/local/atlas-tests/node_modules/playwright-core');
const path = require('node:path');
const fs = require('node:fs/promises');
const { pathToFileURL } = require('node:url');
const assert = require('node:assert/strict');

(async () => {
  const browser = await chromium.launch({ channel: process.env.ATLAS_BROWSER || 'chrome', headless: true });
  console.log('Browser', process.env.ATLAS_BROWSER || 'chrome', browser.version());
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 940 } });
    const problems = [];
    page.setDefaultTimeout(5000);
    page.on('pageerror', (e) => problems.push(e.message));
    page.on('console', (m) => {
      if (m.type() === 'error') problems.push(m.text());
    });
    page.on('request', (req) => {
      if (!/^(file|blob|data):/.test(req.url())) problems.push(req.url());
    });
    const app = process.env.ATLAS_CHECK_DIR || path.resolve(__dirname, '..');
    await page.goto(pathToFileURL(path.join(app, 'index.html')).href);
    const loc = (s) => page.locator(s);
    const text = (s) => loc(s).innerText();
    const click = (s) => loc(s).click();
    const visit = async (id) => {
      if (await loc('#mobileNav').isVisible()) await page.selectOption('#mobileNav', '#' + id);
      else await click('nav a[href="#' + id + '"]');
      await loc('#' + id).waitFor();
    };
    assert.equal(await text('#visible'), '494 / 494');
    assert.equal(await loc('#axisX option').count(), 22);
    await click('#tiles');
    assert.equal(await loc('.occupancy button').count(), 36);
    await loc('.occupancy .vacant').first().click();
    assert.match(await text('#coverageInfo'), /No source molecule/);
    assert.ok(await loc('#openRegion').isDisabled());
    await page.fill('#find', '138558_b3lyp');
    await loc('.occupancy .removed').first().click();
    assert.match(await text('#coverageInfo'), /hidden by/);
    await page.selectOption('#bands', '8');
    assert.equal(await loc('.occupancy button').count(), 64);
    await loc('.occupancy .populated').first().click();
    await click('#openRegion');
    assert.equal(await loc('#record').inputValue(), '138558_b3lyp');
    await click('#reset');
    assert.ok(await loc('#plot').isVisible());
    await click('.axisHelp summary');
    assert.match(await text('#axisNotes'), /daltons/);
    await page.selectOption('#axisX', 'nC');
    assert.match(await text('#axisNotes'), /Carbon atoms/);
    await click('.axisHelp summary');
    await click('#reset');
    await click('#swap');
    assert.equal(await loc('#axisX').inputValue(), 'deltaE_V');
    await click('#reset');
    await click('#ruleSummary');
    await click('#addRule');
    await loc('#rules input').first().fill('1.5');
    await click('#addRule');
    await loc('#rules input').last().fill('200');
    const filtered = await page.evaluate(
      () => window.QUINONES.points.filter((p) => p[2] >= 1.5 && p[1] <= 200).length,
    );
    assert.ok(filtered > 0 && filtered < 494);
    assert.equal(await text('#visible'), filtered + ' / 494');
    assert.equal(await loc('#profiles polyline').count(), filtered);
    await loc('#dimensions select').first().selectOption('nN');
    assert.equal(await loc('#dimensions select').nth(2).inputValue(), 'MW');
    await loc('#rules input').nth(1).fill('1');
    assert.match(await text('#ruleStatus'), /exceeds/);
    assert.ok(await loc('#export').isDisabled());
    await click('#reset');
    await click('#pin');
    await page.fill('#find', '138558_b3lyp');
    assert.match(await text('#exception'), /outside/);
    assert.equal(await loc('#contrast tbody tr').count(), 22);
    assert.match(await text('#pairing'), /outside current filter/);
    await click('.bookmarks summary');
    const viewPromise = page.waitForEvent('download');
    await click('#saveView');
    const view = await (await viewPromise).path();
    await click('#reset');
    await page.setInputFiles('#viewFile', view);
    await loc('#viewMessage').filter({ hasText: 'Map loaded' }).waitFor();
    assert.equal(await loc('#record').inputValue(), '138558_b3lyp');
    assert.match(await text('#pairing'), /outside current filter/);
    await page.setInputFiles('#viewFile', {
      name: 'bad.json',
      mimeType: 'application/json',
      buffer: Buffer.from('{}'),
    });
    await loc('#viewMessage').filter({ hasText: 'Expected an Atlas map' }).waitFor();
    assert.equal(await loc('#record').inputValue(), '138558_b3lyp');
    await click('.bookmarks summary');
    const csvPromise = page.waitForEvent('download');
    await click('#export');
    const csv = await fs.readFile(await (await csvPromise).path(), 'utf8');
    assert.equal(csv.trim().split('\n').length, 2);
    assert.match(csv, /138558_b3lyp,277,calculated/);
    await click('#reset');
    await click('#flagged');
    assert.equal(await text('#visible'), '2 / 494');
    await page.selectOption('#record', '68487052_b3lyp');
    assert.match(await text('#exception'), /14 atoms/);
    await click('#reduced');
    assert.match(await text('#elements'), /Li 2/);
    const image = () => loc('#molecule').evaluate((el) => el.toDataURL());
    const before = await image();
    await loc('#molecule').press('ArrowRight');
    assert.notEqual(await image(), before);
    await click('#home');
    assert.equal(await image(), before);
    await click('#reset');
    for (let i = 0; i < 4; i++) await click('[data-n="' + i + '"]');
    assert.equal(await text('#visible'), '0 / 494');
    assert.ok(await loc('#export').isDisabled());
    await click('#reset');
    await page.selectOption('#axisX', 'nRing');
    await page.selectOption('#axisY', 'nN');
    const point = loc('#scatter [data-row][r="9"]').first();
    await point.click();
    const first = await loc('#record').inputValue();
    await point.click();
    assert.notEqual(first, await loc('#record').inputValue());
    await visit('evidence');
    await loc('#edges path').first().waitFor({ state: 'attached' });
    assert.equal(await loc('#edges path').count(), 20);
    for (const node of await loc('.network button').all()) {
      await node.click();
      assert.equal(await loc('.network [aria-pressed=true]').count(), 2);
      assert.equal(await loc('#edges .d3').count(), 1);
      assert.ok((await loc('.study').count()) > 0);
    }
    await click('#questions button:last-child');
    assert.match(await text('#gap'), /sunlight/);
    assert.equal(await loc('#evidenceMatrix button').count(), 24);
    await loc('#evidenceMatrix tbody tr:nth-child(2) button').nth(2).click();
    assert.match(await text('#matrixDetail'), /200 cycles/);
    assert.match(await text('#trail'), /DHFL/);
    await loc('#evidenceMatrix tbody tr:nth-child(2) button').nth(4).click();
    assert.match(await text('#matrixDetail'), /45 mL against 17.72 mL/);
    await loc('#evidenceMatrix tbody tr:nth-child(4) button').nth(1).click();
    assert.match(await text('#matrixDetail'), /thermoelectric chip/);
    await page.setViewportSize({ width: 375, height: 812 });
    await page.selectOption('#matrixColumn', 'matched');
    assert.equal(await loc('#evidenceMatrix button:visible').count(), 4);
    await loc('#evidenceMatrix button:visible').last().click();
    assert.match(await text('#matrixDetail'), /S3 harvesting/);
    await page.setViewportSize({ width: 1440, height: 940 });
    await visit('design');
    assert.match(await text('#outcome'), /Both bounds met/);
    await page.fill('#slider-overhead', '20');
    assert.match(await text('#outcome'), /Energy shortfall/);
    await click('#try-density');
    assert.equal(await loc('#slider-density').inputValue(), '850');
    assert.match(await text('#outcome'), /Both bounds met/);
    await click('#undoSetting');
    assert.equal(await loc('#slider-density').inputValue(), '800');
    await click('#designReset');
    await loc('#slider-power').press('Home');
    assert.match(await text('#outcome'), /Power shortfall/);
    await page.fill('#designName', 'Test A');
    await click('#saveDesign button[type=submit]');
    const jsonPromise = page.waitForEvent('download');
    await click('#downloadDesign');
    const file = await (await jsonPromise).path();
    await click('#savedTable button:last-child');
    await click('#designReset');
    await page.setInputFiles('#designFile', file);
    await loc('#savedTable button').first().waitFor();
    await click('#savedTable button:first-child');
    assert.match(await text('#outcome'), /Power shortfall/);
    await page.setInputFiles('#designFile', {
      name: 'test.json',
      mimeType: 'application/json',
      buffer: Buffer.from('{}'),
    });
    await loc('#designMessage').filter({ hasText: 'Expected an Atlas' }).waitFor();
    assert.equal(await loc('#savedTable tbody tr').count(), 1);
    await visit('replay');
    for (const [cycle, verdict, models] of [
      ['1', 'RETROSPECTIVE', 3],
      ['6', 'PREDICTION MET', 4],
      ['7', 'PREDICTION FAILED', 4],
    ]) {
      await page.selectOption('#cycle', cycle);
      assert.equal((await text('#lesson .overline')).toUpperCase(), verdict);
      for (const cell of ['RW18', 'RW19', 'RW20']) {
        await page.selectOption('#specimen', cell);
        assert.ok((await text('#observed')).includes(cell));
        assert.equal(await loc('.error-row').count(), models);
      }
    }
    assert.equal(await loc('#dutyGrid .met').count(), 3);
    assert.match(await text('#mixResult'), /0.413016/);
    await page.selectOption('#scenario', '3');
    assert.match(await text('#mixResult'), /No guarantee.*0.404717/);
    await page.selectOption('#mix', '0');
    assert.match(await text('#mixResult'), /0.372870/);
    assert.match(await text('#mixResult'), /possible in some cases/);
    await page.selectOption('#scenario', '2');
    assert.match(await text('#mixResult'), /even in the best case/);
    await visit('rest');
    await loc('#readings td').first().waitFor();
    assert.match(await text('#readings'), /3.348 V/);
    assert.match(await text('#readings'), /-46 mV/);
    await page.selectOption('#restWindow', '15');
    assert.equal(await loc('#minute').inputValue(), '15');
    await page.selectOption('#restMetric', 'change');
    await loc('#minute').press('Home');
    assert.equal(await loc('#readings tr td:last-child').first().innerText(), '0 mV');
    await page.selectOption('#restWindow', '1440');
    await loc('#minute').press('End');
    assert.equal(await loc('#minute').inputValue(), '1440');
    let inspected = 0;
    for (const cell of await loc('#restCell option').all()) {
      await page.selectOption('#restCell', await cell.getAttribute('value'));
      for (const level of await loc('#restLevel option').all()) {
        await page.selectOption('#restLevel', await level.getAttribute('value'));
        const n = await loc('#readings tbody tr').count();
        assert.ok(n === 1 || n === 2);
        assert.equal(await loc('#restChart .trace').count(), n);
        assert.equal(await loc('#downloads a').count(), n);
        assert.doesNotMatch(await text('#readings'), /NaN|undefined/);
        inspected += n;
      }
    }
    assert.equal(inspected, 30);
    await visit('trace');
    await click('#exampleTrace');
    await loc('#traceOutput').waitFor();
    const exampleHash = await text('#digest');
    for (const expected of [/2 to 3 s · Missing/, /3 to 4 s · Missing/, /6 to 9 s · Above/, /1 of 3/]) {
      await click('#nextGap');
      assert.match(await text('#gapDescription'), expected);
    }
    await click('#clearTrace');
    assert.equal(await text('#gapDescription'), '');
    await page.setInputFiles('#traceFile', path.join(app, 'data/example-trace.csv'));
    await loc('#traceOutput').waitFor();
    assert.equal(await text('#digest'), exampleHash);
    await page.setViewportSize({ width: 375, height: 812 });
    await visit('explore');
    assert.ok(await loc('#mapSettings').isHidden());
    await click('#mapOptions');
    assert.ok(await loc('#mapSettings').isVisible());
    await click('#mapOptions');
    await click('#jumpInspector');
    assert.equal(await page.evaluate(() => document.activeElement.id), 'record');
    await click('#jumpPlot');
    await visit('trace');
    assert.match(await text('#traceSummary'), /5 s/);
    assert.match(await text('#traceStatus'), /Partial coverage/);
    assert.match(await loc('#digest').textContent(), /^[a-f0-9]{64}$/);
    await page.fill('#traceLimit', '3');
    assert.match(await text('#traceSummary'), /8 s/);
    await page.fill('#traceLimit', '0.2');
    assert.match(await text('#traceSummary'), /Unknown/);
    await page.fill('#traceLimit', '1');
    await loc('#traceRow').press('End');
    assert.match(await text('#tracePoint'), /sample-8/);
    await page.setInputFiles('#traceFile', {
      name: 'bad.csv',
      mimeType: 'text/csv',
      buffer: Buffer.from('bad header'),
    });
    await loc('#traceStatus').filter({ hasText: 'Unexpected header' }).waitFor();
    assert.ok(await loc('#traceOutput').isHidden());
    assert.equal(await text('#traceSummary'), '');
    await page.setInputFiles('#traceFile', path.join(app, 'data/example-trace.csv'));
    await loc('#traceOutput').waitFor();
    for (const width of [320, 375, 768, 901, 1024, 1440]) {
      await page.setViewportSize({ width, height: 850 });
      for (const id of ['explore', 'evidence', 'design', 'replay', 'rest', 'trace', 'guide']) {
        await visit(id);
        await page.evaluate(
          () => new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve))),
        );
        const layout = await page.evaluate(() => ({
          body: document.documentElement.scrollWidth,
          viewport: innerWidth,
        }));
        assert.ok(layout.body <= layout.viewport, JSON.stringify({ id, width, layout }));
      }
    }
    await page.goto(pathToFileURL(path.join(app, 'review.html')).href);
    assert.equal(await loc('script').count(), 0);
    assert.equal(await loc('main section').count(), 7);
    assert.equal(await loc('td').count(), 24);
    assert.equal(await loc('[id^="obs-"]').count(), 19);
    assert.equal(await loc('article[id^="ref-"]').count(), 15);
    assert.doesNotMatch(await text('main'), /undefined|NaN/);
    await page.setViewportSize({ width: 320, height: 680 });
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.setViewportSize({ width: 680, height: 1009 });
    await page.emulateMedia({ media: 'print' });
    const sizes = await loc('main section').evaluateAll((sections) =>
      sections.map((s) => [s.id, s.scrollWidth, s.offsetHeight]),
    );
    for (const [id, width, height] of sizes)
      assert.ok(width <= 680 && height <= 1009, 'Print overflow in ' + id);
    await page.emulateMedia({ media: 'screen' });
    await page.goto(pathToFileURL(path.join(app, 'research.html')).href);
    assert.equal(await loc('nav a').count(), 6);
    assert.equal(await loc('table').count(), 5);
    assert.match(await text('main'), /45 mL of electrolyte/);
    for (const width of [320, 375, 768, 1024, 1440]) {
      await page.setViewportSize({ width, height: 900 });
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    }
    assert.deepEqual(problems, []);
    console.log(
      'Offline ' +
        (process.env.ATLAS_BROWSER || 'chrome') +
        ' interactions, geometry, export/import, graph and responsive layout passed.',
    );
  } finally {
    await browser.close();
  }
})().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
