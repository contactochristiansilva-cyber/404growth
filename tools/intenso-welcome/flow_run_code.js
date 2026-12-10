// Flow «Regalo de bienvenida: apuntar comprador» · Run code
// Entrada: query { order { email createdAt customer { defaultEmailAddress { emailAddress } } } }
// Salida:  type Output { h: String!  d: String! }
// h = SHA-256 (hex) del correo en minúsculas; d = día del pedido. Con h se crea el metaobjeto «wg_comprador».
function sha256(ascii) {
  const rr = (v, n) => (v >>> n) | (v << (32 - n));
  const K = [], H = [];
  let p = 2;
  const isP = (n) => { for (let f = 2; f * f <= n; f++) if (n % f === 0) return false; return true; };
  while (K.length < 64) { if (isP(p)) { if (H.length < 8) H.push((Math.pow(p, 1 / 2) * 4294967296) | 0); K.push((Math.pow(p, 1 / 3) * 4294967296) | 0); } p++; }
  const bytes = [];
  const u = encodeURIComponent(ascii);
  for (let i = 0; i < u.length; i++) { if (u[i] === '%') { bytes.push(parseInt(u.substr(i + 1, 2), 16)); i += 2; } else bytes.push(u.charCodeAt(i)); }
  const bitLen = bytes.length * 8;
  bytes.push(0x80);
  while (bytes.length % 64 !== 56) bytes.push(0);
  for (let i = 7; i >= 0; i--) bytes.push(i > 3 ? 0 : (bitLen >>> (i * 8)) & 255);
  const h = H.slice();
  for (let o = 0; o < bytes.length; o += 64) {
    const w = [];
    for (let i = 0; i < 16; i++) w[i] = (bytes[o + 4 * i] << 24) | (bytes[o + 4 * i + 1] << 16) | (bytes[o + 4 * i + 2] << 8) | bytes[o + 4 * i + 3];
    for (let i = 16; i < 64; i++) {
      const s0 = rr(w[i - 15], 7) ^ rr(w[i - 15], 18) ^ (w[i - 15] >>> 3);
      const s1 = rr(w[i - 2], 17) ^ rr(w[i - 2], 19) ^ (w[i - 2] >>> 10);
      w[i] = (w[i - 16] + s0 + w[i - 7] + s1) | 0;
    }
    let [a, b, c, d, e, f, g, k] = h;
    for (let i = 0; i < 64; i++) {
      const t1 = (k + (rr(e, 6) ^ rr(e, 11) ^ rr(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i]) | 0;
      const t2 = ((rr(a, 2) ^ rr(a, 13) ^ rr(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) | 0;
      k = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2) | 0;
    }
    h[0] = (h[0] + a) | 0; h[1] = (h[1] + b) | 0; h[2] = (h[2] + c) | 0; h[3] = (h[3] + d) | 0;
    h[4] = (h[4] + e) | 0; h[5] = (h[5] + f) | 0; h[6] = (h[6] + g) | 0; h[7] = (h[7] + k) | 0;
  }
  return h.map((x) => (x >>> 0).toString(16).padStart(8, '0')).join('');
}

export default function main(input) {
  const o = input.order || {};
  const c = (o.customer && o.customer.defaultEmailAddress && o.customer.defaultEmailAddress.emailAddress) || '';
  const m = String(o.email || c || '').trim().toLowerCase();
  return { h: m ? sha256(m) : 'sin-correo', d: String(o.createdAt || '').slice(0, 10) || '2026-01-01' };
}
