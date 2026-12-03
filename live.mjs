import { chromium } from 'playwright';
const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
const p = await b.newPage({ viewport: { width: 1440, height: 950 } });
await p.goto('https://senara.pages.dev/collection', { waitUntil: 'domcontentloaded' });
await p.waitForTimeout(2500);
console.log(JSON.stringify(await p.evaluate(() => ({
  imgs: [...document.querySelectorAll('.thumbnail-placeholder img')].map(i => i.getAttribute('src')),
  letters: [...document.querySelectorAll('.thumbnail-placeholder > span')].map(s => s.textContent),
  placeholders: document.querySelectorAll('.thumbnail-placeholder').length,
}))));
await b.close();
