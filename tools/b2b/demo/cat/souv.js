/* Demo B2B · souvenirs y regalo */
window.SECTOR = {
  id: 'souv', base: 'tienda', cliente: 'Regalos {c}', credito: 6000, gastado: 1510, iva: 0, margen: 1, regla: [2500, 5],
  fam: ['Recuerdos', 'Textil', 'Playa', 'Taza y mesa'],
  arts: [
    ['IM-50', 'Imanes surtidos, 50 unidades', 0, 32, 75, 90, 'iman nevera', 'Tres diseños, con expositor.'],
    ['TA-36', 'Tazas de cerámica, 36 unidades', 3, 63, 129, 40, 'taza ceramica', 'Con caja individual.'],
    ['LL-60', 'Llaveros de tortuga, 60 unidades', 0, 48, 120, 66, 'llavero', 'Metal esmaltado.'],
    ['CA-24', 'Camisetas de algodón, 24 unidades', 1, 94, 190, 34, 'camiseta', 'Tallas surtidas, de S a XL.'],
    ['GO-24', 'Gorras, 24 unidades', 1, 79, 168, 38, 'gorra', 'Cuatro colores.'],
    ['TO-12', 'Toallas de playa, 12 unidades', 2, 66, 132, 44, 'toalla playa', 'De 90 × 170 cm.'],
    ['BO-40', 'Bolsas de tela, 40 unidades', 1, 72, 156, 50, 'bolsa tela tote', 'Algodón, estampada.'],
    ['AB-30', 'Abanicos de madera, 30 unidades', 0, 36, 90, 58, 'abanico', 'Calados, sin pintar.'],
    ['BN-12', 'Bolas de nieve, 12 unidades', 0, 43, 90, 24, 'bola nieve', 'Con palmera.'],
    ['SO-12', 'Sombreros de paja, 12 unidades', 2, 54, 114, 32, 'sombrero paja', 'Talla ajustable.'],
    ['PU-48', 'Pulseras de concha, 48 unidades', 0, 38, 110, 72, 'pulsera concha', 'En cartón para colgar.']
  ],
  fotos: { 'BN-12': 10, 'SO-12': 11, 'PU-48': 12 },
  kits: [['Reponer la semana', { 'IM-50': 2, 'LL-60': 1, 'PU-48': 2, 'TA-36': 1 }], ['Playa', { 'TO-12': 3, 'SO-12': 3, 'BO-40': 1 }], ['Textil', { 'CA-24': 2, 'GO-24': 2 }]],
  lugares: [['Tienda de {p0}', 'Paseo marítimo'], ['Tienda de {p1}', 'Centro'], ['Puesto del puerto', 'Los días de crucero']],
  buscar: 'Imanes, toallas, CA-24…',
  px: {
    h: '¿Preparas la temporada? Te la llenamos.', sub: 'Dinos los metros y los meses. Sale el pedido entero, con tu margen.', txt: 'Tienda de 40 metros en el paseo de {p0}, con textil, para 3 meses de temporada.',
    ej: [['Un puesto', 'Un puesto de 8 metros, sin textil, un mes.'], ['Una tienda grande', '120 metros con textil y 6 meses de temporada.'], ['Una lista suelta', '4 expositores de imanes, 6 packs de toallas y 3 de gorras.']], ayuda: 'cuántos metros y para cuántos meses.',
    aj: [['n', 'Metros de tienda', 1, 1000, 5], ['b', 'Meses de temporada', 1, 12], ['a', 'Textil', [['Con textil', 1], ['Sin textil', 0]]]],
    caps: ['Recuerdos', 'Playa', 'Textil', 'Añadido por ti'],
    lin: function (z) { var t = z.n * z.b, U = Math.ceil; return [[0, 'IM-50', U(t / 12)], [0, 'LL-60', U(t / 20)], [0, 'PU-48', U(t / 24)], [0, 'TA-36', U(t / 30)], [0, 'AB-30', U(t / 40)], [0, 'BN-12', U(t / 40)], [1, 'TO-12', U(t / 20)], [1, 'SO-12', U(t / 24)], [2, 'CA-24', z.a ? U(t / 20) : 0], [2, 'GO-24', z.a ? U(t / 30) : 0], [2, 'BO-40', z.a ? U(t / 40) : 0]]; },
    sup: 'Las cajas por metro salen de tiendas parecidas en zona de playa.', fal: 'Diseños propios con el nombre del pueblo: los ve {com}.',
    n: ['metros?|m2|m', 'Una tienda de 1 m²', 'Tienda de {n} m²'],
    v: [['b', 'mes(?:es)?', 3, 'Un mes', '{n} meses', 'No decías cuántos meses: hemos puesto 3.', 1], ['a', [['sin textil', 0, 'Sin textil'], ['textil|camiseta|ropa', 1, 'Con textil']], 0]],
    extra: [],
    fuera: [['muebles?|estanterias?', 'Muebles'], ['personalizad|con el nombre', 'Diseños propios'], ['bebidas?|comida', 'Alimentación']],
    suelto: [['(?:expositor(?:es)? de )?imanes|iman', 'IM-50'], ['(?:packs? de )?toallas?', 'TO-12'], ['(?:packs? )?(?:de )?gorras?', 'GO-24'], ['tazas?', 'TA-36'], ['llaveros?', 'LL-60'], ['camisetas?', 'CA-24'], ['bolsas?', 'BO-40'], ['abanicos?', 'AB-30'], ['bolas?(?: de nieve)?', 'BN-12'], ['sombreros?', 'SO-12'], ['pulseras?', 'PU-48']]
  }
};
