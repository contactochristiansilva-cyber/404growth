/* Demo B2B · droguería, perfumería y hogar para tiendas */
window.SECTOR = {
  id: 'dro', base: 'tienda', cliente: 'Droguería {c}', credito: 6000, gastado: 1720, margen: 1, regla: [2500, 4],
  fam: ['Ropa', 'Higiene', 'Perfumería', 'Hogar'],
  arts: [
    ['DE-40', 'Detergente líquido, caja de 6', 0, 23.4, 35.4, 140, 'detergente ropa', '40 lavados por botella.'],
    ['SU-60', 'Suavizante, caja de 8', 0, 15.2, 23.5, 110, 'suavizante ropa', '60 lavados por botella.'],
    ['PH-12', 'Papel higiénico de 12 rollos, fardo de 6', 3, 21, 31.8, 96, 'papel higienico', 'Tres capas.'],
    ['CH-40', 'Champú de 400 ml, caja de 12', 1, 22.8, 36, 74, 'champu pelo', 'Uso diario.'],
    ['GE-75', 'Gel de baño de 750 ml, caja de 12', 1, 18.9, 29.8, 88, 'gel bano', 'Piel sensible.'],
    ['CO-10', 'Colonia de 100 ml, caja de 6', 2, 39, 66, 42, 'colonia perfume', 'Con probador en cada caja.'],
    ['CR-07', 'Crema de manos, caja de 12', 1, 14.4, 25, 60, 'crema manos', 'De 75 ml.'],
    ['PD-75', 'Pasta de dientes, caja de 12', 1, 13.2, 21.6, 90, 'pasta dientes dentifrico', 'De 75 ml, con flúor.'],
    ['LV-90', 'Lavavajillas a mano, caja de 12', 3, 12.6, 20.4, 120, 'lavavajillas mano fregar', 'De 900 ml.'],
    ['ES-24', 'Estropajos con esponja, 24 packs', 3, 15.6, 27, 66, 'estropajo esponja', 'Tres unidades por pack.'],
    ['MO-06', 'Mopa de microfibra, caja de 6', 3, 28.8, 48, 28, 'mopa fregona suelo', 'Con mango y recambio.'],
    ['RO-22', 'Rodillo con cubeta, 6 juegos', 3, 21, 37, 24, 'rodillo pintura cubeta', 'Rodillo de 22 cm.']
  ],
  kits: [['Reponer la semana', { 'DE-40': 3, 'SU-60': 2, 'PH-12': 4, 'LV-90': 2, 'GE-75': 2 }], ['Lineal de higiene', { 'CH-40': 2, 'GE-75': 2, 'PD-75': 2, 'CR-07': 1 }], ['Escaparate de regalo', { 'CO-10': 4, 'CR-07': 2 }]],
  lugares: [['Droguería {c}, {p0}', 'Tienda de barrio'], ['Tienda de {p1}', '120 m²'], ['Segunda tienda, {p2}', 'Abre en marzo']],
  buscar: 'Detergente, gel, CO-10…',
  px: {
    h: '¿Abres o reformas tienda? Te la llenamos.', sub: 'Dinos los metros y qué vendes. Sale el pedido entero, con tu precio y tu margen.', txt: 'Tienda de 120 metros en {p1}, con perfumería, y género para 4 semanas.',
    ej: [['Un lineal', 'Un lineal de 12 metros, sin perfumería, 2 semanas.'], ['Un supermercado', '300 metros con perfumería y 3 semanas de género.'], ['Una lista suelta', '6 cajas de detergente, 4 de gel y 10 fardos de papel.']], ayuda: 'cuántos metros y para cuántas semanas.',
    aj: [['n', 'Metros de tienda', 1, 3000, 10], ['b', 'Semanas de género', 1, 12], ['a', 'Perfumería', [['Con perfumería', 1], ['Sin perfumería', 0]]]],
    caps: ['Ropa y hogar', 'Higiene', 'Perfumería', 'Añadido por ti'],
    lin: function (z) { var t = z.n * z.b, U = Math.ceil; return [[0, 'DE-40', U(t / 22)], [0, 'SU-60', U(t / 32)], [0, 'PH-12', U(t / 20)], [0, 'LV-90', U(t / 36)], [0, 'ES-24', U(t / 80)], [0, 'MO-06', U(t / 120)], [1, 'GE-75', U(t / 36)], [1, 'CH-40', U(t / 40)], [1, 'PD-75', U(t / 48)], [2, 'CO-10', z.a ? U(t / 40) : 0], [2, 'CR-07', z.a ? U(t / 60) : 0]]; },
    sup: 'Las cajas por metro salen de tiendas parecidas de barrio.', fal: 'Muebles y estanterías: no están en el precio.',
    n: ['metros?|m2|m', 'Una tienda de 1 m²', 'Tienda de {n} m²'],
    v: [['b', 'semanas?', 4, 'Una semana', '{n} semanas', 'No decías para cuánto tiempo: hemos puesto 4 semanas.', 1], ['a', [['sin perfumeria', 0, 'Sin perfumería'], ['perfum|coloni|cosmetic', 1, 'Con perfumería']], 0]],
    extra: ['RO-22'],
    fuera: [['maquillaje', 'Maquillaje'], ['parafarmacia|medicament', 'Parafarmacia'], ['estanterias?|muebles?', 'Estanterías'], ['alimentacion', 'Alimentación']],
    suelto: [['(?:cajas? de )?detergentes?', 'DE-40'], ['(?:cajas? )?(?:de )?gel', 'GE-75'], ['(?:fardos? de )?papel(?: higienico)?', 'PH-12'], ['(?:cajas? de )?suavizantes?', 'SU-60'], ['(?:cajas? de )?champus?', 'CH-40'], ['(?:cajas? de )?colonias?', 'CO-10'], ['(?:cajas? de )?cremas?', 'CR-07'], ['(?:cajas? de )?pastas?(?: de dientes)?', 'PD-75'], ['(?:cajas? de )?lavavajillas', 'LV-90'], ['(?:packs? de )?estropajos?', 'ES-24'], ['mopas?', 'MO-06'], ['rodillos?', 'RO-22']]
  }
};
