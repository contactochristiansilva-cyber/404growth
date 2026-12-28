/* Demo B2B · materiales de construcción y baño */
window.SECTOR = {
  id: 'mat', base: 'obra', cliente: 'Construcciones {c}', credito: 15000, gastado: 6480, regla: [6000, 4],
  fam: ['Obra', 'Tabiques y aislamiento', 'Baño', 'Evacuación'],
  arts: [
    ['CE-25', 'Cemento gris, saco de 25 kg', 0, 3.95, 6.1, 640, 'cemento saco', 'Uso general. Palet de 56 sacos.'],
    ['LA-07', 'Ladrillo hueco doble, palet', 0, 58, 84, 36, 'ladrillo palet', 'Unas 264 piezas de 24 × 11 × 7 cm.'],
    ['CC-25', 'Cemento cola flexible, saco de 25 kg', 0, 9.8, 17.5, 210, 'cola adhesivo pegar azulejo', 'Clase C2, para azulejo y porcelánico.'],
    ['AR-BB', 'Arena lavada, big bag de 1 m³', 0, 39, 56, 44, 'arena arido bigbag', 'De río, 0 a 4 mm. Saca retornable.'],
    ['PY-13', 'Placa de yeso 13 mm, 2,5 × 1,2 m', 1, 6.3, 10.9, 420, 'placa yeso laminado pladur', 'Estándar, borde afinado.'],
    ['MO-48', 'Montante de 48 mm, 3 m', 1, 2.35, 4.2, 760, 'montante perfil', 'Acero galvanizado.'],
    ['LM-45', 'Lana mineral 45 mm, rollo de 13 m²', 1, 31.5, 52, 58, 'lana aislante aislamiento', 'Para tabique, térmica y acústica.'],
    ['XP-50', 'Aislamiento rígido 50 mm, paquete', 1, 36, 61, 40, 'xps poliestireno aislamiento cubierta', '5,25 m² por paquete. Para suelo y cubierta.'],
    ['AZ-30', 'Azulejo blanco 30 × 60, caja', 2, 14.9, 27, 180, 'azulejo ceramica revestimiento', '1,44 m² por caja, brillo.'],
    ['IN-60', 'Inodoro completo', 2, 118, 205, 16, 'inodoro vater sanitario', 'Con cisterna y asiento de caída amortiguada.'],
    ['PD-12', 'Plato de ducha 120 × 80', 2, 139, 245, 12, 'plato ducha', 'Resina mate antideslizante, con válvula.'],
    ['PV-11', 'Tubo de PVC 110 mm, 3 m', 3, 9.6, 17.8, 130, 'tubo pvc desague bajante', 'Para evacuación, con junta.']
  ],
  fotos: { 'AR-BB': 8, 'PY-13': 4, 'MO-48': 6, 'LM-45': 5, 'XP-50': 12, 'AZ-30': 7 },
  kits: [['Reforma de un baño', { 'AZ-30': 18, 'CC-25': 5, 'PD-12': 1, 'IN-60': 1, 'CE-25': 4 }], ['Tabique de 30 metros', { 'PY-13': 21, 'MO-48': 27, 'LM-45': 3 }], ['Reponer la obra', { 'CE-25': 20, 'AR-BB': 1, 'LA-07': 1 }]],
  lugares: [['Reforma en {p0}', 'Dos baños y cocina'], ['Nave de {p1}', 'Tabiques y aislamiento'], ['Chalet de {p2}', 'Obra nueva']],
  buscar: 'Cemento, placa de yeso, PD-12…',
  px: {
    h: 'Cuéntanos la obra. Te damos el precio.', txt: 'Reforma de 6 baños en {p1}, con 24 metros de azulejo en cada uno y 90 metros de tabique con aislamiento.',
    ej: [['Un baño', 'Un baño con 22 metros de azulejo.'], ['Oficinas', '2 baños y 240 metros de tabique con aislamiento.'], ['Una lista suelta', '3 palets de ladrillo, 40 sacos de cemento y 2 big bags de arena.']], ayuda: 'cuántos baños y cuántos metros de tabique.',
    aj: [['n', 'Baños', 1, 100], ['b', 'Metros de azulejo por baño', 0, 80], ['c', 'Metros de tabique', 0, 3000], ['a', 'Tabique con aislamiento', [['Sí', 1], ['No', 0]]]],
    caps: ['Baño', 'Obra', 'Tabiques', 'Añadido por ti'], ver: { a: 'c' },
    lin: function (z) { var n = z.n, b = z.b, c = z.c, U = Math.ceil; return [[0, 'AZ-30', U(n * b * 1.1 / 1.44)], [0, 'CC-25', U(n * b / 5)], [0, 'PD-12', n], [0, 'IN-60', n], [1, 'CE-25', n * 4], [1, 'AR-BB', U(n * .25)], [1, 'PV-11', n * 2], [2, 'PY-13', U(c * 2 * 1.05 / 3)], [2, 'MO-48', U(c * .9)], [2, 'LM-45', z.a ? U(c / 13) : 0]]; },
    sup: 'Un 10 % más de azulejo por los cortes. El tabique lleva una placa por cada cara.', fal: 'Contenedor y retirada de escombro: depende del ayuntamiento.',
    n: ['banos?|aseos?', 'Un baño', '{n} baños'],
    v: [['b', 'metros de azulejo|m2? de azulejo|metros de ceramica', 22, '1 metro de azulejo', '{n} metros de azulejo', 'No decías cuánto azulejo: hemos puesto 22 metros por baño.'], ['c', 'metros de tabique|m2? de tabique|metros de pladur', 0, '1 metro de tabique', '{n} metros de tabique', '', 1], ['a', [['sin aislamiento', 0, ''], ['aislamiento|aislante|lana', 1, 'Con aislamiento']], 1]],
    extra: ['LA-07', 'XP-50'],
    fuera: [['ventanas?', 'Ventanas'], ['puertas?', 'Puertas'], ['cocina', 'Muebles de cocina'], ['electric|enchuf', 'Instalación eléctrica'], ['mano de obra|albanil', 'Mano de obra'], ['grifos?|griferia', 'Grifería'], ['tejas?', 'Tejas']],
    suelto: [['palets? de ladrillos?|ladrillos?', 'LA-07'], ['(?:big ?bags?|sacas?) de arena|arena', 'AR-BB'], ['sacos? de cola|cemento cola', 'CC-25'], ['(?:sacos? de )?cemento', 'CE-25'], ['placas?(?: de yeso)?|pladur', 'PY-13'], ['montantes?|perfiles?', 'MO-48'], ['(?:rollos? de )?lana(?: mineral)?', 'LM-45'], ['paquetes? de aislamiento|xps', 'XP-50'], ['cajas? de azulejos?|azulejos?', 'AZ-30'], ['inodoros?', 'IN-60'], ['platos?(?: de ducha)?', 'PD-12'], ['tubos?(?: de pvc)?', 'PV-11']]
  }
};
