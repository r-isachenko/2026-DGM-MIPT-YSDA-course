// Rasterise the editable SVG schematics in ../assets to 2x PNGs (same approach as Seminar 11).
const fs = require('fs'), path = require('path'), { createRequire } = require('module');
const { pathToFileURL } = require('url');
const req = createRequire('/Users/matvey/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/package.json');
(async () => {
  const { chromium } = req('playwright');
  const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--disable-gpu'] });
  const root = path.resolve(__dirname, '../assets');
  const names = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(root).filter(n => n.endsWith('.svg')).map(n => n.slice(0, -4));
  for (const name of names) {
    const file = path.join(root, name + '.svg');
    const dims = fs.readFileSync(file, 'utf8').match(/viewBox="0 0 (\d+) (\d+)"/);
    const page = await browser.newPage({ viewport: { width: +dims[1], height: +dims[2] }, deviceScaleFactor: 2 });
    await page.goto(pathToFileURL(file).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(root, name + '.png') });
    await page.close();
  }
  await browser.close();
  console.log('rasterised', names.length);
})().catch(e => { console.error(e); process.exit(1); });
