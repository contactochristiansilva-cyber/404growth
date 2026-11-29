# Scrapeo del 29/11/2026: 35 negocios con el perfil de los que más respondieron

Lo pidió Chris (29/11/2026): sacar lo que tienen en común los que mejor respondieron la semana pasada, los que más tiempo pasaron en su propuesta y las tres reuniones de la semana que viene (Yana Moda/Charo, Udalaitz y Tretze), y usarlo para filtrar.

## Datos usados

- CRM (877 leads) y contador de visitas de las propuestas, exportados el 29/11 (`crm.json` en el scratchpad, no va al repositorio).
- Revisión de los chats de WhatsApp Business del 29/11: 27 «positivos» (piden precio, dicen «háblame el lunes», mandan audios largos o reservan): María Chic, Mila García, Calzados J. Díaz, I Love Complementos, Guapa Tú, Amancia, Antollos, Qué Locura, Uniqo Man, Madejas Tejerlo, Delavega, Memi Shopping, Maribel Calzados, Modas Cereza, Crisly Coquette, Nairobi, Mantones África, MH Mercedes Henares, Isabel Mediavilla, Zapatería Buades, La Marquesa, Nyc Store, Caprichos D'Eva, Yana Moda, Udalaitz, Tretze y La Casa de Inés.
- Comparados con las 284 propuestas enviadas desde el 16/11 que no respondieron así.

## Lo que sale

| Rasgo | Respuesta buena | Lectura |
|---|---|---|
| Menos de 3.000 seguidores | 16 % (frente a 5–8 % del resto) | las pequeñas contestan el doble |
| Web propia que funciona | 2 % (1 de 41) | si ya tienen web, no contestan |
| Anuncian en Meta (nivel A) | 5 % | ya tienen agencia o tienda |
| Joyería | 3 % (1 de 34) | fuera |
| Calzado | 12 % y 38 % de interés en la propuesta | dentro |
| Gran ciudad (Madrid, Málaga, Valencia, Coruña, Murcia, Asturias) | 0 de 64 | fuera |
| Ciudad media o pueblo | 25 % de interés frente a 20 % | dentro |
| «Ya vende a distancia» marcado | 27 % de interés frente a 20 % | obligatorio |
| Lotes 42 y 43 (scrapeo del 21-22/11 por nivel de conciencia) | 21–23 % | el mejor filtro hasta ahora |

Las tres reuniones tienen en común: moda de mujer, **sin ninguna web**, ya venden por Instagram o WhatsApp (pedidos por privado, «ventas a distancia» en la bio, directos), tienda consolidada (desde 1995, dos tiendas o marca propia) y ciudad media o pueblo (Andújar, Vitoria, Girona).

## Filtros de hoy

1. Moda (boutique multimarca, complementos) o calzado. Nada de joyería, mercería, artesanía, muebles ni comida. Nada árabe, ni Canarias, Ceuta, Melilla o Latinoamérica.
2. Ya venden a distancia, dicho en la bio o en sus publicaciones (envíos, pedidos por WhatsApp o privado, Bizum, directos).
3. **Sin web propia** (ni que funcione ni rota); las de web rota solo si no hay bastantes.
4. 1.500–12.000 seguidores, mejor por debajo de 6.000.
5. Activas: última publicación hace menos de 10 días y 6 o más al mes; interacción del 0,8 % o más.
6. Móvil o WhatsApp publicado.
7. Ciudad media o pueblo; no Madrid, Barcelona, Valencia, Málaga, Zaragoza, Bilbao, Murcia, A Coruña, Oviedo, Gijón ni Palma.
8. No se miran los anuncios de Meta (no suman y la Biblioteca puede bloquear).
9. Suman: tienda de hace años, varias tiendas, novedades cada semana, directos.

## Cómo se buscó

Motor de Instagram del 26/11 (`engine48.js`) con estos filtros (`engine30.js`): cuentas parecidas a las 22 positivas y búsquedas «boutique / moda / zapatería + ciudad media».

## Resultado (29/11/2026)

- Revisados unos 5.000 perfiles de Instagram (344 búsquedas y cuentas parecidas a 73 tiendas buenas), sin un solo error 429.
- Pasaron los filtros 51; fuera, a mano: Ooh la la Man (es del dueño de Ooh la la Antequera, ya en el CRM), Nieves Bohórquez y Ezdakit (tienen web que vende), Bendita (Chile), Casa Donna, María & Co. y Cordelia (México), Álvaro Martínez Atelier (novias a medida), Byolga (bolsos artesanos) y Utopía Moda (cadena de «todo a 10 €»).
- Teléfonos y webs que no ponen en Instagram, sacados de su ficha de Google Maps. Las webs que salieron se comprobaron con r.jina.ai: merchemoda.com y principessamoda.com no existen, morrinashop.com está en mantenimiento, locaropa.es y lavieshop.es son ya páginas de apuestas, modasluna.es está hackeada y modaslove.com no tiene productos.
- Ninguna está en el CRM (cruzado por Instagram, teléfono y nombre).
- **35 en `leads.json`**: mediana de 2.391 seguidores y 1,2 % de interacción; 32 con móvil; Luna Modas tiene WhatsApp Business en un fijo, Doméstica solo fijo y Tintarella solo un enlace de WhatsApp sin número.
- Aún no están en el CRM: primero las revisa Chris.
