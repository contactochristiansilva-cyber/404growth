  /* ---------- de los datos del sector a los de esta empresa: sus almacenes, su zona y las palabras de su oficio ---------- */
  function prep(D, E) {
    var Z = E.z, R = { p0: Z.p[0], p1: Z.p[1], p2: Z.p[2], c: Z.c, com: Z.com };
    function loc(x) { if (typeof x === 'string') return x.replace(/\{(p0|p1|p2|c|com)\}/g, function (_, k) { return R[k]; }); if (Array.isArray(x)) return x.map(loc); if (x && typeof x === 'object') { Object.keys(x).forEach(function (k) { x[k] = loc(x[k]); }); } return x; }
    D = loc(D);
    var B = {
      obra: { lug: { tab: 'Obras', la: 'la obra', a: 'a la obra', nueva: 'Obra nueva', ej: 'Calle y número, o el nombre de la obra' }, puesto: 'mostrador', muelle: 'muelle 2', prov: 'de fábrica', art: 'Material', guard: 'Albaranes y garantías quedan guardados aquí.', ent: '¿Una obra entera?', entD: 'Escribe qué lleva y te damos el precio al momento, con todo el material detallado.', p1: 'Haz el presupuesto de una obra', desc: 'Descuento de obra', modo: 'rec', tipos: ['Instalaciones', 'Reformas', 'Clima', 'Hnos.', 'Montajes'] },
      taller: { lug: { tab: 'Talleres', la: 'el taller', a: 'al taller', nueva: 'Taller nuevo', ej: 'Nombre del taller' }, puesto: 'recambios', muelle: 'mostrador', prov: 'del fabricante', art: 'Recambio', guard: 'Albaranes y garantías quedan guardados aquí.', ent: '¿Una flota entera?', entD: 'Escribe cuántos vehículos son y qué necesitan. Te damos el precio al momento, con todos los recambios.', p1: 'Haz el presupuesto de una flota', desc: 'Descuento de flota', modo: 'ent', tipos: ['Garaje', 'Auto', 'Mecánica', 'Talleres', 'Flotas'] },
      planta: { lug: { tab: 'Máquinas', la: 'la máquina', a: 'a la planta', nueva: 'Máquina nueva', ej: 'Línea, máquina o nave' }, puesto: 'oficina técnica', muelle: 'mostrador', prov: 'del fabricante', art: 'Material', guard: 'Albaranes y certificados quedan guardados aquí.', ent: '¿Un proyecto entero?', entD: 'Escribe qué quieres montar y te damos el precio al momento, con todo el material detallado.', p1: 'Haz el presupuesto de un proyecto', desc: 'Descuento por volumen', modo: 'ent', tipos: ['Envases', 'Lácteos', 'Maderas', 'Aceites', 'Plásticos'] },
      local: { lug: { tab: 'Locales', la: 'el local', a: 'al local', nueva: 'Local nuevo', ej: 'Nombre del local' }, puesto: 'pedidos', muelle: 'mostrador', prov: 'del proveedor', art: 'Producto', guard: 'Albaranes y facturas quedan guardados aquí.', ent: '¿Un pedido grande?', entD: 'Escribe para cuántos es y te damos el precio al momento, con todo detallado.', p1: 'Haz el presupuesto de un pedido grande', desc: 'Descuento por volumen', modo: 'ent', tipos: ['Bar', 'Hotel', 'Cafetería', 'Restaurante', 'Taberna'] },
      tienda: { lug: { tab: 'Tiendas', la: 'la tienda', a: 'a la tienda', nueva: 'Tienda nueva', ej: 'Nombre de la tienda' }, puesto: 'pedidos', muelle: 'mostrador', prov: 'del proveedor', art: 'Producto', guard: 'Albaranes y facturas quedan guardados aquí.', ent: '¿Un pedido grande?', entD: 'Escribe qué necesitas y te damos el precio al momento, con todo detallado.', p1: 'Haz el presupuesto de un pedido grande', desc: 'Descuento por volumen', modo: 'ent', tipos: ['Bazar', 'Tienda', 'Comercial', 'Casa', 'Tienda'] }
    }[D.base];
    Object.keys(B).forEach(function (k) { if (D[k] == null) D[k] = B[k]; });
    D.sufijo = D.sufijo || 'Pro'; D.tarifa = D.margen ? 'Tarifa tienda' : 'Tarifa B'; D.saluda = Z.sal; D.comercial = Z.com; D.corto = Z.c; if (D.iva == null) D.iva = 21; if (E.iva != null) D.iva = E.iva; if (E.margen != null) D.margen = E.margen; if (D.margen) D.tarifa = 'Tarifa tienda';
    D.almacenes = E.alm.slice(0, 3); var N = D.almacenes.length;
    var enN = function (s) { return N === 1 ? [s[0] + s[1] + s[2]] : N === 2 ? [s[0], s[1] + s[2]] : s; };
    D.arts = D.arts.map(function (a, i) {
      if (a.length > 9) { a = a.slice(); a[5] = enN(a[5]); return a; }
      var s = a[5], f = (D.fotos || {})[a[0]] || i + 1, fam = D.arts.filter(function (b) { return b[0] !== a[0]; }), w = fam.filter(function (b) { return b[2] === a[2]; }).concat(D.arts.slice(i + 1), D.arts.slice(0, i)).map(function (b) { return b[0]; }).filter(function (r, k, L) { return r !== a[0] && L.indexOf(r) === k; }).slice(0, 3);
      var st = [s, i % 5 === 2 ? 0 : Math.round(s * .42), Math.round(s * .55)], t = st[0] + st[1] + st[2];
      return [a[0], a[1], a[2], a[3], a[4], enN(st), i % 5 === 3 ? t + 6 : Math.ceil(t * .3), 'ABCENP'.charAt(a[2]) + '-' + ('0' + (i * 7 % 23 + 1)).slice(-2), a[6], a[7], w, f];
    });
    var refs = D.arts.map(function (a) { return a[0]; }), K = D.kits.map(function (k) { return k[1]; });
    D.top = D.top || Object.keys(K[0]).concat(Object.keys(K[2]), refs).filter(function (r, i, L) { return L.indexOf(r) === i; }).slice(0, 8);
    if (E.lug) D.lugares = loc(E.lug);
    if (Array.isArray(D.lugares[0])) D.lugares = D.lugares.map(function (l, i) { return { id: 'l' + (i + 1), n: l[0], d: l[1] }; });
    D.primero = K[0]; D.hist = D.hist || [['l1', 3, K[2]], ['l1', 11, K[1]], ['l2', 6, K[0]], ['l3', 18, K[2]]];
    var cl = D.tipos.map(function (t, i) { return t + ' ' + Z.a[i % Z.a.length]; }), T = D.top, o3 = {}; D.arts.slice().sort(function (a, b) { return b[3] - a[3]; }).slice(0, 2).forEach(function (a) { o3[a[0]] = Math.max(1, Math.round(2300 / a[3] / 2)); });
    var par = function (a, b, x, y) { var o = {}; o[T[a]] = x; o[T[b]] = y; return o; };
    D.otros = D.otros || [[cl[0], 'rec', 1 % N, par(4, 1, 2, 3), 'Web, 6:48', 'ok'], [cl[1], 'ent', 2 % N, K[1], 'Web, 9:22', 'pr'], [cl[2], 'ent', 0, o3, 'Comercial, 9:10', 'cr'], [cl[3], 'ent', 0, par(2, 0, 3, 2), 'Teléfono, 9:31', 'po']];
    D.cl = cl;
    var nom = function (r) { return D.arts.filter(function (a) { return a[0] === r; })[0][1].split(',')[0].toLowerCase().replace(/ usb| led/g, function (s) { return s.toUpperCase(); }); };
    D.llamar = D.llamar || [[D.tipos[4] + ' ' + Z.a[4 % Z.a.length], 'Compraba cada 9 días. Lleva 31 sin pedir.', '1.180 € al mes'], [cl[3], 'Ha dejado de comprar ' + nom(T[2]) + '.', '420 € al mes'], [cl[1], 'Miró ' + nom(T[1]) + ' y no pidió.', '310 €']];
    D.kpi = D.kpi || { ped: 118, web: 46, noche: 19, horas: 6.1 };
    var P = D.px; P.sub = P.sub || 'Con tu tarifa, a cualquier hora y sin esperar al comercial.';
    if (!P.leer) {
      P.leer = function (t, num) {
        var z = { n: 0, a: 0, b: 0, c: 0, d: 0 }, he = [], su = [], hay = function (r) { return new RegExp('(?:^|[^a-z0-9])(?:' + r + ')(?![a-z0-9])').test(t); };
        if (!hay(P.n[0]) || (/^m/.test(P.n[0]) && !num(P.n[0]))) { var g = P.v.filter(function (v) { return !Array.isArray(v[1]) && hay(v[1]); }); if (!(g.length && P.extra.length && hay('para|abro|tienda|restaurante|hotel') && !num(P.n[0]) && 0)) return { z: z, he: he, extra: 'todo', t: 'Pedido suelto' }; }
        z.n = Math.max(1, num(P.n[0]) || 1); he.push(P.n[z.n === 1 ? 1 : 2].replace('{n}', mil(z.n)));
        P.v.forEach(function (v) {
          var k = v[0];
          if (Array.isArray(v[1])) { z[k] = v[2]; for (var i = 0; i < v[1].length; i++) if (hay(v[1][i][0])) { z[k] = v[1][i][1]; if (v[1][i][2]) he.push(v[1][i][2]); break; } }
          else if (hay(v[1])) { z[k] = num(v[1]) || 1; he.push(z[k] === 1 ? v[3] : v[4].replace('{n}', mil(z[k])) + (z.n > 1 && !v[6] ? ' en cada uno'.replace('uno', /viv|piso|hab|una /i.test(P.n[1]) ? 'una' : 'uno') : '')); }
          else { z[k] = v[2]; if (v[5]) su.push(v[5]); }
        });
        return { z: z, he: he, su: su, extra: P.extra, t: P.tit(z) };
      };
      P.tit = function (z) { return z.n ? P.n[z.n === 1 ? 1 : 2].replace('{n}', mil(z.n)) : 'Pedido suelto'; };
    }
    return D;
  }
