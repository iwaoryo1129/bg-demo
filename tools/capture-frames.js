// Scrub an animation page frame by frame and save each frame as a PNG.
//   node tools/capture-frames.js <html> <duration-sec> [fps] [outdir]
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
const fs = require('fs');

const file = path.resolve(process.argv[2] || 'flow-animation.html');
const DUR = parseFloat(process.argv[3] || '4');
const FPS = parseInt(process.argv[4] || '25', 10);
const OUT = path.resolve(process.argv[5] || '/tmp/frames');

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  for (const f of fs.readdirSync(OUT)) if (f.endsWith('.png')) fs.unlinkSync(path.join(OUT, f));

  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1120, height: 1200 }, deviceScaleFactor: 2 });
  await p.goto('file://' + file);
  await p.waitForTimeout(500);
  await p.click('#play');                       // pause the timeline, then scrub it
  const svg = await p.$('.stage svg');
  const N = Math.round(DUR * FPS);
  for (let i = 0; i < N; i++) {
    await p.$eval('#seek', (el, v) => { el.value = String(v); el.dispatchEvent(new Event('input')); },
                  Math.round(i / N * 1000));
    await svg.screenshot({ path: path.join(OUT, `f${String(i).padStart(3, '0')}.png`) });
  }
  console.log(`captured ${N} frames -> ${OUT}`);
  await b.close();
})();
