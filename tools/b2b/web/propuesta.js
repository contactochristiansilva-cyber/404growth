/* 404 Growth · propuestas B2B (28/12/2026): la calculadora del retorno, las fechas de las seis semanas y el botón de WhatsApp. */
(function () {
  var d = document, C = window.CALC, $ = function (s) { return [].slice.call(d.querySelectorAll(s)); };
  var f = function (n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }, r = function (n) { return f(Math.round(n / 100) * 100) + ' €'; };
  if (location.protocol === 'file:') $('a[href^="demo/"]').forEach(function (a) { a.setAttribute('href', a.getAttribute('href').replace('demo/', 'demo/index.html')); });
  function put(k, v) { $('[data-b="' + k + '"]').forEach(function (e) { e.textContent = v; }); }
  /* tiempo + presupuestos + margen de lo que compran de más + errores. La hora, 26,42 € (INE, tercer trimestre de 2026) */
  function calc() {
    var on = C.p * C.o / 100, h = on * C.min / 60, a = h * 26.42, hq = C.q * .7 * 25 / 60, g = hq * 26.42, b = on * .02 * C.ce * .75, e = on * C.t * C.x / 100 * C.m / 100, y = (a + b + e + g) * 12, mx = Math.max(a, b, e, g, 1);
    put('hoyh', f(C.p * C.min / 60)); put('fp', f(C.p)); put('fq', f(C.q)); put('ft', f(C.t) + ' €'); put('fo', C.o + ' %'); put('fm', C.m + ' %'); put('fx', C.x + ' %');
    put('h', f(h)); put('hq', f(hq)); put('on', f(on)); put('a', f(a * 12) + ' €'); put('g', f(g * 12) + ' €'); put('e', f(e * 12) + ' €'); put('b', f(b * 12) + ' €'); put('y', r(y)); put('y1', r(y * .5)); put('y3', r(y * 2.5));
    [['wa', a], ['wg', g], ['we', e], ['wb', b]].forEach(function (w) { $('[data-w="' + w[0] + '"]').forEach(function (x) { x.style.width = Math.max(2, Math.round(w[1] / mx * 100)) + '%'; }); });
  }
  $('input[data-k]').forEach(function (i) { i.value = C[i.getAttribute('data-k')]; i.addEventListener('input', function () { C[i.getAttribute('data-k')] = +i.value; calc(); }); });
  calc();
  /* las fechas: hablamos el siguiente día laborable, se empieza el lunes de la semana siguiente y se abre el viernes de la sexta */
  var FE = ['1-1', '6-1', '1-5', '15-8', '12-10', '1-11', '6-12', '8-12', '25-12'], DW = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'], ML = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
  var mas = function (x, n) { return new Date(x.getFullYear(), x.getMonth(), x.getDate() + n, 12); }, lon = function (x) { return DW[x.getDay()] + ' ' + x.getDate() + ' de ' + ML[x.getMonth()]; };
  function fechas(c) {
    var i = mas(c, 8 - (c.getDay() || 7)), g = function (a, b) { var p = mas(i, a), q = mas(i, b); return 'Del ' + p.getDate() + (p.getMonth() === q.getMonth() ? '' : ' de ' + ML[p.getMonth()]) + ' al ' + q.getDate() + ' de ' + ML[q.getMonth()]; };
    put('zday', lon(c)); put('zst', lon(i)); put('zop', lon(mas(i, 39))); put('zr1', g(0, 4)); put('zr2', g(7, 25)); put('zr3', g(28, 32)); put('zr4', g(35, 39));
  }
  var u = new Date(); u = new Date(u.getFullYear(), u.getMonth(), u.getDate(), 12); do { u = mas(u, 1); } while (u.getDay() % 6 === 0 || FE.indexOf(u.getDate() + '-' + (u.getMonth() + 1)) >= 0);
  fechas(u);
  /* en el móvil, el botón de WhatsApp sale al pasar la portada */
  var he = d.getElementById('hero'); if ('IntersectionObserver' in window && he) new IntersectionObserver(function (es) { d.body.classList.toggle('en-hero', es[0].isIntersecting); }, { rootMargin: '-120px 0px 0px 0px' }).observe(he);
  /* el índice marca el capítulo que se está leyendo */
  var L = $('.ix a'); if ('IntersectionObserver' in window && L.length) { var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) L.forEach(function (a) { if (a.getAttribute('href') === '#' + e.target.id) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }); }); }, { rootMargin: '-45% 0px -50% 0px' }); L.forEach(function (a) { var s = d.getElementById(a.getAttribute('href').slice(1)); if (s) io.observe(s); }); }
})();
