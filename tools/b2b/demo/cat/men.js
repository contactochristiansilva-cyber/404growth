/* Demo B2B · menaje y maquinaria de hostelería */
window.SECTOR = {
  id: 'men', base: 'local', cliente: 'Restaurante {c}', credito: 15000, gastado: 4380, regla: [6000, 4],
  fam: ['Mesa', 'Cocina', 'Frío y lavado', 'Cocción'],
  arts: [
    ['PL-27', 'Plato llano de 27 cm, caja de 12', 0, 31, 47, 84, 'plato vajilla porcelana', 'Porcelana reforzada, apta para lavavajillas.'],
    ['CV-45', 'Copa de vino de 45 cl, caja de 6', 0, 13.8, 21.5, 120, 'copa vino cristal', 'Cristal resistente.'],
    ['CB-36', 'Cubiertos de acero, 36 piezas', 0, 24.6, 39, 60, 'cubiertos cuchillo tenedor cuchara', 'Acero 18/10, 12 servicios.'],
    ['SA-28', 'Sartén antiadherente de 28 cm', 1, 21.9, 35, 70, 'sarten', 'Vale para inducción.'],
    ['OL-36', 'Olla de acero con tapa, 36 cm', 1, 64, 98, 22, 'olla marmita', '32 litros, fondo difusor.'],
    ['GN-11', 'Cubeta gastronorm 1/1, 15 cm', 1, 14.2, 23, 140, 'cubeta gastronorm gn', 'Acero inoxidable.'],
    ['CU-25', 'Cuchillo de cocinero, 25 cm', 1, 17.9, 29, 48, 'cuchillo cocinero', 'Mango antideslizante.'],
    ['MI-15', 'Mesa de trabajo inox, 150 cm', 1, 218, 330, 9, 'mesa inox trabajo', 'Con estante y peto.'],
    ['AR-07', 'Armario refrigerado, 700 litros', 2, 1190, 1780, 4, 'armario frigorifico nevera', 'Una puerta, ventilado.'],
    ['LV-50', 'Lavavajillas de capota', 2, 2380, 3490, 3, 'lavavajillas capota', 'Hasta 60 cestas por hora.'],
    ['CO-4F', 'Cocina de gas de 4 fuegos', 3, 1290, 1930, 3, 'cocina fuegos gas', 'Con estante inferior.'],
    ['FR-08', 'Freidora eléctrica de 8 litros', 3, 189, 285, 14, 'freidora', 'Con cesta y grifo de vaciado.']
  ],
  fotos: { 'CU-25': 12, 'MI-15': 11, 'AR-07': 7, 'LV-50': 8, 'CO-4F': 9, 'FR-08': 10 },
  kits: [['Reponer la sala', { 'PL-27': 3, 'CV-45': 6, 'CB-36': 1 }], ['Cocina pequeña', { 'CO-4F': 1, 'MI-15': 1, 'FR-08': 1, 'SA-28': 3 }], ['Batería básica', { 'SA-28': 4, 'OL-36': 2, 'GN-11': 10, 'CU-25': 2 }]],
  lugares: [['Restaurante {c}, {p0}', '60 plazas'], ['Segundo local, {p1}', 'Abre en primavera'], ['Terraza de {p2}', 'Temporada de verano']],
  buscar: 'Copa, cubeta GN, freidora…',
  px: {
    h: '¿Abres local? Te lo equipamos.', sub: 'Dinos las plazas y si montas cocina. Sale el pedido entero, con tu precio.', txt: 'Abro un restaurante de 60 plazas en {p1}, con cocina completa y dos juegos de vajilla por plaza.',
    ej: [['Solo la sala', 'Bar de 30 plazas, solo sala.'], ['Un salón de bodas', '250 plazas, cocina completa y 3 juegos de vajilla.'], ['Una lista suelta', '10 cajas de copas, 4 sartenes y una freidora.']], ayuda: 'cuántas plazas y si lleva cocina.',
    aj: [['n', 'Plazas', 1, 2000, 5], ['b', 'Juegos de vajilla por plaza', 1, 6], ['a', 'Equipamiento', [['Sala y cocina', 1], ['Solo sala', 0]]]],
    caps: ['Sala', 'Cocina', 'Maquinaria', 'Añadido por ti'],
    lin: function (z) { var n = z.n, t = n * z.b, U = Math.ceil, k = z.a ? 1 : 0; return [[0, 'PL-27', U(t * 1.5 / 12)], [0, 'CV-45', U(t * 1.2 / 6)], [0, 'CB-36', U(t * 1.2 / 12)], [1, 'SA-28', k * U(n / 12)], [1, 'OL-36', k * U(n / 25)], [1, 'GN-11', k * U(n / 4)], [1, 'MI-15', k * U(n / 30)], [2, 'AR-07', k * U(n / 70)], [2, 'LV-50', k * U(n / 150)], [2, 'CO-4F', k * U(n / 70)], [2, 'FR-08', k * U(n / 60)]]; },
    sup: 'Un 20 % más de copas y cubiertos por las roturas. Una cocina de 4 fuegos para cada 70 plazas.', fal: 'Instalación de gas y salida de humos: la mide {com} en el local.',
    n: ['plazas?|cubiertos?|comensales?|sillas?', 'Una plaza', 'Local de {n} plazas'],
    v: [['b', 'juegos?', 2, 'Un juego de vajilla', '{n} juegos de vajilla', 'No decías cuánta vajilla: hemos puesto 2 juegos por plaza.', 1], ['a', [['solo (?:la )?sala|sin cocina', 0, 'Solo la sala'], ['cocina|maquinaria', 1, 'Cocina completa']], 1]],
    extra: ['CU-25'],
    fuera: [['mesas?(?! de trabajo)|mobiliario|taburetes?', 'Mobiliario de sala'], ['campanas?|extraccion', 'Campana extractora'], ['tpv|caja registradora', 'TPV'], ['decoracion', 'Decoración'], ['cafetera', 'Cafetera']],
    suelto: [['(?:cajas? de )?copas?', 'CV-45'], ['sarten(?:es)?', 'SA-28'], ['freidoras?', 'FR-08'], ['(?:cajas? de )?platos?', 'PL-27'], ['(?:juegos? de )?cubiertos', 'CB-36'], ['ollas?', 'OL-36'], ['cubetas?', 'GN-11'], ['cuchillos?', 'CU-25'], ['mesas?(?: de trabajo)?', 'MI-15'], ['armarios?|neveras?', 'AR-07'], ['lavavajillas', 'LV-50'], ['cocinas?', 'CO-4F']]
  }
};
