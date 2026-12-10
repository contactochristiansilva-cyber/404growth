# Scrapeo del 10/12/2026: 56 tiendas más (SEED13)

Chris (9/12/2026, por la noche): «Pues scrapea 60 más». Mismos filtros que el del 9/12:

- más de 10.000 seguidores en Instagram;
- primero las que han anunciado en Meta (de más a menos seguidores) y después las que no;
- tienda física en España; moda, calzado o joyería;
- sin tienda online que venda, o muy floja (pocos productos, cerrada, en mantenimiento, rota);
- activas; no están en el CRM (cruzado por Instagram y por teléfono); nada árabe; ni Canarias ni Latinoamérica.

## Resultado

**56 tiendas** (no se llegó a 60). 16 han anunciado en Meta. 53 de moda, 2 joyerías y 1 zapatería. Días: 28 el lunes 14/12 y 28 el martes 15/12, sin dos del mismo pueblo el mismo día (salvo ciudades grandes).

- Con anuncios: Tacatuca (Zaragoza, 104.000), Mis Enriquetas (Vilanova), El Armario de Nadia (Lora del Río), Belusel (Meco), Miansi (Mieres), NuriModa (Barcelona), Benu (Almería), Empoderate (Peñarroya), Vestido y Tacón (Maracena), Bel's (Laviana), Viuda de Sánchez (Puertollano), Pilar Rojas Joyas (Sant Just), Moguez (Madrid), Gina Sallent (Barcelona), Cadizforniachic (Cádiz) y Calçats Busquets (Banyoles).
- Sin anuncios: la primera es Ale Santander (104.000) y la segunda Verónica Romero Moda (Jerez, 99.700).
- 18 con `waOk: false` (el móvil no se publica como WhatsApp); 3 sin teléfono (solo Instagram) y 10 con prioridad 50 (solo fijo o sin teléfono).

## Por qué no llegan a 60

Se revisaron unos 11.700 perfiles de unas 2.100 búsquedas de Instagram (186 ciudades del 9/12 con otras palabras, 220 pueblos nuevos y «moda flamenca», «vestidos invitada», «peletería», «tocados» por ciudad) y las cuentas parecidas de las buenas. Con más de 10.000 seguidores:

- casi todas ya venden online (Shopify, WooCommerce o PrestaShop con cientos de productos);
- muchas de las que no aparecían con web la tienen en su ficha de Google Maps y venden (OKB Store, Fashion Mileniu, Celyan, Calzados La Alquería…);
- unas 30 de las mejores ya estaban en el CRM (beabea, quattro, centvuit, kontiki, aire modas, muymia…), y Carmen's Boutique (Madrid) también: su móvil es el de `mod-carmen-s-boutique-madrid`, ya contactada.

Para llegar a 60 habría que bajar a unos 8.000 seguidores o aceptar tiendas con más productos online.

## Fuera (y por qué)

- No son tienda: Pasarela Flamenca Jerez (una pasarela), Operación Invitada (influencer y wedding planner), Ibiza Trendy (revista), teresaquiroga, aboviedo y otras influencers.
- A medida o con cita: ateliers de novia (Sandra Rojas, Valenzuela, Paola Carolina, María Barcia), Argosfran (rediseño de pieles), Rocío Ruiz Amazonas, Pilar Román.
- Mayoristas: Pompom by Morado, BonBon Colección, Premium Vintage Wholesale, The Beest.
- Venden online (aunque la web de la bio parezca floja): Orobriz (451 productos en /shop), Tuareg (394 en /tienda), Mariona Tallas Grandes (Wix con 472 precios), Berriz, Talante, Climent 1890, Passé Composé, Graphic Surfwear, Tián, Estilísima, Modas Jessty (S250 en su web de Maps), Cataleya Style, Laka Moda (live shopping con web).
- Sin teléfono ni forma de confirmar la tienda física: Interiors BCN, Skua!!, Bravia, Intens, Nora Aceibo, Noras Moda, Modas Manuel y José.
- Latinoamérica: Joyería Chapulín (República Dominicana) y varias cuentas de Colombia, México y Venezuela.
- Canarias: Mor Modda (Corralejo).
- Árabe: Caftan Tarragona.

## Cómo se hizo (lo que funcionó)

- Motor de Instagram de siempre (`../scrapeo-29nov/engine30.js` + `../scrapeo-9dic/over51.js`) en una pestaña de instagram.com: hasta 6 bucles de búsqueda a la vez (1,2–1,5 s entre búsquedas) y 0 errores 429. Al final las búsquedas ya casi solo devolvían perfiles vistos: con 60 búsquedas salían ~30 perfiles nuevos.
- Lo que más rindió en la última hora: pueblos nuevos (`boutique <pueblo>`, `moda <pueblo>`) y las cuentas parecidas (`S.simLoop`) de las tiendas buenas.
- Web, con el Playwright del Mac: `/products.json` (Shopify), `/wp-json/wc/store/v1/products` (WooCommerce) y, si no, la portada. **Ojo:**
  - WooCommerce con la API cerrada: mirar `/tienda/` y `/shop/` («Mostrando 1–12 de N resultados»). Así se vio que Orobriz y Tuareg venden.
  - Wix: el render con `domcontentloaded` no ve los precios; mirar el HTML (`wixstatic` + precios) o esperar a `load`.
  - Siempre la web de la ficha de Google Maps: muchas no la ponen en la bio.
- Google Maps sin abrir fichas: `fetch('/search?tbm=map&hl=es&gl=es&q=<nombre y dirección>')` desde una pestaña de google.com/maps. Teléfono con `/[6789]\d{2} \d{2} \d{2} \d{2}/`, web con las URL que no son de Google y la ciudad con `/\d{5} [A-ZÁÉÍÓÚÑ][^\\",\]]{2,40}/`.
- Anuncios: `adq(nombre)` (frase exacta, España, todos los estados) en la pestaña de la Biblioteca. Las búsquedas largas se lanzan en segundo plano y se recogen después (`javascript_tool` corta a los 45 s). Revisar el nombre del anunciante: «Minueto» es una marca que vende Parlament 4, no la tienda; «El Trastero» y «tic-tak» quedan como dudosos.

## Archivos

- `mkleads.py` + `stats.json` → `leads.json` (las 56).
- `mkrows.py leads.json 2026-12-14 28 rows13.js` → `SEED13` (`seed_20261214`, `order` 6001–6056, solo días laborables).
- `patch_s13.py <worker con SEED12> rows13.js <salida>` y prueba `t_s13.mjs 56 0` (13 comprobaciones; necesita `d1shim.mjs` y `w13mod.mjs` = el worker + `export {…}`).
- `render1.txt`, `decisiones.txt`, `ads10.txt` y `webres*.json`: lo revisado.
