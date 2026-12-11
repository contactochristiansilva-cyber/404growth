# 10/12 por la noche → 11/12/2026: scrapeo con las reglas del 10/12 (WhatsApp comprobado en WhatsApp Web en TODAS,
# desde 5.000 seguidores o 2.000 en suplementos y cosmética, menos moda, más nichos y más ciudades).
# 2.234 búsquedas (ciudades grandes y barrios × 20 nichos, y 8 nichos nuevos × 163 ciudades medianas), unos 19.500 perfiles.
# Fuera: las que ya estaban en el CRM (15, por Instagram o teléfono), las que venden online, servicios (maquillaje, micropigmentación,
# estética), Canarias y Ceuta, y las dos cuyo móvil no tiene WhatsApp (Mimitos Bilbao y Diaor).
# uso: python3 mkleads.py > leads.json
import json

# ig, nombre, nicho, zona, provincia, dirección, móvil (WhatsApp comprobado el 11/12), lo publican como WhatsApp,
# web, cómo vende a distancia, aviso, [seguidores, publicaciones en 30 días, días desde la última, mediana de «me gusta», interacción %]
L = [
 ('lenceriacarmendiaz', 'Lencería Carmen Díaz', 'moda', 'Valdemoro', 'Madrid', 'Pasaje de Colón 2', '657146225', False,
  'lenceriacarmendiaz.es: Shopify con solo 20 productos', 'lencería y corsetería; bio: «Pedidos por privado o al teléfono»', '', [17678, 6, 1, 624, 3.53]),
 ('impar_asturias', 'Impar', 'moda', 'Oviedo', 'Asturias', 'C/ Palacio Valdés 20', '663364769', False,
  'mapironline.es sin carrito ni tienda', 'ropa y complementos multimarca desde 2012', '', [6938, 12, 1, 220, 3.17]),
 ('andarcofrade.shop', 'Andar Cofrade', 'moda', 'Sanlúcar de Barrameda', 'Cádiz', '', '665059744', True,
  'sin web (solo un enlace de WhatsApp)', 'productos cofrades y religiosos (camisetas, sudaderas, incienso); bio: «Pedidos WhatsApp/MD»',
  'no publica la calle: comprobar la tienda física', [10583, 7, 1, 228, 2.15]),
 ('invictus_sport_by_oqc', 'Invictus Sport', 'suplementos', 'Oviedo y Mieres', 'Asturias', 'C/ Llaviada 9 (Oviedo) y C/ Reinerio García 6 (Mieres)', '663945593', True,
  'invictusport.com: WooCommerce con solo 6 productos', 'nutrición deportiva, dos tiendas; bio: «Asesoramiento y pedidos por WhatsApp»', '', [2593, 7, 0, 51, 1.97]),
 ('lavitrinamurcia', 'La Vitrina', 'moda', 'Murcia', 'Murcia', 'C/ Trapería 7', '722473365', True,
  'sin web', 'souvenirs y complementos frente al Real Casino; atienden por WhatsApp', '', [8400, 11, 0, 160, 1.9]),
 ('cuirgranollers', 'Cuir Granollers', 'moda', 'Granollers', 'Barcelona', 'C/ Travesseres 38', '617467775', False,
  'sin web', 'piel y moda; bio: «También ventas por Instagram»', '', [5261, 12, 1, 80, 1.52]),
 ('lainquietashop', 'La Inquieta', 'moda', 'Gijón', 'Asturias', 'C/ Menéndez Valdés 17 y Travesía del Convento 11', '698975821', False,
  'sin web', 'regalos originales y complementos, dos tiendas; bio: «Pedidos 698 975 821 · ¡Envíos nacionales!»', '', [8386, 11, 0, 124, 1.48]),
 ('novomolinos', 'Novo Molinos', 'sneakers', 'Zaragoza', 'Zaragoza', '', '629951911', True,
  'sin web', 'zapatos y bolsos de mujer; bio: «Venta en tienda, vía redes y WhatsApp»',
  'publica poco (2 en 30 días); no publica la calle', [6104, 2, 16, 56, 0.92]),
 ('ortukirolak', 'Ortu Kirolak', 'deporte', 'Amurrio', 'Álava', 'C/ Dionisio Aldama 5', '661221582', False,
  'sin web', 'tienda de trail running y trekking; bio: «Pedidos a toda la península»', '', [5630, 4, 15, 50, 0.89]),
 ('cgcristigonz', 'Cristina González', 'moda', '', '', '', '601677467', False,
  'sin web', 'tienda de moda con horario; bio: «Envíos a toda España · Atención al cliente 601677467»',
  'no publica ciudad ni dirección: comprobar la tienda física', [6430, 4, 0, 48, 0.75]),
 ('duly_complementos', 'Duly Complementos', 'moda', 'Cartagena', 'Murcia', 'C/ Ángel Bruna 22', '663564064', False,
  'sin web', 'complementos', '', [5280, 12, 0, 28, 0.53]),
 ('mariquillalamoderna', 'Mariquilla La Moderna', 'moda', 'Balerma', 'Almería', '', '669598903', False,
  'mariquillalamoderna.es: Shopify cerrado con contraseña', 'tienda multimarca de moda y complementos; «Info y reservas»', '', [7979, 12, 1, 41, 0.51]),
 ('yllanycomplementos_', 'Yllany Complementos', 'joya', 'Murcia', 'Murcia', 'C/ Andrés Baquero (Trapería)', '682685711', False,
  'sin web', 'alta bisutería, tocados, bolsos y complementos de novia', '', [5528, 11, 0, 24, 0.43]),
 ('albiesbypatriciamtero', 'Al Biés by Patricia Montero', 'moda', 'Puente Genil', 'Córdoba', 'Av. Manuel Reina 26', '619461708', True,
  'sin web (el nombre dice «negocio físico y online», pero no enlaza ninguna)', 'personal shopper y moda flamenca; bio: «Hacemos envíos · Pedidos 619461708»', '', [26700, 7, 1, 109, 0.41]),
 ('lacasadelaabuela', 'La Casa de la Abuela', 'moda', 'Murcia (Puente Tocinos)', 'Murcia', 'C/ Mayor 84', '722659152', True,
  'sin web', 'moda y complementos de barrio; bio: «Hacemos envíos · WhatsApp 722659152»', '', [5545, 12, 0, 18, 0.32]),
 ('dulijoyas', 'Duli', 'joya', 'Barcelona', 'Barcelona', 'C/ Muntaner 331', '656328211', True,
  'sin web (solo un linktree)', 'peletería de moda y bisutería para bodas desde 2011; pedidos por WhatsApp', '', [6758, 3, 11, 18, 0.27]),
 ('milenceriar', 'Mi Lencería', 'moda', 'Coria del Río', 'Sevilla', 'C/ Méndez Núñez 12', '695006540', False,
  'milenceria.net no existe (el dominio no responde)', 'lencería; bio: «Pedidos al 695006540 · Enviamos a toda España»', '', [5704, 11, 0, 14, 0.25]),
 ('ellamismashop', 'Ella Misma', 'moda', '', '', '', '611644713', False,
  'ellamisma.es: WordPress sin carrito ni precios', 'bio: «Asesoramiento 100 % personalizado · Pedidos al 611644713»',
  'publica poco (2 en 30 días); no publica ciudad: comprobar la tienda física', [33842, 2, 16, 84, 0.25]),
 ('calzadosduna', 'Calzados Duna', 'sneakers', 'Villabona y Tolosa', 'Guipúzcoa', 'C/ Erniobea 6 (Villabona)', '667750300', False,
  'calzadosduna.com: WooCommerce con solo 4 productos', 'calzado y complementos, dos tiendas; bio: «Bizum · Envíos 24/48 h»', '', [7731, 12, 0, 16, 0.21]),
 ('allflowers_shop', 'Allflowers', 'moda', 'Almendralejo', 'Badajoz', 'C/ Zacarías de la Hera 37', '653724899', False,
  'sin web (grupo de WhatsApp)', 'tienda de ropa; bio: «Envíos a toda España · Pedidos MD»', '', [6832, 12, 16, 10, 0.15]),
 ('dindiabarcelona', 'Dindia', 'moda', 'Barcelona', 'Barcelona', '', '611461950', False,
  'sin web (página de Beacons)', 'moda y hogar hechos a mano en India; «Tienda y almacén directo», 4,9 en Google',
  'no publica la calle: comprobar la tienda física', [6861, 11, 0, 10, 0.15]),
 ('belenangulo_brand', 'Belén Angulo', 'moda', 'Utrera', 'Sevilla', 'C/ Perafán de Ribera 2', '623612073', False,
  'sin web', 'moda de mujer; bio: «Pedidos al 623612073»', '', [31320, 12, 1, 41, 0.13]),
 ('lula_moda_complementos', 'Lula Moda y Complementos', 'moda', 'Castilleja de la Cuesta', 'Sevilla', 'C/ Real 94', '660921124', True,
  'sin web', 'bio: «Envíos a todo el mundo · Pedidos al 660921124»', '', [16792, 10, 0, 20, 0.12]),
 ('nutricionactivamallorca', 'Nutrición Activa Mallorca', 'suplementos', 'Palma', 'Baleares', 'C/ Velázquez 7', '660478578', True,
  'nutricionactivamallorca.com: web sin tienda', 'fitoterapia y suplementación; bio: «Pedidos WhatsApp 660 478 578»', '', [3391, 8, 1, 4, 0.12]),
 ('golden_and_company', 'Golden & Co.', 'moda', 'Madrid', 'Madrid', 'C/ López de Hoyos 295', '627264107', True,
  'sin web', 'complementos; bio: «Pedidos por WhatsApp · Pago por Bizum»', '', [13479, 11, 0, 15, 0.11]),
]
out = []
for ig, name, ni, zone, prov, addr, mob, wa, web, sig, aviso, st in L:
    f, n30, last, med, eng = st
    out.append(dict(ig=ig, name=name, niche=ni, zone=zone, region=prov, address=addr, mobile=mob, waPub=wa, web=web, sig=sig,
                    aviso=aviso, f=f, n30=n30, lastDays=last, med=med, eng=eng))
print(json.dumps(out, ensure_ascii=False, indent=1))
