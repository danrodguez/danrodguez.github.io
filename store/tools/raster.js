const { chromium } = require('playwright');
const fs = require('fs');
// node raster.js file.svg out.png size
(async () => {
  const b = await chromium.launch();
  const [, , ...args] = process.argv;
  const p = await b.newPage({ viewport: { width: 1024, height: 1024 } });
  for (let i = 0; i < args.length; i += 3) {
    const svg = fs.readFileSync(args[i], 'utf8'); const size = +args[i + 2];
    await p.setViewportSize({ width: size, height: size });
    await p.setContent(`<html><body style="margin:0">${svg.replace(/width="\d+" height="\d+"/, `width="${size}" height="${size}"`)}</body></html>`);
    await p.screenshot({ path: args[i + 1], omitBackground: false, clip: { x: 0, y: 0, width: size, height: size } });
  }
  await b.close();
})();
