// Cierre de los anuncios de Intenso: logo blanco arriba y, abajo, la píldora del buscador + intensofragancias.com.
// La franja central queda libre para los subtítulos. PNG transparente 1080×1920.
// Uso: node endcard.js <logo.svg> <fuentes-dir> <salida.png> ["texto del buscador"]
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const [, , logo, fd, out, q] = process.argv;
const f = (w) => fs.readFileSync(path.join(fd, `inter-latin-${w}-normal.woff2`)).toString('base64');
const svg = fs.readFileSync(logo, 'utf8').replace(/fill="#111111"/, 'fill="#ffffff"');
const html = `<!doctype html><html><head><style>
@font-face{font-family:I;src:url(data:font/woff2;base64,${f(400)});font-weight:400}
@font-face{font-family:I;src:url(data:font/woff2;base64,${f(600)});font-weight:600}
html,body{margin:0;width:1080px;height:1920px;background:transparent;font-family:I}
.logo{position:absolute;top:120px;left:0;right:0;display:flex;justify-content:center}.logo svg{width:500px;height:auto;filter:drop-shadow(0 4px 18px rgba(0,0,0,.45))}
.pill{position:absolute;top:1330px;left:110px;right:110px;height:118px;border-radius:59px;background:rgba(255,255,255,.96);display:flex;align-items:center;padding:0 18px 0 44px;box-sizing:border-box;box-shadow:0 10px 40px rgba(0,0,0,.35)}
.pill svg{width:42px;height:42px;flex:none}.pill span{flex:1;margin-left:22px;font-size:36px;color:#6b6b6b;white-space:nowrap;overflow:hidden}
.pill b{flex:none;background:#111;color:#fff;font-weight:600;font-size:32px;border-radius:44px;padding:24px 38px}
.url{position:absolute;top:1490px;left:0;right:0;text-align:center;color:#fff;font-size:46px;font-weight:600;letter-spacing:.01em;text-shadow:0 2px 12px rgba(0,0,0,.5)}
</style></head><body><div class="logo">${svg}</div>
<div class="pill"><svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.2" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg><span>${q || 'Escribe tu perfume favorito'}</span><b>Buscar</b></div>
<div class="url">intensofragancias.com</div></body></html>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: out, omitBackground: true }); await b.close(); })();
