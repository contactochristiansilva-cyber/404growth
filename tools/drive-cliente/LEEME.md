# Drive de cada cliente (desde el 1/12/2026)

Cada cliente nuevo tiene un Drive «<Tienda> · 404 Growth» compartido solo con él (editor) y con Chris. Ahí sube lo que necesitamos para crear la tienda.

Estructura (plantilla «PLANTILLA · Tienda online · 404 Growth» en el Drive de contactochristiansilva, id 1quweApJm3Pdb3PnIqPz-dFeLqQrzhJca):
- «Empieza aquí · Cómo rellenar este Drive» (Documento): guía en 4 pasos (`guia.py`).
- «Catálogo de productos» (Hoja): pestaña «Catálogo» con 50 filas (01–50), cada nº enlaza a su carpeta, una fila de ejemplo, validaciones de precio y unidades, «¿Fotos subidas?» y «Revisado por 404» (nuestra); pestaña «Datos de la tienda» (envíos, devoluciones, datos fiscales…) (`catalogo.py`).
- Carpetas: «1 · Logo y marca», «2 · Productos» (Producto 01 … Producto 50), «3 · Fotos de la tienda y ambiente», «4 · Otros documentos».

Para un cliente nuevo (lo hace Claude con el conector de Google Drive; Drive no copia carpetas):
1. Crear la carpeta raíz «<Tienda> · 404 Growth», las 4 carpetas y las 50 de productos; guardar los ids en un `ids.txt` («clave id»).
2. `python3 catalogo.py ids.txt catalogo.xlsx "<Tienda>"` y `python3 guia.py guia.docx "<Tienda>"`; subirlos convertidos a Google.
3. Compartir la carpeta raíz con el correo del cliente como editor.

## Botón para hacerlo sin Claude (1/12/2026)
- Hoja «Altas de clientes · 404 Growth» (raíz del Drive de contactochristiansilva, id 1Yq_cOwdiAxFwxKFQ3mQKg8iF6vAQxcvjkPZeZAapaos), hecha con `altas.py`.
- Lleva dentro el Apps Script «Altas de clientes 404 Growth» (`altas.gs`): menú «404 Growth › Crear Drive de cliente (fila seleccionada)». Con la tienda en A y el correo en B, crea el Drive desde cero (copia la guía y el catálogo de la PLANTILLA, crea las carpetas y rehace los 50 enlaces), lo comparte como editor y apunta estado, enlace y fecha.
- La primera vez Google pide autorizar el script (lo acepta Chris: «Revisar permisos» › su cuenta › «Configuración avanzada» › «Ir a…» › «Permitir»).
- Si se rehace la plantilla, hay que cambiar los ids de `PLANTILLA` en el script.
