/* Demo B2B · electrodomésticos para tiendas */
window.SECTOR = {
  id: 'ele', base: 'tienda', cliente: 'Electrodomésticos {c}', credito: 20000, gastado: 7850, margen: 1, regla: [8000, 3],
  fam: ['Lavado', 'Frío', 'Cocina', 'Hogar'],
  arts: [
    ['LA-09', 'Lavadora de 9 kg, clase A', 0, 268, 339, 42, 'lavadora', '1.400 vueltas, motor inverter.'],
    ['FR-20', 'Frigorífico combi de 2 metros', 1, 389, 489, 26, 'frigorifico combi nevera', 'Acero, sin escarcha.'],
    ['LV-14', 'Lavavajillas de 14 servicios', 0, 289, 369, 31, 'lavavajillas', 'Tercera bandeja.'],
    ['HO-70', 'Horno de 70 litros', 2, 179, 235, 38, 'horno', 'Limpieza por vapor.'],
    ['IN-60', 'Placa de inducción de 60 cm', 2, 149, 199, 44, 'placa induccion vitro', 'Cuatro zonas.'],
    ['CA-60', 'Campana decorativa de 60 cm', 2, 88, 119, 20, 'campana extractor', '600 m³/h.'],
    ['MI-20', 'Microondas de 20 litros', 2, 58, 79, 64, 'microondas', 'Con grill.'],
    ['SE-08', 'Secadora de 8 kg con bomba de calor', 0, 339, 429, 14, 'secadora', 'Clase A++.'],
    ['TV-43', 'Televisor de 43"', 3, 238, 299, 22, 'television televisor tele', 'Resolución 4K.'],
    ['CF-15', 'Cafetera con molinillo', 3, 96, 135, 28, 'cafetera', '15 bares.'],
    ['AS-25', 'Aspirador sin cable', 3, 118, 159, 33, 'aspirador escoba', '40 minutos de autonomía.'],
    ['TE-80', 'Termo eléctrico de 80 litros', 3, 112, 149, 17, 'termo agua caliente', 'Vertical u horizontal.']
  ],
  kits: [['Reponer la exposición', { 'LA-09': 2, 'FR-20': 1, 'LV-14': 1, 'MI-20': 3 }], ['Cocina completa', { 'IN-60': 1, 'HO-70': 1, 'CA-60': 1, 'FR-20': 1, 'LV-14': 1 }], ['Pequeño aparato', { 'CF-15': 3, 'AS-25': 3, 'MI-20': 4 }]],
  lugares: [['Tienda de {p0}', 'Exposición y almacén'], ['Obra de {p1}', '14 viviendas'], ['Tienda de {p2}', 'Segunda tienda']],
  buscar: 'Lavadora, inducción, FR-20…',
  px: {
    h: '¿Tienes una obra? Te damos el precio.', sub: 'Cocinas para promociones, apartamentos o reformas, con tu precio y a cualquier hora.', txt: 'La cocina de 14 viviendas en {p1}: placa, horno, campana y frigorífico, con lavadora y lavavajillas.',
    ej: [['Un piso', 'Un piso con lavadora, sin lavavajillas.'], ['Apartamentos', '30 apartamentos con lavadora, secadora y lavavajillas.'], ['Una lista suelta', '6 microondas, 4 televisores y 2 aspiradores.']], ayuda: 'cuántas viviendas y qué lleva cada una.',
    aj: [['n', 'Viviendas', 1, 500], ['a', 'Lavado', [['Sin lavadora', 0], ['Lavadora', 1], ['Lavadora y secadora', 2]]], ['b', 'Lavavajillas', [['Sí', 1], ['No', 0]]], ['c', 'Termo', [['Sí', 1], ['No', 0]]]],
    caps: ['Cocina', 'Lavado', 'Agua caliente', 'Añadido por ti'],
    lin: function (z) { var n = z.n; return [[0, 'IN-60', n], [0, 'HO-70', n], [0, 'CA-60', n], [0, 'FR-20', n], [0, 'LV-14', z.b ? n : 0], [1, 'LA-09', z.a ? n : 0], [1, 'SE-08', z.a > 1 ? n : 0], [2, 'TE-80', z.c ? n : 0]]; },
    sup: 'En cada vivienda, placa, horno, campana y frigorífico.', fal: 'Subida a planta e instalación: se acuerdan con {com}.',
    n: ['viviendas?|pisos?|apartamentos?|casas?', 'Una vivienda', 'Cocina de {n} viviendas'],
    v: [['a', [['secadoras?', 2, 'Lavadora y secadora'], ['lavadoras?', 1, 'Lavadora']], 0], ['b', [['sin lavavajillas', 0, 'Sin lavavajillas'], ['lavavajillas', 1, 'Lavavajillas']], 0], ['c', [['termos?', 1, 'Termo']], 0]],
    extra: ['MI-20', 'TV-43', 'CF-15', 'AS-25'],
    fuera: [['muebles? de cocina|encimera', 'Muebles de cocina'], ['aire acondicionado', 'Aire acondicionado'], ['instalacion|montaje', 'Instalación'], ['calderas?', 'Caldera']],
    suelto: [['microondas', 'MI-20'], ['televisor(?:es)?|teles?', 'TV-43'], ['aspirador(?:es|as?)?', 'AS-25'], ['cafeteras?', 'CF-15'], ['lavadoras?', 'LA-09'], ['frigorificos?|neveras?|combis?', 'FR-20'], ['lavavajillas', 'LV-14'], ['hornos?', 'HO-70'], ['placas?|inducciones?', 'IN-60'], ['campanas?', 'CA-60'], ['secadoras?', 'SE-08'], ['termos?', 'TE-80']]
  }
};
