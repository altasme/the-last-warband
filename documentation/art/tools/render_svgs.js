// Render every .svg in a folder to a transparent PNG of the same size.
// usage: node render_svgs.js <dir> [scale] [suffix]   (scale>1 writes <name><suffix>.png)
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2]; const scale = +(process.argv[3] || 1); const suffix = process.argv[4] || '';
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: scale });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg'))) {
    const src = fs.readFileSync(path.join(dir, f), 'utf8');
    const m = src.match(/width="(\d+)" height="(\d+)"/);
    const w = +m[1], h = +m[2];
    await page.setViewportSize({ width: w, height: h });
    await page.setContent(`<html><body style="margin:0;background:transparent">${src}</body></html>`);
    await page.screenshot({ path: path.join(dir, f.replace('.svg', suffix + '.png')), omitBackground: true,
                            clip: { x: 0, y: 0, width: w, height: h } });
  }
  await browser.close();
})();
