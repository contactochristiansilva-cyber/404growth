# 10/12/2026 (tarde): scrapeo con los filtros nuevos de Chris tras ver los datos de la semana.
#   - WhatsApp comprobado en WhatsApp Web (sin escribir nada) en TODAS: si no tiene WhatsApp, no entra.
#   - mínimo 5.000 seguidores; en suplementos y cosmética, desde 2.000 (lo eligió Chris).
#   - menos moda: suplementos, cosmética, calzado, deporte, lencería, complementos y joyería.
#   - sin tienda online que venda (o web caída / sin carrito); activas; fuera del CRM (Instagram y teléfono); nada árabe;
#     ni Canarias, Ceuta, Melilla ni Latinoamérica.
# uso: python3 mkleads.py > leads.json
import json

# ig, nombre, nicho, zona, provincia, dirección, móvil (con WhatsApp comprobado), lo publican como WhatsApp,
# web, cómo vende a distancia, aviso, [seguidores, publicaciones en 30 días, días desde la última, mediana de «me gusta», interacción %]
L = [
 ('muliermodajaen', 'Mulier Moda', 'cosmetica', 'Jaén', 'Jaén', 'C/ La Rioja 11', '654588078', True,
  'sin web', 'belleza, cosmética, cuidado personal y moda; bio: «Pedidos WhatsApp · Envíos 24/48 h»', '', [2748, 12, 1, 42, 1.53]),
 ('la_tienda_amarilla_benidorm', 'La Tienda Amarilla', 'suplementos', 'Benidorm', 'Alicante', '', '640157088', False,
  'sin web', 'herbolario y suplementos naturales desde 1979; bio: «Envíos a la península»', '', [3316, 12, 0, 44, 1.33]),
 ('tacchizapateria', 'Tacchi Zapatería', 'sneakers', 'Barbastro', 'Huesca', 'C/ General Ricardos 31', '605565975', True,
  'sin web', 'zapatería y bolsos; bio: «Hacemos envíos a la península»', '', [8335, 12, 0, 50, 0.6]),
 ('deportevip', 'Deporte VIP', 'deporte', 'Alcázar de San Juan y Tomelloso', 'Ciudad Real', 'dos tiendas (Alcázar de San Juan y Tomelloso)', '690012281', False,
  'sin web', 'tienda de deportes y moda urbana con taller de personalización; dos tiendas', '', [8696, 10, 3, 67, 0.77]),
 ('ashabarcelona', 'Asha', 'moda', 'Argentona', 'Barcelona', 'C/ Gran 2-4', '605271041', False,
  'sin web', 'bio: «Tienda física · Pedidos 605271041 · Envíos 24/48 h · Pago por Bizum»', '', [5060, 12, 0, 48, 0.95]),
 ('modes_serrano', 'Modes Serrano', 'moda', 'Vilafranca del Penedès', 'Barcelona', 'C/ la Cort 27', '609317726', True,
  'sin web', 'peletería y complementos desde 1963; bio: «Fem enviaments»; pedidos por WhatsApp', '', [5948, 12, 2, 354, 5.95]),
 ('moda_zapatos_juani', 'Moda y Zapatos Juani', 'moda', 'Roquetas de Mar', 'Almería', 'C/ Aguamarina 4 (La Rocalla)', '617701319', True,
  'solo una ficha de Google', 'moda de mujer, tallas grandes, zapatos y complementos; «Pedidos WhatsApp»', '', [5010, 9, 1, 126, 2.51]),
 ('lenceriamaribel_ana_belen', 'Lencería Maribel y Ana Belén', 'moda', 'Estepona', 'Málaga', 'C/ Terraza 26', '623445651', True,
  'sin web', 'lencería, corsetería y baño; atienden por WhatsApp', '', [12854, 8, 0, 171, 1.33]),
 ('glusport', 'Glu Sport', 'deporte', 'Maliaño y Renedo', 'Cantabria', 'C/ Eulogio Fernández Barros 17 (Maliaño) y Av. Luis de la Concha 34 (Renedo)', '600543456', False,
  'sin web', 'tienda de running con dos tiendas; bio: «Información y pedidos 600543456 · Envíos a península»', '', [5297, 7, 8, 104, 1.96]),
 ('calzados_lola', 'Calzados Lola', 'sneakers', 'Elche', 'Alicante', 'C/ León Sánchez Sáez 37', '696383649', True,
  'calzadoslola.es no existe (el dominio no responde)', 'zapatería de moda urbana; vídeos de novedades', '', [5350, 12, 3, 30, 0.56]),
 ('manuelaleon_calzados', 'Calzados Manuela León', 'sneakers', 'Puertollano', 'Ciudad Real', 'C/ Aduana 40 y C/ Juan Bravo 3', '681177667', True,
  'calzadosmanuelaleon.com no carga (respuesta vacía): comprobar', 'dos tiendas; bio: «Envíos España y Portugal»', '', [14809, 11, 3, 88, 0.59]),
 ('sutilcalzadoycomplementos', 'Sutil Calzado y Complementos', 'sneakers', 'Villarrobledo, Alcázar de San Juan y Albacete', 'Albacete', 'C/ Graciano Atienza 22 (Villarrobledo), C/ Emilio Castelar 41 (Alcázar) y C/ Rosario 17 (Albacete)', '678959948', True,
  'web de Wix sin precios ni carrito: comprobar', 'tres tiendas; «pedidos telefónicos y por WhatsApp»', '', [15127, 12, 0, 23, 0.15]),
 ('yeito_nativo', 'Yeito Nativo', 'moda', 'Elda', 'Alicante', 'Av. José Martínez González 72', '685680785', False,
  'yeitonativo.com sin carrito ni precios: comprobar', 'multimarca; «puedes hacernos tu encargo por DM o por WhatsApp»; envíos a toda España', '', [9381, 12, 1, 55, 0.59]),
 ('maldita_rita', 'Maldita Rita', 'joya', 'Almería', 'Almería', 'Circunvalación Ulpiano Díaz 1', '647992066', False,
  'malditarita.com: la tienda de Shopify sale «This store is unavailable» (cerrada)', 'joyas de diseño propio hechas en Almería, en puntos de venta y tienda física', '', [5148, 11, 2, 15, 0.29]),
 ('joyerias.s.seijas', 'Joyerías Seijas', 'joya', 'Cáceres', 'Cáceres', 'C/ San Pedro 13 y C/ Rodríguez Moñino 3', '647890497', False,
  'sin web', 'dos joyerías; «Haz tu pedido ↪️ 647890497»', '', [5041, 12, 1, 37, 0.73]),
 ('charlottecloset.es', 'Charlotte Closet', 'moda', 'Bonares', 'Huelva', 'C/ Esperanza 28', '641058415', False,
  'sin web', 'bio: «Envíos a toda España en 24/48 h»; tarjetas regalo', '', [8541, 12, 4, 33, 0.39]),
 ('detallescongusto', 'A&B Detalles con Gusto', 'moda', 'Mairena del Aljarafe', 'Sevilla', 'C/ Filosofía 8', '666279829', True,
  'sin web', 'bio: «Envíos a toda España · Pedidos por mensaje privado o WhatsApp»', '', [7233, 11, 3, 17, 0.24]),
 ('maria_peinetas', 'María Peinetas', 'moda', 'Linares', 'Jaén', 'C/ Tetuán 53', '647686193', True,
  'sin web', 'moda flamenca y femenina; bio: «Envíos a toda España»', '', [8264, 11, 1, 23, 0.28]),
 ('catir_joyasycomplementos', 'Catir Joyas y Complementos', 'joya', 'Granada', 'Granada', '', '669338518', False,
  'sin web (en la bio pone «tienda online», pero no enlaza ninguna)', 'pendientes y complementos de flamenca; bio: «Envíos a toda España»',
  'no publica dirección: comprobar que tenga tienda física', [5948, 9, 1, 16, 0.27]),
 ('amazonia_cronos', 'Deportes Amazonia', 'deporte', 'Los Rosales (Tocina)', 'Sevilla', 'C/ Virgen de Fátima 1A', '610668480', True,
  'sin web (solo un enlace de WhatsApp)', 'tienda de deportes; bio: «Envíos en 24 horas a toda la península · Pedidos aquí»', '', [7340, 9, 0, 9, 0.12]),
 ('noraaceibo', 'Complementos Nora', 'moda', 'Valladolid', 'Valladolid', '', '649190726', True,
  'sin web', 'bio: «Envíos a la península · Transferencia y Bizum · Pedidos por WhatsApp»',
  'no publica dirección y tiene «caseta navideña»: comprobar que tenga tienda física', [14036, 5, 1, 8, 0.06]),
 # interacción muy baja (0,02 %): van al final
 ('lakamodaspain', 'Laka Moda', 'moda', 'Andújar', 'Jaén', 'C/ Castillo 3', '622674001', True,
  'sin web', 'bio: «Live shopping todos los días · Compra en directo por WhatsApp · Envíos a toda España»', '', [19132, 12, 1, 3, 0.02]),
 ('maza_calzado_moda_complementos', 'Maza Calzado', 'sneakers', 'Beas de Segura, Arroyo del Ojanco y Santisteban del Puerto', 'Jaén', 'tres tiendas', '698914453', False,
  'sin web', 'tres tiendas de calzado, moda y complementos', '', [10073, 12, 0, 2, 0.02]),
 ('samantaecollado', 'Samanta', 'moda', 'Calamonte', 'Badajoz', 'Plaza Gonzalo Carvajal 13', '693211256', False,
  'sin web', 'desde 2006; bio: «Envíos 24/48 h · Bizum o transferencia»', '', [24603, 12, 0, 5, 0.02]),
 ('modaselarenal', 'Modas El Arenal', 'moda', 'Dos Hermanas', 'Sevilla', 'C/ Botica 85', '622213193', True,
  'modaselarenal.com no existe (el dominio no responde)', 'bio: «Envíos 24/48 h»', '', [8612, 12, 0, 2, 0.02]),
 ('usafitness_c.c.nevadashopping', 'USA Fitness Nevada', 'suplementos', 'Armilla (Granada)', 'Granada', 'C.C. Nevada Shopping', '623146272', True,
  'sin web', 'suplementación y nutrición deportiva; asesoría por WhatsApp', 'puede ser una franquicia: comprobar', [14994, 12, 1, 3, 0.02]),
]
out = []
for ig, name, ni, zone, prov, addr, mob, wa, web, sig, aviso, st in L:
    f, n30, last, med, eng = st
    out.append(dict(ig=ig, name=name, niche=ni, zone=zone, region=prov, address=addr, mobile=mob, waPub=wa, web=web, sig=sig,
                    aviso=aviso, f=f, n30=n30, lastDays=last, med=med, eng=eng))
print(json.dumps(out, ensure_ascii=False, indent=1))
