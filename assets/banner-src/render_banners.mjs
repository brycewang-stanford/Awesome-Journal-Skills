// Render the README artwork at 2x: assets/banner-{zh,en}.png and assets/partners-{zh,en}.png.
// Usage: node assets/banner-src/render_banners.mjs   (needs Playwright and Google Chrome)
import path from 'path';
import fs from 'fs';
import { fileURLToPath, pathToFileURL } from 'url';
import { createRequire } from 'module';
import { execSync, spawnSync } from 'child_process';

const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execSync('npm root -g').toString().trim(), 'playwright'));

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..', '..');
const assets = path.join(root, 'assets');

const venues = JSON.parse(fs.readFileSync(path.join(root, 'catalog.json'), 'utf8')).venues;
const count = (test) => String(venues.filter(test).length);
const counts = {
  VENUE_COUNT: String(venues.length),
  JOURNAL_COUNT: count((v) => v.venue_type === 'journal'),
  CONFERENCE_COUNT: count((v) => v.venue_type === 'conference'),
  CHINA_COUNT: count((v) => v.region === 'china'),
};

// Covers on the banner, most recognisable ones where the wall is brightest (right side).
const WALL = `
  journal-of-finance economic-research the-lancet cell nature american-economic-review science management-world nejm
  econometrica accounting-research nature-medicine review-of-financial-studies immunity quarterly-journal-of-economics cancer-cell china-industrial-economics jama
  strategic-management-journal sociological-studies neuron marketing-science physical-review-letters journal-of-political-economy pnas journal-of-world-economy nature-energy
  mis-quarterly journal-of-financial-research joule operations-research nature-physics academy-of-management-journal science-advances social-sciences-in-china circulation
  management-science nankai-business-review gut journal-of-marketing nature-climate-change review-of-economic-studies nature-communications china-economic-quarterly the-bmj
  the-accounting-review china-rural-economy blood journal-of-financial-economics nature-genetics administrative-science-quarterly advanced-materials journal-of-management-sciences-china chem
  information-systems-research journal-of-management matter journal-of-accounting-research nature-chemistry academy-of-management-review molecular-cell china-soft-science nature-materials
`.trim().split(/\s+/);
const missing = WALL.filter((slug) => !fs.existsSync(path.join(assets, 'covers', `${slug}.png`)));
if (missing.length) console.warn('no PNG cover, skipped:', missing.join(', '));
const spare = fs.readdirSync(path.join(assets, 'covers')).filter((f) => /^nature-.*\.png$/.test(f))
  .map((f) => f.slice(0, -4)).filter((s) => !WALL.includes(s));
const covers = WALL.map((slug) => (missing.includes(slug) ? spare.shift() : slug))
  .map((slug) => `<img src="${pathToFileURL(path.join(assets, 'covers', `${slug}.png`))}">`).join('');

const STRINGS = {
  zh: {
    LANG: 'zh-CN', UNIT: '本期刊<br>与会议', UNIT_SIZE: '34px', LINE_SIZE: '27px',
    LINE: '每一本，都有自己的投稿 Skill', F_JOURNALS: '本期刊', F_CONFERENCES: '个学术会议', F_CHINA: '本中文刊',
    P_STATSPAI: '面向 AI Agent 的因果推断与计量经济学工具', P_REAP: '由 Stanford REAP 团队开发与维护', P_QR: '扫码访问 GitHub',
  },
  en: {
    LANG: 'en', UNIT: 'journals and<br>conferences', UNIT_SIZE: '30px', LINE_SIZE: '26px',
    LINE: 'Each with its own submission skill', F_JOURNALS: 'journals', F_CONFERENCES: 'conferences', F_CHINA: 'Chinese-language',
    P_STATSPAI: 'Agent-native causal inference for Python', P_REAP: 'Built by the Stanford REAP team', P_QR: 'StatsPAI on GitHub',
  },
};
const JOBS = [['hero', 'banner', 520], ['partners', 'partners', 250]];

const browser = await chromium.launch({ channel: 'chrome' });
for (const [lang, strings] of Object.entries(STRINGS)) {
  for (const [template, output, height] of JOBS) {
    let html = fs.readFileSync(path.join(here, `${template}.html`), 'utf8');
    const values = { ...counts, ...strings, COVERS: covers, ASSETS: pathToFileURL(assets).href };
    html = html.replace(/(<!--[\s\S]*?-->)|{{([A-Z_]+)}}/g, (whole, comment, key) => {
      if (comment) return '';
      if (!(key in values)) throw new Error(`${template}.html: unknown token {{${key}}}`);
      return values[key];
    });
    const temp = path.join(here, `.${template}-${lang}.html`);   // a file:// page may load file:// images
    fs.writeFileSync(temp, html);
    const page = await browser.newPage({ viewport: { width: 1200, height }, deviceScaleFactor: 2 });
    await page.goto(pathToFileURL(temp).href, { waitUntil: 'load' });
    const out = path.join(assets, `${output}-${lang}.png`);
    await page.screenshot({ path: out, omitBackground: true });
    await page.close();
    fs.unlinkSync(temp);
    // 256 colours cut the banner from 2.1 MB to a quarter of that, with no visible change.
    const small = spawnSync('magick', [out, '-colors', '256', `PNG8:${out}`]);
    if (small.status !== 0) console.warn('ImageMagick not available, left uncompressed');
    console.log('rendered', path.relative(root, out));
  }
}
await browser.close();
