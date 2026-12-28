/* Demo B2B · datos del sector Obra e instalaciones. El motor está en motor.js: aquí solo catálogo, textos y la cuenta del presupuesto. */
window.SECTOR = {
  id: 'obra', sufijo: 'Pro', cliente: 'Instalaciones Arrieta', corto: 'Arrieta', tarifa: 'Tarifa B', saluda: 'Mikel', comercial: 'Iker',
  almacenes: ['Zamudio', 'Bilbao', 'Vitoria'], muelle: 'muelle 2', credito: 12000, gastado: 5160, iva: 21, regla: [30000, 4],
  lug: { tab: 'Obras', una: 'obra', la: 'la obra', nueva: 'Obra nueva', ej: 'Calle y número, o el nombre de la obra' },
  fam: ['Calefacción', 'Climatización', 'Fontanería', 'Baño', 'Herramienta'],
  /* ref, nombre, familia, tu precio, tarifa, stock por almacén, mínimo, hueco, palabras de búsqueda, frase, va con, foto */
  arts: [
    ['CM-24C', 'Caldera mural de condensación 24 kW', 0, 962, 1480, [6, 2, 3], 4, 'P-02', 'caldera gas calentador', 'Calefacción y agua caliente para un piso de hasta 120 m². Kit de salida de humos aparte.', ['TP-02', 'VE-12', 'LT-15'], 1],
    ['BC-08A', 'Bomba de calor aire-agua 8 kW', 1, 2874.3, 4290, [3, 0, 1], 2, 'P-05', 'aerotermia bomba calor', 'Para una vivienda de unos 130 m². Trabaja con radiadores y con suelo radiante.', ['AC-200', 'VE-18', 'TP-02'], 2],
    ['GR-110', 'Monomando de lavabo', 3, 48.95, 89, [41, 12, 18], 15, 'C-11', 'grifo lavabo', 'Cartucho cerámico y latiguillos incluidos.', ['SB-40', 'GR-140', 'VE-12'], 3],
    ['RP-61', 'Radiador panel 600 × 1000', 0, 97.9, 178, [22, 9, 14], 12, 'N-03', 'radiador panel acero', 'Panel doble de acero, 1.720 W. Soportes y purgador incluidos.', ['LT-15', 'RC-20', 'CI-25'], 4],
    ['MC-20', 'Tubo multicapa 20 × 2, rollo de 100 m', 2, 79, 168, [38, 16, 21], 20, 'E-01', 'tubo tuberia multicapa rollo', 'Para agua sanitaria y calefacción, hasta 95 °C.', ['RC-20', 'MP-20', 'VE-12'], 5],
    ['RC-20', 'Racores de prensar 20 mm, bolsa de 10', 2, 23, 46, [120, 64, 85], 40, 'A-22', 'racor codo te manguito prensar', 'Codos, tes y manguitos surtidos en latón.', ['MC-20', 'MP-20', 'VE-12'], 6],
    ['CI-25', 'Bomba circuladora 25-60', 0, 128.4, 214, [11, 4, 0], 5, 'B-14', 'bomba circuladora circulador recirculacion', 'Electrónica, clase A. Conexión de 1 pulgada y media.', ['VE-18', 'VE-12', 'LT-15'], 7],
    ['SP-35', 'Split de pared 3,5 kW', 1, 578.5, 890, [9, 5, 2], 4, 'P-07', 'aire acondicionado split maquina', 'Unidad interior y exterior, para 30 m². Frío y calor.', ['TP-02', 'EX-10', 'MP-20'], 8],
    ['VE-18', 'Vaso de expansión 18 l', 0, 21.45, 39, [27, 8, 13], 10, 'B-09', 'vaso expansion', 'Membrana recambiable, 4 bar.', ['CI-25', 'VE-12', 'CM-24C'], 9],
    ['AC-200', 'Depósito de agua caliente 200 l', 1, 742, 1120, [2, 1, 1], 2, 'P-09', 'deposito acumulador agua caliente', 'Acero vitrificado, con serpentín para aerotermia.', ['BC-08A', 'VE-18', 'VE-12'], 10],
    ['LT-15', 'Llave termostática y detentor 1/2"', 0, 18.6, 33, [96, 40, 52], 30, 'B-21', 'llave valvula termostatica detentor cabezal', 'El juego completo para un radiador.', ['RP-61', 'RC-20', 'TP-02'], 11],
    ['TP-02', 'Termostato programable', 0, 62.4, 104, [19, 7, 9], 8, 'B-24', 'termostato cronotermostato', 'Semanal, con pilas. Vale para caldera y para aerotermia.', ['CM-24C', 'BC-08A', 'LT-15'], 12],
    ['SB-40', 'Lavabo e inodoro completos', 3, 256, 420, [8, 3, 5], 6, 'S-02', 'lavabo inodoro vater sanitario pedestal', 'Inodoro con cisterna y asiento, y lavabo con pedestal.', ['GR-110', 'GR-140', 'PD-80'], 13],
    ['GR-140', 'Monomando de ducha', 3, 71.2, 129, [24, 9, 11], 10, 'C-14', 'grifo ducha', 'Con flexo, mango y soporte.', ['PD-80', 'GR-110', 'SB-40'], 14],
    ['PD-80', 'Plato de ducha 80 × 80', 3, 118, 205, [7, 4, 6], 5, 'S-06', 'plato ducha', 'Resina mate antideslizante, con válvula.', ['GR-140', 'SB-40', 'EX-10'], 15],
    ['VE-12', 'Válvula de esfera 1/2"', 2, 6.4, 11.9, [210, 95, 130], 60, 'A-07', 'valvula esfera llave paso corte', 'Latón niquelado, palanca roja.', ['RC-20', 'MC-20', 'VE-18'], 16],
    ['EX-10', 'Extractor de baño 100 mm', 3, 34.9, 58, [16, 6, 8], 6, 'C-19', 'extractor ventilador bano', 'Silencioso, con temporizador.', ['PD-80', 'SB-40', 'TP-02'], 17],
    ['MP-20', 'Prensadora a batería', 4, 890, 1390, [3, 1, 1], 1, 'H-01', 'prensadora maquina prensar herramienta', 'Mordazas de 16, 20 y 26 mm en el maletín.', ['RC-20', 'MC-20', 'VE-12'], 18]
  ],
  top: ['RP-61', 'MC-20', 'RC-20', 'CI-25', 'GR-110', 'LT-15', 'VE-12', 'VE-18'],
  kits: [
    ['Baño completo', { 'SB-40': 1, 'GR-110': 1, 'GR-140': 1, 'PD-80': 1, 'EX-10': 1, 'VE-12': 4, 'RC-20': 2 }],
    ['Calefacción de un piso', { 'CM-24C': 1, 'RP-61': 7, 'LT-15': 7, 'TP-02': 1, 'MC-20': 2, 'RC-20': 4 }],
    ['Reponer la furgoneta', { 'RC-20': 4, 'VE-12': 10, 'LT-15': 3, 'VE-18': 1 }]
  ],
  lugares: [
    { id: 'l1', n: 'Iparraguirre 14, Bilbao', d: 'Reforma de baño y calefacción' },
    { id: 'l2', n: 'Bloque Ugaldeguren', d: '28 viviendas en Zamudio' },
    { id: 'l3', n: 'Bar Ortuella', d: 'Agua caliente y extracción' }
  ],
  /* lo que ya compró este cliente: [lugar, días atrás, líneas] */
  hist: [
    ['l1', 3, { 'CM-24C': 1, 'RP-61': 5, 'LT-15': 5 }], ['l1', 11, { 'SB-40': 1, 'GR-110': 1, 'MC-20': 1 }],
    ['l2', 6, { 'MC-20': 12, 'RC-20': 18 }], ['l3', 18, { 'EX-10': 2, 'VE-12': 6, 'CI-25': 1 }]
  ],
  /* pedidos de otros clientes que ya están en el almacén */
  otros: [
    ['Fontanería Goiri', 'Recoge en Bilbao', 1, { 'GR-110': 2, 'VE-12': 6, 'RC-20': 2 }, 'Web, 6:48', 'ok'],
    ['Saneamientos Ibai', 'Recoge en Vitoria', 2, { 'SB-40': 1, 'GR-110': 1 }, 'Web, 9:22', 'pr'],
    ['Clima Nervión', 'Entrega en obra', 0, { 'BC-08A': 1, 'AC-200': 1, 'VE-18': 1 }, 'Comercial, 9:10', 'cr'],
    ['Reformas Uribe', 'Entrega en obra', 0, { 'RP-61': 6, 'LT-15': 6, 'MC-20': 2 }, 'Teléfono, 9:31', 'po']
  ],
  presus: [
    ['Clima Nervión', 'Chalet con aerotermia', { n: 1, a: 1, b: 2, c: 8, d: 0 }, 'ok'],
    ['Fontanería Goiri', 'Reforma de 2 baños', { n: 1, a: 2, b: 2, c: 0, d: 0 }, 'ok'],
    ['Reformas Uribe', '12 viviendas en Basauri', { n: 12, a: 0, b: 2, c: 6, d: 0 }, 'vi'],
    ['Hnos. Lasa', 'Piso con caldera y 9 radiadores', { n: 1, a: 0, b: 1, c: 9, d: 0 }, 'no']
  ],
  llamar: [
    ['Calefacciones Egia', 'Compraba cada 9 días. Lleva 31 sin pedir.', '1.180 € al mes'],
    ['Hnos. Lasa', 'Ha dejado de comprar racores.', '420 € al mes'],
    ['Gas y Agua Deba', 'Miró 3 calderas y no pidió.', '2.900 €']
  ],
  kpi: { ped: 118, web: 46, noche: 19, horas: 6.1 },
  fotoHero: 'h-obra.jpg',
  buscar: 'Radiador, racor 20, RP-61…',
  px: {
    h: 'Cuéntanos la obra. Te damos el precio.', sub: 'Con tu Tarifa B, a cualquier hora y sin esperar al comercial.',
    txt: '28 viviendas en Galdakao. Un baño por vivienda, caldera de gas individual y 6 radiadores en cada una.',
    ej: [['Un chalet con aerotermia', 'Un chalet con aerotermia, dos baños y 8 radiadores.'], ['Reforma de un baño', 'Reforma de un baño con plato de ducha y extractor.'], ['Una lista suelta', '3 bombas circuladoras, 3 vasos de expansión y 12 válvulas de esfera.']],
    q0: { n: 28, a: 0, b: 1, c: 6, d: 0 },
    aj: [['n', 'Viviendas', 1, 300], ['a', 'Calefacción', [['Caldera', 0], ['Aerotermia', 1], ['No', 2]]], ['b', 'Baños por vivienda', 0, 5], ['c', 'Radiadores por vivienda', 0, 20], ['d', 'Splits por vivienda', 0, 6]],
    caps: ['Calefacción', 'Fontanería', 'Baño', 'Añadido por ti'],
    lin: function (z) {
      var n = z.n, a = z.a, b = z.b, c = z.c, d = z.d, up = Math.ceil; if (!n) return [];
      return [[0, 'CM-24C', a === 0 ? n : 0], [0, 'BC-08A', a === 1 ? n : 0], [0, 'AC-200', a === 1 ? n : 0], [0, 'VE-18', a === 1 ? n : 0], [0, 'RP-61', a < 2 ? n * c : 0], [0, 'LT-15', a < 2 ? n * c : 0], [0, 'TP-02', a < 2 ? n : 0], [0, 'SP-35', n * d],
        [1, 'MC-20', a < 2 ? up(n * (1 + b * 0.5)) : up(n * b * 0.5)], [1, 'RC-20', a < 2 ? n * (2 + b * 2) : n * b * 2],
        [2, 'SB-40', n * b], [2, 'GR-110', n * b], [2, 'GR-140', n * b]];
    },
    sup: function (z) { return z.n ? ['Por vivienda, un rollo de tubo y 2 bolsas de racores. Por baño, medio rollo y 2 bolsas más.'] : []; },
    fal: 'Salida de humos: depende de la cubierta. La mide Iker si aceptas.',
    fuera: [['suelo radiante', 'Suelo radiante'], ['placas? solar|fotovolt|solares', 'Placas solares'], ['cocina', 'Cocina'], ['azulej|alicat|baldosa', 'Azulejos'], ['electric|enchuf|cuadro', 'Instalación eléctrica'], ['ventanas?', 'Ventanas'], ['mampara', 'Mampara'], ['ascensor', 'Ascensor'], ['mano de obra|instalacion incluida|montaje', 'Mano de obra']],
    suelto: [['calderas?', 'CM-24C'], ['bombas? de calor|aerotermias?', 'BC-08A'], ['radiador(?:es)?', 'RP-61'], ['(?:bombas? )?circulador(?:as?|es)?', 'CI-25'], ['vasos?(?: de expansion)?', 'VE-18'], ['(?:valvulas?|llaves?) (?:de )?(?:esfera|paso|corte)', 'VE-12'], ['(?:valvulas?|llaves?) termostaticas?', 'LT-15'], ['extractor(?:es)?', 'EX-10'], ['platos?(?: de ducha)?', 'PD-80'], ['termostatos?', 'TP-02'], ['splits?', 'SP-35'], ['prensadoras?', 'MP-20'], ['(?:rollos?|tubos?)(?: de tubo| multicapa)?', 'MC-20'], ['(?:bolsas? de )?racor(?:es)?', 'RC-20'], ['lavabos?|inodoros?', 'SB-40'], ['monomandos? de ducha|grifos? de ducha', 'GR-140'], ['monomandos?(?: de lavabo)?|grifos?(?: de lavabo)?', 'GR-110'], ['depositos?|acumulador(?:es)?', 'AC-200']],
    /* de la frase a los datos. t llega sin tildes y en minúsculas; num(regex) busca el número que va delante */
    leer: function (t, num) {
      var viv = 'viviendas?|pisos?|casas?|chalets?|apartamentos?|adosados?|unifamiliar(?:es)?|villas?', z = { n: 0, a: 2, b: 0, c: 0, d: 0 }, he = [], su = [], hv = new RegExp('\\b(' + viv + ')\\b').test(t), bn = /\bbanos?\b/.test(t);
      var aero = /aeroterm|bomba de calor/.test(t), gas = /caldera|\bgas\b/.test(t), extra = !hv && !(bn && (/reforma/.test(t) || !/\d/.test(t.replace(/\d+ banos?/, '')))) ? 'todo' : ['EX-10', 'PD-80', 'CI-25', 'VE-12', 'MP-20'];
      if (extra === 'todo') return { z: z, he: he, extra: extra, t: 'Material suelto' };
      z.n = hv ? Math.max(1, num(viv) || 1) : 1; z.a = aero ? 1 : gas || (hv && /radiador|calefac/.test(t)) ? 0 : 2; z.b = bn ? (num('banos?') || 1) : 0; var rn = num('radiador(?:es)?'); z.c = z.a < 2 ? rn || 6 : 0; if (z.c && !rn) su.push('No decías cuántos radiadores: hemos puesto 6.'); z.d = /split|aire acondicionado/.test(t) ? (num('splits?') || 1) : 0;
      if (hv && !bn && !gas && !aero && !z.d) { z.b = 1; z.a = 0; z.c = 6; su = ['No decías qué lleva: hemos puesto caldera, 6 radiadores y un baño. Cámbialo arriba.']; }
      if (hv) he.push(z.n === 1 ? 'Una vivienda' : z.n + ' viviendas'); if (aero || gas) he.push(z.a ? 'Aerotermia' : 'Caldera de gas'); if (bn) he.push(z.b === 1 ? (z.n > 1 ? 'Un baño en cada una' : 'Un baño') : z.b + ' baños' + (z.n > 1 ? ' en cada una' : '')); if (rn && z.c) he.push(z.c + ' radiadores' + (z.n > 1 ? ' en cada una' : '')); if (z.d) he.push(z.d === 1 ? 'Un split' : z.d + ' splits');
      return { z: z, he: he, su: su, extra: extra, t: this.tit(z) };
    },
    tit: function (z) { return !z.n ? 'Material suelto' : z.n > 1 ? z.n + ' viviendas' : z.a === 2 ? (z.b === 1 ? 'Reforma de un baño' : z.b ? 'Reforma de ' + z.b + ' baños' : 'Una vivienda') : z.a === 1 ? 'Vivienda con aerotermia' : 'Vivienda con caldera'; }
  }
};
