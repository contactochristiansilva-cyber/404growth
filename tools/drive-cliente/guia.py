# Guía «Empieza aquí» del Drive de cada cliente (plantilla del 1/12/2026).
# uso: python3 guia.py <salida.docx> ["Nombre de la tienda"]  → se sube a Drive convertida a Documento de Google.
import sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

out = sys.argv[1]
tienda = sys.argv[2] if len(sys.argv) > 2 else 'vuestra tienda'
BOSQUE, VERDE, GRIS, TXT = RGBColor(0x0B, 0x2B, 0x26), RGBColor(0x2E, 0x7A, 0x64), RGBColor(0x6F, 0x7C, 0x77), RGBColor(0x1C, 0x2B, 0x27)
F = 'Inter'

d = Document()
for s in d.sections:
    s.left_margin = s.right_margin = Cm(2.2)
    s.top_margin = s.bottom_margin = Cm(2)
st = d.styles['Normal']
st.font.name = F
st.font.size = Pt(11)
st.font.color.rgb = TXT
st.element.rPr.rFonts.set(qn('w:eastAsia'), F)
st.paragraph_format.space_after = Pt(4)
st.paragraph_format.line_spacing = 1.25


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcolor)
    tcPr.append(sh)


def p(text='', size=11, bold=False, color=TXT, after=4, before=0, italic=False):
    para = d.add_paragraph()
    para.paragraph_format.space_after = Pt(after)
    para.paragraph_format.space_before = Pt(before)
    if text:
        r = para.add_run(text); r.font.size = Pt(size); r.bold = bold; r.italic = italic; r.font.color.rgb = color; r.font.name = F
    return para


def rich(parts, after=4, bullet=False):
    para = d.add_paragraph(style='List Bullet' if bullet else None)
    para.paragraph_format.space_after = Pt(after)
    for t, b in parts:
        r = para.add_run(t); r.bold = b; r.font.name = F; r.font.size = Pt(11); r.font.color.rgb = BOSQUE if b else TXT
    return para


def step(n, title):
    t = d.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    c = t.rows[0].cells[0]
    shade(c, '0B2B26')
    c.paragraphs[0].paragraph_format.space_before = Pt(6)
    c.paragraphs[0].paragraph_format.space_after = Pt(6)
    r = c.paragraphs[0].add_run(f'  Paso {n}  ·  '); r.font.color.rgb = RGBColor(0xD4, 0xF2, 0x7A); r.bold = True; r.font.size = Pt(12); r.font.name = F
    r = c.paragraphs[0].add_run(title); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); r.bold = True; r.font.size = Pt(12); r.font.name = F
    p(after=2)


# Cabecera
p('404 GROWTH', 9, True, VERDE, after=2)
p('Empieza aquí', 30, True, BOSQUE, after=2)
p(f'Todo lo que necesitamos para montar la tienda online de {tienda}.', 13, False, VERDE, after=10)
p('Son 3 pasos y podéis hacerlo poco a poco, desde el móvil o desde el ordenador. Lo que subáis aquí lo vemos nosotros '
  'y con eso creamos la tienda y los productos con los que arranca. Podéis volver cuando queráis para cambiar o borrar cualquier cosa.', after=10)

# Mapa del Drive
t = d.add_table(rows=6, cols=2)
t.alignment = WD_TABLE_ALIGNMENT.LEFT
mapa = [('Catálogo de productos', 'La hoja con un producto por fila: nombre, precio, tallas, unidades…'),
        ('1 · Logo y marca', 'Vuestro logo y lo que tengáis de vuestra marca.'),
        ('2 · Productos', '50 carpetas, de «Producto 01» a «Producto 50». Las fotos de cada producto, en la suya.'),
        ('3 · Fotos de la tienda y ambiente', 'El local, el escaparate, vosotros… para la portada y «Quiénes somos».'),
        ('4 · Otros documentos', 'Catálogos, tarifas o cualquier cosa que nos queráis pasar.'),
        ('Empieza aquí', 'Esta guía.')]
for i, (a, b) in enumerate(mapa):
    c0, c1 = t.rows[i].cells
    shade(c0, 'E3F4EC'); shade(c1, 'F6F7F3')
    r = c0.paragraphs[0].add_run(a); r.bold = True; r.font.color.rgb = BOSQUE; r.font.size = Pt(10.5); r.font.name = F
    r = c1.paragraphs[0].add_run(b); r.font.size = Pt(10.5); r.font.name = F; r.font.color.rgb = TXT
    c0.width = Cm(5.6); c1.width = Cm(11)
p(after=8)

step(1, 'Rellenad el «Catálogo de productos»')
rich([('Una fila por producto. ', True), ('Para arrancar, con 20 o 30 productos es perfecto. Las filas que sobren se quedan vacías.', False)])
rich([('Fijaos en la fila verde de ejemplo ', True), ('(«Ej.»): así es como queda bien rellena.', False)])
rich([('Un color por fila. ', True), ('Si la misma prenda la tenéis en otro color, ponedla en la fila siguiente y en «Notas» escribid «mismo modelo que el 04».', False)])
rich([('Tallas y unidades: ', True), ('cuántas unidades queréis tener a la venta de cada talla al abrir. Por ejemplo: «S: 2 · M: 3 · L: 1». Si es talla única: «Única: 5».', False)])
rich([('Precio antes: ', True), ('solo si el producto está rebajado. Si no, dejadlo vacío.', False)])
rich([('Si no sabéis algo, dejadlo en blanco ', True), ('o escribidlo en «Notas para 404» y lo vemos juntos.', False)], after=10)

step(2, 'Subid las fotos de cada producto a su carpeta')
rich([('El número manda: ', True), ('el producto de la fila 01 va en la carpeta «Producto 01», el de la fila 02 en «Producto 02», y así. '
      'En la hoja, al pulsar el número se abre su carpeta.', False)])
rich([('De 3 a 6 fotos por producto: ', True), ('de frente, de espaldas, un detalle (tejido, botones, etiqueta) y, si podéis, puesto.', False)])
rich([('Las fotos originales del móvil, ', True), ('no capturas de pantalla ni fotos reenviadas por WhatsApp o Instagram (pierden calidad).', False)])
rich([('Mejor con luz natural y fondo liso. ', True), ('Sin filtros. Las mejoramos nosotros.', False)])
rich([('No hace falta ponerles nombre a las fotos. ', True), ('Con que estén en su carpeta, basta.', False)], after=6)
p('Desde el móvil: abrid la app de Google Drive → entrad en la carpeta del producto → pulsad «+» → «Subir» → elegid las fotos.', 10, False, GRIS, after=10, italic=True)

step(3, 'Logo, fotos de la tienda y datos')
rich([('1 · Logo y marca: ', True), ('el logo con la mejor calidad que tengáis (mejor en PNG o en el archivo de quien lo diseñó). Si tenéis colores o letra de marca, también.', False)])
rich([('3 · Fotos de la tienda y ambiente: ', True), ('el local, el escaparate, vosotros trabajando… Son las que más confianza dan en la portada.', False)])
rich([('Pestaña «Datos de la tienda» ', True), ('(abajo, dentro del Catálogo): envíos, devoluciones y datos para los textos legales.', False)])
rich([('4 · Otros documentos: ', True), ('lo que creáis que nos ayuda: catálogos de proveedores, tarifas, ideas…', False)], after=10)

step(4, 'Avisadnos y listo')
p('Cuando lo tengáis (aunque falte algo), escribid a Christian por WhatsApp. Nosotros lo revisamos, marcamos cada producto en la columna '
  '«Revisado por 404» y os decimos si falta algo.', after=8)
t = d.add_table(rows=1, cols=1)
c = t.rows[0].cells[0]; shade(c, 'D4F27A')
r = c.paragraphs[0].add_run('Importante: aquí no escribáis ninguna contraseña. Los accesos (Shopify, dominio, Instagram) los hacemos juntos en la llamada de arranque.')
r.bold = True; r.font.color.rgb = BOSQUE; r.font.size = Pt(10.5); r.font.name = F
p(after=10)
p('Christian · 404 Growth · WhatsApp 610 594 450 · hola@404growth.com', 9.5, False, GRIS)
d.save(out)
print('ok', out)
