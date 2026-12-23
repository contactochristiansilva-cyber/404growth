# Intenso: stock por ml (Shopify Flow)

Cada perfume (Esenciales, Nicho, Extractos) tiene 500 ml que comparten sus 4 tamaños.
El metacampo `custom.ml_stock` guarda lo que queda. Las variantes van con seguimiento de inventario,
«no vender sin stock» (DENY) y cantidad = floor(ml / tamaño).

Flujo «Stock en ml: descontar con cada pedido y avisar al 30 %» (Order created):
1. Get product data con la consulta en Liquid de `consulta_get_product_data.liquid` (máx. 100).
2. Run code: entrada `entrada_run_code.graphql`, código `run_code.js`, salida `salida_run_code.graphql`.
   Prueba local: `node test.mjs`.
3. For each `runCode.updates` → inventorySetQuantities (absoluto, `available`) + metafieldsSet,
   y si `aviso` → Send internal email a holaintenso@gmail.com y contactochristiansilva@gmail.com
   con asunto `{{ updatesForeachitem.asunto }}` y mensaje `{{ updatesForeachitem.texto }}` (los escribe el código).
   Desde el 14/12/2026 `aviso` salta en dos casos: «Queda poco» (antes ≥ 150 y queda < 150) y
   «Agotado» (antes > 0 y queda = 0). La entrada lleva también `order.name` para el texto.
   Remitente: store+102602408263@shopifyemail.com (el correo de la tienda en Shopify).

Flujo «Stock: resumen semanal de perfumes por debajo del 30 % (lunes 11:00)» (Hora programada, cada lunes
a las 11:00 de Madrid, desde el 14/12/2026): Get product data con `metafields.custom.ml_stock:<150 AND status:active`
(máx. 100, variable `mlEnStock` creada desde «Agregar variable») → Send internal email a las mismas dos direcciones,
con la lista en Liquid (`{% for p in getProductData %}… {% else %}Ninguno…{% endfor %}`). Sale aunque no haya ninguno,
así también sirve para comprobar que los avisos llegan. En Flow `getProductData.size` no es válido.

Cuenta: tamaño normal = ml × cantidad; decant 5 ml (`Perfume: Nº X`, variante = línea) = 5 ml;
packs Dúo/Trío (`Perfume 1..3`, variante = tamaño) = tamaño por perfume. Los decants de regalo (3 ml) no cuentan.
Las cancelaciones y devoluciones no devuelven ml.

Ojo al editar «Run code»: el código pegado solo se guarda al sacar el cursor del editor; después, «Aplicar cambios» y comprobar
la siguiente ejecución. El 14/12/2026 se guardaron las salidas pero no el código y el flujo falló hasta el 23/12.
`asunto` y `texto` nunca van vacíos («Sin aviso»).

## Protección desde el 23/12/2026
- Flujo «AVISO: ha fallado un flujo (stock u otro)» (activador «Se produjo un error en el flujo de trabajo»): correo interno a
  contactochristiansilva@gmail.com con el flujo y el enlace a la ejecución. Shopify avisa una vez por versión del flujo cada 7 días.
- Creada el 23/12 (`trig_01DKiFrygoSkemu1TmB5LubF`): tarea programada de Claude «Intenso: revisar que los pedidos descuentan los ml», cada día a las 8:43 (Madrid), solo lectura:
  compara cada pedido con `custom.ml_stock` (`updatedAt` y cantidades = floor(ml/tamaño)) y busca cambios de cantidades a mano.
- Los pedidos #1029–#1052 no se descuentan (Chris, 23/12: «no restes nada»). El Nº 222 quedó en 5.000 ml (166/100/50/10): Chris, 23/12 a las 19:03. El resto, como estaba (también el Nº 167 y el Nº 7008). Puede haber perfumes con más de 500 ml: el código del flujo no tiene tope.

## Correo de los lunes (cambiado el 23/12/2026, sustituye al «por debajo del 30 %»)
- Flujo «Stock: correo de los lunes con los perfumes que menos tienen (11:00)»: consulta `metafields.custom.ml_stock:<=350 AND status:active`
  y mensaje de `correo_lunes.liquid`, que los ordena de menos a más (recorre tramos de 5 ml) y marca REPONER (<150) y AGOTADO (0).
  A holaintenso@ y contactochristiansilva@. Antes solo listaba los de menos de 150 ml y llegaba vacío.
- Este flujo sí se puede simular («Seleccionar evento de prueba» > paso del correo > «Resultados de la prueba»). Hacerlo siempre antes de aplicar:
  el mensaje pegado no se guardó a la primera (hay que hacer clic en un hueco del panel, no en otro campo).
