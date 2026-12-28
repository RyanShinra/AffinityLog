// Builds the emailable handout: each slide, with every click step showing, and its note
// from notes.md underneath. One landscape letter page per slide.
//
//   node docs/deck/family/handout/build-handout.js <fonts-dir> <out.pdf>
//
// <fonts-dir> holds inter.ttf and jbmono.ttf (Inter and JetBrains Mono variable TTFs from
// github.com/google/fonts). The slide images the deck loads from its own storage are mapped
// to their copies in ../renders, by asset id; a new picture in the deck needs a line in BLOBS.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [fontsDir, outPdf] = process.argv.slice(2);
if (!fontsDir || !outPdf) { console.error('usage: build-handout.js <fonts-dir> <out.pdf>'); process.exit(2); }

const FAMILY = path.resolve(__dirname, '..');
const PROJECT = path.join(FAMILY, 'project');
const BLOBS = {
  '827a5dfed6a87b0b1bd906c1cfeedfbf': 'renders/single-cropped.png',
  '476603cdfceea628bda04a7149a29ec2': 'renders/pair-cropped.png',
  'fb19c904252e1d6c39c7c742e5ad3f87': 'renders/complex-cropped.png',
  '8819b6e77bd5894f63a74f44f79377a2': 'renders/antibody-her2-family.png',
};

const fontFaces = `
@font-face{font-family:Inter;src:url('file://${path.resolve(fontsDir, 'inter.ttf')}') format('truetype-variations');font-weight:100 900}
@font-face{font-family:'JetBrains Mono';src:url('file://${path.resolve(fontsDir, 'jbmono.ttf')}') format('truetype-variations');font-weight:100 900}`;

const deckCss = fs.readFileSync(path.join(PROJECT, 'deck.css'), 'utf8');
const order = JSON.parse(fs.readFileSync(path.join(PROJECT, 'deck.json'), 'utf8')).order;

// notes.md: "## <slide id>" then the note's paragraph(s)
const notes = {};
let current = null;
for (const line of fs.readFileSync(path.join(__dirname, 'notes.md'), 'utf8').split('\n')) {
  const h = line.match(/^## (\S+)/);
  if (h) { current = h[1]; notes[current] = []; continue; }
  if (current && line.trim()) notes[current].push(line.trim());
}

const slideHtml = id => fs.readFileSync(path.join(PROJECT, 'slides', id + '.html'), 'utf8')
  .replace(/<aside[\s\S]*?<\/aside>/g, '')
  .replace(/\/_blob\/(\w+)/g, (m, blob) => {
    if (!BLOBS[blob]) throw new Error(`slide ${id}: no local copy for picture ${blob}`);
    return 'file://' + path.join(FAMILY, BLOBS[blob]);
  });

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

(async () => {
  const browser = await chromium.launch();
  const shots = [];
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1.5 });
  for (const id of order) {
    if (!notes[id]) throw new Error(`notes.md has no note for slide ${id}`);
    const html = `<html><head><style>${fontFaces}*{margin:0}${deckCss}
      section{width:1920px;height:1080px;position:relative;overflow:hidden}
      .rise{animation:none!important}
      .fragment{opacity:1!important;transform:none!important}
      body{width:1920px;height:1080px}</style></head><body>${slideHtml(id)}</body></html>`;
    const file = `/tmp/handout-${id}.html`;
    fs.writeFileSync(file, html);
    await page.goto('file://' + file);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    const png = `/tmp/handout-${id}.png`;
    await page.screenshot({ path: png, clip: { x: 0, y: 0, width: 1920, height: 1080 } });
    shots.push({ id, png });
  }

  const pages = shots.map(({ id, png }, i) => `
    <div class="page">
      <img src="file://${png}">
      <div class="note">${notes[id].map(p => `<p>${esc(p)}</p>`).join('')}</div>
      <div class="num">${i + 1} / ${shots.length}</div>
    </div>`).join('');
  const doc = `<html><head><style>${fontFaces}
    @page{size:11in 8.5in;margin:0}
    body{margin:0;font-family:Inter,sans-serif;color:#33404d}
    .page{width:11in;height:8.5in;box-sizing:border-box;padding:0.45in 0.6in;position:relative;page-break-after:always}
    .page img{width:9.8in;display:block;border:1px solid #d5dbe5;border-radius:6px}
    .note{margin-top:0.22in;font-size:12.5pt;line-height:1.5;border-left:5px solid #2457c5;padding-left:0.18in}
    .note p{margin:0 0 0.08in}
    .num{position:absolute;right:0.6in;bottom:0.35in;font-size:9pt;color:#6b7785}
  </style></head><body>${pages}</body></html>`;
  fs.writeFileSync('/tmp/handout.html', doc);
  const p2 = await browser.newPage();
  await p2.goto('file:///tmp/handout.html');
  await p2.evaluate(() => document.fonts.ready);
  await p2.pdf({ path: outPdf, width: '11in', height: '8.5in', printBackground: true });
  await browser.close();
  console.log('wrote', outPdf, shots.length, 'pages');
})();
