/* Demo B2B · golosinas, snacks y fiesta */
window.SECTOR = {
  id: 'tien', base: 'tienda', cliente: 'Kiosco {c}', credito: 3000, gastado: 640, iva: 0, margen: 1, regla: [1500, 5],
  fam: ['Chuches', 'Picoteo', 'Fiesta', 'Expositores'],
  /* precio de coste y venta recomendada, los dos sin IVA y por caja */
  arts: [
    ['GO-02', 'Gominolas surtidas, cubo de 2 kg', 0, 9.8, 21.8, 160, 'gominola chuches', 'Se vende a granel, a 1,20 € los 100 g.'],
    ['CA-10', 'Caramelos de cabalgata, 10 bolsas de 1 kg', 0, 24, 40.9, 90, 'caramelo cabalgata', 'Sin gluten, envueltos.'],
    ['PI-10', 'Piruletas redondas, expositor de 100', 0, 11.5, 27.3, 74, 'piruleta', 'Se vende a 0,30 € la unidad.'],
    ['PA-12', 'Patatas fritas de 150 g, caja de 12', 1, 12.6, 21.3, 130, 'patatas fritas bolsa', 'Fritas en aceite de oliva.'],
    ['MO-24', 'Monedas de chocolate, 24 mallas', 0, 20.4, 38.2, 46, 'monedas chocolate', 'Para Reyes y comuniones.'],
    ['GL-10', 'Globos surtidos, 10 bolsas de 25', 2, 13.5, 24.4, 60, 'globos', 'Látex natural.'],
    ['AN-12', 'Antifaces de carnaval, caja de 12', 2, 15, 29.3, 38, 'antifaz carnaval mascara', 'Seis colores.'],
    ['PL-06', 'Platos y vasos de fiesta, 6 juegos', 2, 10.8, 19.6, 52, 'platos vasos cumpleanos', 'Cartón, 8 servicios por juego.'],
    ['CO-12', 'Cañón de confeti, caja de 12', 2, 16.2, 29.3, 30, 'confeti canon', 'De 40 cm.'],
    ['FS-05', 'Frutos secos tostados, 5 bolsas de 1 kg', 1, 39, 62, 56, 'frutos secos cacahuete almendra', 'Mezcla con sal.'],
    ['PP-24', 'Pipas, caja de 24 bolsas', 1, 14.4, 26, 110, 'pipas girasol', 'Bolsa de 150 g.'],
    ['EX-24', 'Expositor de 24 cubetas con pinzas', 3, 420, 0, 5, 'expositor mueble cubetas', 'Metacrilato, 120 cm de ancho.']
  ],
  fotos: { 'FS-05': 'ext9', 'PP-24': 'ext10', 'EX-24': 'ext12' },
  kits: [['Reponer la semana', { 'GO-02': 6, 'PI-10': 2, 'PA-12': 4, 'PP-24': 2 }], ['Un cumpleaños en el escaparate', { 'GL-10': 2, 'PL-06': 4, 'CO-12': 1 }], ['Carnaval', { 'AN-12': 6, 'CO-12': 4, 'GL-10': 3 }]],
  lugares: [['Kiosco {c}, {p0}', 'Junto al colegio'], ['Segunda tienda, {p1}', 'Abre en primavera'], ['Puesto de feria', 'Una semana al año']],
  buscar: 'Gominolas, pipas, globos…',
  px: {
    h: '¿Abres tienda? Te la llenamos.', sub: 'Dinos los metros y qué vas a vender. Sale el pedido entero, con tu precio.', txt: 'Abro una tienda de chuches y fiesta de 60 metros en {p1}. Necesito también los expositores.',
    ej: [['Un rincón', 'Un rincón de chuches de 10 metros en mi papelería, con expositores.'], ['Local grande', 'Local de 150 metros con chuches y fiesta, sin expositores.'], ['Una lista suelta', '10 cubos de gominolas, 6 cajas de pipas y 3 de globos.']], ayuda: 'cuántos metros tiene la tienda.',
    aj: [['n', 'Metros de tienda', 1, 1000, 5], ['a', 'Qué vendes', [['Chuches y fiesta', 1], ['Solo chuches', 0]]], ['b', 'Expositores', [['Sí', 1], ['Ya tengo', 0]]]],
    caps: ['Chuches y picoteo', 'Fiesta', 'Expositores', 'Añadido por ti'],
    lin: function (z) { var n = z.n, U = Math.ceil; return [[0, 'GO-02', U(n * 1.2)], [0, 'CA-10', U(n * .3)], [0, 'PI-10', U(n * .3)], [0, 'PA-12', U(n * .8)], [0, 'PP-24', U(n * .4)], [0, 'FS-05', U(n * .15)], [1, 'GL-10', z.a ? U(n * .4) : 0], [1, 'PL-06', z.a ? U(n * .4) : 0], [1, 'AN-12', z.a ? U(n * .25) : 0], [2, 'EX-24', z.b ? U(n / 12) : 0]]; },
    sup: 'Las cajas por metro salen de tiendas parecidas. Lo de campaña que siga cerrado se puede cambiar.', fal: 'Rótulo y montaje de los muebles: no están en el precio.',
    n: ['metros?|m2|m', 'Una tienda de 1 m²', 'Tienda de {n} m²'],
    v: [['a', [['fiesta|cumplean|carnaval', 1, 'Chuches y fiesta'], ['chuche|golosin', 0, 'Chuches']], 0], ['b', [['sin expositor(?:es)?|ya tengo', 0, 'Sin expositores'], ['expositor|muebles?', 1, 'Con expositores']], 0]],
    extra: ['MO-24', 'CO-12'],
    fuera: [['prensa|revistas', 'Prensa'], ['tabaco', 'Tabaco'], ['bebidas?|refrescos?', 'Bebidas'], ['helados?', 'Helados'], ['rotulo', 'Rótulo']],
    suelto: [['(?:cubos? de )?gominolas?', 'GO-02'], ['(?:cajas? de )?pipas', 'PP-24'], ['(?:cajas? )?(?:de )?globos?', 'GL-10'], ['(?:bolsas? de )?caramelos?', 'CA-10'], ['piruletas?', 'PI-10'], ['(?:cajas? de )?patatas?', 'PA-12'], ['monedas?', 'MO-24'], ['antifaces|antifaz', 'AN-12'], ['(?:cajas? de )?confeti', 'CO-12'], ['platos?', 'PL-06'], ['frutos secos', 'FS-05'], ['expositor(?:es)?', 'EX-24']]
  }
};
