// Subtítulos «palabra a palabra» al estilo de la referencia: una palabra grande en el centro, Inter Black en mayúsculas,
// relleno metálico (blanco → gris) con borde oscuro, y las palabras clave en dorado. Entra con un pequeño «pop».
// Uso: node subs.js <words.json> <carpeta salida> <fuente-dir> [fps=30] [dur]
// words.json: [{"t":"TENEMOS","a":0.0,"b":0.42,"g":0}, ...]  (g=1 → dorado)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , wf, out, fontdir, fpsArg, durArg] = process.argv;
const W = JSON.parse(fs.readFileSync(wf, 'utf8')); const FPS = +(fpsArg || 30);
const DUR = +(durArg || (W[W.length - 1].b + 0.2));
fs.mkdirSync(out, { recursive: true });
const f900 = fs.readFileSync(path.join(fontdir, 'inter-latin-900-normal.woff2')).toString('base64');
const html = `<!doctype html><html><head><style>
@font-face{font-family:IB;src:url(data:font/woff2;base64,${f900}) format('woff2');font-weight:900}
html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
#w{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center}
#t{display:inline-block;font-family:IB;font-weight:900;text-transform:uppercase;letter-spacing:-0.01em;line-height:1;
  white-space:nowrap;transform-origin:50% 55%;padding:0 20px}
.s{background:linear-gradient(180deg,#ffffff 0%,#f4f4f4 46%,#bdbdbd 54%,#e9e9e9 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  -webkit-text-stroke:0;filter:drop-shadow(0 0 0.5px #000) drop-shadow(0 4px 0 #0b0b0b) drop-shadow(0 0 7px rgba(0,0,0,.55))}
.g{background:linear-gradient(180deg,#fff3c9 0%,#e9c77a 45%,#b8873b 56%,#f0d08a 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 0.5px #000) drop-shadow(0 4px 0 #1a1206) drop-shadow(0 0 8px rgba(0,0,0,.6))}
#o{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;pointer-events:none}
#ot{display:inline-block;font-family:IB;font-weight:900;text-transform:uppercase;letter-spacing:-0.01em;line-height:1;white-space:nowrap;
  color:transparent;-webkit-text-stroke:10px #0a0a0a;transform-origin:50% 55%;padding:0 20px}
</style></head><body><div id="o"><span id="ot"></span></div><div id="w"><span id="t"></span></div></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready);
  const n = Math.ceil(DUR * FPS); let last = '';
  for (let i = 0; i < n; i++) {
    const t = i / FPS; const w = W.find((x) => t >= x.a && t < x.b);
    const key = w ? w.t + '|' + w.g + '|' + Math.min(1, (t - w.a) / 0.09).toFixed(2) : '';
    if (key !== last) {
      await p.evaluate(({ w, t }) => {
        const T = document.getElementById('t'), O = document.getElementById('ot');
        if (!w) { T.textContent = ''; O.textContent = ''; return; }
        T.textContent = w.t; O.textContent = w.t; T.className = w.g ? 'g' : 's';
        let fs = 150; T.style.fontSize = O.style.fontSize = fs + 'px';
        while (T.getBoundingClientRect().width > 1000 && fs > 60) { fs -= 4; T.style.fontSize = O.style.fontSize = fs + 'px'; }
        const k = Math.min(1, (t - w.a) / 0.09); const s = 0.82 + 0.18 * (1 - Math.pow(1 - k, 3));
        T.style.transform = O.style.transform = `scale(${s})`; T.style.opacity = O.style.opacity = String(0.4 + 0.6 * k);
      }, { w: w || null, t });
      last = key;
    }
    await p.screenshot({ path: path.join(out, String(i).padStart(5, '0') + '.png'), omitBackground: true });
  }
  await b.close(); console.log('frames', n);
})();
