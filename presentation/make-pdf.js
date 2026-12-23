// libKriging-ioslides.html -> libKriging-ioslides.pdf (one page per slide, same layout as on screen)
// and ../profile/libKriging-slides.png (preview linked from the organization page).
// The print mode of ioslides changes the layout, hence one PDF per slide, merged with pdfunite.
// Usage: node make-pdf.js   (requires playwright; pdfunite, pdftoppm: poppler-utils; montage: ImageMagick)
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), os = require('os'), path = require('path');
const PREVIEW = [1, 13, 22, 24, 26, 36]; // slides shown in the preview
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'slides-'));
  const size = { width: 1100, height: 700 }; // widescreen slide of ioslides
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: size });
  await page.emulateMedia({ media: 'screen' });
  await page.goto('file://' + path.join(__dirname, 'libKriging-ioslides.html'));
  await page.waitForFunction(() => window.MathJax && MathJax.Hub && MathJax.Hub.queue.pending === 0 && document.querySelector('.MathJax, .MathJax_SVG'));
  await page.addStyleTag({ content: `
    * { transition: none !important; animation: none !important; }
    html, body { overflow: hidden !important; background: #fff !important; }
    body, slides { zoom: 1 !important; transform: none !important; }
    slides { left: 0 !important; top: 0 !important; margin: 0 !important; overflow: hidden !important; contain: strict;
      width: ${size.width}px !important; height: ${size.height}px !important; }
    slides > slide { display: none !important; }
    slides > slide.current { display: block !important; left: 0 !important; top: 0 !important; margin: 0 !important;
      width: ${size.width}px !important; height: ${size.height}px !important;
      transform: none !important; border-radius: 0 !important; box-shadow: none !important; }
    slides > slide.current.segue, slides > slide.current.title-slide { display: flex !important; }` });
  await page.waitForTimeout(2000);
  const n = await page.evaluate(() => document.querySelectorAll('slides > slide:not(.backdrop)').length);
  const pdfs = [];
  for (let i = 1; i <= n; i++) {
    await page.waitForTimeout(150);
    const f = path.join(tmp, String(i).padStart(3, '0') + '.pdf');
    await page.pdf({ path: f, width: size.width + 'px', height: size.height + 'px', printBackground: true, pageRanges: '1' });
    pdfs.push(f);
    await page.keyboard.press('ArrowRight');
  }
  await browser.close();
  const pdf = path.join(__dirname, 'libKriging-ioslides.pdf');
  execFileSync('pdfunite', [...pdfs, pdf]);
  const pngs = PREVIEW.map(i => {
    const out = path.join(tmp, 'p' + i);
    execFileSync('pdftoppm', ['-r', '64', '-png', '-singlefile', '-f', i, '-l', i, pdf, out].map(String));
    return out + '.png';
  });
  execFileSync('montage', [...pngs, '-tile', '3x', '-geometry', '+6+6', '-background', '#cccccc', path.join(__dirname, '../profile/libKriging-slides.png')]);
  fs.rmSync(tmp, { recursive: true });
  console.log(n + ' slides -> ' + pdf);
})();
