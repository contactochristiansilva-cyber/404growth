# Scrapeo del 9/12/2026: más de 10.000 seguidores, primero las que han anunciado en Meta

Chris (9/12/2026): las últimas, con pocos seguidores, «ni siquiera lo han planteado en su vida». Ahora:

- mínimo 10.000 seguidores en Instagram;
- mejor si han tenido anuncios en Meta (activos ahora o en algún momento);
- orden: primero las que han anunciado, de más a menos seguidores; después las que no, de más a menos seguidores.

Se mantienen los filtros de siempre: tienda física en España; moda, calzado o joyería; sin tienda online que venda (o muy floja:
pocas fichas, cerrada, en mantenimiento, rota); activas; no estaban en el CRM; nada árabe. Vuelven a valer las ciudades grandes.

## Resultado: 67 tiendas (no 70)

- 36 con anuncios en la Biblioteca de anuncios de Meta (22 de ellas, con anuncios en noviembre o diciembre), 31 sin anuncios.
- 64 de moda, 2 joyerías (Agurcho, Los Collares de Amali) y 1 zapatería (La Garza Style).
- Webs: 30 sin web; el resto con web rota, cerrada, en mantenimiento, sin tienda o con muy pocos productos (3–34).
- Contacto: 6 sin teléfono publicado (solo Instagram) y 17 solo con fijo; las que no tienen móvil ni fijo con WhatsApp van con prioridad 50 (22); 14 con móvil que no dicen que sea WhatsApp (`waOk: false`).
- Días: 34 el 10/12 y 33 el 11/12 (sin dos del mismo pueblo el mismo día; en las ciudades grandes sí).
- En el CRM como `SEED12` (`seed_20261210`), `order` 5001–5067 en el orden pedido, sin propuesta. Los que han anunciado llevan `flags: ['meta-ads']` y prioridad 95.

Faltaron 3 para 70: tras unas 1.250 búsquedas y 9.700 perfiles, las de +10.000 que encajan son muy pocas. Casi todas las de ese tamaño
ya venden online, y las que anuncian en Meta aún más.

## Cómo se buscó

- Instagram (desde una pestaña de instagram.com): `PolarisKeywordSearchExplorePageRelayQuery` («boutique», «moda mujer», «moda flamenca» + ciudad),
  cuentas parecidas de las buenas (`PolarisProfileSuggestedUsersWithPreloadableQuery`), perfil con `PolarisProfilePageContentQuery`
  y publicaciones con `PolarisProfilePostsQuery`. Sin un solo 429.
- Anuncios: `AdLibrarySearchPaginationQuery` repetida desde facebook.com/ads/library: por la página de Facebook enlazada (`linked_fb_info`)
  o por frase exacta del nombre, quedándose solo con los anunciantes cuyo nombre coincide. Revisado a mano: se descartaron coincidencias
  falsas («Embutidos Pedro y Ana», «Cuinem per tu», «Fabrique By Am…» para Ambali). Para Colonial y Trendy Shop hay anuncios de páginas
  con nombre parecido sin confirmar: van como «sin anuncios» con la nota.
- También salieron anunciantes nuevos buscando en la Biblioteca frases como «pedidos por whatsapp» moda o «tienda física» boutique.
- Webs: con el Playwright del Mac (`page.goto` o `page.request`: `/products.json`, `/wp-json/wc/store/v1/products` con `x-wp-total`,
  precios y carrito en la portada). Shopify da 429 por la IP del Mac: se toma como «vende».
- Teléfonos y webs que no ponen en Instagram: `fetch('/search?tbm=map&q=…')` desde una pestaña de Google Maps.
- CRM: cruce por Instagram, teléfono y nombre con `crm/state` (911 leads) desde la pestaña del admin.

## Descartadas (las más claras)

- Ya en el CRM: Seville&Chic, Coccu, Sevilla Flamenca, Niza Atelier, Islu Creaciones, Mar de Caprichos, M de A, Ábaco Moda, Twins,
  Mantones África, Pimara, La Platería del Sur, Merakih y las de la lista del resumen (Bea-Bea, Mercedes Beltrán, Quattro, Rocío Ortega…).
  Hermanas Romero comparte teléfono con La Vera (El Rocío), que ya está.
- Venden online: Micaela Villa (641 productos), Carrusel Moda, Marta Trens, Castizo, OKB Store, Colo Colo, L'Alqueria, Queralt Ruiz, Capo d'Oro,
  Mepiachi, Abril Boutique, Anna LC, Armano, Marupa, Joyas del Sur, Blue Denim, Yolanda Crespo, Conchi Alcaraz, Mada Díaz, Fly Project,
  Vestuario, Álex Guerrero, Coral Shop, Alba López, Lovely Rita, Sutil, entre otras.
- Sin tienda física: Pedro y Ana (mercadillos), Pinyes Pinyons (markets), Las Joyitas de Miu, Ábaco Moda.
- Fuera de España: Golden Twin (Marruecos), Joyería Siba (México), Bella (Colombia), Tinkerbell y Suite (Venezuela).
- Mayoristas o no encajan: BonBon, Letaa, Celian; alta costura a medida (Lucía Cano, Manuel de la Vega, Atelier Anna, Ana Faustino);
  Atelier de Bodas (cadena nupcial, sin web confirmada); Serendipia (cierra el 9/01/2027); Flamenkura (cerrada hasta 2027).

## Archivos

- `mkleads.py` (datos de cada tienda) + `stats.json` (publicaciones en 30 días, días desde la última, mediana de «me gusta», interacción) → `leads.json`.
- `mkrows.py leads.json 2026-12-10 35 rows12.js` → `SEED12`.
- `patch_s12.py <worker con SEED11> rows12.js <salida>` y prueba `t_s12.mjs 67` (13 comprobaciones; necesita `d1shim.mjs` y `w12mod.mjs`,
  la copia del worker con `export { seedOnce, DDL, LEAD_DEL, SEED…, SEED12, SEED12_KEY }`).
