/* Demo B2B · material eléctrico */
window.SECTOR = {
  id: 'elec', base: 'obra', cliente: 'Electricidad {c}', credito: 9000, gastado: 3240, regla: [6000, 4],
  fam: ['Cable y tubo', 'Cuadro', 'Mecanismos', 'Iluminación', 'Carga y redes'],
  arts: [
    ['H07-25', 'Cable flexible 2,5 mm², rollo de 100 m', 0, 36.9, 68, 84, 'hilo cable rollo', 'Libre de halógenos, en azul, marrón, negro y tierra.'],
    ['CO-20', 'Tubo corrugado 20 mm, rollo de 100 m', 0, 19.8, 37, 62, 'tubo corrugado', 'Para empotrar en pared y techo.'],
    ['CU-24', 'Cuadro de empotrar, 24 elementos', 1, 27.5, 49, 18, 'cuadro caja', 'Con puerta transparente y bornero.'],
    ['MA-16', 'Magnetotérmico 1P+N, 16 A', 1, 6.9, 14.2, 140, 'magnetotermico automatico pia', 'Curva C, 6 kA.'],
    ['DI-40', 'Diferencial 2P, 40 A y 30 mA', 1, 24.6, 48, 46, 'diferencial', 'Clase A, para vivienda.'],
    ['EN-16', 'Base de enchufe con marco', 2, 3.2, 6.4, 260, 'enchufe schuko', 'Blanco, 16 A, con embornamiento rápido.'],
    ['IN-10', 'Interruptor con marco', 2, 3.4, 6.8, 190, 'interruptor llave conmutador', 'Blanco. Vale como conmutador.'],
    ['DL-12', 'Downlight LED 12 W', 3, 7.9, 16.5, 120, 'downlight foco led', 'Empotrable, 4.000 K, 1.100 lúmenes.'],
    ['PL-60', 'Panel LED 60 × 60, 40 W', 3, 24.9, 48, 52, 'panel pantalla led', 'Para techo registrable, sin parpadeo.'],
    ['EM-20', 'Luminaria de emergencia, 200 lúmenes', 3, 17.4, 33, 38, 'emergencia', 'Una hora de autonomía, con autotest.'],
    ['WB-74', 'Cargador de coche 7,4 kW', 4, 468, 690, 5, 'cargador coche punto recarga wallbox', 'Con cable de 5 m y control de potencia.'],
    ['UT-06', 'Cable de red Cat 6, bobina de 305 m', 4, 84, 149, 14, 'red datos utp ethernet', 'Libre de halógenos, 23 AWG.']
  ],
  kits: [['Piso de 3 habitaciones', { 'CU-24': 1, 'DI-40': 2, 'MA-16': 7, 'H07-25': 5, 'CO-20': 4, 'EN-16': 20 }], ['Luz para una oficina', { 'PL-60': 12, 'EM-20': 3, 'IN-10': 4 }], ['Reponer la furgoneta', { 'EN-16': 20, 'IN-10': 10, 'MA-16': 6, 'H07-25': 2 }]],
  lugares: [['Reforma en {p0}', 'Piso de 4 habitaciones'], ['Edificio de {p1}', '12 viviendas'], ['Oficinas de {p2}', 'Iluminación y red']],
  buscar: 'Enchufe, cable 2,5, DI-40…',
  px: {
    h: 'Cuéntanos la instalación. Te damos el precio.', txt: '12 viviendas en {p1}, con 3 habitaciones cada una, iluminación LED y un cargador de coche por vivienda.',
    ej: [['Un piso', 'Un piso de 4 habitaciones con iluminación LED.'], ['Edificio sin luz', '20 viviendas de 2 habitaciones, sin iluminación.'], ['Una lista suelta', '10 paneles LED, 6 luminarias de emergencia y 2 bobinas de cable de red.']], ayuda: 'cuántas viviendas y cuántas habitaciones.',
    aj: [['n', 'Viviendas', 1, 300], ['b', 'Habitaciones por vivienda', 1, 8], ['a', 'Iluminación', [['LED incluida', 1], ['Sin luz', 0]]], ['d', 'Cargadores de coche por vivienda', 0, 3]],
    caps: ['Cable y tubo', 'Cuadro', 'Mecanismos y luz', 'Añadido por ti'],
    lin: function (z) { var n = z.n, b = z.b, U = Math.ceil; return [[0, 'H07-25', U(n * (2 + b * .7))], [0, 'CO-20', U(n * (2 + b * .6))], [1, 'CU-24', n], [1, 'DI-40', n * 2], [1, 'MA-16', n * (5 + U(b / 2))], [2, 'EN-16', n * (8 + b * 4)], [2, 'IN-10', n * (4 + b * 2)], [2, 'DL-12', z.a ? n * (4 + b * 2) : 0], [2, 'WB-74', n * z.d]]; },
    sup: 'Por habitación, 4 enchufes, 2 interruptores y 2 puntos de luz. El cable, a 70 metros por habitación.', fal: 'Boletín y mano de obra: son del instalador.',
    n: ['viviendas?|pisos?|casas?|chalets?|apartamentos?', 'Una vivienda', '{n} viviendas'],
    v: [['b', 'habitacion(?:es)?|dormitorios?', 3, 'Una habitación', '{n} habitaciones', 'No decías cuántas habitaciones: hemos puesto 3.'], ['a', [['sin (?:iluminacion|luz|luces)', 0, 'Sin iluminación'], ['led|ilumin|luces|downlight', 1, 'Con iluminación LED']], 1], ['d', 'cargador(?:es)?', 0, 'Un cargador de coche', '{n} cargadores de coche']],
    extra: ['PL-60', 'EM-20', 'UT-06'],
    fuera: [['placas? solar|fotovolt|solares', 'Placas solares'], ['aire acondicionado|split', 'Aire acondicionado'], ['domotic', 'Domótica'], ['portero|videoportero', 'Videoportero'], ['mano de obra|montaje', 'Mano de obra']],
    suelto: [['(?:paneles?|pantallas?)(?: led)?', 'PL-60'], ['(?:luminarias? de )?emergencias?', 'EM-20'], ['(?:bobinas? de )?cable de red|bobinas?', 'UT-06'], ['cargador(?:es)?', 'WB-74'], ['downlights?|focos?', 'DL-12'], ['enchufes?', 'EN-16'], ['interruptor(?:es)?', 'IN-10'], ['diferencial(?:es)?', 'DI-40'], ['magnetotermicos?|automaticos?', 'MA-16'], ['cuadros?', 'CU-24'], ['(?:rollos? de )?(?:tubo|corrugado)', 'CO-20'], ['(?:rollos? de )?cable', 'H07-25']]
  }
};
