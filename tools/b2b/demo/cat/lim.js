/* Demo B2B · limpieza, higiene y desechables */
window.SECTOR = {
  id: 'lim', base: 'local', cliente: 'Hotel {c}', credito: 5000, gastado: 1420, regla: [2000, 4],
  fam: ['Papel', 'Productos', 'Un solo uso', 'Útiles'],
  arts: [
    ['PH-18', 'Papel higiénico industrial, 18 rollos', 0, 19.8, 28.5, 140, 'papel higienico', 'Doble capa, 130 m por rollo.'],
    ['BO-06', 'Bobina secamanos, 6 rollos', 0, 17.4, 25, 120, 'bobina secamanos papel', 'Extracción central.'],
    ['SV-12', 'Servilletas 40 × 40, 1.200 unidades', 0, 21, 31, 64, 'servilletas', 'Dos capas, blancas.'],
    ['MU-05', 'Limpiador multiusos, garrafa de 5 l', 1, 6.9, 11.8, 180, 'limpiador multiusos quimico', 'Ficha de seguridad para descargar.'],
    ['LV-20', 'Detergente de lavavajillas, 20 l', 1, 34, 52, 48, 'detergente lavavajillas', 'Para máquina industrial, agua dura.'],
    ['GN-10', 'Guantes de nitrilo, 100 unidades', 2, 4.6, 7.5, 320, 'guantes nitrilo', 'Sin polvo, tallas S a XL.'],
    ['BB-10', 'Bolsas de basura, 10 rollos', 2, 12.5, 19, 150, 'bolsa basura', 'De 85 × 105 cm.'],
    ['VK-10', 'Vasos compostables, 1.000 unidades', 2, 48, 71, 26, 'vaso compostable carton', 'De 240 ml, para bebida caliente.'],
    ['EK-30', 'Envases para llevar, 300 unidades', 2, 39, 58, 34, 'envase kraft comida llevar', 'Cartón kraft, resiste grasa.'],
    ['DJ-01', 'Dosificador de jabón', 3, 14.9, 24, 40, 'dosificador jabon', 'De pared, 1 litro.'],
    ['CL-01', 'Carro de limpieza completo', 3, 129, 198, 9, 'carro limpieza', 'Con prensa, dos cubos y saco.'],
    ['FR-01', 'Fregona con cubo', 3, 16.9, 27, 52, 'fregona cubo', 'Microfibra, 15 litros.']
  ],
  fotos: { 'SV-12': 7, 'MU-05': 4, 'LV-20': 5, 'GN-10': 3, 'BB-10': 6 },
  kits: [['Lo de cada mes', { 'PH-18': 6, 'BO-06': 4, 'MU-05': 5, 'BB-10': 4, 'GN-10': 6 }], ['Cocina', { 'LV-20': 2, 'GN-10': 4, 'BB-10': 3, 'SV-12': 2 }], ['Pedidos para llevar', { 'EK-30': 3, 'VK-10': 1, 'SV-12': 2 }]],
  lugares: [['Hotel {c}, {p0}', '45 habitaciones'], ['Residencia de {p1}', 'Pedido mensual'], ['Cafetería de {p2}', 'Desechables']],
  buscar: 'Bobina, guantes, LV-20…',
  px: {
    h: 'Dinos cómo es tu negocio. Te damos el pedido.', sub: 'Con tu precio, a cualquier hora y con las fichas de seguridad incluidas.', txt: 'Hotel de 45 habitaciones en {p0}, para tres meses, con cocina y 4 carros de limpieza.',
    ej: [['Una residencia', 'Residencia de 80 habitaciones, 6 meses, con cocina.'], ['Un hostal', 'Hostal de 14 habitaciones, 2 meses, sin cocina.'], ['Una lista suelta', '10 cajas de guantes, 5 garrafas de limpiador y 2 fregonas.']], ayuda: 'cuántas habitaciones y para cuántos meses.',
    aj: [['n', 'Habitaciones', 1, 2000], ['b', 'Meses', 1, 12], ['a', 'Cocina', [['Con cocina', 1], ['Sin cocina', 0]]], ['c', 'Carros de limpieza', 0, 60]],
    caps: ['Papel', 'Limpieza', 'Cocina', 'Añadido por ti'],
    lin: function (z) { var t = z.n * z.b, U = Math.ceil; return [[0, 'PH-18', U(t / 9)], [0, 'BO-06', U(t / 15)], [1, 'MU-05', U(t / 9)], [1, 'GN-10', U(t / 8)], [1, 'BB-10', U(t / 12)], [1, 'CL-01', z.c], [2, 'LV-20', z.a ? U(t / 45) : 0], [2, 'SV-12', z.a ? U(t / 25) : 0]]; },
    sup: 'Dos rollos de papel por habitación y mes, y una garrafa de limpiador para cada nueve.', fal: 'Instalar los dosificadores: se acuerda con {com}.',
    n: ['habitaciones?|habitacion|camas?|plazas?', 'Una habitación', '{n} habitaciones'],
    v: [['b', 'mes(?:es)?', 1, 'Un mes', '{n} meses', 'No decías para cuánto tiempo: hemos puesto un mes.', 1], ['a', [['sin cocina', 0, 'Sin cocina'], ['cocina|restaurante|cafeteria', 1, 'Con cocina']], 0], ['c', 'carros?', 0, 'Un carro de limpieza', '{n} carros de limpieza', '', 1]],
    extra: ['VK-10', 'EK-30', 'DJ-01', 'FR-01'],
    fuera: [['sabanas?|toallas?|lenceria', 'Lencería'], ['maquina|fregadora', 'Maquinaria'], ['uniformes?', 'Uniformes'], ['amenities|champu', 'Artículos de baño']],
    suelto: [['(?:cajas? de )?guantes?', 'GN-10'], ['(?:garrafas? de )?(?:limpiador|multiusos)', 'MU-05'], ['fregonas?', 'FR-01'], ['(?:cajas? de )?bobinas?', 'BO-06'], ['(?:packs? de )?papel(?: higienico)?', 'PH-18'], ['(?:cajas? de )?servilletas?', 'SV-12'], ['(?:bidones? de )?detergente', 'LV-20'], ['(?:cajas? de )?bolsas?(?: de basura)?', 'BB-10'], ['(?:cajas? de )?vasos?', 'VK-10'], ['(?:cajas? de )?envases?', 'EK-30'], ['dosificador(?:es)?', 'DJ-01'], ['carros?', 'CL-01']]
  }
};
