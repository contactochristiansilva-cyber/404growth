/* Demo B2B · recambios de automoción */
window.SECTOR = {
  id: 'auto', base: 'taller', cliente: 'Talleres {c}', credito: 8000, gastado: 2960, regla: [2500, 4],
  fam: ['Frenos', 'Filtros y aceite', 'Motor', 'Suspensión', 'Electricidad y visión'],
  arts: [
    ['PF-21', 'Pastillas de freno delanteras, juego', 0, 21.9, 46, 64, 'pastillas freno', 'Con testigo de desgaste. Busca también por matrícula o bastidor.'],
    ['DF-28', 'Discos de freno delanteros, par', 0, 48.5, 98, 38, 'discos freno', 'Ventilados, 280 mm.'],
    ['FA-10', 'Filtro de aceite', 1, 5.4, 12.5, 180, 'filtro aceite', 'De rosca, con junta.'],
    ['FI-22', 'Filtro de aire', 1, 8.7, 19.8, 96, 'filtro aire', 'Panel plisado.'],
    ['AC-53', 'Aceite 5W-30, garrafa de 5 l', 1, 26.9, 54, 140, 'aceite lubricante', 'Sintético, bajo en cenizas.'],
    ['RE-05', 'Anticongelante, garrafa de 5 l', 1, 8.4, 17, 76, 'anticongelante refrigerante', 'Listo para usar, hasta 35 °C bajo cero.'],
    ['BA-70', 'Batería de 70 Ah', 4, 69, 124, 22, 'bateria', '640 A de arranque, dos años de garantía.'],
    ['AM-14', 'Amortiguador delantero', 3, 47, 99, 18, 'amortiguador suspension', 'De gas. Se montan de dos en dos.'],
    ['EM-08', 'Kit de embrague', 2, 148, 296, 7, 'embrague', 'Disco, maza y cojinete.'],
    ['DI-33', 'Kit de distribución con tensores', 2, 92, 189, 9, 'distribucion correa', 'Correa, tensor y rodillos.'],
    ['ES-60', 'Escobillas limpiaparabrisas, par', 4, 9.8, 22, 88, 'escobillas limpia', 'Planas, con adaptadores.'],
    ['H7-55', 'Bombilla H7, 55 W', 4, 2.6, 6.9, 240, 'bombilla lampara faro', 'Para cruce y carretera.']
  ],
  fotos: { 'RE-05': 12, 'BA-70': 6, 'AM-14': 7, 'EM-08': 8, 'DI-33': 9, 'ES-60': 10, 'H7-55': 11 },
  kits: [['Revisión completa', { 'FA-10': 1, 'FI-22': 1, 'AC-53': 1, 'RE-05': 1 }], ['Frenos delanteros', { 'PF-21': 1, 'DF-28': 1 }], ['Reponer el almacén', { 'FA-10': 12, 'AC-53': 8, 'H7-55': 10, 'ES-60': 4 }]],
  lugares: [['Taller de {p0}', 'Mecánica general'], ['Taller de {p1}', 'Neumático y frenos'], ['Flota de reparto', '15 furgonetas de un cliente']],
  buscar: 'Pastillas, filtro, BA-70…',
  px: {
    h: 'Cuéntanos la reparación. Te damos el precio.', txt: 'Revisión de 15 furgonetas de reparto: aceite, filtros, pastillas y discos de freno, y 4 baterías.',
    ej: [['Un coche', 'Revisión de un coche con pastillas de freno.'], ['Una flota', '40 coches de autoescuela con escobillas y pastillas de freno.'], ['Una lista suelta', '2 kits de embrague, 4 amortiguadores y 10 bombillas.']], ayuda: 'cuántos vehículos y si llevan frenos.',
    aj: [['n', 'Vehículos', 1, 300], ['a', 'Frenos delanteros', [['No', 0], ['Pastillas', 1], ['Pastillas y discos', 2]]], ['d', 'Baterías en total', 0, 300], ['c', 'Escobillas', [['Sí', 1], ['No', 0]]]],
    caps: ['Aceite y filtros', 'Frenos', 'Batería y visión', 'Añadido por ti'],
    lin: function (z) { var n = z.n; return [[0, 'FA-10', n], [0, 'FI-22', n], [0, 'AC-53', n], [0, 'RE-05', Math.ceil(n / 4)], [1, 'PF-21', z.a ? n : 0], [1, 'DF-28', z.a > 1 ? n : 0], [2, 'BA-70', z.d], [2, 'ES-60', z.c ? n : 0]]; },
    sup: 'Una garrafa de aceite por vehículo y una de anticongelante para cada cuatro.', fal: 'La referencia exacta sale de la matrícula: se comprueba antes de servir.',
    n: ['furgonetas?|coches?|vehiculos?|camiones?|turismos?|taxis?', 'Un vehículo', '{n} vehículos'],
    v: [['a', [['discos?', 2, 'Pastillas y discos de freno'], ['pastillas?|frenos?', 1, 'Pastillas de freno']], 0], ['d', 'baterias?', 0, 'Una batería', '{n} baterías', '', 1], ['c', [['escobillas?', 1, 'Escobillas']], 0]],
    extra: ['AM-14', 'EM-08', 'DI-33', 'H7-55'],
    fuera: [['neumaticos?|ruedas?', 'Neumáticos'], ['chapa|pintura', 'Chapa y pintura'], ['lunas?|parabrisas roto', 'Lunas'], ['mano de obra', 'Mano de obra']],
    suelto: [['(?:kits? de )?embragues?', 'EM-08'], ['(?:kits? de )?distribucion', 'DI-33'], ['amortiguador(?:es)?', 'AM-14'], ['bombillas?|lamparas?', 'H7-55'], ['baterias?', 'BA-70'], ['escobillas?', 'ES-60'], ['pastillas?(?: de freno)?', 'PF-21'], ['discos?(?: de freno)?', 'DF-28'], ['filtros? de aire', 'FI-22'], ['filtros?(?: de aceite)?', 'FA-10'], ['(?:garrafas? de )?anticongelante', 'RE-05'], ['(?:garrafas? de )?aceite', 'AC-53']]
  }
};
