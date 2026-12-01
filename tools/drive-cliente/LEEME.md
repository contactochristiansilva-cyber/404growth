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
