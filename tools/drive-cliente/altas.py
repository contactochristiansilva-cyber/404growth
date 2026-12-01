# Hoja «Altas de clientes · 404 Growth» (el script altas.gs va dentro, en Extensiones › Apps Script).
import sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
F='Inter'; th=Side(style='thin',color='E1E6E2'); box=Border(left=th,right=th,top=th,bottom=th)
wb=Workbook(); ws=wb.active; ws.title='Altas'; ws.sheet_view.showGridLines=False
ws.merge_cells('A1:E1')
ws['A1']='Altas de clientes · 404 Growth  —  escribe la tienda y el correo, selecciona la fila y pulsa «404 Growth › Crear Drive de cliente»'
ws['A1'].font=Font(name=F,size=12,bold=True,color='FFFFFF'); ws['A1'].fill=PatternFill('solid',fgColor='0B2B26')
ws['A1'].alignment=Alignment(vertical='center',indent=1,wrap_text=True); ws.row_dimensions[1].height=44
for i,(h,w) in enumerate([('Tienda',30),('Correo del cliente',34),('Estado',22),('Drive del cliente',60),('Creado el',18)],1):
    c=ws.cell(row=2,column=i,value=h); c.font=Font(name=F,size=10,bold=True,color='0B2B26'); c.fill=PatternFill('solid',fgColor='D4F27A'); c.border=box
    c.alignment=Alignment(vertical='center',indent=1); ws.column_dimensions[chr(64+i)].width=w
ws.row_dimensions[2].height=28
for r in range(3,103):
    for i in range(1,6):
        c=ws.cell(row=r,column=i); c.font=Font(name=F,size=10); c.border=box; c.alignment=Alignment(vertical='center',indent=1)
        if i>2: c.fill=PatternFill('solid',fgColor='F6F7F3')
    ws.cell(row=r,column=5).number_format='dd/mm/yyyy hh:mm'
    ws.row_dimensions[r].height=24
ws.freeze_panes='A3'
wb.save(sys.argv[1])
