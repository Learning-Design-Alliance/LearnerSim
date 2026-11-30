// Render the social preview card: tools/site/src/og-card.html -> site/assets/og-card.png (1200 x 630).
// Needs Node with Playwright and Chromium (npm i playwright && npx playwright install chromium). The PNG is committed,
// so the site build and Pages need neither; rerun only when the card's source changes:  node tools/site/og_card.js
const path = require("path");
const { chromium } = require("playwright");
const src = path.join(__dirname, "src", "og-card.html");
const out = path.join(__dirname, "..", "..", "site", "assets", "og-card.png");
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  await p.goto("file://" + src, { waitUntil: "networkidle" });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: 1200, height: 630 } });
  await b.close();
  console.log("wrote site/assets/og-card.png");
})();
