const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const FPS = 25, DUR = 4.0, N = FPS * DUR;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1120, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto('file:///home/user/bg-demo/flow-animation.html');
  await p.waitForTimeout(500);
  await p.click('#play');                       // pause the RAF timeline
  const svg = await p.$('.stage svg');
  for (let i = 0; i < N; i++) {
    const t = i / FPS;
    await p.$eval('#seek', (el, v) => { el.value = String(v); el.dispatchEvent(new Event('input')); },
                  Math.round(t / DUR * 1000));
    await svg.screenshot({ path: `/tmp/frames/f${String(i).padStart(3,'0')}.png` });
  }
  console.log('captured', N);
  await b.close();
})();
