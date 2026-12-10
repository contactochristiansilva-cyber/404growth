set -e
F=assets/intenso-welcome.js
cat > /tmp/h1.js <<'EOF'
  /* ¿este correo ya ha comprado? SHA-256 del correo en minúsculas contra los metaobjetos «wg_comprador» (templates/search.wg.liquid). Los rellena el flujo de Flow con cada pedido. */
  async function sha(s) { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)); return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join(''); }
  async function bought(m) {
    const h = await sha(m.trim().toLowerCase());
    const r = await fetch('/search?view=wg&type=product&q=' + h, { headers: { Accept: 'application/json' } });
    if (!r.ok) throw new Error('check');
    return !!JSON.parse(await r.text()).b;
  }
EOF
cat > /tmp/h2.js <<'EOF'
      let was = false;
      try { was = await bought(m); } catch (ex) { err.textContent = 'No hemos podido comprobar tu correo. Inténtalo de nuevo.'; err.hidden = false; btn.disabled = false; return; }
      if (was) { btn.disabled = false; st.set({ used: 1 }); W.ok = false; step(3); return; }
EOF
cat > /tmp/h3.js <<'EOF'
    const s3 = $('[data-wg-s3]', box); if (s3) s3.hidden = n !== 3;
EOF
cat > /tmp/h4.js <<'EOF'
  if (st.get().used) W.ok = false; /* este navegador ya usó un correo de cliente: no se le vuelve a ofrecer */
EOF
awk -v a=/tmp/h1.js -v b=/tmp/h2.js -v c=/tmp/h3.js -v d=/tmp/h4.js '
function cat(f,  l){ while((getline l < f)>0) print l; close(f) }
index($0,"  async function addGift(p, m) {")==1{cat(a)}
{print}
index($0,"      btn.disabled = true; err.hidden = true;")==1{cat(b)}
index($0,"    s2.hidden = n !== 2;")==1{cat(c)}
index($0,"  window.i404wOpen = show;")==1{cat(d)}
' $F > /tmp/w.js && cp /tmp/w.js $F
S=snippets/welcome-gift.liquid
cat > /tmp/s3.liq <<'EOF'
    <div data-wg-s3 hidden>
      <p class="wg-k">Perfume de bienvenida</p>
      <h2 class="wg-h">Este correo <b>ya ha comprado.</b></h2>
      <p class="wg-t">El perfume de bienvenida es solo para el primer pedido de cada cliente, así que esta oferta no es válida para ti. Gracias por volver a Intenso.</p>
      <button class="wg-btn wg-ok" type="button" data-wg-x>Seguir comprando</button>
    </div>
EOF
awk -v a=/tmp/s3.liq 'function cat(f,  l){ while((getline l < f)>0) print l; close(f) } {print} index($0,"    </form>")==1{cat(a)}' $S > /tmp/s.liq && cp /tmp/s.liq $S
echo '.wg-ok{align-self:flex-start;margin-top:26px;height:50px;padding:0 26px}' >> assets/intenso-welcome.css
grep -c "bought\|data-wg-s3\|st.get().used" $F; grep -c "data-wg-s3" $S; tail -1 assets/intenso-welcome.css
