/* Demo B2B · suministro industrial */
window.SECTOR = {
  id: 'ind', base: 'planta', cliente: 'Conservas {c}', credito: 18000, gastado: 7120, regla: [12000, 3],
  fam: ['Control', 'Detección y medida', 'Maniobra', 'Mecánica y neumática', 'Protección'],
  arts: [
    ['PLC-24', 'Autómata compacto, 24 entradas y salidas', 0, 312, 468, 14, 'plc automata control', 'Con puerto Ethernet. Ficha técnica y certificado para descargar.'],
    ['HMI-07', 'Pantalla táctil de 7"', 0, 428, 640, 5, 'hmi pantalla', 'Color, IP65 en el frontal.'],
    ['VF-22', 'Variador de frecuencia 2,2 kW', 0, 386, 590, 8, 'variador convertidor motor', 'Trifásico, con filtro.'],
    ['SI-12', 'Sensor inductivo M12, PNP', 1, 27.4, 46, 96, 'sensor detector inductivo', 'Alcance de 4 mm, conector M12.'],
    ['TP-10', 'Transmisor de presión, 0 a 10 bar', 1, 148, 230, 3, 'presion transmisor sonda', 'Salida de 4 a 20 mA.'],
    ['CT-25', 'Contactor tripolar 25 A', 2, 34.9, 61, 61, 'contactor rele', 'Bobina de 24 V.'],
    ['SE-40', 'Seta de emergencia en caja', 2, 29.8, 49, 33, 'seta paro emergencia pulsador', 'Con enclavamiento y llave.'],
    ['TG-160', 'Cámara termográfica 160 × 120', 1, 1190, 1690, 2, 'camara termografica', 'Para encontrar puntos calientes en cuadros y motores.'],
    ['FR-04', 'Fotocélula réflex, 4 m', 1, 61.5, 98, 27, 'fotocelula sensor optico', 'Con reflector y soporte.'],
    ['RO-62', 'Rodamiento 6205 de dos tapas', 3, 3.9, 8.6, 210, 'rodamiento cojinete bolas', '25 × 52 × 15 mm.'],
    ['CN-32', 'Cilindro neumático 32 × 100', 3, 46, 84, 12, 'cilindro neumatica piston', 'Doble efecto, con amortiguación.'],
    ['GT-09', 'Guantes de trabajo, 12 pares', 4, 14.4, 26, 90, 'guantes epi proteccion', 'Nitrilo, talla 9.']
  ],
  fotos: { 'RO-62': 'ext1', 'CN-32': 'ext2', 'GT-09': 'ext3' },
  kits: [['Repuestos de la llenadora', { 'SI-12': 2, 'CT-25': 1, 'RO-62': 4 }], ['Una cinta de prueba', { 'PLC-24': 1, 'VF-22': 1, 'FR-04': 2, 'SE-40': 1, 'CT-25': 1 }], ['Reponer el almacén', { 'RO-62': 10, 'SI-12': 6, 'GT-09': 4, 'CT-25': 3 }]],
  lugares: [['Línea 2, llenadora', 'Planta de {p0}'], ['Línea 1, etiquetado', 'Planta de {p0}'], ['Almacén frigorífico', 'Nave de {p1}']],
  buscar: 'Sensor, rodamiento 6205, CT-25…',
  px: {
    h: 'Describe lo que quieres automatizar.', sub: 'Sale el material completo, con tus condiciones y sin esperar a la oferta.', txt: 'Automatizar 12 cintas transportadoras con motor de 2,2 kW, con fotocélulas y una sola pantalla para todas.',
    ej: [['Una cinta', 'Una cinta transportadora con sensor inductivo y pantalla.'], ['Una nave nueva', '40 cintas transportadoras con fotocélulas y una pantalla por armario.'], ['Una lista suelta', '6 sensores, 20 rodamientos y 2 cilindros.']], ayuda: 'cuántas cintas son y cómo detectan la pieza.',
    aj: [['n', 'Cintas', 1, 200], ['a', 'Cómo detecta la pieza', [['Fotocélula', 0], ['Sensor inductivo', 1]]], ['b', 'Pantallas', [['Una para todas', 0], ['Una por armario', 1]]]],
    caps: ['Control', 'En cada cinta', 'Seguridad', 'Añadido por ti'],
    lin: function (z) { var n = z.n, U = Math.ceil; return [[0, 'PLC-24', U(n / 4)], [0, 'HMI-07', z.b ? U(n / 4) : n ? 1 : 0], [1, 'VF-22', n], [1, 'CT-25', n], [1, 'FR-04', z.a ? 0 : n * 2], [1, 'SI-12', z.a ? n * 2 : 0], [2, 'SE-40', n]]; },
    sup: 'Un autómata lleva hasta 4 cintas, y cada cinta dos detectores.', fal: 'Programación y puesta en marcha: la valora {com} al ver la línea.',
    n: ['cintas?(?: transportadoras?)?|lineas?', 'Una cinta transportadora', '{n} cintas transportadoras'],
    v: [['a', [['inductiv', 1, 'Sensor inductivo'], ['fotocelula|optic', 0, 'Fotocélulas']], 0], ['b', [['pantalla por armario|pantallas por|una por armario', 1, 'Una pantalla por armario'], ['pantalla', 0, 'Una pantalla para todas']], 0]],
    extra: ['TP-10', 'RO-62', 'CN-32', 'GT-09', 'TG-160'],
    fuera: [['robots?', 'Robots'], ['programa(?:r|cion)', 'Programación'], ['mano de obra|montaje', 'Montaje'], ['motor(?:es)? nuevos?', 'Motores']],
    suelto: [['rodamientos?', 'RO-62'], ['cilindros?', 'CN-32'], ['guantes?|cajas? de guantes', 'GT-09'], ['camaras?', 'TG-160'], ['transmisor(?:es)?|sondas?', 'TP-10'], ['variador(?:es)?', 'VF-22'], ['automatas?|plcs?', 'PLC-24'], ['pantallas?', 'HMI-07'], ['fotocelulas?', 'FR-04'], ['sensor(?:es)?', 'SI-12'], ['contactor(?:es)?', 'CT-25'], ['setas?', 'SE-40']]
  }
};
