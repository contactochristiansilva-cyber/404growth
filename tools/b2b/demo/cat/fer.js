/* Demo B2B · ferretería al por mayor */
window.SECTOR = {
  id: 'fer', base: 'tienda', cliente: 'Ferretería {c}', credito: 8000, gastado: 2240, margen: 1, regla: [2500, 4],
  fam: ['Herramienta', 'Fijación', 'Jardín y pintura', 'Hogar y seguridad'],
  arts: [
    ['TA-18', 'Taladro a batería de 18 V', 0, 62, 94, 34, 'taladro atornillador bateria', 'Con dos baterías y maletín.'],
    ['DE-06', 'Destornilladores, 6 juegos', 0, 39, 63, 40, 'destornillador', 'Seis piezas por juego.'],
    ['MA-06', 'Martillos de carpintero, caja de 6', 0, 33, 54, 28, 'martillo', 'Mango de haya.'],
    ['CA-12', 'Candados de latón de 40 mm, caja de 12', 3, 46, 78, 52, 'candado', 'Con dos llaves cada uno.'],
    ['TO-06', 'Surtido de tornillos y tacos, 6 cajas', 1, 42, 72, 60, 'tornillo taco surtido', '300 piezas por caja.'],
    ['FX-12', 'Flexómetros de 5 m, caja de 12', 0, 31, 54, 46, 'flexometro metro cinta', 'Con freno.'],
    ['MG-25', 'Manguera de jardín, 25 m', 2, 14.9, 24.5, 70, 'manguera riego jardin', 'Con lanza y conectores.'],
    ['BO-30', 'Bombillas LED, caja de 30', 3, 27, 51, 84, 'bombilla led', 'Rosca gruesa, 9 W.'],
    ['PI-15', 'Pintura blanca, cubo de 15 l', 2, 34, 54, 48, 'pintura plastica blanca', 'Mate, para interior.'],
    ['ES-04', 'Escalera de 4 peldaños', 3, 29.5, 46, 22, 'escalera', 'Aluminio, 150 kg.'],
    ['LL-08', 'Llaves combinadas, juego de 8', 0, 18.6, 31, 38, 'llave inglesa combinada', 'De 8 a 19 mm.'],
    ['BN-30', 'Bombín de seguridad 30 × 30', 3, 11.8, 21, 64, 'bombin cerradura cilindro', 'Con cinco llaves.']
  ],
  kits: [['Reponer la semana', { 'TO-06': 2, 'BO-30': 1, 'CA-12': 1, 'BN-30': 4 }], ['Mostrador de herramienta', { 'DE-06': 1, 'FX-12': 1, 'LL-08': 3, 'MA-06': 1 }], ['Campaña de jardín', { 'MG-25': 12, 'PI-15': 4 }]],
  lugares: [['Ferretería {c}, {p0}', 'Tienda de barrio'], ['Tienda de {p1}', 'Con jardín'], ['Cooperativa de {p2}', 'Pedido mensual']],
  buscar: 'Taladro, candado, PI-15…',
  px: {
    h: '¿Abres o renuevas la tienda? Te la llenamos.', sub: 'Dinos los metros y qué secciones llevas. Sale el pedido entero, con tu margen.', txt: 'Ferretería de 90 metros en {p1}, con sección de jardín y género para 6 semanas.',
    ej: [['Un rincón', 'Un rincón de 15 metros en mi bazar, sin jardín, 4 semanas.'], ['Una tienda grande', '250 metros con jardín y 8 semanas de género.'], ['Una lista suelta', '4 taladros, 10 mangueras y 6 cubos de pintura.']], ayuda: 'cuántos metros y para cuántas semanas.',
    aj: [['n', 'Metros de tienda', 1, 3000, 5], ['b', 'Semanas de género', 1, 20], ['a', 'Sección de jardín', [['Sí', 1], ['No', 0]]]],
    caps: ['Herramienta y fijación', 'Hogar y seguridad', 'Jardín y pintura', 'Añadido por ti'],
    lin: function (z) { var t = z.n * z.b, U = Math.ceil; return [[0, 'TA-18', U(t / 90)], [0, 'DE-06', U(t / 160)], [0, 'FX-12', U(t / 200)], [0, 'LL-08', U(t / 90)], [0, 'TO-06', U(t / 70)], [1, 'BO-30', U(t / 70)], [1, 'CA-12', U(t / 180)], [1, 'BN-30', U(t / 40)], [1, 'ES-04', U(t / 180)], [2, 'PI-15', U(t / 60)], [2, 'MG-25', z.a ? U(t / 45) : 0]]; },
    sup: 'Las cajas por metro salen de ferreterías de barrio parecidas.', fal: 'Expositores y rótulo: no están en el precio.',
    n: ['metros?|m2|m', 'Una tienda de 1 m²', 'Ferretería de {n} m²'],
    v: [['b', 'semanas?', 4, 'Una semana', '{n} semanas', 'No decías para cuánto tiempo: hemos puesto 4 semanas.', 1], ['a', [['sin jardin', 0, 'Sin jardín'], ['jardin|riego', 1, 'Con jardín']], 0]],
    extra: ['MA-06'],
    fuera: [['copias? de llaves|duplicad', 'Máquina de llaves'], ['madera|tableros?', 'Madera'], ['estanterias?|muebles?', 'Estanterías'], ['electrodomest', 'Electrodomésticos']],
    suelto: [['taladros?', 'TA-18'], ['mangueras?', 'MG-25'], ['(?:cubos? de )?pinturas?', 'PI-15'], ['(?:juegos? de )?destornillador(?:es)?', 'DE-06'], ['martillos?', 'MA-06'], ['candados?', 'CA-12'], ['tornillos?', 'TO-06'], ['flexometros?|metros de cinta', 'FX-12'], ['bombillas?', 'BO-30'], ['escaleras?', 'ES-04'], ['(?:juegos? de )?llaves?', 'LL-08'], ['bombin(?:es)?|cerraduras?', 'BN-30']]
  }
};
