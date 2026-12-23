"""Guiones de la serie «100 días solo» → PDF A5 (python3 gen.py <salida.pdf>). Un guion por página."""
import sys,re,html
from playwright.sync_api import sync_playwright
G=[
("Reel de arranque · Día 1","Una sola persona",
"""Tengo 24 años y una empresa en la que trabaja una sola persona. Yo.
Vendo, diseño, monto las tiendas, contesto a los clientes y grabo esto.
Lo lógico es pensar que así no se puede crecer.
Igual es verdad. Vamos a comprobarlo.
Cien días. Quiero abrir **[N]** tiendas online yo solo. Sin contratar a nadie.
Cada semana te enseño un día entero: lo que hago, lo que me sale mal y lo que me salva.
Si lo consigo, vas a saber cómo. Y si no lo consigo, vas a saber por qué.
Día uno. Empezamos.""",
[("Tuyo","tu mesa antes de encender nada; las manos en el teclado; tú solo en la habitación, plano abierto"),("IA","una oficina con cinco sillas vacías que se apagan una a una, al decir «vendo, diseño, monto…»")]),
("Valor 1","252 propuestas",
"""En noviembre mandé 252 propuestas en diecisiete días. A gente que no me conocía de nada.
Más de la mitad ni las abrió.
Te lo cuento porque tú has mandado diez mensajes, no te ha contestado nadie y ya has decidido que tu idea no funciona.
Diez mensajes no son una prueba. Son una mañana.
Tu negocio no está fallando. Es que todavía no ha empezado.
Antes de cambiar de idea, de nombre o de web, haz una lista de cien personas. Cien nombres. Escríbeles a todas.
Y cuando llegues a la cien, entonces decides.
¿Por qué número vas tú?""",
[("Tuyo","tú escribiendo mensajes en el móvil; la lista de envíos con los nombres tapados"),("IA","cientos de sobres cayendo en un buzón; la mitad se queda sin abrir")]),
("Valor 2","El logo",
"""¿Cuántos clientes te ha traído tu logo?
Piénsalo. Llevas semanas con el nombre, los colores, la web. Y te sientes ocupado.
Pero nadie te ha comprado, porque nadie sabe que existes.
El logo es cómodo. No te puede decir que no. Una persona sí. Por eso lo vas dejando.
Haz esto hoy: cierra el diseño y escribe a cinco personas que tengan el problema que tú resuelves.
No les vendas nada. Pregúntales cómo lo solucionan ahora y qué es lo que más les molesta.
Con cinco respuestas sabes más de tu negocio que con cinco logos.
El logo puede esperar. Ellos no.""",
[("Tuyo","tú cerrando el portátil de golpe al decir «cierra el diseño»"),("IA","una tienda preciosa, recién pintada, en mitad de un desierto. Sin nadie")]),
("Valor 3","La palabra",
"""Hay una palabra que está matando tu negocio. Y la dices tú.
Te preguntan a quién vendes y contestas: a todos.
Si le hablas a todos, nadie siente que le hablas a él.
Mira la diferencia. «Hago páginas web.» O esta: «Monto tiendas online a tiendas de ropa que hoy venden por WhatsApp.»
La segunda deja fuera a casi todo el mundo. Y justo por eso la dueña de una tienda de ropa levanta la mano.
Completa esta frase: ayudo a quién, a conseguir qué, sin lo que más odia.
Si no te sale en diez segundos, ese es tu problema. No el algoritmo.""",
[("Tuyo","tú hablando; ningún corte hasta «mira la diferencia»"),("IA","una plaza llena de gente de espaldas; una sola mujer se gira y mira a cámara")]),
("Valor 4","¿Te interesa?",
"""Deja de preguntar «¿te interesa?». Es la pregunta más fácil del mundo para contestar que no.
Yo hago otra cosa. Cuando quiero trabajar con una tienda, no le cuento lo que hago.
Le mando su tienda online ya dibujada. Con sus productos y con su nombre.
No tiene que imaginarse nada. Solo mirar.
¿Se tarda más? Sí. ¿Me dicen que no? Muchísimas veces. Pero quien contesta ya ha visto lo que compra.
Elige a una sola persona a la que quieras vender. Hazle una parte del trabajo antes de que te la pida.
Y mándasela hoy. Sin preguntarle si le interesa.""",
[("Tuyo","tu pantalla montando una propuesta, con una tienda de ejemplo, nunca la de un cliente"),("IA","un plano de arquitecto en papel que se levanta y se convierte en una tienda")]),
("Valor 5","El día doce",
"""¿Cuántos negocios has empezado este año?
Una tienda en enero. Una agencia en marzo. En junio, un canal de YouTube.
Y cada vez que uno se pone difícil, aparece otro que parece más fácil.
No es que no encuentres el bueno. Es que te vas siempre en el mismo punto: cuando deja de ser divertido.
Ahí empieza el trabajo de verdad.
Noventa días. Un tipo de cliente, una oferta y un solo sitio para encontrarlo.
Las ideas nuevas van a una nota, y esa nota se abre el día noventa y uno.
Vas a querer abrirla el día doce. Ese día decide si tienes un negocio o una colección.""",
[("Tuyo","tú tachando un día en un calendario de papel"),("IA","una fila de casas a medio construir, todas paradas en la misma altura")]),
("Valor 6","Lo que no le doy a la IA",
"""La IA no te va a montar un negocio. Y te lo dice uno que la usa todos los días.
La uso para lo que se repite: borradores, imágenes, código, ordenar información.
Pero hay tres cosas que no le doy. Decidir a quién vendo. Hablar con esa persona. Y dar la cara cuando algo sale mal.
Eso es el negocio. El resto son tareas.
Casi todos lo hacen al revés: le piden a la IA la idea y se quedan ellos con las tareas.
Escribe todo lo que hiciste ayer. Marca lo que se repite. Eso es para la IA.
Lo que queda sin marcar es por lo que te pagan.""",
[("Tuyo","la lista de ayer en papel, y tú marcando líneas con un bolígrafo"),("IA","unas manos mecánicas ordenando papeles; una silla vacía delante de un cliente")]),
]
L=[("Vídeo largo · Día 1","Un día entero llevando una empresa yo solo","10–12 minutos, para YouTube. De aquí salen tres reels.",[
("0:00","Gancho","El peor momento del día, sin explicar cómo acaba. «Son las **[hora]** y esto todavía no funciona.» Corte."),
("0:20","El objetivo de hoy","Una sola cosa que se pueda contestar con sí o no. «Hoy esta tienda se queda lista. Si no, no cierro el portátil.»"),
("1:00","La mañana","Levantarte, café, mesa. Mientras se ve, cuentas qué va primero y por qué. Una frase, no una rutina."),
("2:30","Primer bloque","Tú trabajando, pantalla y manos. Explica una decisión de verdad que hayas tomado hoy."),
("5:00","Lo que se tuerce","Grábalo cuando pase, aunque estés de mala leche. Es lo que más engancha."),
("7:00","Comer, moverte, volver","Paseo o gimnasio. Aquí va la reflexión del día, hablando mientras andas."),
("8:30","El último empujón","Ya de noche. Se resuelve o no se resuelve. Vuelve al gancho del principio."),
("10:30","Cierre","«Día uno. Tiendas abiertas: **[X]** de **[N]**. Mañana, otra vez.»")]),
("Vídeo largo · Día 8","Me han dicho que no todo el día","Mismo esquema, otro tema: un día solo de buscar clientes.",[
("0:00","Gancho","«Hoy voy a escribir a **[30]** tiendas. Quiero ver cuántas me contestan antes de que se haga de noche.»"),
("0:30","La lista","Cómo eliges a quién escribir. Nombres tapados."),
("2:00","Contador en pantalla","Enviados, abiertos, contestados. Sube durante todo el vídeo: por eso se quedan hasta el final."),
("4:00","El primer no","Lo lees, tapando quién es, y dices qué harías distinto."),
("6:00","Una propuesta por dentro","Haces una con la cámara puesta. Es la parte de más valor."),
("8:30","El recuento","Los números de verdad, aunque sean malos."),
("10:00","Cierre","Qué cambias mañana por lo que has visto hoy. Y el contador de tiendas.")])]
CAL=[("1","Reel de arranque. Grabas el día entero"),("2","Valor 1 · 252 propuestas"),("3","Largo del Día 1 y su primer trozo"),("4","Valor 2 · El logo"),("5","Trozo: lo que se tuerce"),("6","Valor 3 · La palabra"),("7","Trozo: la reflexión andando"),("8","Valor 4 · ¿Te interesa? Grabas el día entero"),("9","Historias: qué quieren ver"),("10","Largo del Día 8 y su primer trozo"),("11","Valor 5 · El día doce"),("12","Trozo: el primer no"),("13","Valor 6 · Lo que no le doy a la IA"),("14","Trozo: el recuento")]
b=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(s,quote=False))
P=['''<section class="t"><h1>100 días.<br>Una empresa.<br>Solo yo.</h1><p>La serie, sin hablar de dinero.</p><p class="g">El objetivo se cuenta en tiendas abiertas, no en euros. Se entiende igual y cualquiera puede comprobarlo.</p></section>''',
'''<section><h2>Tres tipos de vídeo</h2>
<h3>El día entero</h3><p>Uno a la semana, de 10 a 12 minutos. Todo real, sin IA.</p>
<h3>Trozos del día</h3><p>Tres reels a la semana, sacados del largo. No grabas nada más.</p>
<h3>Valor</h3><p>Tres reels a la semana, de 30 a 40 segundos. Tú a cámara con tu base, y uno o dos planos de IA para que la idea se vea.</p>
<h2 class="s">Qué enseñas y qué no</h2>
<p><b>Sí:</b> horas, tiendas abiertas, propuestas enviadas, noes, errores.</p>
<p><b>No:</b> ingresos, facturas, el banco, compras, restaurantes, viajes ni coches. Tampoco nombres de clientes sin su permiso.</p>
<p><b>Nunca digas que empiezas de cero.</b> Ya tienes empresa y clientes. No contar las cifras está bien; decir algo que no es verdad te lo sacarán cuando vendas.</p></section>''',
'<section><h2>Las dos primeras semanas</h2><table>'+''.join(f'<tr><td>{d}</td><td>{html.escape(t)}</td></tr>' for d,t in CAL)+'</table><p class="g">Si arrancas el 1 de enero, el día 100 cae el 10 de abril. La lista de espera del infoproducto la abriría en la tercera semana.</p></section>']
for k,t,x,pl in G:
  n=len(re.findall(r'\w+',x));print(t,n,'palabras ~',round(n/3.1),'s')
  P.append(f'<section><p class="k">{k}</p><h2>{html.escape(t)}</h2><div class="x">'+''.join(f'<p>{b(l)}</p>' for l in x.split('\n'))+'</div><div class="pl">'+''.join(f'<p><b>{a}:</b> {html.escape(c)}.</p>' for a,c in pl)+'</div></section>')
for k,t,s,r in L:
  P.append(f'<section class="l"><p class="k">{k}</p><h2>{html.escape(t)}</h2><p class="g">{s}</p><table>'+''.join(f'<tr><td>{a}</td><td><b>{q}.</b> {b(c)}</td></tr>' for a,q,c in r)+'</table></section>')
F='/usr/share/fonts/opentype/inter/';ff=''.join(f"@font-face{{font-family:I;font-weight:{w};src:url('file://{F}{n}.otf')}}" for w,n in((400,'Inter-Regular'),(600,'Inter-SemiBold'),(800,'InterDisplay-ExtraBold')))
H=f'''<!doctype html><meta charset=utf8><style>{ff}@page{{size:148mm 210mm;margin:0}}*{{margin:0;box-sizing:border-box}}body{{font:400 11pt/1.5 I;color:#111;letter-spacing:-.005em}}
section{{width:148mm;height:210mm;padding:15mm 14mm 12mm;page-break-after:always;overflow:hidden;display:flex;flex-direction:column}}section:last-child{{page-break-after:auto}}
h1{{font:800 38pt/1.02 I;letter-spacing:-.035em;margin-bottom:9mm}}h2{{font:800 21pt/1.1 I;letter-spacing:-.025em;margin-bottom:6mm}}h2.s{{margin-top:7mm;margin-bottom:4mm}}h3{{font:600 12pt/1.3 I;margin-top:3mm}}b{{font-weight:600}}
p+p{{margin-top:2.4mm}}.g,.k{{color:#6b6b6b}}.k{{margin-bottom:1.5mm}}h2+.g{{margin:-3mm 0 5mm}}.t{{justify-content:center}}.x p{{font-size:13pt;line-height:1.4}}.x p+p{{margin-top:2.5mm}}
.pl{{margin-top:auto;padding-top:6mm;font-size:9.5pt;line-height:1.45;color:#555}}.pl p+p{{margin-top:1.5mm}}
table{{border-collapse:collapse;margin-bottom:6mm}}td{{vertical-align:top;padding:1.7mm 0}}td:first-child{{width:13mm;font-weight:600;font-variant-numeric:tabular-nums}}.l td{{font-size:10.4pt;line-height:1.42;padding:1.6mm 0}}</style>{''.join(P)}'''
open('/tmp/g.html','w').write(H)
with sync_playwright() as p:
  B=p.chromium.launch();g=B.new_page();g.goto('file:///tmp/g.html');g.wait_for_timeout(400)
  print('se salen:',g.evaluate("[...document.querySelectorAll('section')].map((s,i)=>[i+1,s.scrollHeight-s.clientHeight]).filter(x=>x[1]>0)"))
  g.pdf(path=sys.argv[1],prefer_css_page_size=True,print_background=True);B.close()
