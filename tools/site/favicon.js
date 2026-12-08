// Renders site/assets/favicon.svg to the PNG fallbacks: favicon-32.png and apple-touch-icon.png (180 px).
// Run from the repository root: node tools/site/favicon.js
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const svg = fs.readFileSync('site/assets/favicon.svg', 'utf8');
  const b = await chromium.launch();
  for (const [name, px] of [['favicon-32.png', 32], ['apple-touch-icon.png', 180]]) {
    const p = await b.newPage({ viewport: { width: px, height: px }, deviceScaleFactor: 1 });
    await p.setContent(`<html><body style="margin:0;background:transparent">${svg.replace('<svg ', `<svg width="${px}" height="${px}" `)}</body></html>`);
    await p.screenshot({ path: `site/assets/${name}`, omitBackground: true });
    await p.close();
  }
  await b.close();
})();
