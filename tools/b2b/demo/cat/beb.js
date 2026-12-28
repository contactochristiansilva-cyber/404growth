/* Demo B2B · bebidas para hostelería */
window.SECTOR = {
  id: 'host', base: 'local', cliente: 'Bar {c}', credito: 4000, gastado: 1180, iva: 0, regla: [3000, 3],
  fam: ['Cerveza', 'Refrescos y agua', 'Vino y licor', 'Café y leche'],
  arts: [
    ['CE-24', 'Cerveza tercio retornable, caja de 24', 0, 19.2, 24.5, 420, 'cerveza tercio botellin', 'Con envase retornable. Los vacíos se recogen en el mismo reparto.'],
    ['CE-30', 'Barril de cerveza, 30 litros', 0, 78.5, 96, 64, 'barril cerveza grifo', 'Con fianza de envase.'],
    ['AG-06', 'Agua mineral 1,5 l, pack de 6', 1, 2.4, 3.2, 380, 'agua', 'Sin gas.'],
    ['VI-06', 'Vino tinto crianza, caja de 6', 2, 29.4, 39, 58, 'vino tinto crianza', 'Botella de 75 cl.'],
    ['RE-24', 'Refresco de cola, vidrio, caja de 24', 1, 17.8, 23.4, 260, 'refresco cola', 'Retornable, 20 cl.'],
    ['CF-01', 'Café en grano, 1 kg', 3, 14.9, 19.5, 90, 'cafe', 'Mezcla natural 80/20.'],
    ['ZU-06', 'Zumo de naranja 20 cl, pack de 6', 1, 4.3, 5.8, 74, 'zumo naranja', 'En vidrio.'],
    ['LE-06', 'Leche entera 1 l, pack de 6', 3, 6.3, 7.9, 120, 'leche', 'Para espumar.'],
    ['TO-24', 'Tónica 20 cl, caja de 24', 1, 15.6, 21, 86, 'tonica', 'En vidrio, para copas.'],
    ['GI-07', 'Ginebra seca 70 cl', 2, 9.8, 13.9, 72, 'ginebra copa licor', '40 grados, destilada con enebro.'],
    ['CV-06', 'Cava brut, caja de 6', 2, 27.6, 38, 30, 'cava espumoso', 'Botella de 75 cl.'],
    ['CS-24', 'Cerveza sin alcohol, 24 latas', 0, 14.2, 18.6, 65, 'cerveza sin alcohol lata', 'De 33 cl.']
  ],
  fotos: { 'GI-07': 'ext5', 'CV-06': 'ext6', 'CS-24': 'ext7' },
  kits: [['Lo de siempre', { 'CE-24': 6, 'CE-30': 2, 'RE-24': 4, 'AG-06': 8, 'CF-01': 5, 'LE-06': 6 }], ['Fin de semana largo', { 'CE-24': 12, 'CE-30': 4, 'RE-24': 6, 'TO-24': 3, 'GI-07': 6 }], ['Desayunos', { 'CF-01': 6, 'LE-06': 10, 'ZU-06': 6 }]],
  lugares: [['Bar {c}, {p0}', 'Reparto martes y viernes'], ['Terraza de {p1}', 'Abre de mayo a octubre'], ['Caseta de la feria', 'Una semana al año']],
  buscar: 'Barril, agua, tónica…',
  px: {
    h: '¿Montas algo grande? Dinos para cuántos.', sub: 'Fiestas, bodas o una apertura, con tu precio y a cualquier hora.', txt: 'Barra para la fiesta de {p0}: 1.500 personas por noche, dos noches, con copas.',
    ej: [['Una boda', 'Barra libre de una boda de 200 personas, una noche, con copas.'], ['Un torneo', '600 personas y 3 noches, sin copas.'], ['Una lista suelta', '4 barriles, 10 cajas de refrescos y 6 packs de agua.']], ayuda: 'cuántas personas y cuántas noches.',
    aj: [['n', 'Personas por noche', 1, 20000, 50], ['b', 'Noches', 1, 15], ['a', 'Copas', [['Con copas', 1], ['Sin copas', 0]]]],
    caps: ['Cerveza', 'Refrescos y agua', 'Copas', 'Añadido por ti'],
    lin: function (z) { var t = z.n * z.b, U = Math.ceil; return [[0, 'CE-30', U(t / 60)], [0, 'CS-24', U(t / 400)], [1, 'RE-24', U(t / 40)], [1, 'AG-06', U(t / 45)], [2, 'TO-24', z.a ? U(t / 30) : 0], [2, 'GI-07', z.a ? U(t / 18) : 0]]; },
    sup: 'Medio litro de cerveza por persona y noche, y un refresco para seis de cada diez. Lo que vuelva cerrado se abona.', fal: 'Fianza de barriles: se paga al cargar y se devuelve al recoger.',
    n: ['personas?|invitados?|asistentes?|comensales?', 'Una persona', 'Evento para {n} personas por noche'],
    v: [['b', 'noches?|dias?', 1, 'Una noche', '{n} noches', '', 1], ['a', [['sin copas', 0, 'Sin copas'], ['copas?|barra libre|combinad', 1, 'Con copas']], 0]],
    extra: ['CV-06', 'VI-06', 'CE-24'],
    fuera: [['grifos?', 'Grifos'], ['hielo', 'Hielo'], ['carpas?', 'Carpa'], ['vasos?', 'Vasos'], ['camareros?', 'Camareros'], ['comida|tapas', 'Comida']],
    suelto: [['barriles?', 'CE-30'], ['(?:cajas? de )?cervezas? sin', 'CS-24'], ['(?:cajas? de )?(?:cervezas?|tercios?)', 'CE-24'], ['(?:cajas? de )?refrescos?(?: de cola)?|colas?', 'RE-24'], ['(?:packs? de )?aguas?', 'AG-06'], ['(?:cajas? de )?vinos?(?: tinto)?', 'VI-06'], ['(?:cajas? de )?cavas?', 'CV-06'], ['(?:cajas? de )?tonicas?', 'TO-24'], ['(?:botellas? de )?ginebras?', 'GI-07'], ['(?:kilos? de )?cafe', 'CF-01'], ['(?:packs? de )?leche', 'LE-06'], ['(?:packs? de )?zumos?', 'ZU-06']]
  }
};
