// Render SVG files to PNG with headless Chromium, using the book's own fonts.
// Usage: node render_figs.js <svgDir> <pngDir> <fontDir>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [,, svgDir, pngDir, fontDir] = process.argv;
  const b64 = f => fs.readFileSync(path.join(fontDir, f)).toString('base64');
  const face = (fam, file, w) => `@font-face{font-family:"${fam}";font-weight:${w};src:url(data:font/woff2;base64,${b64(file)}) format("woff2");}`;
  const css = [400, 700].map(w =>
    face('Noto Naskh Latin', `noto-naskh-arabic-latin-${w}-normal.woff2`, w) +
    face('Noto Naskh Arabic', `noto-naskh-arabic-arabic-${w}-normal.woff2`, w) +
    face('Noto Kufi Arabic', `noto-kufi-arabic-arabic-${w}-normal.woff2`, w)).join('');
  const files = fs.readdirSync(svgDir).filter(f => f.endsWith('.svg'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });
  for (const f of files) {
    const svg = fs.readFileSync(path.join(svgDir, f), 'utf8')
      .replace(/'Noto Naskh Arabic'/g, "'Noto Naskh Latin', 'Noto Naskh Arabic'")
      // keep year ranges in the same order as the body text (1947–1949)
      .replace(/(\d{4})–(\d{4})/g, '\u2066$1–$2\u2069');
    const vb = svg.match(/viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"/);
    const [w, h] = vb ? [+vb[1], +vb[2]] : [1000, 600];
    const W = 2400, H = Math.round(W * h / w);
    await page.setViewportSize({ width: W, height: H });
    await page.setContent(`<style>${css}html,body{margin:0}svg{display:block;width:${W}px!important;height:${H}px!important}</style>${svg}`);
    await page.evaluate(() => Promise.all([...document.fonts].map(x => x.load())));
    await page.screenshot({ path: path.join(pngDir, f.replace(/\.svg$/, '.png')) });
  }
  await browser.close();
  console.log('rendered', files.length, 'figures');
})().catch(e => { console.error(e); process.exit(1); });
