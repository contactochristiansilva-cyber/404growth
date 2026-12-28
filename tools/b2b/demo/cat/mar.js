/* Demo B2B · pescado, marisco y congelados */
window.SECTOR = {
  id: 'mar', base: 'local', cliente: 'Restaurante {c}', credito: 6000, gastado: 2310, iva: 0, regla: [2500, 3],
  fam: ['Cefalópodo', 'Marisco', 'Pescado', 'Congelado'],
  arts: [
    ['SE-05', 'Sepia limpia, caja de 5 kg', 0, 49.5, 61, 60, 'sepia choco', 'De 500 a 800 g la pieza.'],
    ['CA-05', 'Anilla de calamar, caja de 5 kg', 0, 36, 45, 74, 'calamar anilla romana', 'Congelada pieza a pieza.'],
    ['LG-02', 'Langostino crudo 30/40, caja de 2 kg', 1, 21.8, 27.5, 130, 'langostino gambon', 'Entero, congelado en barco.'],
    ['GR-01', 'Gamba roja, caja de 1 kg', 1, 34, 43, 28, 'gamba roja', 'Mediana, de la lonja del día.'],
    ['ME-05', 'Lomo de merluza, caja de 5 kg', 2, 47, 58, 52, 'merluza lomo', 'Sin piel ni espinas.'],
    ['BA-05', 'Bacalao al punto de sal, 5 kg', 2, 68, 84, 26, 'bacalao', 'Lomos de 200 a 250 g.'],
    ['PU-01', 'Pata de pulpo cocida, 1 kg', 0, 29, 37, 44, 'pulpo pata', 'Al vacío, lista para plancha.'],
    ['MJ-05', 'Mejillón, malla de 5 kg', 1, 13.5, 17, 36, 'mejillon', 'Depurado, con etiqueta sanitaria.'],
    ['SA-03', 'Lomo de salmón, 3 kg', 2, 41, 51, 30, 'salmon', 'Con piel, fresco.'],
    ['CR-04', 'Croquetas de marisco, caja de 4 kg', 3, 22, 28, 48, 'croquetas', 'Unas 130 unidades.'],
    ['VE-10', 'Menestra de verduras, 4 bolsas de 2,5 kg', 3, 17, 21.5, 40, 'verdura menestra', 'Ultracongelada.'],
    ['AL-02', 'Almeja, malla de 2 kg', 1, 23, 29, 22, 'almeja', 'Depurada, mediana.']
  ],
  kits: [['Lo de siempre', { 'SE-05': 2, 'CA-05': 2, 'LG-02': 4, 'ME-05': 1, 'MJ-05': 2 }], ['Arroces del domingo', { 'SE-05': 3, 'LG-02': 6, 'GR-01': 2, 'MJ-05': 3 }], ['Congelador al día', { 'CR-04': 3, 'CA-05': 3, 'VE-10': 2 }]],
  lugares: [['Restaurante {c}, {p0}', 'Reparto de martes a sábado'], ['Chiringuito de {p1}', 'De mayo a septiembre'], ['Pescadería de {p2}', 'Mostrador']],
  buscar: 'Sepia, merluza, LG-02…',
  px: {
    h: '¿Para cuántos cocinas? Te damos el pedido.', sub: 'Con el precio de hoy, a cualquier hora y sin esperar a que abra el mostrador.', txt: 'Arroz de marisco para 200 personas en {p0}, con entrantes de croquetas y calamar.',
    ej: [['Una boda', '150 personas, bacalao de segundo y entrantes.'], ['Un menú semanal', '80 personas y 5 días, merluza sin entrantes.'], ['Una lista suelta', '4 cajas de sepia, 6 de langostino y 10 patas de pulpo.']], ayuda: 'para cuántas personas y qué plato.',
    aj: [['n', 'Personas', 1, 5000, 10], ['b', 'Días', 1, 60], ['a', 'Plato', [['Arroz de marisco', 0], ['Merluza', 1], ['Bacalao', 2]]], ['c', 'Entrantes', [['Sí', 1], ['No', 0]]]],
    caps: ['Plato', 'Entrantes', 'Añadido por ti'],
    lin: function (z) { var t = z.n * z.b, U = Math.ceil, r = z.a === 0; return [[0, 'SE-05', r ? U(t * .08 / 5) : 0], [0, 'LG-02', r ? U(t * .1 / 2) : 0], [0, 'MJ-05', r ? U(t * .1 / 5) : 0], [0, 'ME-05', z.a === 1 ? U(t * .2 / 5) : 0], [0, 'BA-05', z.a === 2 ? U(t * .22 / 5) : 0], [0, 'VE-10', r ? 0 : U(t * .1 / 10)], [1, 'CR-04', z.c ? U(t * 3 / 130) : 0], [1, 'CA-05', z.c ? U(t * .1 / 5) : 0]]; },
    sup: 'Por persona, 80 g de sepia, 100 g de langostino y 3 croquetas.', fal: 'El peso exacto se ajusta en el albarán. El precio del fresco se confirma cada mañana.',
    n: ['personas?|comensales?|cubiertos?|invitados?', 'Una persona', 'Menú para {n} personas'],
    v: [['b', 'dias?', 1, 'Un día', '{n} días', '', 1], ['a', [['merluza', 1, 'Merluza'], ['bacalao', 2, 'Bacalao'], ['arroz|paella|marisco', 0, 'Arroz de marisco']], 0], ['c', [['sin entrantes?', 0, 'Sin entrantes'], ['entrantes?|croquetas|calamar', 1, 'Con entrantes']], 0]],
    extra: ['PU-01', 'GR-01', 'SA-03', 'AL-02'],
    fuera: [['carne|pollo|ternera', 'Carne'], ['postres?', 'Postres'], ['bebidas?|vino', 'Bebidas'], ['azafran|sacos? de arroz', 'Arroz y especias']],
    suelto: [['(?:cajas? de )?sepias?', 'SE-05'], ['(?:cajas? )?(?:de )?langostinos?', 'LG-02'], ['(?:patas? de )?pulpos?', 'PU-01'], ['(?:cajas? de )?gambas?', 'GR-01'], ['(?:cajas? de )?calamar(?:es)?', 'CA-05'], ['(?:cajas? de )?merluzas?', 'ME-05'], ['(?:cajas? de )?bacalaos?', 'BA-05'], ['(?:mallas? de )?mejillon(?:es)?', 'MJ-05'], ['(?:lomos? de )?salmon(?:es)?', 'SA-03'], ['(?:cajas? de )?croquetas?', 'CR-04'], ['menestras?|verduras?', 'VE-10'], ['(?:mallas? de )?almejas?', 'AL-02']]
  }
};
