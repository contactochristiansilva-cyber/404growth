/* Demo B2B · mobiliario */
window.SECTOR = {
  id: 'mob', base: 'local', cliente: 'Apartamentos {c}', credito: 20000, gastado: 6900, regla: [8000, 4],
  fam: ['Terraza', 'Comedor', 'Salón', 'Dormitorio'],
  arts: [
    ['SI-A1', 'Silla de terraza de aluminio', 0, 34, 54, 220, 'silla terraza apilable', 'Apilable, no se oxida.'],
    ['ME-T7', 'Mesa de terraza 70 × 70', 0, 59, 92, 84, 'mesa terraza', 'Abatible, pie central.'],
    ['TA-75', 'Taburete alto de madera', 1, 64, 99, 46, 'taburete barra', 'Asiento a 75 cm.'],
    ['SO-2P', 'Sofá de 2 plazas', 2, 298, 460, 12, 'sofa', 'Tela resistente a manchas, desenfundable.'],
    ['SL-01', 'Butaca tapizada', 2, 149, 235, 18, 'butaca sillon', 'Patas de roble.'],
    ['SI-R1', 'Silla de comedor tapizada', 1, 58, 89, 130, 'silla comedor', 'Estructura de roble.'],
    ['ME-C16', 'Mesa de comedor, 160 cm', 1, 189, 295, 20, 'mesa comedor', 'Chapa de roble, para 6.'],
    ['CA-15', 'Cama de 150 con cabecero', 3, 246, 385, 14, 'cama cabecero', 'Con somier. Colchón aparte.'],
    ['MS-01', 'Mesilla de noche', 3, 62, 97, 40, 'mesilla', 'Un cajón y un hueco.'],
    ['AR-2P', 'Armario de 2 puertas', 3, 178, 279, 11, 'armario', '100 cm de ancho, con barra y balda.'],
    ['TU-01', 'Tumbona apilable', 0, 89, 139, 60, 'tumbona hamaca', 'Respaldo de 4 posiciones.'],
    ['PA-30', 'Parasol de 3 metros', 0, 138, 215, 24, 'parasol sombrilla', 'Con base y funda.']
  ],
  kits: [['Terraza de 5 mesas', { 'ME-T7': 5, 'SI-A1': 20, 'PA-30': 3 }], ['Un dormitorio', { 'CA-15': 1, 'MS-01': 2, 'AR-2P': 1 }], ['Un salón', { 'SO-2P': 1, 'SL-01': 1, 'ME-C16': 1, 'SI-R1': 4 }]],
  lugares: [['Apartamentos {c}, {p0}', '12 apartamentos'], ['Hotel de {p1}', 'Terraza y piscina'], ['Restaurante de {p2}', 'Comedor']],
  buscar: 'Silla, tumbona, CA-15…',
  px: {
    h: 'Dinos qué amueblas. Te damos el precio.', sub: 'Apartamentos, hoteles o terrazas, con tu precio y los plazos a la vista.', txt: '12 apartamentos en {p0}, con dos dormitorios cada uno, salón y terraza.',
    ej: [['Un apartamento', 'Un apartamento de un dormitorio, sin terraza.'], ['Un edificio', '40 apartamentos de un dormitorio con terraza.'], ['Una lista suelta', '30 sillas de terraza, 8 mesas y 4 parasoles.']], ayuda: 'cuántos apartamentos y cuántos dormitorios.',
    aj: [['n', 'Apartamentos', 1, 500], ['b', 'Dormitorios por apartamento', 0, 6], ['a', 'Terraza', [['Con terraza', 1], ['Sin terraza', 0]]]],
    caps: ['Salón y comedor', 'Dormitorios', 'Terraza', 'Añadido por ti'],
    lin: function (z) { var n = z.n, d = n * z.b; return [[0, 'SO-2P', n], [0, 'ME-C16', n], [0, 'SI-R1', n * 4], [1, 'CA-15', d], [1, 'MS-01', d * 2], [1, 'AR-2P', d], [2, 'ME-T7', z.a ? n : 0], [2, 'SI-A1', z.a ? n * 2 : 0]]; },
    sup: 'Por apartamento, un sofá, una mesa y 4 sillas. Por dormitorio, cama, dos mesillas y armario.', fal: 'Colchones y montaje: se valoran aparte.',
    n: ['apartamentos?|pisos?|estudios?|habitaciones? de hotel', 'Un apartamento', '{n} apartamentos'],
    v: [['b', 'dormitorios?', 1, 'Un dormitorio', '{n} dormitorios', 'No decías cuántos dormitorios: hemos puesto uno.'], ['a', [['sin terraza', 0, 'Sin terraza'], ['terraza|balcon', 1, 'Con terraza']], 0]],
    extra: ['TU-01', 'PA-30', 'TA-75', 'SL-01'],
    fuera: [['colchon(?:es)?', 'Colchones'], ['lamparas?|iluminacion', 'Lámparas'], ['cortinas?', 'Cortinas'], ['montaje', 'Montaje'], ['cocinas?|electrodom', 'Cocina']],
    suelto: [['sillas? de comedor', 'SI-R1'], ['sillas?(?: de terraza)?', 'SI-A1'], ['mesas? de comedor', 'ME-C16'], ['mesas?(?: de terraza)?', 'ME-T7'], ['parasol(?:es)?|sombrillas?', 'PA-30'], ['tumbonas?|hamacas?', 'TU-01'], ['taburetes?', 'TA-75'], ['sofas?', 'SO-2P'], ['butacas?|sillon(?:es)?', 'SL-01'], ['camas?', 'CA-15'], ['mesillas?', 'MS-01'], ['armarios?', 'AR-2P']]
  }
};
