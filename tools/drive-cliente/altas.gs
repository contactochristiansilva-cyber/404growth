/* Altas de clientes · 404 Growth (1/12/2026)
   Hoja «Altas de clientes»: una fila por cliente (Tienda, Correo). Menú «404 Growth › Crear Drive de cliente»
   crea «<Tienda> · 404 Growth» desde cero copiando la PLANTILLA (guía y catálogo), con sus 4 carpetas y 50 de productos,
   enlaza el catálogo a sus carpetas y lo comparte con el correo como editor. La plantilla no se toca nunca. */
var PLANTILLA = {
  guia: '128zVLxyfn98EsU_UrUwzIOONonSsYeaQftrbnON6hms',
  catalogo: '19Q_fas81RbIT0eXaY7AgnbWXS-H-f_EvUSYBiPv7feU'
};
var PRODUCTOS = 50;

function onOpen() {
  SpreadsheetApp.getUi().createMenu('404 Growth')
    .addItem('Crear Drive de cliente (fila seleccionada)', 'crearDrive')
    .addToUi();
}

function crearDrive() {
  var ui = SpreadsheetApp.getUi();
  var sh = SpreadsheetApp.getActiveSheet();
  var r = sh.getActiveRange().getRow();
  if (r < 3) { ui.alert('Selecciona la fila del cliente (desde la fila 3).'); return; }
  var tienda = String(sh.getRange(r, 1).getValue()).trim();
  var correo = String(sh.getRange(r, 2).getValue()).trim();
  var hecho = String(sh.getRange(r, 4).getValue()).trim();
  if (!tienda) { ui.alert('Falta el nombre de la tienda en la columna A.'); return; }
  if (hecho) { ui.alert('Este cliente ya tiene su Drive: ' + hecho); return; }
  if (correo && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(correo)) { ui.alert('El correo no parece válido: ' + correo); return; }
  var ok = ui.alert('Crear Drive', 'Se va a crear «' + tienda + ' · 404 Growth»' + (correo ? ' y se compartirá con ' + correo : ' (sin compartir: no hay correo)') + '. ¿Seguimos?', ui.ButtonSet.YES_NO);
  if (ok !== ui.Button.YES) return;
  sh.getRange(r, 3).setValue('Creando…'); SpreadsheetApp.flush();

  var raiz = DriveApp.createFolder(tienda + ' · 404 Growth');
  raiz.createFolder('1 · Logo y marca');
  var prod = raiz.createFolder('2 · Productos');
  raiz.createFolder('3 · Fotos de la tienda y ambiente');
  raiz.createFolder('4 · Otros documentos');
  var ids = [];
  for (var k = 1; k <= PRODUCTOS; k++) ids.push(prod.createFolder('Producto ' + (k < 10 ? '0' + k : k)).getId());

  // Guía
  var g = DriveApp.getFileById(PLANTILLA.guia).makeCopy('Empieza aquí · Cómo rellenar este Drive', raiz);
  var doc = DocumentApp.openById(g.getId());
  doc.getBody().replaceText('vuestra tienda', tienda);
  doc.saveAndClose();

  // Catálogo enlazado a sus carpetas
  var c = DriveApp.getFileById(PLANTILLA.catalogo).makeCopy('Catálogo de productos', raiz);
  var ss = SpreadsheetApp.openById(c.getId());
  var cat = ss.getSheetByName('Catálogo');
  cat.getRange('A1').setValue('Catálogo de productos · ' + tienda);
  // Enlaces como texto enlazado (no fórmula): una fórmula con «,» da #ERROR! en hojas en español.
  var f = [];
  for (var i = 0; i < PRODUCTOS; i++) {
    var n = (i + 1 < 10 ? '0' : '') + (i + 1);
    f.push([SpreadsheetApp.newRichTextValue().setText(n)
      .setLinkUrl('https://drive.google.com/drive/folders/' + ids[i]).build()]);
  }
  var rng = cat.getRange(6, 1, PRODUCTOS, 1);
  rng.clearContent().setNumberFormat('@').setRichTextValues(f);

  if (correo) raiz.addEditor(correo);   // le llega el aviso de Google con el enlace
  sh.getRange(r, 3).setValue(correo ? 'Compartido' : 'Creado (sin compartir)');
  sh.getRange(r, 4).setValue(raiz.getUrl());
  sh.getRange(r, 5).setValue(new Date());
  ui.alert('Listo', '«' + tienda + ' · 404 Growth» creado' + (correo ? ' y compartido con ' + correo : '') + '.\n\n' + raiz.getUrl(), ui.ButtonSet.OK);
}
