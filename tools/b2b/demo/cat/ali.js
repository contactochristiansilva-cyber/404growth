/* Demo B2B · alimentación para hostelería */
window.SECTOR = {
  id: 'ali', base: 'local', cliente: 'Restaurante {c}', credito: 5000, gastado: 1640, iva: 0, regla: [2500, 3],
  fam: ['Despensa', 'Carne', 'Lácteos y huevos', 'Congelado y pan'],
  arts: [
    ['AO-05', 'Aceite de oliva, garrafa de 5 l', 0, 23.9, 29.5, 140, 'aceite oliva', 'Virgen extra para acabar y cocinar.'],
    ['AR-05', 'Arroz redondo, saco de 5 kg', 0, 7.2, 9.4, 210, 'arroz', 'Aguanta bien el punto.'],
    ['PA-10', 'Patata prefrita, 4 bolsas de 2,5 kg', 3, 13.9, 17.8, 160, 'patata frita congelada', 'Corte de 9 mm.'],
    ['EN-05', 'Entrecot de ternera, 5 kg', 1, 84, 102, 24, 'entrecot ternera carne', 'Porcionado a 300 g, al vacío.'],
    ['PO-05', 'Pechuga de pollo, 5 kg', 1, 31.5, 38, 70, 'pollo pechuga', 'Fileteada, fresca.'],
    ['HA-24', 'Hamburguesa de 160 g, caja de 24', 1, 28.8, 36, 46, 'hamburguesa ternera', 'De ternera, con separador.'],
    ['QU-03', 'Queso semicurado, pieza de 3 kg', 2, 29.4, 37, 38, 'queso', 'De vaca, oveja y cabra.'],
    ['HU-18', 'Huevos L, caja de 180', 2, 29, 35, 42, 'huevos', 'De gallinas criadas en suelo.'],
    ['TO-03', 'Tomate triturado, lata de 3 kg', 0, 3.9, 5.2, 260, 'tomate conserva', 'Sin sal añadida.'],
    ['PN-40', 'Pan precocido, caja de 40', 3, 15.6, 19.9, 88, 'pan baguette', 'Listo en 12 minutos de horno.'],
    ['MA-05', 'Mayonesa, cubo de 5 kg', 0, 12.8, 16.4, 54, 'mayonesa salsa', 'Con dosificador aparte.'],
    ['CF-01', 'Café en grano, 1 kg', 0, 13.9, 18.5, 96, 'cafe', 'Mezcla natural 80/20.']
  ],
  kits: [['Lo de siempre', { 'AO-05': 2, 'PA-10': 3, 'PO-05': 2, 'HU-18': 1, 'PN-40': 3, 'TO-03': 6 }], ['Fin de semana', { 'EN-05': 2, 'HA-24': 2, 'PA-10': 5, 'PN-40': 4 }], ['Desayunos', { 'CF-01': 5, 'PN-40': 3, 'HU-18': 1, 'QU-03': 1 }]],
  lugares: [['Restaurante {c}, {p0}', 'Reparto lunes y jueves'], ['Arrocería de {p1}', 'Abre fines de semana'], ['Catering', 'Bodas y comuniones']],
  buscar: 'Aceite, pollo, AR-05…',
  px: {
    h: '¿Para cuántos cocinas? Te damos el pedido.', sub: 'Bodas, menús o una temporada entera, con tu precio y a cualquier hora.', txt: 'Comida para 180 personas durante dos días en {p0}. De segundo, entrecot.',
    ej: [['Un campamento', '60 personas y 7 días, con pollo.'], ['Una fiesta', 'Hamburguesas para 300 personas, un día.'], ['Una lista suelta', '6 garrafas de aceite, 10 sacos de arroz y 4 cajas de huevos.']], ayuda: 'para cuántas personas y cuántos días.',
    aj: [['n', 'Personas', 1, 5000, 10], ['b', 'Días', 1, 90], ['a', 'Segundo plato', [['Pollo', 0], ['Entrecot', 1], ['Hamburguesa', 2]]]],
    caps: ['Despensa', 'Segundo', 'Guarnición y pan', 'Añadido por ti'],
    lin: function (z) { var t = z.n * z.b, U = Math.ceil; return [[0, 'AR-05', U(t * .09 / 5)], [0, 'AO-05', U(t * .03 / 5)], [0, 'TO-03', U(t / 60)], [1, 'PO-05', z.a === 0 ? U(t * .2 / 5) : 0], [1, 'EN-05', z.a === 1 ? U(t * .3 / 5) : 0], [1, 'HA-24', z.a === 2 ? U(t / 24) : 0], [2, 'PA-10', U(t * .15 / 10)], [2, 'PN-40', U(t / 40)]]; },
    sup: '90 g de arroz, 150 g de patata y una barrita de pan por persona y día.', fal: 'El peso exacto de la carne se ajusta en el albarán.',
    n: ['personas?|comensales?|cubiertos?|invitados?', 'Una persona', 'Comida para {n} personas'],
    v: [['b', 'dias?|jornadas?', 1, 'Un día', '{n} días', '', 1], ['a', [['entrecot|ternera|carne roja', 1, 'Entrecot de segundo'], ['hamburgues', 2, 'Hamburguesa'], ['pollo', 0, 'Pollo de segundo']], 0]],
    extra: ['QU-03', 'HU-18', 'MA-05', 'CF-01'],
    fuera: [['pescado|merluza|marisco', 'Pescado'], ['fruta|verdura|ensalada', 'Fruta y verdura'], ['postres?|tarta', 'Postres'], ['bebidas?|vino|cerveza', 'Bebidas'], ['camareros?|cocinero', 'Personal']],
    suelto: [['(?:garrafas? de )?aceites?', 'AO-05'], ['(?:sacos? de )?arroz', 'AR-05'], ['(?:cajas? de )?huevos', 'HU-18'], ['(?:cajas? de )?patatas?', 'PA-10'], ['entrecots?', 'EN-05'], ['pechugas?|pollos?', 'PO-05'], ['(?:cajas? de )?hamburguesas?', 'HA-24'], ['quesos?', 'QU-03'], ['(?:latas? de )?tomate', 'TO-03'], ['(?:cajas? de )?pan', 'PN-40'], ['(?:cubos? de )?mayonesa', 'MA-05'], ['(?:kilos? de )?cafe', 'CF-01']]
  }
};
