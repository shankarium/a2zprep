const { chromium } = require('playwright');
const fs = require('fs');
const pages = [
  ['01-home', '/'],
  ['02-exam-guide', '/ssc-cgl/'],
  ['03-mock-test', '/mock-tests/ssc-cgl-tier-1-mock-test-1/'],
  ['04-practice', '/ssc-cgl/practice/'],
  ['05-study-material', '/study-material/'],
  ['06-daily-quiz', '/daily-quiz/'],
  ['07-offline', '/app/'],
  ['08-kids', '/kids/class-5/'],
];
(async () => {
  fs.mkdirSync('output/screenshots', { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 360, height: 640 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, serviceWorkers: 'block' });
  // keep analytics and the service worker out of the screenshots
  await ctx.route(/googletagmanager|google-analytics|\/sw\.js/, r => r.abort());
  const p = await ctx.newPage();
  for (const [name, path] of pages) {
    try {
      await p.goto('http://localhost:8080' + path, { waitUntil: 'networkidle', timeout: 45000 });
      await p.waitForTimeout(1500);
      await p.screenshot({ path: 'output/screenshots/' + name + '.png' });
      console.log('saved', name);
    } catch (e) { console.log('failed', name, e.message); }
  }
  await b.close();
})();
