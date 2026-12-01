# Hoja «Catálogo de productos» del Drive de cada cliente (plantilla del 1/12/2026).
# uso: python3 catalogo.py <ids.txt> <salida.xlsx> ["Nombre de la tienda"]
#   ids.txt: líneas «clave id» con las carpetas ya creadas en Drive (01…50 = Producto 01…50).
# Se sube a Drive convertida a Hoja de cálculo de Google.
import sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

ids_path, out = sys.argv[1], sys.argv[2]
tienda = sys.argv[3] if len(sys.argv) > 3 else 'vuestra tienda'
ids = dict(l.split() for l in open(ids_path) if l.strip())

BOSQUE, LIMA, MENTA, CREMA, GRIS, TXT = '0B2B26', 'D4F27A', 'E3F4EC', 'F6F7F3', '8A958F', '1C2B27'
F = 'Inter'
thin = Side(style='thin', color='E1E6E2')
box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical='center')

wb = Workbook()
ws = wb.active
ws.title = 'Catálogo'
ws.sheet_view.showGridLines = False

cols = [  # cabecera, ancho, ayuda (fila 4)
    ('Nº', 10, 'Abre su carpeta'),
    ('Nombre del producto', 30, 'Como queréis que salga en la tienda'),
    ('Categoría', 18, 'Vestidos, abrigos, bolsos…'),
    ('Precio (€)', 12, 'Precio de venta'),
    ('Precio antes (€)', 14, 'Solo si está rebajado'),
    ('Color', 16, 'Un color por fila'),
    ('Tallas y unidades', 26, 'Ej.: S: 2 · M: 3 · L: 1'),
    ('Total unidades', 12, 'Para arrancar la tienda'),
    ('Descripción y detalles', 42, 'Tejido, cómo sienta, medidas, cuidados…'),
    ('Notas para 404', 30, 'Lo que queráis contarnos'),
    ('¿Fotos subidas?', 13, 'Sí / Falta'),
    ('Revisado por 404', 14, 'Lo rellenamos nosotros'),
]
last = len(cols)
L = lambda c: chr(64 + c)

# Título y explicación
ws.merge_cells(f'A1:{L(last)}1')
ws['A1'] = f'Catálogo de productos · {tienda}'
ws['A1'].font = Font(name=F, size=18, bold=True, color='FFFFFF')
ws['A1'].fill = PatternFill('solid', fgColor=BOSQUE)
ws['A1'].alignment = Alignment(vertical='center', indent=1)
ws.row_dimensions[1].height = 44
ws.merge_cells(f'A2:{L(last)}2')
ws['A2'] = ('Una fila por producto. Las fotos van en la carpeta con el mismo número (pulsa el número para abrirla). '
            'Rellenad solo los productos que tengáis: las filas que sobren se quedan vacías. Podéis cambiar o borrar lo que queráis cuando queráis.')
ws['A2'].font = Font(name=F, size=10, color=BOSQUE)
ws['A2'].fill = PatternFill('solid', fgColor=LIMA)
ws['A2'].alignment = Alignment(wrap_text=True, vertical='center', indent=1)
ws.row_dimensions[2].height = 40

# Cabeceras (fila 3) y ayuda (fila 4)
for c, (h, w, help_) in enumerate(cols, 1):
    ws.column_dimensions[L(c)].width = w
    a = ws.cell(row=3, column=c, value=h)
    a.font = Font(name=F, size=10, bold=True, color='FFFFFF')
    a.fill = PatternFill('solid', fgColor='2E7A64' if c < last else GRIS)
    a.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center' if c in (1, 4, 5, 8, 11, 12) else 'left')
    a.border = box
    b = ws.cell(row=4, column=c, value=help_)
    b.font = Font(name=F, size=8, italic=True, color=GRIS)
    b.fill = PatternFill('solid', fgColor=CREMA)
    b.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center' if c in (1, 4, 5, 8, 11, 12) else 'left')
    b.border = box
ws.row_dimensions[3].height = 30
ws.row_dimensions[4].height = 26

# Fila de ejemplo (5)
ej = ['Ej.', 'Vestido cruzado satinado', 'Vestidos', 39.9, 49.9, 'Burdeos', 'S: 2 · M: 3 · L: 1', 6,
      'Vestido cruzado de satén con cinturón. Largo midi. Lavar a mano en frío.', 'También lo tenemos en negro (producto 02)', 'Sí', '']
for c, v in enumerate(ej, 1):
    a = ws.cell(row=5, column=c, value=v)
    a.font = Font(name=F, size=10, italic=True, color=GRIS)
    a.fill = PatternFill('solid', fgColor=MENTA)
    a.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center' if c in (1, 4, 5, 8, 11, 12) else 'left')
    a.border = box
    if c in (4, 5):
        a.number_format = '#,##0.00 "€"'
ws.row_dimensions[5].height = 34

# 50 filas, una por carpeta
for k in range(1, 51):
    r = 5 + k
    n = f'{k:02d}'
    a = ws.cell(row=r, column=1, value=f'=HYPERLINK("https://drive.google.com/drive/folders/{ids[n]}","{n}")')
    a.font = Font(name=F, size=11, bold=True, color='2E7A64', underline='single')
    a.alignment = Alignment(horizontal='center', vertical='center')
    a.fill = PatternFill('solid', fgColor=CREMA)
    a.border = box
    for c in range(2, last + 1):
        x = ws.cell(row=r, column=c)
        x.font = Font(name=F, size=10, color=TXT)
        x.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center' if c in (4, 5, 8, 11, 12) else 'left')
        x.border = box
        if c in (4, 5):
            x.number_format = '#,##0.00 "€"'
        if c == last:
            x.fill = PatternFill('solid', fgColor='EEF0EE')
    ws.row_dimensions[r].height = 30

dv = DataValidation(type='list', formula1='"Sí,Falta"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f'K6:K55')
dv2 = DataValidation(type='list', formula1='"Listo,Falta info,Subido a la tienda"', allow_blank=True)
ws.add_data_validation(dv2); dv2.add(f'L6:L55')
num = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', allow_blank=True,
                     showErrorMessage=True, errorTitle='Solo números', error='Escribe solo el número, por ejemplo 39,90')
ws.add_data_validation(num); num.add('D6:E55')
ent = DataValidation(type='whole', operator='greaterThanOrEqual', formula1='0', allow_blank=True,
                     showErrorMessage=True, errorTitle='Solo números', error='Escribe solo el número de unidades, por ejemplo 6')
ws.add_data_validation(ent); ent.add('H6:H55')
ws.freeze_panes = 'A6'

# Segunda pestaña: datos de la tienda
ds = wb.create_sheet('Datos de la tienda')
ds.sheet_view.showGridLines = False
ds.column_dimensions['A'].width = 38
ds.column_dimensions['B'].width = 60
ds.merge_cells('A1:B1')
ds['A1'] = 'Datos de la tienda'
ds['A1'].font = Font(name=F, size=18, bold=True, color='FFFFFF')
ds['A1'].fill = PatternFill('solid', fgColor=BOSQUE)
ds['A1'].alignment = Alignment(vertical='center', indent=1)
ds.row_dimensions[1].height = 44
ds.merge_cells('A2:B2')
ds['A2'] = 'Con esto preparamos los envíos, las políticas y los textos legales. Si algo no lo sabéis, dejadlo vacío y lo vemos juntos.'
ds['A2'].font = Font(name=F, size=10, color=BOSQUE)
ds['A2'].fill = PatternFill('solid', fgColor=LIMA)
ds['A2'].alignment = Alignment(wrap_text=True, vertical='center', indent=1)
ds.row_dimensions[2].height = 32
secs = [
    ('La tienda', ['Nombre de la tienda (como queréis que salga)', 'Dirección de la tienda física', 'Horario', 'Instagram', 'WhatsApp para clientes', 'Email para clientes', 'Dominio (si ya tenéis uno)']),
    ('Envíos y recogida', ['Precio del envío', 'Envío gratis a partir de… (€)', 'Plazo de entrega', '¿A dónde enviáis? (Península, Baleares, Canarias…)', '¿Recogida en tienda? (sí / no)', 'Empresa de transporte (si ya trabajáis con una)']),
    ('Cambios y devoluciones', ['Días para cambiar o devolver', '¿Quién paga el envío de la devolución?', 'Lo que no se puede devolver (si hay algo)']),
    ('Datos fiscales (para el aviso legal y las facturas)', ['Nombre o razón social', 'NIF / CIF', 'Dirección fiscal']),
    ('Otros', ['Marcas que vendéis (si es multimarca)', 'Lo que hace especial a vuestra tienda', 'Cualquier otra cosa que debamos saber']),
]
r = 4
for t, qs in secs:
    ds.merge_cells(f'A{r}:B{r}')
    ds[f'A{r}'] = t
    ds[f'A{r}'].font = Font(name=F, size=11, bold=True, color='FFFFFF')
    ds[f'A{r}'].fill = PatternFill('solid', fgColor='2E7A64')
    ds[f'A{r}'].alignment = Alignment(vertical='center', indent=1)
    ds.row_dimensions[r].height = 26
    r += 1
    for q in qs:
        a = ds.cell(row=r, column=1, value=q)
        a.font = Font(name=F, size=10, color=TXT)
        a.fill = PatternFill('solid', fgColor=CREMA)
        a.alignment = Alignment(wrap_text=True, vertical='center', indent=1)
        a.border = box
        b = ds.cell(row=r, column=2)
        b.font = Font(name=F, size=10, color=TXT)
        b.alignment = wrap
        b.border = box
        ds.row_dimensions[r].height = 28
        r += 1
    r += 1
wb.save(out)
print('ok', out)
