/* 28/12/2026 · reservas desde una propuesta B2B (404growth.com/b2b/<empresa>/): ni en la invitación, ni en el .ics, ni en los correos
   se habla de tiendas online ni de los 8 vídeos. node patch_b2b.mjs <entrada> <salida> */
import fs from 'fs';
let s = fs.readFileSync(process.argv[2], 'utf8');
if (s.includes('const b2bOf')) { console.log('ya estaba'); process.exit(1); }
const R = (a, b, n = 1) => { const c = s.split(a).length - 1; if (c !== n) throw new Error(c + ' veces: ' + a.slice(0, 90)); s = s.split(a).join(b); };
R('async function vslBook(req, env, b, k) {', `/* b2b (28/12/2026): lead que reservó desde la propuesta de una plataforma de pedidos para distribuidores */
const b2bOf = (l) => { const a = typeof (l && l.ans) === "string" ? parse(l.ans, {}) : (l && l.ans) || {}; return a && a.b2b ? SITE + "/b2b/" + String(a.p || "").replace(/-b2b$/, "") + "/" : ""; };
const B2B_CAL = "La plataforma de pedidos para vuestros clientes.", VSL_CAL = "Tu tienda online en 15 días.";
const B2B_TXT = "En la llamada vemos cómo os entran hoy los pedidos, cómo quedaría la plataforma con vuestro catálogo y vuestras tarifas, y hacemos la cuenta con vuestros números. Para aprovecharla, ten a mano cuántos pedidos entran al mes por teléfono o WhatsApp y qué programa de gestión usáis.";
async function vslBook(req, env, b, k) {`);
R('  const budTxt = bud ?', '  const b2b = !!(b.b2b && via.endsWith("-b2b")), b2bUrl = b2b ? SITE + "/b2b/" + via.slice(0, -4) + "/" : "";\n  const budTxt = bud ?');
R('  const notes = "Tienda: " + biz + "\\nVende: " + VSL_SEC[sec] + "\\nInversión: "', '  const notes = b2b ? "Empresa: " + biz + "\\nPlataforma de pedidos B2B para sus clientes\\nWhatsApp: " + tel + "\\nEmail: " + email + "\\nReservada en su propuesta: " + b2bUrl : "Tienda: " + biz + "\\nVende: " + VSL_SEC[sec] + "\\nInversión: "');
R('metUrl = SITE + "/metodo?c=" + id;                       // v42', 'metUrl = b2b ? "" : SITE + "/metodo?c=" + id;                       // v42');
R('notes: "Antes de la llamada, 8 vídeos cortos con las dudas de siempre: " + metUrl + "\\n\\n¿Necesitas', 'notes: (b2b ? "Vuestra propuesta: " + b2bUrl : "Antes de la llamada, 8 vídeos cortos con las dudas de siempre: " + metUrl) + "\\n\\n¿Necesitas');
R('JSON.stringify(via ? { bud: bud, sec: sec, p: via } :', 'JSON.stringify(b2b ? { bud: bud, sec: sec, p: via, b2b: 1 } : via ? { bud: bud, sec: sec, p: via } :');
R('icsDate(end) + "&details=" + encodeURIComponent("Tu tienda online en 15 días." +', 'icsDate(end) + "&details=" + encodeURIComponent((b2b ? B2B_CAL : VSL_CAL) +');
R('const m = vslMail({ name, met: metUrl }, whenTxt, join, gcal, resched), ics = vslIcs(id, startMs, end, name, join);', 'const m = vslMail({ name, met: metUrl, b2b: b2bUrl }, whenTxt, join, gcal, resched), ics = vslIcs(id, startMs, end, name, join, b2b);');
R('body: (via ? "Desde su propuesta" + (crmName', 'body: (b2b ? "Desde su propuesta B2B. " : via ? "Desde su propuesta" + (crmName');
R('? " (ya en «Pendiente de reunión» en el CRM)" : "") + ". " : "") + biz + " (" + VSL_SEC[sec] + ")" +', '? " (ya en «Pendiente de reunión» en el CRM)" : "") + ". " : "") + biz + (b2b ? "" : " (" + VSL_SEC[sec] + ")") +');
R('resched: resched, met: metUrl });', 'resched: resched, met: b2b ? "" : metUrl });');
R('function vslIcs(id, start, end, name, join) {', 'function vslIcs(id, start, end, name, join, b2b) {');
R('"DESCRIPTION:Tu tienda online en 15 días. " +', '"DESCRIPTION:" + (b2b ? B2B_CAL : VSL_CAL) + " " +');
R('En la llamada me cuentas tu tienda, te enseño cómo quedaría online con tu catálogo y te doy precio y plazos cerrados. Para aprovecharla, ten a mano tu web o tu Instagram, más o menos cuántos productos tienes y qué TPV usas.</td>', "' + (l.b2b ? vslEsc(B2B_TXT) : 'En la llamada me cuentas tu tienda, te enseño cómo quedaría online con tu catálogo y te doy precio y plazos cerrados. Para aprovecharla, ten a mano tu web o tu Instagram, más o menos cuántos productos tienes y qué TPV usas.') + '</td>");
// cambio de hora
R('icsDate(e) + "&details=" + encodeURIComponent("Tu tienda online en 15 días." +', 'icsDate(e) + "&details=" + encodeURIComponent((b2bOf(l) ? B2B_CAL : VSL_CAL) +');
R('vslMail({ name: l.name, met: SITE + "/metodo?c=" + id }, whenTxt', 'vslMail({ name: l.name, met: b2bOf(l) ? "" : SITE + "/metodo?c=" + id, b2b: b2bOf(l) }, whenTxt');
// recordatorios
R('const rs = await rsLink(env, l.id), met = SITE + "/metodo?c=" + l.id;', 'const rs = await rsLink(env, l.id), bb = b2bOf(l), met = bb || SITE + "/metodo?c=" + l.id;');
R('          "Para aprovecharla, ten a mano tu web o tu Instagram, más o menos cuántos productos tienes y qué TPV usas. Si te apetece, antes mira los vídeos cortos con las dudas de siempre."]', '          bb ? "Para aprovecharla, ten a mano cuántos pedidos os entran al mes por teléfono o WhatsApp y qué programa de gestión usáis. Si te apetece, antes prueba la plataforma: está en vuestra propuesta." : "Para aprovecharla, ten a mano tu web o tu Instagram, más o menos cuántos productos tienes y qué TPV usas. Si te apetece, antes mira los vídeos cortos con las dudas de siempre."]');
R('[met, "Ver los vídeos", false]', '[met, bb ? "Ver la propuesta" : "Ver los vídeos", false]');
R('"\\n\\nLos vídeos antes de la llamada: " + met', '(bb ? "\\n\\nVuestra propuesta: " : "\\n\\nLos vídeos antes de la llamada: ") + met');
R('" minutos: me cuentas tu tienda y te enseño cómo quedaría online."]', '" minutos: " + (b2bOf(l) ? "vemos cómo os entran hoy los pedidos y cómo quedaría la plataforma." : "me cuentas tu tienda y te enseño cómo quedaría online.")]');
// no vino
R('"SELECT id, name, email, ns FROM ll WHERE id = ?1"', '"SELECT id, name, email, ns, ans FROM ll WHERE id = ?1"');
R('link = SITE + "/book?utm_source=email&utm_medium=noshow";', 'bb = b2bOf(l), link = bb ? bb + "#agenda" : SITE + "/book?utm_source=email&utm_medium=noshow";');
R('Si sigues queriendo ver cómo quedaría tu tienda online, elige', 'Si sigues queriendo ver cómo quedaría " + (bb ? "vuestra plataforma de pedidos" : "tu tienda online") + ", elige');
fs.writeFileSync(process.argv[3], s); console.log('hecho', s.length);
