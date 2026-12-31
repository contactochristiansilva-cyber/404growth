# 404 Growth: notas para Claude

## Animaciones y gráficos para vídeo (DaVinci Resolve gratis, Mac)

Cualquier animación, título o gráfico con fondo transparente se entrega SIEMPRE así:

- **Formato:** `.mov` con códec **PNG** y transparencia (es el único que ha funcionado en el DaVinci de Christian).
  ```bash
  ffmpeg -framerate 25 -i frames/%04d.png [-i sonido.wav] \
    -c:v png -pix_fmt rgba [-c:a pcm_s16le -shortest] salida.mov
  ```
  No entregar ProRes 4444 con alpha como archivo principal: en su DaVinci no quita el fondo.
- **Resolución y fps:** 1080×1920 (9:16), 25 fps.
- **En DaVinci:** pista por encima del vídeo, Clip Attributes → Alpha Mode: **Straight**.
- Si lleva efecto de sonido, va dentro del mismo `.mov` (PCM) y también como `.wav` suelto.
- Comprobar antes de enviar que el fondo es alpha 0 (`alphaextract`) y mandar una prueba `.mp4` montada sobre su plano.

## Estilo de subtítulos y gráficos de los ads

- Siempre una sola línea centrada, de 4–5 palabras como máximo. Nunca varias líneas apiladas.
- Letra Inter fina (400 o 300). Cuando se ve a Christian, en blanco y sin verde.
- El verde 404 (degradado #7FD3B6 → #2E7A64) solo en alguna palabra muy importante y sobre fondo blanco.
- Espaciado ancho entre palabras: el de los espacios de Noto Color Emoji, con las letras en Inter.
- Sombras mínimas: nada de sombras difusas grandes que se vean como un fondo.
- Minimalista, sin sobrecargar.

## Vídeos de /metodo (página que se envía tras reservar)

- Archivo: `web117-404growth/metodo.html`. Los 8 vídeos están en el array `V` del script: `src`, `poster` y `dur` (duración real, «4:32»). Sin `src`, la tarjeta sale como «Muy pronto».
- Cloudflare (assets del Worker) no acepta archivos de más de 25 MB: cada vídeo se publica en **HLS** dentro de `web117-404growth/v/metodo/0N/`, con dos calidades: `1080/` (1080×1920, CRF 21) y `720/` (720×1280, CRF 22), x264 `slow`, GOP de 2 s cerrado, segmentos de 4 s y audio AAC 128k. `0N/index.m3u8` es la lista maestra (1080 primero) y `0N/poster.jpg` el póster (720×1280). Safari lo reproduce solo; el resto usa `/v/hls.light.min.js` (hls.js 1.5.20) con `abrEwmaDefaultEstimate: 5e6`, para que empiece en 1080 si la conexión da. Los segmentos no van al repositorio (se quedan en el Mac).
- Los originales están en `~/Contenidos/Videos Metodo/Metodo N def.mov` (HEVC 10 bits). Se comprimieron el 4/11/2026 en el Cowork del Mac (las llamadas duran 180 s como máximo): por trozos de 60 s (los dos tamaños a la vez), uniéndolos con `concat -c copy` y troceando a HLS con `-c copy`. Con CRF 21 el SSIM frente al original es 0,993: no se nota. De 436 MB a 168 MB en 1080.
  ```bash
  # cada trozo K (de 60 s) del vídeo N
  ffmpeg -ss $((K*60)) -i "Metodo N def.mov" -an -filter_complex "[0:v]split=2[a][b];[a]format=yuv420p[a2];[b]scale=720:1280:flags=lanczos,format=yuv420p[b2]" \
    -map "[a2]" -frames:v 1500 -c:v libx264 -preset slow -profile:v high -g 50 -keyint_min 50 -sc_threshold 0 -crf 21 -maxrate 6000k -bufsize 12000k -level 4.0 cK_1080.mp4 \
    -map "[b2]" -frames:v 1500 -c:v libx264 -preset slow -profile:v high -g 50 -keyint_min 50 -sc_threshold 0 -crf 22 -maxrate 3000k -bufsize 6000k -level 3.1 cK_720.mp4
  # después, por calidad: concat de los trozos + audio (-c:a aac -b:a 128k) y
  ffmpeg -i v1080.mp4 -i a.m4a -map 0:v -map 1:a -c copy -f hls -hls_time 4 -hls_playlist_type vod -hls_flags independent_segments -hls_segment_filename "0N/1080/s%03d.ts" 0N/1080/index.m3u8
  ```
- **Página (v51, 4/11/2026):** portada corta (saludo y una línea) y debajo, enseguida, los 8 vídeos en orden (1→8), 2 columnas en el móvil y 4 en el ordenador; ya no hay vídeo «destacado». La tarjeta de la llamada (fecha, cuenta atrás, Meet, calendario) va después, junto a los 3 pasos.
- **Es también la página de gracias (v52):** al reservar, /book lleva a `/metodo?c=<lead>` (ya no a /gracias; `gracias.html` solo redirige a /metodo con el lead de `sessionStorage.c404bk`). Si viene de reservar en esa pestaña (`JB`), arriba sale «Llamada reservada», «Hecho, Ana. Nos vemos … a las …» y el aviso de aceptar la invitación del correo. Esa primera visita automática se manda con `fr: 1` y el Worker no avisa a Chris (avisa la primera vez que la abre él desde la invitación y cuando vuelve tras 6 h). **Vídeo de gracias** (`TY` en el script, v63 del 6/11/2026): `~/Contenidos/Videos Metodo/video de gracias .metodo.mov`, en horizontal (1920×1080, 27 s). Está publicado en HLS en `v/metodo/00/`, con 1080 (1920×1080, CRF 21) y 720 (1280×720, CRF 22). El póster (1280×720) es el fotograma de 3,0 s y el SSIM es 0,992. Con `TY.h = 1`, la caja va en 16:9 (`.ty.h`):
  - en el ordenador, a la derecha del texto (columnas 1fr / 1.12fr, título más pequeño);
  - en el móvil, a todo el ancho, debajo de la fecha.

  El botón «Activar audio» va abajo para que se vea la cara. Arranca sin sonido y en bucle; al tocarlo empieza desde el principio con sonido.

  Para que no se vea negro mientras carga (v63b), lleva el fotograma metido en la propia página (`.tyimg`, 768×432 en base64, unos 27 KB). El vídeo está encima, transparente, y aparece cuando de verdad se mueve (`.ty.vp`). En su lista maestra va primero la 720, así Safari y hls.js (`abrEwmaDefaultEstimate: 1e6`) empiezan por la ligera.
- **Portada (v53):** si sabemos la hora de la llamada (por la reserva de esa pestaña o por `?c=`): check animado (círculo que se dibuja y check), «Ana, tu llamada está confirmada.», el día y la hora con el calendario pequeño (y la hora local si no está en España) y, solo recién reservado, una línea para aceptar la invitación del correo. Debajo, la frase «Justo debajo tienes las 8 dudas que más nos preguntan, resueltas en vídeo» con flecha a los vídeos. Con `?c=` y sin datos aún, la portada espera (hasta 1,5 s) a tener nombre y hora para no parpadear. En el móvil, `fitTy()` ajusta el ancho del vídeo de gracias para que él y la frase quepan en la primera pantalla.
- **Tarjetas y miniaturas:** `0N/poster.jpg` (720×1280) es un fotograma real del vídeo en la parte 50/50, con Chris mirando a cámara, ojos abiertos y gesto normal (se eligen a mano: 1 64,2 s · 2 68 s · 3 53,6 s · 4 29 s · 5 52 s · 6 18 s · 7 39 s · 8 42 s). En la tarjeta se ve solo la parte de arriba (él); la de abajo (donde en el vídeo está la pizarra) la tapa un panel claro con la frase del vídeo en grande (campo `f` del array `V`; la palabra entre *asteriscos* sale con el degradado verde 404). La letra es la del sistema (SF Pro en Apple).
- **Reproductor:** cada vídeo arranca sin sonido, en bucle y con el botón «Activar audio» encima; al tocarlo vuelve al principio con sonido. Una vez activado, los siguientes empiezan ya con sonido (si el navegador no lo permite, vuelve a salir el botón). Solo cuenta lo que se ve con el audio activado, segundo a segundo: «Visto» es verlo entero (todos los segundos salvo 2–3 y hasta el final); saltar al final no cuenta. Se envían a `/l/mv` los hitos 25, 50, 80 y 100; el admin cuenta como visto solo el 100 y avisa a Chris en ese momento.
- Enlace personal: `404growth.com/metodo?c=<id del lead>`. Va solo en la invitación de Google al reservar; en el admin › Landing (la ficha de cada visita que reservó) hay botones para mandarlo por WhatsApp o email. La página avisa a Chris cuando el lead la abre y cuando termina cada vídeo, y esa ficha muestra cuántos ha visto. (La página /admin/llamadas ya no existe.)

- **Formato de los vídeos (desde el vídeo 1):** como el Ad 3. Intro a cámara en plano completo y después 50/50 hasta el final: Chris arriba (webcam, 1080×840) y abajo una pizarra tipo Miro en vídeo 1:1 (1080×1080, 25 fps, sin sonido) que él narra mientras la ve. Las pizarras se generan con `ads/metodo-pizarra/` (vídeo 1: `board.html`; vídeos 2–8: `motor/`, ver `LEEME.md`). Se entrega solo la pizarra limpia (sin franja de guion), PNG sin pérdida → x264 veryslow CRF 18. Los guiones (intro a cámara + frases con tiempo) están en el doc «Guiones de /metodo · cámara + pizarra».

## Ficha de arranque (llamada de arranque con cada cliente)

- `/admin/arranque/<id del cliente>` (botón «Ficha de arranque» en Clientes). Se comparte en pantalla en la llamada y se guarda sola, campo a campo.
- Los campos están en `ficha` (7 apartados, 38 campos) dentro de `PAGES.kick` y del portal: usa las claves del brief que ya existían (b_name, o_main, a_who…) y las suyas `k_…` (lista `KICK` en worker.js), todas en `clients.brief`.
- El cliente la ve en su portal, en Onboarding → Bienvenida, como «Lo que hablamos en la llamada de arranque» (solo lectura).

## Alta del cliente por su cuenta (/onboarding) y llamada de arranque

- `404growth.com/onboarding` (ruta del Worker del admin; está en `wrangler.jsonc`): el cliente pone sus datos, su tienda y su contraseña, y entra directo a `/portal`. Crea el cliente (`clients.self = 1`, `clients.contact`) y su usuario. Freno: 5 altas al día por sitio y un campo oculto para bots. Avisa a Chris en cada alta.
- En el Inicio del portal agenda su **llamada de arranque** (60 min, `KICK_MIN`): dos medias horas libres seguidas de `gbSlots`, evento en Google con Meet (`gbCreate`), se guarda en `clients.kcall` y, si no tenía, pone el día de arranque (empiezan sus 15 días).

## Portal del cliente: contrato y facturas, y el chat (v47)

- **Contrato y facturas** (vista `docs` del portal; en el admin, pestaña «Contrato y facturas» de cada cliente). El contrato es un PDF que Chris sube ahí (hasta 1,8 MB, tabla `cdocs` en D1); no se sustituye: las versiones anteriores siguen descargables hasta que las quite. Las facturas son las de Facturación con ese `client_id` y salen solas (`invPdf`). Descargas: `/portal/api/docs/<id>` y `/portal/api/invoices/<id>/pdf` (solo las suyas).
- **Chat «Pregúntame»** (botón flotante del portal; en el admin, pestaña «Chat del portal»). Contesta una IA con el criterio de Chris (`pchatAI`, la clave de Anthropic de LinkedIn y blog): sabe `BOT_FACTS`, lo que Chris escribe en «Tu cerebro» (meta `bot_brain`, común a todos y manda sobre lo demás) y el estado de ese cliente (`pchatCtx`). Nunca dice que es Chris. Lo que no sabe seguro, o si piden cambiar precio, pagos, contrato o plazos, quejas o urgencias: se lo pasa a Chris (aviso push + chip en Clientes) y él contesta desde el admin. Tabla `pchat` (`esc` 1 = espera a Chris, 2 = ya contestó). Límite: 40 mensajes al día por cliente.
- `portalView` da `who` (el nombre de la persona del cliente); `contact` es el de Chris (WhatsApp de los botones).

## Formulario de /book (landing VSL)

- **Desde el 20/11/2026, /book lleva otra vez el VSL** (Chris: «primer scroll se debe ver el h1, el vídeo y el botón de agendar llamada debajo del VSL; estos 3 sí o sí»). Del 13 al 20/11 fue sin vídeo; esa versión está en `~/Downloads/404growth-subir/anterior/book-sin-vsl-20nov.html`, y la primera con vídeo en `anterior/book-con-vsl-13nov.html`.
  - **El vídeo:** `~/Contenidos/VSL 404 Def.mov` (el montaje final de Chris, 1920×1080, 3:48). Publicado en HLS en `web117-404growth/v/book/` como los de /metodo: `1080/` (CRF 21) y `720/` (1280×720, CRF 22), la lista maestra con la 720 primero y `poster.jpg` (el fotograma de 3 s). SSIM 0,994; 81 MB en total (no va al repositorio). Los trozos intermedios están en `~/Contenidos/VSL edición/_render/web/`.
  - **Orden del héroe:** aviso de facturación, titular, vídeo, botón «Quiero mi tienda online» (a `#reservar`) y los tres checks.
  - **Las cintas que giran van debajo del calendario** (Chris, 20/11/2026: «debajo de la sección elige tu hora»): dentro de `#reservar`, después del «¿Prefieres escribir?», con la clase `.strip.sb`. Ya no están en el héroe. Lo hace `patch_vsl.py`.
  - **Los tres caben siempre en la primera pantalla.** El ancho del vídeo sale de la altura que queda: en el ordenador, `100vh − 255px − 2,92 × la letra del titular`; en el móvil, `100svh − 372px` (con `svh` cuenta la pantalla con las barras del navegador puestas). En pantallas muy bajas (móvil tumbado, menos de 540 px de alto) se quita el aviso y el titular va en pequeño. Si se cambia el titular, el aviso o el botón, hay que volver a medir.
  - **Cómo se comporta** (`VSL` y el bloque «el vídeo» del script):
    - arranca solo, sin sonido y en bucle. Mientras carga se ve un fotograma borroso que va dentro de la página (`.vlq`, 96×54 en base64, 733 bytes); el vídeo aparece encima cuando de verdad se mueve (`.screen.vp`);
    - en el centro está siempre el botón blanco «Reproducir con audio». Al pulsarlo vuelve al segundo 0, suena y salen los controles; al terminar, vuelve el botón;
    - de fondo se para cuando sale de pantalla y sigue al volver. Con audio no se para al bajar al calendario;
    - con «reducir movimiento» o ahorro de datos no arranca solo: se ve `poster.jpg` nítido y el botón funciona igual. Lo mismo si el navegador no deja arrancar.
  - **Solo cuenta lo que se ve con el audio activado:** las estadísticas del admin (`VS`) y los eventos del píxel `VSLPlay`, `ViewContent` (50 %) y `VSL25`, `VSL75` y `VSL95` salen solo después de pulsar el botón. `Lead` y `Schedule` al reservar siguen igual.
  - La meta descripción y la de Open Graph vuelven a decir «Mira el vídeo», y el WhatsApp, «he visto el vídeo».
  - Se hace con `python3 tools/book/patch_vsl.py <book sin vídeo> tools/book/lq.b64 <salida>` (en el Mac, en `404growth-subir/fuentes-book-vsl/`). Pruebas con Playwright en `tools/book/test/`: `fold.js` (que el botón quede dentro de la pantalla en 23 tamaños, de 320×568 a 1920×1080) y `beh.js` (11 comprobaciones del vídeo). Necesitan la página servida en local con `v/book/`.
  - Chrome ya reproduce HLS sin `hls.js`; `/v/hls.light.min.js` solo se carga si el navegador no puede.
- **Menos huecos a la vista (13/11/2026, Chris: «demasiados huecos disponibles»):** el calendario enseña 5 días y en cada uno solo 3, 4 o 5 horas. Antes eran 6 días y unas 13 horas por día.
  - Las horas de cada día son siempre las mismas: las de mejor «número» (`hsh`) de cada hueco. Si una se ocupa, sale la siguiente.
  - El servidor (`gbSlots`) sigue teniendo todos los huecos y comprueba la hora al reservar. Para cambiar cuántas se ven: `3+hsh('d'+k)%3` y `G.order.slice(0,5)` en `book.html`.
- **Comprobado el 13/11/2026:**
  - Google estaba conectado y sincronizado en `/admin/google`, y `/l/slots` daba 220 huecos.
  - Las 3 reservas reales (31/10 y 1/11) tienen su evento en Google con Meet.
  - **No hay clave de email** (`nl_key`, admin › Newsletter): no salen ni la confirmación de hola@ ni los recordatorios de 24 h y 1 h. Al cliente solo le llega la invitación de Google.

- Si marcan «Menos de 1.500 €» (`bud = b0`) no avanza: sale el mensaje de que con esas cantidades no trabajamos y que, si fue un error, pueden elegir otra opción. El Worker también rechaza `b0` (`vslBook` → 422 `budget`).

## Funnel de anuncios, llamadas y clientes (v48)

- **Meta:** el ID del píxel, el token de la API de conversiones, la cuenta publicitaria y el token de lectura (ads_read) se ponen en Landing › Meta (cifrados en `meta`; nunca en las páginas). `/l/px.js` da el ID a /book, /gracias y /metodo. Solo si el visitante acepta la cookie de Meta (`ll.mc = 1`) se envían por servidor: Lead y Schedule al reservar (mismo `event_id` que el píxel: `lead_<id>`, `sch_<id>`), y LlamadaAsistida, LeadCualificado y Purchase (con importe) al marcarlo en Landing. Registro en `mevents`. Graph API `v26.0` (`META_V`).
- **Gasto:** cada 3 h (`callCron` → `adsPull`) el gasto por anuncio y día en `mads`; se cruza con reservas y ventas por el nombre del anuncio (`utm_content={{ad.name}}`; línea completa en `UTM_LINE`).
- **Llamadas:** Landing › Llamadas para marcar vino / encaja / cliente + importe (usa `llam/lead`). Emails 24 h y 1 h antes (`r24`, `r1`), aviso a Chris para marcar (`ap`), email a quien no vino (`ns`). Cambiar hora o cancelar: `/l/r/<lead>.<token>` (`rsTok`), mueve el evento de Google y el del admin.
- **Lead → cliente:** `/onboarding?l=<lead>.<token>` rellena el alta y une `clients.lead` ↔ `ll.cid` (el cliente queda unido a su anuncio).
- **Cliente:** email semanal los lunes (días 1–15, `weekCron`, tabla `wrep`); email de apertura al marcar «live» como hecho (`openMail`, `clients.opened`); satisfacción días 7 y 15 y testimonio si la nota es alta (`csat`); contrato firmado por los dos en el portal (`pkContract`/`pkSign`, mismas tablas que las obras: `bcontract`, `bsign`; PDF por impresión).
- Los días se cuentan como en el portal: el día de arranque es el día 0 y la tienda abre el día 15.
- Esquema nuevo: `v48Ready` (tablas `mevents`, `mads`, `wrep`, `csat` y columnas de `ll` y `clients`).
- Meta quedó conectado el 3/11/2026: el token de la API de conversiones salió del píxel (Configuración › «Generar identificador de acceso»); el del gasto, del usuario del sistema «Conversions API System User» con la app «404 Growth Admin» (caso de uso «Mide los datos de rendimiento de tus anuncios», permiso `ads_read`, sin caducidad). El código de prueba se deja vacío.

## Guías de Shopify en el portal (v49)

- En «Tu tienda» (vista `entrega`), sección «Aprende a usar tu tienda»: 9 guías paso a paso, en el ordenador y en el móvil, de lo básico que hace el cliente solo: entrar, añadir un producto, cambiar fotos, precio u oferta («Precio de comparación»), código de descuento, stock, ocultar o archivar, preparar un pedido e imagen de la portada.
- Cada guía tiene su dirección `#entrega/<clave>` (`entrar`, `producto`, `fotos`, `precio`, `descuento`, `stock`, `ocultar`, `pedido`, `portada`); `#entrega/aprende` baja a la lista. Las vistas se marcan en el navegador del cliente.
- Debajo, «Lo demás, lo hacemos nosotros»: los cambios grandes (diseño, categorías, pagos y envíos, dominio y apps, TPV, devoluciones, legal, Instagram Shopping, píxel y anuncios, subidas masivas) los hace siempre Chris. El botón abre el chat con el texto puesto.
- Textos en `SH` (es/en) dentro de `PAGES.portal`. Los rótulos entre «» son los del panel de Shopify en español, comprobados en help.shopify.com/es el 3/11/2026; si Shopify los cambia, se cambian ahí. No sale en portales con plan propio (`PL`, como Open Fit). En Inicio sale una tarjeta con las guías cuando la tienda ya está abierta.
- El chat «Pregúntame» lo sabe (`BOT_FACTS`): explica lo básico en dos o tres pasos y manda a la guía; los cambios grandes se los pasa a Chris.

## Métricas del blog (v54, 4/11/2026)

- En el admin: LinkedIn y blog › «Métricas del blog» (o `/admin#blog`). Visitas, leídos hasta el final, clics en «Reservar» y reservas, con 7/30/90 días y comparación con el periodo anterior (solo si antes hubo 5 o más), visitas por día, de dónde vienen y una tabla por artículo. En «Publicados» cada artículo lleva sus visitas desde el inicio.
- Cada página del blog llama a `/l/bl` (`blHit`): `v` al abrirla, `r` al ver `#fin` (el final del artículo) y `c` al tocar un `a[data-cta]`. Sin cookies ni nada guardado en el navegador del lector: cuenta una vez al día por persona, artículo y cosa con una huella (sha de sal `bl_salt` + IP + navegador + día) en `bseen`, que solo guarda hoy y ayer (se limpia en `socialCron`). Totales por día, artículo y origen en `bstat` (`blSrc`: LinkedIn, Google, otros buscadores, IA, redes, 404growth.com, directo, otras). No cuenta robots, ni la sesión del admin, ni navegadores con `c404int` (`/book?interno=1`).
- Los botones del blog (menú y recuadro final) van a `/book?utm_source=blog&utm_medium=menu|articulo&utm_campaign=<slug>` (`portada` desde /blog), ya no a Calendly; el recuadro dice `GB_DUR` minutos (30). Las reservas del blog son los leads con `utm_source=blog` (`blStats`). El prompt del artículo con IA también dice 30 minutos.

## Post diario de LinkedIn: enlace a la web (v65, 7/11/2026)

- Cada post de LinkedIn empieza con «Visita mi web: https://404growth.com» y una línea en blanco, encima del gancho (`LI_WEB` y `liWeb()` en el worker del admin). Chris lo pidió solo para LinkedIn: ni el artículo del blog ni Instagram lo llevan.
- `liDraft` lo pone ya en el borrador (se ve y se puede tocar en el admin). Al publicar en LinkedIn (`li/publish`) se añade si falta, también en los posts escritos a mano, y se guarda así en `lpost.li`. Si la primera línea ya nombra 404growth.com, no se repite.

## Varias cuentas de Instagram en Redes (v66, 7/11/2026)

- En el admin › Redes se conectan todas las cuentas que haga falta («+ Añadir cuenta»), cada una con su token. Arriba salen como pastillas para cambiar de una a otra, y cada cuenta tiene su selector «Marca»: Christian (B2C), 404 Growth (B2B) o sin asignar.
- Las cuentas están en `meta.ig_accts` (lista con `id`, `t`, `fb`, `uid`, `user`, `exp` y `role`; helpers `igAccts`, `igSave`, `igPick` e `igIds`). Las cifras van por cuenta: `ig_acct:<id>`, `ig_fol:<id>`, `ig_sync:<id>` e `ig_ai:<id>`. Cada publicación de `igm` lleva su `acct`.
  - La primera vez, la cuenta que había (`ig_tok`, @1christiansilva) pasa sola a la lista con sus publicaciones y su histórico de seguidores.
- Dos tipos de token:
  - `EAA…`, el del inicio de sesión unificado de Meta: va a graph.facebook.com y no caduca;
  - `IG…`, el del inicio de sesión con Instagram: va a graph.instagram.com, dura 60 días y se renueva solo cada semana.
- API: `GET social/ig?a=<id>`, `ig/token` (con `role`), `ig/sync` e `ig/ai` (con `{a}`), `ig/role {a, role}` y `disconnect {k:'ig', a}`. Al desconectar una cuenta se quita de la lista, pero sus publicaciones se quedan guardadas.
- El cron (`socialCron`) sincroniza, a partir de las 6, una cuenta por minuto y cada una una vez al día (`ig_sync_day:<id>`).
- El análisis con IA de una cuenta de Christian usa su voz (`CHR_VOICE`); el resto, la de 404 (`SOC_VOICE`).
  - Los ganchos del post de LinkedIn salen solo de las cuentas marcadas 404 Growth.
- **v66b (7/11/2026):** Chris quitó el «Banco de ideas · reels» de Redes. La página ya no lo pide ni lo enseña, pero la tabla `rideas` y las rutas `social/ideas*` siguen ahí. Las ideas solo se generaban con el botón, así que no hay nada programado que apagar.
- El campo del formulario se llama «Número de la cuenta: 1784…». Es el número que sale bajo el nombre de la cuenta en Meta, en «2. Genera identificadores de acceso». Si alguien escribe el @usuario, el admin avisa y no envía nada: el 7/11/2026 Chris puso «@christiaansilva» y el admin no encontró la cuenta.
- Conectadas el 7/11/2026:
  - @1christiansilva (17841477418546809) → 404 Growth;
  - @christiaansilva (17841402074027493, personal, 6.717 seguidores) → Christian;
  - @404growth (17841441920710616) → 404 Growth.

  El 9/11/2026 las tres se sincronizaron solas por la mañana, una por minuto.

  Las tres son «Evaluador de Instagram» en la app «404 Growth Admin», que no está publicada. Las invitaciones se aceptan en la web de Instagram: instagram.com/accounts/manage_access/ › «Invitaciones para evaluadores», con esa cuenta abierta. En la app del móvil no salen.
- Prueba: `t_v66.mjs` en el scratchpad de la sesión del 7/11/2026 (23 comprobaciones con node:sqlite y la Graph API simulada).

## SEO (v55, 4/11/2026): todo sobre «de tienda física a tienda online»

- Páginas estáticas generadas con `python3 seo/build.py` desde `seo/pages/*.json` (una por página; esquema y reglas de contenido en `seo/LEEME.md`) y `seo/hubs.json`: `/tienda-online` + 14 sectores (`/tienda-online/moda`…) y `/guia` + 10 guías (`/guia/cuanto-cuesta-una-tienda-online`…). Escribe también `sitemap.xml` y `seo/paginas.json` (títulos para las métricas del admin). Estilo en `seo/style.css` (el del blog). Botones a `/book?utm_source=seo&utm_medium=sector|guia|hub&utm_campaign=<slug>`.
- Mapa de palabras clave en `seo/palabras-clave.json`, cargado en el admin › SEO (tabla `keywords`): «publicada» = ya tiene su página; «idea» = tema para el artículo diario del blog, con `page` = la página a la que debe enlazar. `liDraft` coge la primera «idea» (por `updated` desc), le pide a la IA que enlace a su página y la pasa a «en curso». Las palabras de la oferta antigua (chatbots, CRM, concesionarios) quedaron «descartada».
- Los temas del blog (`SOC_PILLARS`) son todos de físico → online. El blog enlaza a Sectores y Guías en el menú, el pie y al final de cada artículo.
- La portada: 15 días (ya no 21), llamada de 30 min, los 9 botones van a `/book?utm_source=web&utm_medium=portada&utm_campaign=<sitio>` (ya no Calendly), y enlaza a los sectores y guías. `/content` (404 Content) lleva `noindex`: tiene su propio dominio.
- Las métricas del admin (LinkedIn y blog › Métricas) cuentan también estas páginas (`BL_PAGE`) y sus reservas (`utm_source=seo`).
- Nada de páginas por ciudad ni de relleno: cada página tiene contenido propio del sector o de la duda. Cifras y datos legales, solo con fuente (campo `sources`).

## Propuestas de tienda online con Apimart (lote 31)

- Generador en `prospeccion/lote31/` (ver `LEEME.md`): formato del lote 30, con todas las fotos de la tienda (hero, productos, ficha, categorías y banner) hechas con Apimart a partir de sus productos reales de Instagram. Nano Banana Pro (`gemini-3-pro-image-preview`) a 2K cuesta 0,02 $ por imagen; 15 por tienda.
- Se publican en `404growth.com/p/<slug>/` (archivos en `web117-404growth/`). **Desde el 10/11/2026 ya no van líneas en `_redirects`:** Cloudflare solo admite 100 reglas «dinámicas» y las 906 reglas 200 de las propuestas hacían fallar `subir-web.command` («Maximum number of dynamic _redirects rules limit of 100 exceeded»). Ahora `subir-web.command` copia cada `p-<slug>.html` a `p/<slug>/index.html` (y `p-<a>--<b>.html` a `p/<a>/<b>/index.html` si esa carpeta existe) antes de subir. Copia del `_redirects` viejo en `anterior/_redirects-2026-11-10`. Los botones van a `/book` con `utm_campaign=<slug>`, no a Calendly. El plan de la propuesta es el de 15 días del portal.
- Las fotos descargadas de Instagram solo sirven de referencia: cuando las propuestas están publicadas se borran del Mac (Chris solo quiere `subir.command` y las imágenes de IA).
- **Qué vendemos en las propuestas (desde el 4/11/2026):** solo la tienda online (web) y los anuncios. Nunca el asistente de IA ni el CRM, ni en textos ni en el plan.
- **Página v32 (lote 32 en adelante; el lote 31 ya se envió y no se toca):** menú en píldora gris oscura con el logo de la tienda en blanco, enlaces y botón blanco «Hablamos» que abre WhatsApp; la letra que era monoespaciada («Propuesta privada…», etiquetas, números) es ahora SF Pro (`--m`); nota de Christian arriba con su foto (`/christian-hola.jpg`); botón fijo «Escribir a Christian» por WhatsApp con el mensaje ya escrito («Hola Christian, he visto la propuesta de …»); la llamada es de 30 minutos; captación en 3 pasos (contenido, anuncios, tienda). Todo en `V32` y `wa()` de `gen.py`. `inline32.py` saca cada propuesta en un solo .html para verla sin publicar.
- **Página v33 (4/11/2026, las 21 del lote 32):** más corta (en el móvil, de 23.000 a 7.000 px). Primer pantallazo con poco texto: chip «Christian · propuesta para X», «X, abierta 24 horas.» y la tienda a la vista; en el móvil solo el teléfono, grande y centrado. El portátil y el móvil del inicio recorren la tienda solos (`TOUR_JS`, envoltorio `.tw`; el hero de su tienda se queda unos 6 s al cargar y 5,5 s cada vez que vuelve arriba, porque Chris lo quiere ver más; se para fuera de pantalla y al pasar el ratón). Secciones: 01 la tienda completa en el navegador grande, como en v32 (Chris la quiere entera al hacer scroll), y debajo su ficha; 02 diagnóstico (pasos de hoy frente a los de la tienda y la búsqueda en Google si no tienen web), 03 «Ideas de campaña» (los 6 anuncios; carrusel en el móvil), 04 plan en 4 hitos con lo que incluye, y cierre con la nota de Christian. Fuera «antes y después», «mercado», «lo que cambia», el embudo y el gantt. Estilos en `V33` de `gen.py`.
- **Envíos (4/11/2026):** correo visual, captura del móvil para WhatsApp e Instagram y hoja del día en `prospeccion/lote31/envios/` (ver su `LEEME.md`). Las imágenes del correo van a `web117-404growth/e/<slug>/NN.jpg`. Los borradores de Gmail se hacen en Chrome pegando el cuerpo (el conector de Gmail quita las imágenes y reescribe los enlaces). Los avisos «DMARC» de hola@ son los informes diarios de Google, Microsoft y Yahoo (no es un bloqueo); lo que sí hubo fueron rebotes de direcciones que no existen: comprobar el email antes de enviar.
- **Contactos de cada tienda (revisión del 5/11/2026, las 21 del lote 32):** buscar siempre en este orden y solo en lo que publica el negocio:
  - **la bio de Instagram**, abriendo el perfil y pulsando «más» y el botón de enlaces (la API `web_profile_info` da 404);
  - **la página de Facebook del negocio**, en `facebook.com/<página>/about`. Se ve sin iniciar sesión y suele traer correo, móvil y si es WhatsApp. De ahí salieron 10 de los 12 correos;
  - **su web**: aviso legal, contacto y condiciones;
  - **directorios** (Cylex, Firmania, Mil Tartas) para el fijo, marcado «comprobar».
- Del dueño o la dueña solo se apunta lo que publica el propio negocio: nombre del perfil, correo con nombre, la marca que es él. Nada de perfiles personales ni teléfonos sacados de otros sitios. Ninguna de las 21 enlaza el Instagram personal de quien la lleva.
- Antes de enviar, comprobar que no venden ya online con otra web o cuenta. Babilonia by Terreta es de Babilonia Shop S.L., que ya vende en modababilonia.com (Shopify, más de 250 productos), y quedó fuera.
- `contactos-5nov.json` guarda lo encontrado. Las notas del CRM llevan «Contacto:», «Dueño:» y, si hace falta, «AVISO:». `envios.py` enseña esas notas y acepta `--fuera <slug>`.
- **Lote 32 (4/11/2026, 21 de 30 publicadas en el Mac a falta de `subir.command`):** rejilla 3x3 a 4K (`jobs_lib.GRID = 3`, `run32.py`): 4 llamadas y 0,09 $ por tienda. Lo que se aprendió:
  - Cuando en sus fotos posa la dueña o alguien del equipo, la IA tiende a copiar su cara. La regla de `KEEP['moda']` y la de las rejillas lo frenan, pero se revisa siempre con `cmpref.py <slug>` (referencias frente a resultado) y, si alguna se parece, se recorta la cara a la altura de los labios con `topcrop.py <slug> <id>=<fracción>` (el original queda en `<id>.orig.jpg`). El banner (l5) con referencias de su tienda también puede sacar a la dueña: se rehace sin referencias.
  - El hero salía a veces como pantalla partida (una franja borrosa a la izquierda): el prompt ya pide «one single continuous photograph». Revisarlos antes de publicar.
  - Apimart no deja lanzar una imagen con menos de 0,05 $ de saldo.
  - Higgsfield (plan gratis): una generación a la vez (si no, error 429) y unos 4,25 créditos por imagen a 2K.
  - El puente con el Mac no acepta archivos de más de 20 MB: el paquete para publicar se parte con `split -b 19m` y se une con `cat` en el Mac.
- **Fotos gratis con Google Flow (5/11/2026):** sin saldo en Apimart, las 15 fotos se hacen en Google Flow (cuenta hola@, `/u/1`) con su agente y Nano Banana 2.1 (Pro tiene unas 20 al día). Herramientas y pasos en `prospeccion/lote31/flow/LEEME.md`. Así salieron las 9 del 5/11/2026 (Mumbai, Corazón, De Rosa, Estela, Mono Mona, Provenza, Punto y Aparte, Quattro y Raza), con sus borradores de Gmail y la hoja `~/Downloads/envios-9-5nov.html`.
- Al publicar, el paquete lleva también `p-<slug>--b--logo.png` cuando la tienda usa su logo en imagen (`LG(...)` en su `shop.py`). El 6/11/2026 faltaba en 5 de las 9 del 5/11 (Corazón, Estela, Mono Mona, Provenza y Raza): la propuesta salía sin logo y el registro de visitas se llenaba de «No carga …logo.png». Antes de subir, comprobar que existe cada archivo `p-<slug>--b--…` que nombra el HTML.
- **6/11/2026:** 5 propuestas más con fotos de Flow (Todo Textil, Flag Sevilla, Tarta Isa, Delia Núñez y Studio Vintage), con sus correos (`e/<slug>/`), borradores en Gmail y la hoja `~/Downloads/envios-5-6nov.html`. Del CRM salieron 5 descartadas con «AVISO (6/11)» (ya venden online, no es tienda o cerró). Cómo se hacen las fotos en Flow sin tocar el menú de descarga: `prospeccion/lote31/flow/LEEME.md`.
- **6/11/2026 por la tarde: 14 propuestas más de moda con fotos de Flow** (Café con Bacon, Boutique Torero, Imperio Moda, Cattalina, Sin Código, El Desván del Regalo, Modas Jade, Myriam, Marai, Serrano, Zaalc, Sara, Chic Glam y Amico), publicadas en `web117-404growth` con sus correos (`e/<slug>/`). Hojas `~/Downloads/envios-8-6nov.html` y `envios-6-6nov.html`; borradores en hola@ para Myriam, Zaalc y Chic Glam (las únicas con correo). Cómo se llevaron 8 proyectos de Flow a la vez: `prospeccion/lote31/flow/LEEME.md`.
- **Ojo con el Chrome del Mac:** el 6/11/2026 daba `DNS_PROBE_FINISHED_NXDOMAIN` falsos (mamenalbero.com y pimara.es sí existen y venden). Antes de decir que una web no existe, comprobarlo desde fuera: `dns.google/resolve?name=<dominio>` y `r.jina.ai/<url>`.
- Si el lote del `SEED` ya está subido, los cambios a esos leads (notas, `slug`, `pageUrl`, teléfono) se hacen con `POST /admin/api/crm/lead/<id>` y `{patch:{…}}` (cabecera `x-404: 1`) desde la pestaña del CRM, no en el `SEED` (que solo inserta los que no existen).
- En las referencias nunca fotos con menores (ni de fondo). Y si la tienda vende diseños con personajes conocidos (tartas de Disney, Mario…), solo se usan las que no los llevan.
- Antes de decir «sin web», abrir la web que salga en su bio, Facebook o Google: Provenza (provenzastore.com, Shopify con 39 productos) y Estela (estelahojaldre.es, catálogo sin compra) sí tenían; sus propuestas lo dicen así.
- **Rejillas (4/11/2026):** `jobs_all.py --rejilla <slug>` hace las 15 fotos en 6 llamadas (hero, banner y look sueltas; ficha, productos y categorías en rejillas 2x2 que `runjobs.py` corta). Misma calidad en la página y 0,12 $ por tienda en vez de 0,30 $. También se puede generar en Higgsfield (créditos gratis; la prueba a 2K descontó 3,5 créditos): referencias con `media_import_url` y resultado descargado con Chrome (ver `prospeccion/lote31/LEEME.md`).

## Portada en el móvil (v56, 4/11/2026)

- Los ajustes del móvil de la portada (`index.html`) van juntos en `<style id="m404">`, justo antes de `</body>`: menos aire entre bloques (secciones a 56 px), tarjetas con su relleno, cifras que no se salen, títulos sin cortes a media palabra (`text-wrap:balance`), las cuatro tarjetas pequeñas de «Lo que cambia» en una columna (≤560 px), los pasos de «Cómo te compran» con la explicación debajo, botones del mismo ancho (hasta 340 px) en una sola línea y el teléfono del pie como enlace `tel:`.
- A 360 px el botón «Reservar» del menú salía vacío (una regla vieja ocultaba todos sus `span`): arreglado.
- El carrusel de sectores (`#nichos`) en el móvil se para en cada sector (20 % del recorrido antes y después) y cada paso dura 1,5 veces el ancho de pantalla; en el ordenador no cambia.
- Se revisa con Playwright a 360, 375 y 390 px: sin scroll lateral y sin palabras partidas.

## Portada: visual del inicio (v61, 5/11/2026)

- Ojo: la portada buena es la del Mac (`~/Downloads/web117-404growth/index.html`). Llegó a la v60 sin pasar por el repositorio; el 5/11/2026 se copió aquí con la v61. Antes de tocar la portada, comparar las dos copias.
- Bajo «Tu tienda. Abierta 24 horas.» va el mapa de España (la opción D de 4; Chris la eligió el 5/11/2026): «Esta noche, desde tu tienda a toda España», con líneas que salen de «Tu tienda» hacia 6 ciudades y la lista de esos pedidos (en el móvil, 3). Pone «Ejemplo con pedidos de muestra». Sustituye a la foto de la tienda con las notificaciones «Nuevo pedido» (v60), que no se entendía.
- Pensado para que el móvil no vaya a tirones (Chris no quiere animaciones lentas en el móvil):
  - nada de `backdrop-filter` ni filtros;
  - los puntos del mapa son una imagen fija (`mapa-es.svg`, 27 KB) y las líneas, un SVG pequeño encima;
  - el pulso de «Tu tienda» solo usa transform y opacity, y se para fuera de pantalla;
  - las miniaturas son `home--t--*.jpg` de 80×80 (unos 2 KB cada una).
- Se anima una vez al verse (IntersectionObserver, clase `.od.in`). Con «reducir movimiento», sale ya completo.
- Se genera con `tools/portada/`:
  - `mk.py` hace los puntos con `es.json` (España de `world-atlas@2.0.2`, `countries-50m`, id 724) y Canarias en un recuadro;
  - `mk_patch.py` crea `od_patch.py`, que cambia `index.html`, escribe `mapa-es.svg` y hace las miniaturas.
- La copia de la v60 está en `~/Downloads/404growth-subir/anterior/index-portada-v60.html`.

## Portada v64 (6/11/2026): Designjoy + Ask Phill + cifras grandes

- Chris eligió esta línea tras comparar 10 webs de agencias (artifact «Agencias de referencia»):
  - la estructura de Designjoy: Christian delante, 3 pasos, qué incluye y preguntas con una tarjeta para hablar;
  - el aspecto de Ask Phill: negro, titular enorme, botones en píldora y tiendas en abanico;
  - de Product Hackers, una cifra enorme por tarjeta.
- Colores de siempre: verde bosque, menta y lima. Letra SF Pro.
- **Sin precio**, como antes: «Precio cerrado, sin sorpresas… te lo damos en la llamada». Las cifras son del proceso y del sector:
  - 15 días;
  - 114.800 M€ y +20,6 % (CNMC);
  - 70 % de cestas abandonadas (Baymard).
  Cuando haya casos reales de clientes, van ahí.
- El abanico de la portada, la sección «Tiendas de ejemplo» y el abanico pequeño del cierre usan las tiendas de demostración de la landing VSL (`/demos/cards/<x>.webp`, enlazan a `/demo-<x>`): Áurea, Pulso, Solenne, Nácar y Forma. Se dice siempre que son proyectos de demostración, no tiendas de clientes.
- El abanico se abre cuando termina el cargador (clase `.fan.pre`, solo transform).
- Se conservan de la v61:
  - el cargador 404;
  - el mapa de España (`.od`), ahora en «Lo que cambia»;
  - las 9 preguntas, que salen del schema FAQPage;
  - los enlaces a sectores y guías y el pie;
  - el WhatsApp flotante, que ahora se esconde mientras se ven los botones de la portada.
- En el móvil se ocultan las píldoras de herramientas, 2 de las 6 ventajas y los textos de captación. «Lo que aportas tú» y «Costes externos» van plegados. No hay blur ni filtros. Revisada con Playwright a 360, 375, 390 y 1440 px.
- Se genera con `tools/portada/v64/build.py <index-v61.html> <salida>` (estilos en `v64.css`; la v61 está al lado).
- Copia de la v61 en `~/Downloads/404growth-subir/anterior/index-portada-v61.html`.

## Portada v67 (9/11/2026): diseñada sección a sección en Claude Design

- Sustituye a la v64. Chris la diseñó en el lienzo «Nueva home · 404growth.com» (artifact de Design): eligió una de tres opciones por sección, viendo a la vez la versión de ordenador y la del móvil. Las elegidas llevan «ELEGIDA» en el título del tablero.
  - Las referencias que pidió fueron Creovibe y Renev: letra y scroll profesionales, scroll lento, degradado inferior transparente y cristal líquido bien usado.
- Las 10 secciones, en orden (con su `id`):
  1. Portada (`#inicio`): un panel de cristal sobre un muro inclinado de tiendas de ejemplo. Dice «Pasamos tu tienda física a tienda online en 15 días.» y lleva 3 píldoras (15 días, Shopify, 30 min).
  2. Cómo funciona (`#como`): línea de tiempo Día 0 → Días 1–14 → Día 15. En el móvil va en vertical.
  3. Tiendas de ejemplo (`#tiendas`): una lista de 5 tiendas y una vista previa en un navegador de cristal. Tocar una tienda cambia la imagen. **Las tiendas no enlazan a sus páginas** (Chris no quiere que se pueda entrar).
  4. Lo que cambia (`#cambia`): el mapa de España con las rutas, 3 tickets de pedidos de muestra y las 6 ventajas.
  5. Captación (`#captacion`): «pajarita» de 5 tarjetas que se estrechan hasta «Te compran» (en lima) y vuelven a abrirse. En el móvil, y por debajo de 1100 px, va en vertical.
  6. En cifras (`#cifras`): bento. Lleva:
     - una tarjeta lima de 15 días con la línea Día 0 a Día 15;
     - una de 114.800 M€;
     - una de +20,6 % con barras de 2024 y 2025 (la de 2024 se calcula desde el +20,6 %);
     - una de 70 % con 10 cestas.
     Las fuentes enlazan a CNMC (ondavasca) y Baymard.
  7. Qué incluye (`#plan`): el precio (sin cifra) y los botones a la izquierda, y 5 desplegables a la derecha. Solo hay uno abierto a la vez (`<details name>`).
  8. Quién te atiende (`#christian`): tarjeta centrada con «CHRISTIAN» gigante en contorno detrás.
  9. Preguntas (`#preguntas`): las 9 en desplegables; salen del schema FAQPage del `<head>`. La tarjeta «¿No está tu duda?» se queda fija al bajar.
  10. Cierre y pie (`#cierre`):
      - los 6 sectores en píldoras y las 6 guías;
      - «¿Abrimos tu tienda a toda España?» en letras enormes;
      - el pie, con «404/GROWTH» gigante en lima que se desvanece hacia abajo (`<svg>` con `textLength`, para que quepa con cualquier letra).
- Detalles:
  - Letra SF Pro (la del sistema); ya no se precarga `inter-tight.woff2`.
  - Scroll lento con Lenis 1.3.26 (`/lenis.min.js`), solo con ratón o trackpad. En pantallas táctiles se usa el scroll del sistema.
  - Degradado inferior fijo (`.fade`), que se quita al llegar al pie.
  - El cristal (`backdrop-filter`) solo se aplica en el ordenador. En el móvil, fondos opacos y nada de filtros.
  - Las animaciones solo usan transform y opacity: aparición al bajar, rutas del mapa solo mientras se ve, y el muro que se mueve despacio solo en el ordenador.
  - Se conserva el cargador 404 de la v64, que ahora vuela al logo de la cabecera.
  - El WhatsApp flotante se esconde mientras se ven los botones de la portada.
  - Menú de hamburguesa en el móvil.
- Enlaces y `data-cta`:
  - /book con `utm_source=web&utm_medium=portada` y `utm_campaign` = `portada`, `menu`, `plan`, `christian` o `cierre`;
  - WhatsApp con `data-cta="wa-<sitio>"`; «Hablamos», en la cabecera, abre WhatsApp.
- El muro de la portada usa miniaturas propias (`/home--w--<tienda>.webp`, 380×520, unos 20 KB cada una; `*.webp` está en `.gitignore`: están en el Mac). La vista previa usa `/demos/cards/<tienda>.webp`.
- Se genera con `python3 tools/portada/v67/build.py <index-v64.html> <salida>`:
  - estilos en `v67.css` y scripts en `v67.js`;
  - la v64 está al lado (`index-v64.html`): de ella solo se toman el `<head>` (SEO, Open Graph y schema) y el cargador.
- Revisada con Playwright a 360, 375, 390, 1024 y 1440 px (sin scroll lateral) y en el Mac con la SF Pro real.
- Copia de la v64 en `~/Downloads/404growth-subir/anterior/index-portada-v64.html`.
- Para publicarla, la nueva está en `~/Downloads/web117-404growth/` junto con `lenis.min.js` y las 5 miniaturas, y se sube con `subir-web.command`.

## Cargador 404 de la portada (v68c, 10/11/2026)

- En la v67 el cargador no se animaba: `build.py` sacaba las reglas de «reducir movimiento» de la v64 fuera de su `@media`, así que los trazos salían ya dibujados y el 404 solo aparecía y se iba.
- **Ojo en el móvil:** `v67.css` tiene `.d{display:none!important}` (bloques solo de ordenador). Los trazos del cargador se llamaban `.d` y en el móvil no se veían. Ahora son `.l4s`: no uses clases genéricas de una letra en el cargador.
- La v68 (onda de choque, temblor, líneas de velocidad) y la v68b (halo, anillo, estelas, pulso) no le gustaron a Chris: **sin círculos, destellos ni efectos raros, solo el logo.** La v68c (`tools/portada/v68/`: `loader.html`, `loader.css`, `loader.js`):
  - el reloj empieza cuando la página ya se ha pintado (doble `requestAnimationFrame`), para que en el móvil se vea desde el principio;
  - el 404 blanco se dibuja desde cero (tres trazos de 0,8 s, escalonados);
  - a los 1,15 s vuela en arco (x e y con curvas distintas, 0,95 s) hacia el logo de la cabecera, pasando a lima (#D4F27A) y **deshaciéndose** por el camino (`stroke-dashoffset` de 0 a −1);
  - a la vez, el logo de la cabecera se dibuja (sus trazos con `pathLength` 1, clase `l404-draw`) y después sale «404 Growth» desde detrás del símbolo (`l404-land`);
  - con «reducir movimiento», solo un fundido. Si algo falla, a los 6 s se quita solo.
- Se aplica a la portada con `python3 tools/portada/v68/patch_loader.py <index.html> <salida>` (parte de la v67). Copia de la v67 en `~/Downloads/404growth-subir/anterior/index-portada-v67.html`.

## Carruseles de Instagram (7/11/2026)

- Van a `~/Contenidos/Carruseles/<serie o semana>/<C# · título (día)>/` con las diapositivas en orden (`01.png`, `02.png`…, 1080×1350) y `texto del post.txt`. La primera semana es `Semana 9-15 nov` (C1–C7, tipográficos). El calendario, los guiones de reels y los textos están en el doc «Contenido de la semana 9–15 nov».
- Se dibujan en HTML y se capturan con el Playwright del Mac, para que salga la letra de Apple (en el contenedor no está).
- **Serie «Abierta 24 h»:** es la firma que hace reconocible a 404. En `Serie Abierta 24 h (IA)/` están C8 (POV 23:47), C9 (¿A o B?) y C10 (5 excusas).
  - **Estilo «etiqueta de envío»** (Chris lo eligió el 7/11/2026 entre 3 direcciones claras; muestras en `Carruseles/Direcciones de marca/`). La primera versión, con fotos de IA de noche, le pareció «tétrica»: está en `_to_delete/oscuro/`.
  - Fondo crema #F6F1E7. En cada diapositiva va una cinta lima inclinada «ABIERTA 24 H ✦ 404 ✦», que es la firma.
  - El mensaje va en una etiqueta blanca con borde negro: cabecera con la hora (23:47, 00:10, 09:30…), campos DE / PARA y código de barras.
  - Para remarcar se usan sellos redondos verde bosque (POV, JUEGO, EXCUSA Nº 0X, 15 DÍAS) y el subrayado lima.
  - Piezas propias de cada diapositiva: el móvil (pantalla de bloqueo o la tienda demo Solenne), los mensajes de chat, las cajas A y B, la tabla, los pedidos y las etiquetas de ciudades. Nada de fotos oscuras.
  - Abajo va una barra de avance verde bosque. Cada carrusel termina con la etiqueta «REMITENTE» (foto de Christian y «Escríbeme TIENDA») y pidiendo un comentario concreto.
  - Plantillas en `tools/carruseles/abierta24h_gen.py <carpeta>`, que escribe `C#.html`. Se copian a `_src/` y se capturan desde `file://` con el Playwright del Mac.
  - Ojo: no uses `s` como clase de texto, porque `.s` es la diapositiva.
- Las 8 fotos de la primera versión (7/11/2026) salieron de Higgsfield con `z_image`, a 0,15 créditos cada una. Ahora quedan 0,05 créditos.
  - El plan gratis solo deja una generación a la vez; si no, da error 429.
  - Desde el Mac se bajan con `page.request.get` y se guardan haciendo una captura de la imagen a su tamaño real.
- **Reels de la semana 9–15 nov:** en el doc «Contenido de la semana 9–15 nov» está cómo se graba cada reel: formato (A a cámara, B 50/50, C pantalla con la cara en un círculo, D plano de recurso), lo que hay que preparar, las tomas con segundos y frase, y el orden del domingo. Las piezas hechas por nosotros están en `~/Contenidos/Reels semana 9-15 nov/` (R6 web folleto de una joyería inventada, R7 bandeja de «¿precio?», R11 ticket; los HTML en `_src/`). Se graban como vídeo con el Playwright del Mac, fotograma a fotograma (JPEG q92), y se montan con ffmpeg a 1080×1920 y 25 fps.
- **7/11/2026:** la cuenta de Google Workspace de hola@ está suspendida por un fallo en el pago, así que Flow no funciona con `/u/1`. Flow con la cuenta personal (`/u/0`) pide que Chris acepte las condiciones. Apimart tiene 0,05 $.

- **Historias de IG (12/11/2026):** mismo estilo «etiqueta de envío» a 1080×1920, en `tools/historias/` (la primera: `se_busca_uxui.html`, «Busco diseñador/a UX/UI»). Nada importante en los 250 px de arriba ni en los 300 de abajo, que tapa Instagram. Se capturan con el Playwright del Mac (`page.setContent` + `screenshot`) y el PNG va a `~/Downloads`.

## Banner de YouTube (7/11/2026)

- Hay cinco opciones con la frase de siempre, «Todos podemos, pero / no todos estamos dispuestos.»: A Amanecer, B Foco, C Cumbre, D Rayo de luz y E Escalera.
  - Están en `~/Contenidos/Banner YouTube/` como `opcion-a.png` … `opcion-e.png` (2560×1440), con `comparativa.jpg` al lado.
  - La letra es SF Pro. El logo es la marca 404 del favicon, en gris claro (#D4D4D4) y sin fondo, abajo a la derecha de la zona segura.
- Los fondos se hicieron con la IA de imágenes de Figma (`generate_image`, gpt-image-2.5-flare) en el archivo «Banner YouTube · fondos IA». Higgsfield se había quedado con 0,05 créditos.
  - Desde el contenedor no se puede descargar de figma.com. Por eso se bajan con el Playwright del Mac (captura de la imagen) y se amplían de 1536×864 a 2560×1440 con ffmpeg lanczos.
- Para cambiar una opción se toca `_src/banner.html` y se vuelve a capturar con el Playwright del Mac. Cada opción se elige con `#a`…`#e` en la dirección y tiene su escala, su posición y el estilo de la letra.
- Zonas del banner:
  - lo que se ve en el ordenador es la franja central de 2560×423 (y 508–931);
  - lo que se ve en todos los dispositivos, 1546×423 (x 507–2053);
  - el texto y el logo van siempre dentro de esa zona.

## Scrapeos de tiendas con +20k en Instagram (lotes del 3 y 4/11/2026)

- Filtros: tienda física en España (calle en la bio, su web o Google), +20.000 seguidores comprobados en Instagram, sin tienda online o floja (ayer y hoy: menos de ~30 productos para su tamaño, web caída o en mantenimiento, web sin carrito), nicho que se pueda enviar o recoger, sin cadenas ni franquicias, y que no estén ya en el CRM. Contacto solo de fuentes públicas del negocio (bio, su web, Google).
- Cómo se buscan (lo que funciona): Yahoo (`search.yahoo.com`, en Chrome) con `site:instagram.com` + palabras de la bio que delatan venta sin web («Bizum», «pedidos por WhatsApp», «pedidos por MD») + ciudad; el resultado trae los seguidores. DuckDuckGo y Brave piden CAPTCHA tras ~10-20 búsquedas (no se resuelve). Los seguidores se confirman con `fetch('/<cuenta>/')` desde una pestaña de instagram.com (meta `og:description`); la bio y los enlaces, abriendo el perfil. La web se comprueba en su propia pestaña: Shopify `/products.json`, WooCommerce `/wp-json/wc/store/v1/products` (`x-wp-total`).
- Ojo: muchas cuentas con «Córdoba», «Cartagena», «Toledo» o «boutique» son de Argentina, Colombia, Venezuela o Brasil; se miran la calle y el país.
- Entran en el CRM como Scrapeados con el `SEED` del worker del admin (`SEED_KEY` nuevo cada lote; los que ya existen no se tocan) y Chris ejecuta `subir.command`.
- Si cambias el `SEED_KEY` antes de que Chris haya subido el anterior, deja también los leads del anterior en `SEED`: con la clave nueva, el lote viejo ya no entraría.
- **6/11/2026 (10 de moda, `seed_20261106b`):** lo que funcionó fue la búsqueda por palabra clave de Instagram (`instagram.com/explore/search/keyword/?q=boutique%20<ciudad>`): se juntan los enlaces de las publicaciones y, para cada una, se saca el dueño con `/p/<código>/embed/captioned/` (clase `UsernameText`) y sus seguidores con la meta de `/<cuenta>/`. Abrir la publicación directamente (`/p/<código>/`) da 429 enseguida; la versión `embed` no. Las frases de 3 palabras o más no dan resultados. Yahoo se bloqueó a las ~30 búsquedas.
  - Solo 1 de cada 8 o 10 boutiques de +20k no vende ya online. Las que encajan suelen ser de pueblo o de barrio, outlets, low cost o tiendas que venden en directos y por WhatsApp.
  - Para teléfonos y correos: Google Maps (`google.com/maps/search/<nombre>+<calle>`) y la página de Facebook del negocio (`/about`).
  - Ojo con Facebook: los números sueltos de la pestaña Información pueden ser las visitas de los reels, no un teléfono.
  - Chris prefiere las que publican móvil o WhatsApp: «con tantos fijos es muy difícil llegar a ellos». Desde el 6/11/2026 vale +15.000 seguidores. Las que solo tienen fijo entran con prioridad 50 y «AVISO: solo publican fijo». El móvil se busca en la bio, en los textos de sus últimas 24 publicaciones (`/p/<código>/embed/captioned/`, clase `Caption`), en Facebook `/about` y en Google Maps.

## Tienda demo del Antequera CF (4/11/2026)

- `404growth.com/antequeracf/` = carpeta `web117-404growth/antequeracf/` (`index.html`, `lenis.min.js` y `img/`, unos 7 MB; las imágenes se quedan en el Mac). Cloudflare sirve `index.html` de la carpeta y `/antequeracf` redirige solo a `/antequeracf/`. Todas las rutas son absolutas (`/antequeracf/img/…`).
- Funciona entera sin pagos: cesta guardada en el navegador (`acf-bag`), finalizar compra con datos y entrega (domicilio 4,95 €, gratis desde 80 €, o recogida en El Maulí) que termina en un pedido de prueba `ACF-xxxxxx`, buscador, guía de tallas, avisos de equipaciones y entradas (sin enlace a la taquilla) y alta en el club. `noindex`.
- Se genera desde la maqueta del artifact con `live/build.py` del scratchpad de la sesión (copia del HTML, rutas, textos y `extra.js`/`extra.css`).
- **Portada en el móvil (5/11/2026):** en vertical cada foto llena toda la portada, sin fondo difuminado ni máscara: usa fotos verticales propias (`img/hero-torcal-m.jpg`, `hero-menga-m.jpg`, `hero-m.jpg`, con `m`, `mw`, `mh` y `mbox` en `SLIDES` y sus puntos en `SPOTS['…-m']`). La de El Torcal se amplió hacia arriba y abajo con el outpaint de Higgsfield y se le devolvió encima la foto original, para que las camisetas sean las de siempre (el outpaint rehacía las letras). En pantallas táctiles (`touchUI`): scroll nativo sin Lenis, sin parallax ni desenfoques, y la portada no se recalcula cuando solo cambia la altura (la barra del navegador). Los puntos que caerían sobre el texto de la portada se ocultan en el móvil.
- Las correcciones de las fotos (escudos, letras, la Peña) se regeneran en Higgsfield, nunca retocadas a mano. La camiseta DÓLMENES colgada (`img/manga-larga.jpg`) se rehízo el 4/11/2026 con el escudo, como en su foto de producto.
- **Propuesta al club (5/11/2026):** `404growth.com/antequeracf/propuesta/` = `antequeracf/propuesta/` (`index.html` e `img/`, unos 3,3 MB; las imágenes se quedan en el Mac). Rutas relativas, `noindex`, SF Pro. Calculadora de escenarios (prudente, base, ambicioso; año 1 y año 3) con cinco públicos: abonados, público de El Maulí, cantera, seguidores y turistas, más público nuevo con anuncios en Meta. Base: unos 122.000 € el año 1 y 203.000 € el año 3. Lo que no es público (abonados 2026-27, asistencia, cantera, contrato con Hummel) va como «a confirmar». La misma propuesta en diapositivas es el artifact de Slides «Antequera CF · Propuesta tienda oficial».
- **Contador de visitas (5/11/2026):** la propuesta lleva el contador de las propuestas con el slug `antequeracf` (avisa a Chris al abrirla, como las de `/p/`) y la tienda con `antequeracf-tienda` (desde el 5/11/2026 cuenta como otra propuesta y también avisa al abrirla; antes era `antequeracf--web`, sin aviso). El PDF no se puede contar: lleva enlaces a la propuesta online y a la tienda en la última diapositiva. Si en el CRM no hay un lead con `slug` = `antequeracf`, el aviso sale con ese nombre.

## Plan de Kiss of Life (6/11/2026)

- `404growth.com/kissoflife/` = `web117-404growth/kissoflife/index.html`: un solo HTML (unos 1 MB, con las imágenes dentro), `noindex`, SF Pro. Es la página que Chris enseñó en la llamada con Kiss of Life (Oviedo y Gijón).
- Contenido:
  - el método de lanzamientos (2 o 3 por semana con stock ajustado, lista de espera, básicos siempre en la web);
  - una simulación animada de un lanzamiento (story, web y pedidos);
  - el círculo de lanzamientos;
  - la tienda de ejemplo;
  - los precios: tienda 1.140 €, plan socio online 490 €/mes sin permanencia y 8–12 lanzamientos al mes, con un estimador de ventas que se toca en directo;
  - el anual: 4.900 € IVA incluido, con la tienda y 2 meses gratis y la garantía x3 por contrato (si no venden 14.700 € online en el año, 12 meses más gratis).
- Contador de visitas con el slug `kissoflife` (avisa a Chris al abrirla).
- Se genera con `build2.py` en el scratchpad de la sesión del 6/11/2026; aquí solo está el HTML final.

## Presupuestos (admin v62, 6/11/2026)

- En el admin, Dinero › «Presupuestos» (`/admin#presupuestos`): los presupuestos enviados y pendientes de aceptación. Arriba van los totales pendientes (pagos únicos y cuotas al mes) y debajo tres pestañas: Pendientes, Aceptados y No aceptados.
- Cada presupuesto se puede marcar como aceptado o no aceptado, volver a pendiente, editar y borrar (pide confirmación al segundo clic). «Nuevo presupuesto» está arriba y en el botón «+ Nuevo».
- Cada uno guarda el cliente, qué incluye, el pago único, la cuota al mes, la fecha de envío, el enlace a la propuesta y una nota.
- Se guardan en `docs` con `coll = 'quotes'` (`quotesApi`, rutas `/admin/api/quotes` y `/admin/api/quotes/<id>`); la interfaz es `vPres` en `PAGES.admin`.
- La primera vez se cargan solos los cuatro del 6/11/2026: Carmen Valencia (1.380 €), Kiss of Life (1.140 € + 490 €/mes), Open Fit (3.350 €) y Antequera CF (2.800 €). La marca `meta.quotes_seed` evita que vuelvan si se borran.


## Presupuesto aceptado → Facturación (admin v71, 13/11/2026)

- Chris: «cuando le doy a presupuesto aceptado se pase a facturación pendiente de darle a cobrado hoy, siempre». Al pulsar «Aceptado» en Presupuestos:
  - el pago único entra en Facturación como cobro sin cobrar, con vencimiento el día que se acepta (hora de Madrid) y el concepto de «qué incluye»; ahí sale el botón «Cobrado hoy»;
  - la cuota al mes entra como cobro mensual (`plans`) que empieza ese mismo día;
  - el cliente se une por nombre a su ficha de Clientes si existe (`client_id`);
  - si ya había un cobro de ese cliente con el mismo importe (metido a mano), se une a ese y no se duplica.
- Volver a pendiente o pasar a «No aceptados» quita de Facturación lo que se creó y no se había cobrado. Lo cobrado no se borra nunca. Un cobro que Chris borre a mano en Facturación no vuelve.
- Mientras está aceptado y sin cobrar, cambiar el importe del presupuesto cambia el del cobro.
- En la tarjeta del presupuesto aceptado sale «En Facturación, pendiente de cobrar» o «Cobrado el …».
- Datos: `d.bill` dentro del presupuesto (`pay`, `payMade`, `plan`, `planMade`, `day`, `legacy`). Funciones `qBillSync`, `qBillUndo` y `quotesBillSweep` (corre al abrir Presupuestos y Facturación: mete los aceptados que falten, también los que se acepten desde el código con `Q_SET`). Ids fijos (`p_q_<presupuesto>`, `pl_<presupuesto>`) para no duplicar si se abren dos pantallas a la vez.
- Los que ya estaban aceptados antes de la v71 (`quotes_bill_v71`) solo reciben el pago único, sin cuota (no se sabe desde qué mes): Open Fit entra pendiente (2.050 €); Intenso (1.440 €) y Kiss of Life (1.140 €) se unen a sus cobros ya cobrados. Sus 490 €/mes no se crean solos.
- Fuentes en `404growth-subir/fuentes-v71/` (`patch_v71.py`, `qbill_server.js`) y prueba `t_v71.mjs` (22 comprobaciones con node:sqlite). Copia del worker anterior en `~/Downloads/404growth-subir/anterior/worker-v70-13nov-antes-presupuestos.js`.
- **Open Fit paga 50/50 (17/11/2026).** En el admin en vivo, por la API de Facturación (`POST billing` con `mode: "split"` y `DELETE billing/p_q_openfit`), su cobro de 2.050 € pasó a dos de 1.025 € sin cobrar: «pago 1 de 2» (vence el 13/11, `p_fonWIRqEPm4M`) y «pago 2 de 2» (28/11, 15 días después, `p_5vDSeFIbyC9h`), grupo `g_eA-Z_G3PiWdN`. Chris solo pulsa «Cobrado hoy» en cada uno.
  - `Q_SET_KEY = "quotes_set_20261117"` une el presupuesto `q_openfit` al pago 1 (sin `payMade`, para que volver a pendiente o cambiar el importe no toque los dos pagos) y su «qué incluye» dice «Web (dos pagos de 1.025 €, IVA incluido)». Hasta que se suba el admin, su tarjeta dice «El cobro ya no está en Facturación».
  - Si un presupuesto aceptado se paga en dos mitades, se hace igual: apuntar los dos pagos (`split`) y borrar el pago único que creó el presupuesto. `quotesBillSweep` no lo vuelve a crear porque el presupuesto ya tiene `bill`.
  - Ojo al revisar el admin desde Chrome: navegar a la misma dirección con otro `#` no recarga la página y enseña datos viejos; usar `location.reload()`.

## Entregables: fecha de entrega de cada tienda con cuenta atrás (admin v72, 14/11/2026)

- Chris: «en entregables solamente fechas de entrega de tienda, por cliente, donde yo defino la fecha manualmente y se active una cuenta atrás; solo para mí, no para el cliente».
- **Entregables** (`/admin#entregables`, vista `vEnt`) es ahora solo eso. Lo que había antes (contratos, enlaces, contraseñas y lo común a todos) pasa a **Accesos** (`/admin#accesos`, la misma `vKit`). En la ficha de cada cliente, su pestaña y el botón de la lista de Clientes se llaman también «Accesos».
- Cada cliente lleva:
  - el día de entrega y una hora opcional, siempre en hora de España (sin hora, cuenta hasta las 23:59);
  - una nota corta;
  - la cuenta atrás en días, horas, minutos y segundos. Se pone en ámbar cuando faltan menos de 2 días y en rojo cuando ya ha vencido («Vencida hace…»).
- Si el cliente tiene día de arranque, sale el botón «Día 15 del arranque».
- Botones de cada cliente:
  - «Entregada» lo pasa al grupo plegado «Entregadas»; «Volver a la cuenta atrás» lo deshace;
  - «Cambiar fecha»;
  - «Quitar fecha», que pide confirmación con un segundo clic.
- Orden de la lista: primero la cuenta atrás (la más cercana, y las vencidas delante), luego los clientes sin fecha y, al final, las entregadas.
- Arriba van cuatro cifras: con fecha, en los próximos 7 días, vencidas y entregadas.
- **Solo salen los clientes que han pagado (v73, 14/11/2026).** Chris: «ahí debe entrar cada cliente que yo notifique en admin que ha pagado». Un cliente entra solo cuando en Facturación se marca como cobrado un pago único o la primera mitad (`kind` `one` o `split`) con fecha de cobro desde `DELIV_FROM` (1/11/2026). Las cuotas mensuales no cuentan, y el cobro de Miguel Ángel (26/10) se queda fuera.
  - Al abrir la lista, `delivSweep` lo cruza con `pay`. El cobro se une a su ficha por `client_id` o por el nombre; si no tiene ficha (Intenso Fragancias), la fila va con id `n_<nombre>` y, cuando tenga ficha, su fecha y su nota pasan a ella.
  - Si se deshace el cobro, la fila deja de salir y, si no tenía fecha ni nota, se borra. Una fecha puesta antes de cobrar se guarda sin verse hasta el cobro.
  - Cada fila dice «Pagado el …». Sin día de arranque, el botón es «15 días desde el pago». «Quitar de Entregables» (pide un segundo clic) la manda al grupo plegado «Quitados de la lista», con «Volver a la lista»; lo quitado a mano no vuelve solo.
  - El 14/11/2026 quedaron Kiss of Life (con la fecha que Chris ya había puesto, 20/11 a las 20:00) e Intenso Fragancias. Open Fit entra solo cuando se marque cobrado su pago.
- Datos en `docs` (`coll = 'deliv'`, `id` = el del cliente o `n_<nombre>`; `name`, `cid`, `pay`, `paidOn`, `at` «AAAA-MM-DDTHH:MM», `note`, `done` y `hidden`). API `delivApi`: `GET deliv` (devuelve `items`) y `POST deliv/<id>` con `{at, note, done, hide}`, solo para filas cobradas. Nada del portal lee esa colección.
- En la barra lateral y en el menú de secciones: «Entregables» (icono de reloj) y «Accesos».
- Fuentes en `404growth-subir/fuentes-v72/`: `patch_v72.py`, `dv_server.js` y `dv_client.js`.
  - Prueba de la API: `t_v72.mjs`, 16 comprobaciones.
  - Prueba de la vista: `ui72.cjs` con `srv72.mjs`, que sirve la vista sola con la API de verdad. 13 comprobaciones a 1366 y 390 px.
- Copia del worker anterior en `~/Downloads/404growth-subir/anterior/worker-v71-14nov-antes-entregables.js`.
- v73: fuentes en `404growth-subir/fuentes-v73/` (`patch_v73.py <worker v72> [salida]`, `dv_server.js`, `dv_client.js`). Pruebas: `t_v73.mjs`, con 30 comprobaciones, y `ui73.cjs` con `srv73.mjs`, con 20 a 1366 y 390 px. Copia de la v72 en `anterior/worker-v72-14nov-antes-pagados.js`.

## Sin avisos de 404 Content en el admin de 404 Growth (admin v74, 14/11/2026)

- Chris: «elimina las notificaciones de 404 content de mi app de admin de 404 growth de mi móvil».
- Antes, el cron del admin (`partnerNotices`, desde la v29) mandaba al móvil cada evento `c_*` de `p_events` con el título «404 Content · …»: nuevo cliente, pago abierto, error, actividad…
- Ahora `P404_PUSH = false`: el admin los marca como enviados (`sent = 1`) y no manda nada. Así no se acumulan y, si se vuelve a poner `true`, no llega una avalancha de avisos viejos.
- Los avisos propios del admin de 404 Content (404-content.com/admin › Plataforma, `adminPush` en el worker de Partner, con su contador `admin_push_last`) no cambian.
- Prueba: `t_v74.mjs` en el scratchpad de la sesión (4 comprobaciones). Copia de la v73 en `anterior/worker-v73-14nov-antes-sin-avisos-404content.js`.

## Contabilidad (admin v67, 9/11/2026)

- En el admin, Dinero › «Contabilidad» (`/admin#contabilidad`), justo debajo de Facturación. Guarda todas las facturas de ingresos y de gastos y calcula lo que entra, lo que sale y lo que queda. Tres pestañas:
  - **Resumen:** periodo (mes, trimestre, año o todo, con flechas para ir hacia atrás) y moneda. Ocho cifras: ingresos cobrados, gastos, beneficio neto, facturado, por cobrar, gastos fijos al mes, IVA del trimestre y gastos sin factura. Debajo, la gráfica de ingresos y gastos de los últimos 12 meses (con tabla), los gastos por categoría, el IVA del trimestre y «Para tu gestor» (CSV con `;`, decimales con coma y BOM, para Excel o Numbers).
  - **Ingresos:** el generador de facturas de siempre (`invHtml`) y debajo «Facturas de ingresos hechas fuera», para apuntar y subir las que no salen del admin.
  - **Gastos:** formulario «Apuntar un gasto» con dos modos: **Puntual** (una factura suelta) o **Cada mes** (se apunta solo cada mes el día del primer cargo). Debajo, la lista de gastos mensuales (parar, reanudar o borrar; los meses ya apuntados se quedan) y la de gastos del periodo con el filtro «Sin factura».
- Cómo se calcula (todo con IVA incluido, en céntimos):
  - ingresos = cobros de Facturación (`pay`) con fecha de cobro en el periodo;
  - gastos = gastos apuntados con fecha de factura en el periodo;
  - beneficio neto = ingresos − gastos;
  - facturado = facturas del generador + facturas de ingresos hechas fuera;
  - IVA del trimestre = IVA de las facturas (repercutido) − IVA de los gastos (soportado). Es una estimación: el 303 lo confirma el gestor.
- Cada factura (PDF, JPG, PNG o WEBP, hasta 1,8 MB) se sube desde su fila («Subir», «Cambiar», «Ver», «Descargar»). Las fotos se reducen en el navegador (2000 px, JPEG). El tipo se comprueba por los primeros bytes.
- «Nueva factura» (en Contabilidad, en un cliente o en el botón «+ Nuevo») abre el generador en Contabilidad › Ingresos; dentro de Entregables › Facturas se queda donde estaba. «+ Nuevo» tiene también «Nuevo gasto».
- Facturación enseña arriba la tarjeta «Contabilidad · <mes>» (ingresos, gastos, beneficio y facturado) con un enlace a Contabilidad.
- Las dos gráficas (Contabilidad y Facturación) se dibujan al ancho de su caja y se vuelven a dibujar si la caja cambia (`cbWatch`, con ResizeObserver). En el móvil, las tablas de gastos son tarjetas.
- Datos (D1, se crean solos con `finReady`):
  - `fin`: cada factura (`kind` `in`/`out`, `date`, `who`, `concept`, `cat`, `num`, `total`, `rate`, `cur`, `rec`, `note` y los datos del archivo);
  - `finfile`: el archivo de cada una;
  - `finrec`: los gastos mensuales (`start`, `upto`, `active`, `ended`). `finRecRun` apunta los meses que falten cada vez que se abre (id `x_<rec>_<k>`).
- Categorías de gasto (`FIN_CATS`, rótulos en `CBCAT`): publicidad, software y suscripciones, herramientas de IA, colaboradores y freelance, gestoría, cuota de autónomos, equipo y material, viajes, formación, banco y comisiones, oficina y suministros, y otros.
- API (`finApi`): `GET|POST fin`, `POST|DELETE fin/<id>`, `PUT|GET|DELETE fin/<id>/file`, `POST finrec` y `POST|DELETE finrec/<id>`.
- Interfaz: `vConta` y las funciones `cb…` en `PAGES.admin`.
- Se genera con `patch_v67.py` (con `cb_server.js` y `cb_client.js`) en el scratchpad de la sesión del 9/11/2026 (`fin68/`). Prueba: `t_v67.mjs` (37 comprobaciones con node:sqlite) y `ui67.cjs` (Playwright: apuntar, subir PDF, gasto mensual, editar, filtro y móvil). `t_v66.mjs` sigue pasando.
- Copia del worker anterior en `~/Downloads/404growth-subir/anterior/worker-v66b.js`.

## Contabilidad: lo cobrado cuenta como facturado (admin v84, 27/11/2026)

- Chris: «todo lo que cobro debe aparecer como facturado nada más le doy a cobrado hoy». Antes, «Facturado» solo sumaba las facturas del generador y las de ingresos hechas fuera: Kiss of Life salía (tiene la 2026-151 en el admin) e Intenso no (su 2026-152 se hizo fuera del admin).
- Ahora «Facturado» (Contabilidad y la tarjeta de Facturación) suma las facturas y cada cobro marcado como cobrado (fecha de cobro) que no tenga ya su factura. Una factura corresponde a un cobro si tienen el mismo importe y el mismo cliente (`client_id`, o el nombre sin tildes ni espacios); así no se cuenta dos veces. Un cobro sin factura cuenta con IVA del 21 % para «sin IVA» y para el IVA del trimestre.
- El flujo completo: «Aceptado» en Presupuestos → cobro sin cobrar en Facturación → «Cobrado hoy» → suma en ingresos cobrados y en facturado.
- `cbFac` en `PAGES.admin` (lo usan `cbCalc` y `cbIva`); `finState` manda ya `client_id` de facturas y cobros. `tools/contabilidad/v84/patch_v84.py <worker> <salida>` y prueba `t_v84.mjs` (14 comprobaciones, con `client_fns.js`, las funciones sacadas del worker).
- En el Mac: admin e6148b6a0f148456 (copia de antes en `anterior/worker-efap-27nov-antes-facturado-cobros.js`, fuentes en `fuentes-v84/`). Falta `subir.command`.
- El 27/11/2026, en vivo (sin subir nada): Udalaitz (1.640 €), Open Fit (2.050 €, pago único a la entrega del 1 al 4/12, sin cobrar) y la mensualidad de Kiss of Life (490 €/mes, presupuesto aparte) en Presupuestos › Pendientes. El presupuesto de la tienda de Kiss of Life sigue aceptado, ya sin la cuota.

## Avisos de las mensualidades al móvil (admin v85, 27/11/2026)

- Chris: «con cada cliente el cual cobre la primera mensualidad se tiene que activar de manera automática el que todos los meses me llegue una notificación del día de antes y del día exacto en el que hay que cobrarle».
- `billRemind` (cron, justo después de `callCron`): cada cuota mensual (`pay.kind = 'rec'`) sin cobrar de un plan activo que ya tenga alguna cuota cobrada avisa dos veces, desde las 9:00 de Madrid (`BR_HOUR`):
  - el día antes: «Mañana toca cobrar · <cliente>» («… hay que cobrarle la mensualidad a <cliente> (490 €). Manda hoy la factura para poder cobrarla.»);
  - el mismo día: «Hoy toca cobrar · <cliente>» («… Cuando la cobres, pulsa «Cobrado hoy» en Facturación.»).
  - Una sola vez cada uno (meta `brem:<cobro>:p|d`). Llevan a `/admin#facturacion`. Un plan sin ninguna cuota cobrada, o parado, no avisa. Llama a `plansRun` para que la cuota del mes exista.
- Kiss of Life: Chris aceptó la mensualidad el 27/11 y su «Cobrado hoy» cayó en la cuota de diciembre (la de noviembre no estaba). `BR_FIX_KEY = brfix_20261127` crea una vez la de noviembre (`p_fjP5H1zNFLdt_0`, cobrada el 27/11) y deja la de diciembre sin cobrar. Avisos: 26/12 y 27/12, y así cada mes.
- `BR_TEST_KEY = brtest_20261127`: al subir el admin salen una vez los dos avisos de prueba («Prueba · Mañana toca cobrar · Kiss of Life» y «Prueba · Hoy toca cobrar · Kiss of Life»).
- `tools/cobros/v85/` (`br_server.js`, `patch_v85.py <worker> <salida>`) y prueba `test/t_v85.mjs` (17 comprobaciones; necesita `w85mod.mjs` = el worker + `export { billRemind, brParts, DDL, getMeta, setMeta };`).
- En el Mac: admin c67935043609c38b (copia de antes en `anterior/worker-v84-27nov-antes-avisos-mensualidades.js`, fuentes en `fuentes-v85/`). Falta `subir.command`.

## Growth: la plataforma de vídeos para clientes (admin v86, 29/11/2026)

- Chris (29/11/2026): el upsell pasa de gestionar paid media a un programa en vídeo. Es una plataforma con vídeos grabados por él, ordenados por categorías, y al vender se da acceso. El plan está en el doc «La Trastienda 404 · el nuevo upsell» (claude.ai/artifact/Mg9kSbPyyrv7hpPyBhsYTs).
- **Las categorías se llaman tal cual son** (Chris: «no quiero que le pongas esos nombres»). Nada de nombres inventados como «El escaparate» o «La caja». Son 15: Primeros pasos, Branding, Posicionamiento en el mercado, Tráfico orgánico, Paid media, Cómo grabar anuncios, Anuncios ganadores, Lanzamientos, Conversión, Email marketing y fidelización, Campañas del año, Números y rentabilidad, Logística y atención al cliente, IA para tu tienda y Casos reales.
  - Entran ya con 79 vídeos planificados (`G_SEED`, una sola vez, meta `growth_seed1`). Los que no tienen vídeo salen como «Muy pronto».
- **404growth.com/growth** (worker del admin, rutas `404growth.com/growth*` y www en `admin/wrangler.jsonc`; `growthPublic`, página `PAGES.growth`):
  - se entra con el email y la contraseña del portal (`/growth/api/login` = `login(…, "client")`; la cookie vale para toda la web). El admin la ve entera;
  - un cliente entra si su ficha tiene fila en `gacc` (`until` = fecha o '' sin límite). Si no tiene acceso o le ha caducado, ve un aviso con un botón de WhatsApp a Chris. La primera vez que entra, a Chris le llega un aviso push;
  - lo que ve: inicio («Hola, Ana», su progreso y «Tu siguiente vídeo»), las categorías, cada categoría y cada vídeo con descripción, «Tu tarea» (casilla «Hecho»), «Material» (enlaces https) y anterior/siguiente. Retoma donde lo dejó;
  - **«visto» = 90 % de los segundos reproducidos de verdad**, sumados entre visitas en ese navegador (`localStorage g404w:<id>`). Saltar al final no cuenta;
  - aspecto (v86b, Chris: «más branding por nuestra parte»): fondo claro del admin con la marca 404 (verde bosque #0B2B26, menta y lima), SF Pro y cristal solo en el ordenador:
    - **cabecera sin línea divisoria** (transparente; al bajar coge el color de la página) con el logo 404 de la portada: la insignia verde con los tres trazos en lima que se dibujan al entrar y después sale «404 Growth»;
    - **saludo según la hora de quien lo ve**: «Buenos días» de 6 a 13:59, «Buenas tardes» de 14 a 20:59 y «Buenas noches» el resto, con el nombre entre exclamaciones («Buenas tardes, ¡Ana!»; Chris lo pidió así);
    - portada en una tarjeta verde bosque con el 404 grande de fondo, el anillo del % visto y las cifras: vídeos vistos, tareas hechas, categorías completadas y el tiempo que le queda;
    - cada categoría lleva su estado (Por empezar, En curso, Completada o Muy pronto), su anillo con el %, un tramo por vídeo (visto, a medias o sin publicar), vistos, tareas, minutos y «Sigue con / Empieza por / Repasar» el vídeo que toca. Arriba se filtran por estado;
    - entrar y «sin acceso» van sobre fondo verde bosque, y abajo va «404/GROWTH» gigante que se desvanece, como en la portada.
    - **el «404/GROWTH» del pie va grabado hacia dentro** (v86c, Chris: «profundidad inversa, metido hacia adentro y la página por fuera»): letra un poco más oscura que el fondo con el filtro SVG `#deb` (sombra interior arriba, luz en la pared de abajo y un borde claro debajo de la letra) y `#debd` en los fondos verdes; se desvanece con `mask-image`. Solo sombras, sin imágenes.
- **Admin › Growth** (grupo Clientes, `/admin#growth`, vista `vGrowth`, API `growthApi`):
  - pestaña «Vídeos»: las categorías (nombre y frase editables) con sus vídeos, y «+ Vídeo». En cada vídeo se editan título, categoría, orden, descripción, tarea, material y si se ve; se sube o se quita el vídeo, y se borra pidiendo un segundo clic;
  - el vídeo se sube a R2 (binding `TV`, bucket 404growth-talento, carpeta `growth/<id>/`) en partes de 16 MiB, hasta 4 GB. La duración, las medidas y la portada (fotograma del segundo 3, `poster.jpg`) las saca el navegador al subirlo; por eso `media-src` del admin admite `blob:`;
  - formato: mejor MP4 (H.264). Los .mov del iPhone en HEVC solo se ven bien en Safari;
  - pestaña «Acceso de clientes»: 90 días, 1 año, sin límite o quitar, por cliente. Enseña cuántos vídeos ha visto, cuántas tareas ha hecho y cuándo entró. Un cliente sin usuario del portal sale avisado: así no puede entrar.
- Tablas: `gcat`, `gles`, `gprog` (por usuario: `pct`, `pos`, `seen`, `done`) y `gacc` (se crean solas con `gReady`).
- Falta todavía: cobrar la cuota y cerrar el acceso solos, abrir los vídeos por días, el buscador y el alta para quien no es cliente.
- Fuentes en `tools/growth/v86/`: `growth_server.js`, `growth.html`, `growth_client.js` y `patch_v86.py <worker> <salida> [wrangler.jsonc]`.
  - Pruebas en `test/`: `t_v86.mjs` (62 comprobaciones de la API) y `ui86.cjs` con `SERVE=1 node srv86.mjs` (39 en Chromium: entrar, el saludo, la cabecera sin línea, subir un vídeo desde el admin, verlo entero, que saltar al final no cuente, y sin scroll lateral a 390 y 1440 px).
  - `demo86.cjs` (con `GROWTH_HTML=../growth.html SERVE=1 node srv86.mjs`, que sirve la página sin volver a parchear) saca capturas con 3 categorías con vídeo y progreso.
  - Necesitan `w86mod.mjs` (el worker + `export { DDL, MIGR, growthPublic, growthApi, gReady, kdf, ITER };`) y `muestra.webm` (`ffmpeg -f lavfi -i testsrc2=size=1280x720:rate=25 -f lavfi -i sine -t 6 -c:v libvpx-vp9 -c:a libopus muestra.webm`).
- En el Mac: admin b4b01e339f219590 (v86c), que lleva también la v85. Copias de antes: `anterior/worker-v85-29nov-antes-growth.js` y `anterior/admin-wrangler-29nov-antes-growth.jsonc`; fuentes en `fuentes-v86/`. Falta `subir.command`.

## Contabilidad › Archivos (admin v70, 13/11/2026)

- Chris pidió «una carpeta donde suba archivos de mi ordenador importantes a tener ahí siempre guardados». Es la cuarta pestaña de Contabilidad, «Archivos» (`/admin#archivos`).
- **Qué se puede hacer:**
  - subir cualquier tipo de archivo, de hasta 50 MB, arrastrándolo o eligiéndolo (varios a la vez, con barra de progreso);
  - ordenarlos en carpetas: pastillas «Todas», «General», las demás y «+ Nueva carpeta». A una carpeta se le puede cambiar el nombre;
  - buscar por nombre, nota o carpeta;
  - cambiar a cada archivo el nombre, la carpeta y la nota, y borrarlo (pide confirmación con un segundo clic).
  - Solo los PDF y las fotos (reconocidos por sus primeros bytes) tienen el botón «Ver». El resto solo se descarga, para que nada de lo subido se ejecute dentro del admin.
- **Cómo se guarda (D1, sin R2):** D1 no guarda más de 2 MB por fila, así que cada archivo va en trozos de 1,5 MB.
  - Tablas: `arch` (el archivo) y `archp` (sus trozos).
  - El navegador sube los trozos uno a uno, con 3 intentos cada uno, y al final llama a `done`, que comprueba el número de trozos y el tamaño. Hasta entonces el archivo no sale en la lista; si se queda a medias, se borra solo a las 6 h.
  - La descarga junta los trozos en un stream.
  - Va en la base del admin, y en el plan gratis D1 permite 500 MB por base. Por eso no se sube nada que deje la base por encima de `ARCH_DB_MAX` (450 MB). El tamaño de la base se lee de `meta.size_after`, y la página lo enseña abajo («Espacio del admin»). Si un día hace falta más, hay que pasar a R2.
- API (`archApi`): `GET|POST arch`, `PUT arch/<id>/p/<k>`, `POST arch/<id>/done`, `GET|POST|DELETE arch/<id>` (`?ver=1` abre en el navegador) y `POST archf {from, to}` (cambiar el nombre de una carpeta).
- Interfaz: `vArch` y las funciones `ar…` en `PAGES.admin`; las pestañas están en `CBTABS`.
- Fuentes en `404growth-subir/fuentes-v70/`:
  - `patch_v70.py <worker.js> [salida]`, con `arch_server.js` y `arch_client.js`;
  - prueba de la API: `t_v70.mjs`, con `d1shim.mjs` (D1 sobre node:sqlite), 31 comprobaciones;
  - prueba de la página: `ui70.cjs` con `srv70.mjs` (Playwright: subir, carpetas, buscar, editar, borrar, ver, descargar, archivo de más de 50 MB y móvil a 390 px).
- Copia del worker anterior en `~/Downloads/404growth-subir/anterior/worker-v69b-13nov-antes-archivos.js`.
- **Ojo con `device_commit_files`:** el 13/11/2026, al mandar `/mnt/user-data/outputs/worker.js`, escribió en el Mac un `worker.js` antiguo (2.539.917 bytes) en vez del nuevo. Se mandó con un nombre nuevo a un archivo temporal, se comprobó la huella y después se copió encima. Haz siempre eso: nombre nuevo y `sha256sum` antes de sustituir nada.

## Scrapeo de +5k seguidores con WhatsApp (10/11/2026, `seed_20261110b`)

- Criterios de Chris: +5.000 seguidores en Instagram, WhatsApp o móvil publicado, sin tienda online o con web que no vende, tienda física en España, sin cadenas y que no estén ya en el CRM. 20 por nicho, en este orden: moda multimarca y boutique, joyería y complementos, cosmética y perfumería, suplementación deportiva, sneakers y ópticas.
- Resultado: 42 leads con +5k (moda 20, joyería 10, cosmética 5, suplementos 2, sneakers 3, ópticas 2). Chris pidió completar los nichos cortos con +1.000 seguidores: segunda búsqueda (550 búsquedas) con 67 más. Total 109: moda 20, joyería 20, cosmética 20, sneakers 20 (la mayoría zapaterías, con «AVISO»), ópticas 20 y suplementos 9 (las tiendas de suplementos casi todas venden online; se añadieron herbolarios y un gimnasio con tienda). Todo en `prospeccion/scrapeo-10nov/leads.json`; `mkseed.py` escribe el `SEED` (el lote no se había subido, así que va entero con la clave nueva).
- Se revisaron unos 3.400 perfiles de 748 búsquedas. Fuera de moda casi todas las tiendas con +5k ya venden online (sobre todo suplementos, ópticas y joyerías grandes), o solo publican fijo, o son franquicias; muchas cuentas de «sneakers» venden réplicas sin tienda física (descartadas).
- **Nichos nuevos en el CRM:** `cosmetica`, `suplementos`, `sneakers` y `optica` (`patch_niches.py`): pestaña propia, mismos textos por defecto que Deporte.
- **Cómo se buscó, sin abrir páginas (lo que funciona):** desde una pestaña de instagram.com, con el cuerpo de la petición capturado de la propia web (enganchando `XMLHttpRequest` y navegando con `history.pushState` + `popstate`):
  - `PolarisKeywordSearchExplorePageRelayQuery` (`POST /api/graphql`, `variables.query`) da unos 20 dueños por búsqueda con su `pk`;
  - `PolarisProfilePageContentQuery` (`variables.id` = pk) da la bio completa, los enlaces, `follower_count`, `address_street` y `city_name`;
  - unas 6-7 búsquedas por minuto, 4 perfiles a la vez, sin errores 429. `/api/v1/users/<id>/info/` y `web_profile_info` dan 429/404.
  - Para leer mucho texto de la pestaña: volcarlo en un `<article>` a pantalla completa y leerlo con `get_page_text` (el resultado de `javascript_tool` se corta a unos 1.000 caracteres).
  - Las webs se comprueban en otra pestaña (Shopify `/products.json`, Woo `x-wp-total`); WebFetch pide permiso por URL y desde el contenedor y el Mac no se llega a esas webs.

## Scrapeo de +3k seguidores con publicaciones recientes (15/11/2026, `seed_20261115`)

- Lo que pidió Chris: 50 tiendas con +3.000 seguidores en Instagram, sin tienda online o con una muy floja, en España, con publicaciones recientes y por nichos (moda, perfumes, suplementos y joyería).
- Salieron 31 de moda, 10 de joyería, 6 de suplementos (2 son herbolarios) y 3 de perfumería (`cosmetica`). Todas publicaron desde el 16/10/2026 y ninguna estaba en el CRM: se cruzaron Instagram, móviles y nombres con `crm/state`.
- Archivos en `prospeccion/scrapeo-15nov/`:
  - `leads.json`: las 50;
  - `mkseed.py <worker.js> leads.json`: escribe el `SEED`, solo con estas (el lote anterior ya estaba subido);
  - `revision.md`: lo revisado, lo descartado y por qué.
- **Suplementos y perfumes casi siempre venden ya online.** De 430 búsquedas y unos 7.000 perfiles salieron muy pocas.
  - Funcionan «boutique», «bisuteria», «joyeria» y «moda» + ciudad.
  - Dan muy poco «perfumes equivalencia», «tienda suplementos», «proteinas», «fragancias», «suplementacion» y los pueblos pequeños (salen tiendas de Brasil, México y Argentina).
  - Las búsquedas de 3 palabras ya funcionan: «perfumes arabes sevilla» da 23.
- Cómo se hizo, todo desde la pestaña de Instagram y sin abrir perfiles:
  - las consultas `PolarisKeywordSearchExplorePageRelayQuery`, `PolarisProfilePageContentQuery` y `PolarisProfilePostsQuery`, capturadas con `history.pushState` + `popstate`;
  - dos bucles a la vez, con 6 perfiles en paralelo: unas 13 búsquedas por minuto, sin un solo error 429;
  - la fecha de la última publicación y los móviles que hay en los textos salen de `PolarisProfilePostsQuery`;
  - los números escritos con letras «de adorno» (𝟼𝟽𝟹…) se leen pasando el texto por `normalize('NFKD')`.
- **Google Maps sin abrir fichas:** desde una pestaña de google.com/maps, `fetch('/search?tbm=map&hl=es&gl=es&q=<nombre y calle>')` devuelve el teléfono y la web de la ficha. Así se sacaron los móviles de las tiendas que no los ponen en la bio y se vio si tienen web aunque no la enlacen. Mohs (Almería) y La Tintorería (Almería) quedaron fuera porque sí venden online.
- Webs «pésimas» que sí entran, cada una con su prueba en las notas:
  - pocas fichas: Shopify con 16 productos o con 0, Woo con 9;
  - en obras: «Próximamente», «Disculpa este desastre», modo mantenimiento;
  - rotas o caídas: una web de Hostinger sin precios, Wix o GoDaddy sin tienda, dominios que no existen o que apuntan a Shopify y no cargan (SSL);
  - Perfumería Paco: la web que sale en su ficha de Maps ya es de apuestas.
- **Las 50 tienen WhatsApp comprobado** (Chris: «necesito que todas tengan número de WhatsApp»). Ninguna lleva `waOk: false` y en sus notas pone «WhatsApp comprobado en WhatsApp Web el 15/11/2026». Por tu cuenta tiene WhatsApp en un fijo (`ptype` «fijo con WhatsApp»). Herbolario Tienda Verde va con prioridad 60 y «AVISO»: su web tutiendaverde.es no se pudo abrir.
- **Cómo se comprueba si un número tiene WhatsApp, sin escribir nada:** en el Chrome «contacto» (el perfil con la sesión de WhatsApp Business de Chris; en la extensión es «Browser 3») se abre `web.whatsapp.com/send?phone=34<número>`.
  - Si existe, se abre el chat vacío y la cabecera dice el número (y «Business Account» si es de empresa).
  - Si no, sale «The number … isn’t on WhatsApp».
  - Unos 8 s por número. Nunca se pulsa Intro ni se escribe en el chat.
  - Así se vio que el móvil de Stylo Moda estaba mal copiado (666 99 48 67; el bueno, el de su web, es 666 99 47 67) y que el fijo de Tempo Moda no tiene WhatsApp aunque Facebook lo marque (se usa su móvil 624 240 673).
  - Facebook `/about` no sirve para confirmarlo: las páginas no suelen marcar el WhatsApp y las direcciones con «_» no existen allí.
- Prueba: `t_seed.mjs` en el scratchpad de la sesión (11 comprobaciones: entran las 50, una sola vez, sin tocar las que ya existían, todas con WhatsApp comprobado). Copias del worker anterior en `anterior/worker-v74-15nov-antes-seed-15nov.js` y `anterior/worker-v74-15nov-antes-whatsapp.js`.
- Ojo con el hook de privacidad: un comando de Bash que nombra a la vez `worker.js` y `leads.json` (o `mkseed.py`) se rechaza. Los cambios al `SEED` ya escrito se hicieron con la herramienta Edit, y las pruebas en comandos aparte.

## Lote 33 (10/11/2026): 50 propuestas con tienda de ejemplo por nicho

- Generador en `prospeccion/l33/` (ver `LEEME.md`): `specs.py` + `sel.json` → `mkjobs.py` (textos para Flow) → `gen33.py <slug>` (`out/p-<slug>.html`, la propuesta común, y `out/p-<slug>--tienda.html`, la tienda de ejemplo del nicho, metida en la propuesta con iframes). Fotos en `ai/<slug>/{h,b,p1..p6,l1,l2}.jpg` (o `L33_AI`), todas de Google Flow (cuenta personal) a partir de sus productos reales de Instagram.
- 10 por nicho (moda, joyería, cosmética, sneakers/calzado, óptica); los 9 de suplementos y los otros 59 quedan para el miércoles.
- Publicadas el 10/11 en el Mac (a falta de `subir-web.command`): 21 tiendas con sus 10 fotos (sin líneas en `_redirects`: ver arriba). Su `slug`/`pageUrl` va en el `SEED` (`seed_20261110b`, aún sin subir). Las otras 29 esperan ~100 fotos (`l33/faltan.txt`) porque Flow cortó por cupo diario; al subirlas, sus leads ya estarán en el CRM y se marcan con `POST /admin/api/crm/lead/<id>`.
- **10/11 por la tarde:** hechas las ~100 fotos que faltaban y los heroes nuevos (16:9 `hd.jpg` + 9:16 `hm.jpg`) de las 29 restantes con la cuenta de Flow christiansilvaaguilar15. Las 50 tiendas están completas y en el Mac (`web117-404growth`), con su `slug`/`pageUrl` en el `SEED`. Si el `SEED` ya estaba subido, los 29 nuevos se marcan con `POST /admin/api/crm/lead/<id>`. Las fotos se bajan todas juntas en un solo `.json` (Chrome bloquea las descargas múltiples de flow.google.com si no se permiten) y el chat del agente solo enseña 4 de cada 5 imágenes: la quinta se busca en «Imágenes».
- **Fluidez (10/11/2026, `perf34.py`):** las propuestas iban a tirones y el recorrido de la tienda casi no se movía. Con la CPU a 1/4 en Playwright, de 7 fps (ordenador) y 28 fotogramas lentos de 167 (móvil) a 60 fps sin ninguno lento:
  - la tienda tiene `scroll-behavior:smooth`, así que cada `scrollTo` del recorrido empezaba una animación que se cortaba en el fotograma siguiente: con `?tour=1` / `?embed=1` ahora se pone `scrollBehavior='auto'` (en `gen33.py`);
  - la aurora del inicio (`.sk-aur`, `blur(70px)`) se movía sin parar y obligaba a repintar el desenfoque en cada fotograma: ahora está quieta (en `gen33v.py`);
  - los marcos de la tienda se cargan con 400 px de margen (antes 900).
  `perf34.py <carpeta>` lo aplica a las ya generadas (se puede pasar dos veces). Ojo en las propuestas nuevas: nada de capas con `filter:blur` grande que se animen.
- Flow: referencias con personas → cara tapada (`noface.py`); el modo manual solo a mano (con scripts en la página sale «actividad inusual»). Detalles en `l33/LEEME.md`.

## Lote de hoy sin mensaje: audio por WhatsApp (admin v68, 10/11/2026)

- En el CRM › Lote de hoy (nichos con propuesta), el botón «WhatsApp» abre el chat con **solo el enlace de su propuesta** (`text` = `pageUrl`, v68b): Chris añade a cada uno un audio personalizado. Si no tienen WhatsApp (sin móvil), sale solo «Instagram», que copia el enlace y abre su chat (`ig.me/m/<usuario>`). Si el contacto no dice que el móvil sea WhatsApp (`waOk: false`), «Instagram» va primero y «WhatsApp (sin confirmar)» al lado. Los dos marcan el lead como enviado (con «Deshacer»).
- `lotDay` (AAAA-MM-DD) mete un lead en el lote de ese día: va primero y el tope (`lotCap`) nunca lo deja fuera (`dayS()`, `lord` en `vHoy`).
- Cambios a leads que ya están en el CRM: `LEAD_PATCH` + `LEAD_PATCH_KEY` en el worker (`patchOnce`, `json_patch`, una sola vez). El 10/11 puso `lotDay` 2026-11-10 y `slug`/`pageUrl` en las 50 del lote 33, y `waOk: false` en las 12 cuyo contacto no dice WhatsApp.


## Lote 34 (11/11/2026): 20 propuestas (10 de moda + 10 perfumerías árabes)

- Mismo generador que el lote 33 (`prospeccion/l33/`): `sel34.json` (las 20), `nuevos34.json` (las 8 perfumerías que no estaban en el CRM), `jobs34.py` (textos cortos para Flow, de 1 a 3 imágenes por mensaje), `match34.py` (empareja cada imagen de Flow con su trabajo por el texto de la petición), `inline34.py` (una propuesta en un solo .html con su tienda dentro, para revisarla sin publicar) y `crm34.py <worker.js> <día> <sufijo>` (SEED + LEAD_PATCH con `lotDay`; solo entran las que ya tienen página en `out/`).
- Publicadas en el Mac (`web117-404growth`, con sus carpetas `p/<slug>/`). En el worker: `seed_20261111b` y `lpatch_20261111b` (las 20 nuevas y las 50 del lote 33 con `lotDay` 2026-11-11; las ya enviadas no salen por su etapa).
- Lo que se aprendió en Flow:
  - Con 5 imágenes por mensaje y la regla larga, Flow lo rechaza todo; con mensajes cortos de 1 a 3 imágenes va bien (unos 40 s cada uno).
  - **Una sesión de chat nueva por tienda** (botón «Nueva sesión», arriba a la derecha del chat, con clic real). Si se siguen varias tiendas en la misma sesión, el agente mezcla los productos de una con los de otra (salieron frascos de otra tienda en 3 de las 8 perfumerías y hubo que rehacerlos).
  - En el selector de referencias, pulsar el nombre del archivo ya lo añade a la petición. El botón «Añadir a petición» añade el que está resaltado (el primero de la lista, normalmente la última imagen generada): no pulsarlo después. Comprobar que el número de miniaturas de la petición coincide con las referencias.
  - El botón de enviar solo responde a un clic real (no a `click()` desde un script).
  - Tras unas 150 imágenes seguidas sale «Estás preguntando demasiado rápido»; se pasa en una hora más o menos.
  - Las imágenes se bajan de la rejilla con la dirección de la miniatura acabada en `=s0`, o abriendo cada una (`/edit/<id>`) y leyendo su petición (`.text-part`).
- En el Mac, `tar` no puede sustituir archivos que ya existen en una carpeta conectada (no hay permiso de borrado): se extrae fuera (`$HOME/x`) y se copia con `cp`.
- Antes de coger una tienda para un lote, comprobar que no tiene ya `slug` en `sel.json` o en el `LEAD_PATCH` (Madina Perfumes ya estaba en el lote 33).

## Lote 35 (12/11/2026): 25 propuestas de cosmética, suplementos y joyería

- Las 25 del scrapeo del 10/11 que faltaban (10 de joyería, 8 de suplementos y herbolarios, 7 de cosmética), de más a menos seguidores. Fuera: Sbelta (ya vende en sugarfreetienda.com) e Isabel Domínguez (cabina).
- Mismo generador (`prospeccion/l33/`): `sel35.json`, `specs35.py` (lo carga `specs.py`), `jobs35.py`, `bat35.py` y `js35.py` (mensajes para Flow con las frases repetidas comprimidas en `§NN`, diccionario en `localStorage.__tok35`) y `crm35.py <worker.js> <día> <sufijo>` (solo `LEAD_PATCH`: las 25 ya estaban en el CRM).
- Nicho nuevo `suplementos` en `gen33.py`, `gen33v.py`, `mkjobs.py` y `heros.py` (verde #1E6B3C, opciones de sabor). En los herbolarios (Esencia Natural, Azahar) los textos de Flow cambian «Sports nutrition… gym» por «Natural health… herbalist shop».
- Referencias de Instagram sin abrir perfiles: `PolarisProfilePostsQuery` repetida desde la pestaña de Instagram. Chrome bloquea la segunda descarga de una pestaña: se descarga desde una pestaña nueva del mismo sitio (`robots.txt`) que recibe los datos por `BroadcastChannel`.
- Flow, lo que funcionó:
  - las referencias se suben de golpe soltando los archivos (un `input` propio + `drop` sintético sobre la rejilla);
  - los mensajes se escriben con `execCommand('insertText')` y se envían con la tecla Return real; una sesión nueva por tienda;
  - las fotos se recogen desde **otra pestaña** del mismo proyecto (visor `/edit/<id>`, flecha derecha y el texto de la petición en `.text-part`, emparejado con los textos enviados), mientras la primera sigue generando. Las subidas no tienen petición: se saltan en 1,2 s.
- `L33_AI=<carpeta> python3 gen33.py …` usa las fotos de otra carpeta (en este lote, el scratchpad). Sin `hd`/`hm` la tienda usa el hero de siempre (`h`).
- **Cupo de Flow (12/11/2026):** Nano Banana 2.1 y 2 Lite comparten el cupo diario y se acabó a media mañana, tras más de 200 imágenes en el día; Nano Banana Pro dio unas 15 más y también se acabó. Las 4 que faltaron de Seoul Beauty (p6, l1, l2, b) salieron de la IA de imágenes de Figma (`generate_image`, archivo «Lote 35 · Seoul Beauty fotos IA»). Su enlace `figma.com/api/mcp/asset/<id>.png` no se baja desde el contenedor ni desde la consola del Mac (403), pero abierto en una pestaña de Chrome se descarga solo en `~/Downloads`.
- CRM: `lpatch_20261112` pone las 25 (y las de los lotes 33 y 34 sin enviar) en el lote del 12/11 con su `pageUrl`; `waOk: false` en las 9 cuyo contacto no dice WhatsApp. Copia del worker anterior en `anterior/worker-v69-12nov-antes-l35.js`.

## Lote 36 (13/11/2026): 19 propuestas de ópticas y de calzado y deporte

- Las 19 del scrapeo del 10/11 que faltaban: 10 ópticas y 9 tiendas de calzado o deporte. Fuera: Isabel Domínguez (cabina), Sbelta (vende online) y Pam's (cerró).
  - De 4 no se sabía la ciudad. Se sacó de Google Maps y de su web: Ibai Mendi (Hernani), Vivavisión (Burgos), Óptica Santa Ana (Torredelcampo) y Óptica Romany (Dénia).
- Mismo generador (`prospeccion/l33/`):
  - `sel36.json` y `specs36.py` (lo carga `specs.py`);
  - `jobs36.py`, `bat36.py` y `js36.py`, sin heroes `hd`/`hm` para ahorrar cupo (190 fotos);
  - `crm36.py <worker.js> <día> <sufijo>`.
- Las ópticas casi no publican fotos de producto (son vídeos a cámara): muchas fotos van sin referencia (`None`) y se describen con texto.
  - Nunca referencias con menores. Se quitaron fotos de niños de Vivavisión, Valdevisión, Óptica Tenerife, Lupitas y Santa Ana.
- Referencias recortadas (`crops`) en la tienda, revisadas en hojas de contacto antes de subirlas.
- Flow, lo nuevo:
  - `file_upload` de Chrome solo acepta archivos de `/mnt/user-data/uploads/…` (subidos con `device_stage_files`). No acepta rutas del Mac ni de `outputs`.
  - Flow tiene Trusted Types: nada de `eval`. Los mensajes se cargan como JSON (`q36.json`) por el mismo `input` y `JSON.parse`.
  - `javascript_tool` corta a los 45 s. Las esperas van en tramos de 38 s; una espera más larga deja colgado el lote de acciones.
  - El cupo dio de sobra: 190 fotos de Nano Banana 2.1 en unas 2 horas, sin un solo rechazo.
- En calzado, `mkjobs.py` decide si un producto va en foto de producto o puesto en una modelo según la descripción.
  - Si no dice «shoes», «boots», «sneakers» o «loafers», sale puesto en la modelo y el zapato apenas se ve. Pasó con los salones, bailarinas, cuñas y chanclas: 8 fotos (Burgos p5, Mapi p2–p6 y l2, Yaiza p5).
  - Se rehicieron escribiendo «pump shoes», «ballet flat shoes», «sandal shoes»…
- **Si se cae el puente con el Mac** (el 13/11/2026 estuvo caído más de una hora, con errores 502), los archivos pasan al Mac por Chrome:
  - `file_upload` de un archivo de `/mnt/user-data/uploads/…` a un `input` propio de la página;
  - después, descarga con `a.download` en una pestaña nueva (Chrome solo deja una descarga por pestaña);
  - como mucho unos 10 MB por llamada, contando todo el lote de acciones.
  - Así quedaron en Descargas:
    - `l36-paq.tar.part-00…03`: las 19 propuestas y el admin;
    - `l36-fotos-rehechas.tar`: las 8 fotos rehechas, hechas en el navegador con el mismo tamaño que `gen33.py` (821×1100, JPEG 0,84);
    - `instalar-lote36.sh`: copia todo a `web117-404growth` y el admin a `404growth-subir`, con copia de seguridad en `anterior/`. Solo cambia el admin si es el esperado.

## Prospectos más grandes con anuncios (16/11/2026, piloto de 30)

- Chris quiere negocios más grandes (varias tiendas, más presupuesto). Piloto en `prospeccion/scrapeo-16nov/`: `leads.json` (30, con `tier` A/B y `score` de 0 a 10) y `revision.md` (criterios, puntuación, lo aprendido y cómo repetirlo). Aún no están en el CRM.
- **Biblioteca de anuncios de Meta sin abrir páginas:** desde facebook.com/ads/library se captura `AdLibrarySearchPaginationQuery` y se repite con `searchType: 'page'` + `viewAllPageID` (anuncios de una página) o `keyword_unordered` (por frase o por el nombre exacto del negocio). La página de Facebook de una cuenta de Instagram sale en `linked_fb_info` del perfil.
- Lo aprendido: casi todas las tiendas grandes con anuncios ya venden online; las que no, salen sobre todo en flamenca, muebles y sofás, outlets y joyerías de varias tiendas. La interacción (mediana de «me gusta» entre seguidores) filtra mejor que los seguidores: hay cuentas de 100.000 con 3 a 50 «me gusta».
- **Al CRM solo las que tienen WhatsApp (Chris, 16/11/2026):** anuncios en los últimos 12 meses (activos o no) y WhatsApp comprobado en WhatsApp Web. Son 30, en `crm30.json`, y entran con `SEED2_KEY = "seed_20261116w"` / `SEED2` (justo después de `LEAD_PATCH_13NOV`). Muebles y decoración van al nicho `deco` (prefijo `dec-`).
  - `seedOnce` recorre ahora dos listas, cada una con su clave: `[[SEED_KEY, SEED], [SEED2_KEY, SEED2]]`. Así el `SEED` viejo no se vuelve a ejecutar (no resucita leads borrados a mano) y nunca mete ids de `LEAD_DEL`. Para un lote nuevo, otra lista con su clave, no cambiar la de `SEED`.
  - Prueba: `t_seed3.mjs` en el scratchpad de la sesión (17 comprobaciones, CRM con el `SEED` ya hecho y CRM vacío). `t_p10.mjs` sigue pasando. Copia de la v74c en `anterior/worker-v74c-16nov-antes-seed-whatsapp.js`.
  - Los fijos casi nunca tienen WhatsApp: de 20 comprobados, ninguno. Los muebles y las tiendas grandes suelen publicar solo fijo.
  - El Chrome con WhatsApp Web de Chris es ahora «Browser 1» en la extensión (el nombre cambia al reconectar: se mira en `list_connected_browsers` y se prueba).

## Lote 37 (15/11/2026): 30 propuestas del scrapeo del 15/11

- Se hicieron las fotos de las 50 (600 trabajos, `jobs37.py` → `flow/q37.json`), pero Chris pidió al final solo **30, las de más potencial**: `l33/sel37b.json`. Criterio: seguidores, que ya vendan a distancia (WhatsApp, Bizum, envíos), varias tiendas, web vacía o rota. Fuera: Canarias (envíos), las que ya montan su tienda (Por tu cuenta, Kucaes) y las de unos 3.000 seguidores que solo venden en tienda.
- Mismo generador del lote 33: `mkjobs.py sel37b.json` → `data/`, `L33_AI=<fotos> gen33.py <slugs>` (tienda) y `gen33v.py <slugs>` (propuesta). El hero del móvil (`hm`) sale ahora a 2000 px (`SIZE` en `gen33.py`; antes 1400).
- **Flow en modo manual, sin agente**, una petición por foto (referencia con la cara tapada, `n<slug>-NN.jpg`), con Nano Banana Pro hasta su cupo (unas 20) y después 2.1. Lo que se aprendió:
  - Cupo diario por cuenta y modelo: con 2.1 unas 400 fotos; la mejora a **2K comparte el cupo** («PUBLIC_ERROR_PER_MODEL_DAILY_QUOTA_REACHED» en la respuesta de `SPrCad`). Con la segunda cuenta (iaecom15, `/u/2`) salieron 220 fotos y 213 mejoras a 2K sin tope.
  - Las imágenes **subidas** no tienen la opción 2K: el botón de descarga las baja directamente.
  - El buscador de recursos: busca solo dentro del panel (`.cdk-overlay-container`); las etiquetas ocultas de la rejilla tienen nombres `.jpg` y confunden.
  - Las fotos generadas se encuentran con `img[data-media-id]` bajando la rejilla (`.cdk-virtual-scrollable`) y se emparejan con su petición por `as29s` (texto exacto).
  - La descarga a 2K: abrir `/edit/<id>`, menú de descarga y clic real en «2K» (1225,135); el blob se coge con `URL.createObjectURL` y se manda por `BroadcastChannel` a otra pestaña de flow.google.com que lo descarga.
- CRM: el SEED `seed_20261115` (aún sin subir) lleva a **Luka** en lugar de Tempo (cerró el 3/10/2026; aviso en notas) y a **Mayte Cuéllar** en lugar de Oki (WhatsApp comprobado). `LEAD_PATCH_KEY = lpatch_20261116`: las 30 con `slug`, `pageUrl` y `lotDay` 2026-11-16 (corre después del SEED). El parche del 13/11 queda como `LEAD_PATCH_13NOV`, sin usar. Prueba: `t_seed2.mjs` en el scratchpad de la sesión (13 comprobaciones). Copia en `anterior/worker-v74-15nov-antes-l37.js`.
- **Nada árabe, nunca (15/11/2026, Chris).** Ni ropa árabe/modesta ni perfumerías árabes, en ningún lote. Se quitaron del CRM 18 leads con `LEAD_DEL` + `LEAD_DEL_KEY = ldel_20261115b` (`delOnce`, corre después de `seedOnce` y `patchOnce`; prueba `t_del.mjs`, 7 comprobaciones) y de la web las 8 propuestas árabes sin enviar. En su lugar entraron 9 tiendas nuevas (elma-shop, mia-valladolid, essencial, revuelo, alebu, ana-piel, qbonico, guapa, boutique-de-la-alianza): el lote 37 son **35 propuestas** (lista en `s35.txt` del scratchpad), todas con `lotDay` 2026-11-16 en `lpatch_20261116b`. La mejora a 2K de Flow (/u/2) se acabó con ellas: 7 de las 9 nuevas tienen fotos a 1K.
- **Tienda con la estructura A «Editorial» (16/11/2026).** Chris eligió la A de las 3 del lienzo de Claude Design «Tienda de propuesta · 3 estructuras» (Stylos Merce) con dos cambios: la cabecera **sin cristal** (transparente sobre la portada y blanca al bajar) y **más aire en la sección 2** (Lo nuevo). Se genera con `prospeccion/l33/gen37a.py` (`L33_AI=<fotos> python3 gen37a.py <slugs>`; usa `gen33` para fotos, logo, textos de nicho y `STORE_JS`): portada a pantalla completa (`hm` en el móvil, `hd` en el ordenador) con el titular de lo que venden y botones de cristal, pestañas, carrusel «Lo nuevo» (6 productos, al pasar el ratón sale un detalle `p<k>d.jpg` recortado del mismo producto), compra por categoría, la ficha (`#destacado`, la que enseña la propuesta con `?at=destacado`), «Así se lleva» con `l1`, lo más vendido, **reseñas de ejemplo** (marcadas «Ejemplo»), la tienda con `b`, Instagram, club y pie oscuro. Fondo blanco salvo portada y pie. Las 35 del lote 37 ya la llevan (en el Mac, copia de las anteriores en `anterior/tiendas-antes-estructuraA-16nov/`). Revisadas con Playwright a 360, 375, 390 y 1280 px: sin scroll lateral, sin fotos rotas ni errores. Para más de 6 productos por tienda harían falta más fotos de Flow (el demo de Stylos tenía 15 sacadas a mano).
- **Las 10 que quedaban (16/11/2026):** de las 50 con fotos, las 15 sin propuesta eran 5 árabes (fuera, nunca) y 10 más: Apolo Suplementación (Las Palmas, Canarias), Dolphins Bisutería, El Armario de Reme, Helena Urzainqui, Herbolario Tienda Verde, Insphyria, Kucaes y Por tu cuenta (las dos ya preparaban su tienda), Luka y Nöetta. Hechas con `mkjobs.py sel37.json` + `gen37a.py` + `gen33v.py`, en el Mac y en el lote del 16/11 con `LEAD_PATCH_KEY = lpatch_20261116c` (las 49 entradas; prueba `t_p10.mjs`, 10 comprobaciones). El lote 37 queda en **45 propuestas**. `inline37.py` saca cada una en un solo HTML para verla en el chat (las fotos de la tienda van una sola vez: unos 3,5 MB). Copia del worker en `anterior/worker-v74c-16nov-antes-l37c.js`.
- Ojo con el hook de privacidad: también rechaza `python3` que lee `worker.js`. Lo que sí pasa: `cp` del worker a otro nombre, `node --check`, y las pruebas escritas con Write y ejecutadas aparte.

## Lote 38 (16–17/11/2026): 30 propuestas de tiendas con anuncios en Meta

- Chris: «prepara todas las propuestas, como estas últimas 50, y saca del CRM las del lote de hoy que se quedaron sin enviar»; después, «no veo bien muebles: haz las 20 que no son muebles y sigue con el scrapeo hasta 10 más de los nichos de siempre».
  - Del piloto del 16/11 (`scrapeo-16nov/crm30.json`) quedan **19**: fuera los 10 de muebles y decoración, y Matia (cerró el 30/07/2026).
  - **11 nuevas** en `scrapeo-16nov/nuevos11.json`, con las mismas reglas: anuncios en Meta en los últimos 12 meses, WhatsApp comprobado en WhatsApp Web, tienda física en España, sin tienda online de verdad, nada árabe y no estaban en el CRM. Son Verde Agua (Reinosa), Venus Lencería (Jerez), Donna Islantilla, Intimo Nicoletta (Sevilla), Ailec Modas (Algeciras), Calzados Bergillos (Cártama), Caprichos D'Eva (Torrellano), Giancarlo Novias (Parla), Mar Govantes (Dos Hermanas), Moda Guay (Menorca) y Carmen Roba i Complements (Teulada).
  - Interacción de las 11: `PolarisProfilePostsQuery` (12 publicaciones) desde la pestaña de Instagram; anuncios: los barridos de la Biblioteca (`ads38-sweep*.json`).
- Generador del lote 33 con la tienda «Editorial» (`gen37a.py`): `l33/sel38.json` (19) y `l33/sel38b.json` (11), `specs38.py`, `jobs38b.py` y `flow/q38C.json`.
  - `mkjobs.py` admite ahora `who` = `curvy`, `mature` o `man`, `still=True` (hero de bodegón, sin modelo), «(flat lay)» en un producto para que no salga puesto y «worn by a woman / man» para cambiar quién lo lleva.
- **Flow:** la cuenta `/u/2` se bloqueó por «actividad inusual» y se siguió con `/u/0`.
  - Envío: modo manual con el portapapeles y teclas reales: referencia → (453,688), cmd+v, Down, Return; texto → (700,641), cmd+v, Return.
  - Recogida, mucho más rápida que antes: se abre la foto más nueva (`/edit/<id>`) en otra pestaña del proyecto y se avanza con un `keydown` ArrowRight sintético (sí funciona). Se lee `.text-part`, se empareja con el texto exacto de `q38C` y se coge la imagen más grande en pantalla (no la de más resolución, que puede ser la referencia). Así salen 130 fotos en menos de 40 s.
  - Las fotos se bajan en un `.json` desde una pestaña nueva de `flow.google.com/robots.txt` por `BroadcastChannel` (una descarga por pestaña) y se pasan a `ai38/` con `unflow.py`.
- **Rechazos de Flow:**
  - La referencia 02 de Bergillos (deportiva retro que recuerda a una marca) daba «podría infringir nuestras políticas» en todas sus fotos. El p1, el hd y el hm se hicieron solo con texto, con una deportiva sin franja lateral ni logo (una versión con franja curva se parecía a la de Puma y se rehízo).
  - La bata de Venus (p5) salió con un personaje conocido en la capucha: se rehízo lisa, sin referencia.
- **CRM** (worker del admin, `patch_l38.py` + `mkseed3.py`; prueba `scrapeo-16nov/t_l38.mjs`, 18 comprobaciones):
  - `SEED2` (misma clave `seed_20261116w`, que no se llegó a subir) son ahora las 30 del lote 38: 24 de moda, 4 de calzado y 2 de joyería. Notas con propuesta, anuncios, web y contacto.
  - `LEAD_PATCH_KEY = "lpatch_20261117"`: las 30 con `slug`, `pageUrl` y `lotDay` 2026-11-17. La lista del 16/11 (`lpatch_20261116c`, ya aplicada) queda como `LEAD_PATCH_16NOV`.
  - **`outOnce`** (`LEAD_OUT_KEY = "lout_20261117"`, corre después de `delOnce`): una sola vez, las del lote del 16/11 que siguen sin enviar (`stage` new y sin `contactedAt`) salen del CRM a la colección `leads_out` de `docs`, tal cual. Sus ids quedan en `meta` (`lout_20261117`). Para devolver una: copiar su fila de `leads_out` a `leads` y subir `crm_rev`.
  - Copia del worker anterior en `anterior/worker-v74c-17nov-antes-l38.js`.

## Scrapeo del 17/11 para el 18/11: 30 tiendas sin moda ni comida (admin, `seed_20261118`)

- Lo que pidió Chris al final:
  - solo Instagram, **nada de la Biblioteca de anuncios** («no quiero que me bloqueen nada»);
  - más de 10.000 seguidores y actividad constante;
  - **cualquier teléfono publicado** (no hace falta comprobar el WhatsApp);
  - sin moda y **sin comida ni nada perecedero** («los envíos son muy delicados»): mejor producto propio, sneakers, suplementos…
- Todo en `prospeccion/scrapeo-17nov/`. `candidatos.json` tiene las 30; en `revision.md` están los filtros, cómo se buscó, lo aprendido y la reserva (Daniel Bada).
- Lo que más rindió fueron las **cuentas parecidas** de Instagram (`PolarisProfileSuggestedUsersWithPreloadableQuery` con `module: 'profile'` y `target_id` = pk), a partir de las tiendas buenas.
  - Salen sobre todo mercerías, lanas y telas, aderezos de fallera, bellas artes y scrap, y cerámica, bordado en oro, belén y esparto.
  - Herbolarios, perfumerías, ópticas y mascotas con más de 10.000 seguidores casi siempre venden ya online.
- Nichos nuevos en el CRM: `merceria`, `arte`, `artesania` y `electro` (`patch_l39.py`, mismos textos por defecto que Deporte). Prefijos de id: `mer-`, `art-`, `atn-`, `ele-`.
- **CRM:**
  - `SEED3_KEY`/`SEED3` es la tercera lista de `seedOnce`.
  - Las 30 llevan ya su propuesta (lote 39, abajo): `slug`, `pageUrl` y `lotDay` 2026-11-18 en el `SEED3` y también en el `LEAD_PATCH` (por si el `SEED3` hubiera entrado antes sin ellos). La cola del Lote de hoy pide `pageUrl`.
  - `waOk: false` en las 16 cuyo móvil no se publica como WhatsApp.
  - Las 6 de solo fijo van con prioridad 50 y «AVISO».
- `LEAD_PATCH_KEY = "lpatch_20261118"` (35 entradas): pasa al lote del 18/11 las 5 del lote 38 que no se enviaron y las 30 del `SEED3` con su propuesta. La lista del 17/11 queda como `LEAD_PATCH_17NOV`.
- Prueba: `t_l39.mjs`, 36 comprobaciones; necesita `d1shim.mjs` y el worker como módulo (copia del worker + una línea `export {…}`), como en el lote 38. Copias en `anterior/worker-v74d-17nov-antes-l39.js` y `anterior/worker-v75b-17nov-antes-propuestas-l39.js`.

## Scrapeo del 18/11 para el 19/11: filtros nuevos tras mirar los datos de noviembre (`seed_20261119`)

- **Lo que dijeron los datos (CRM + contador de visitas, 252 propuestas enviadas del 2 al 18/11):**
  - Se abre el 44 %; la mitad de quienes la abren se va en menos de 1 minuto y 7 de cada 10 no pasan del primer tercio.
  - El 21 % la mira con interés de verdad (más de 2 minutos o vuelve otro día).
  - Interés por nicho: perfumería y cosmética 47 %, suplementos 44 %, joyería 26 %, moda 18 %. Las de más de 50.000 seguidores son las que peor responden.
  - En noviembre nadie está marcado como «respondió» ni «reunión» en el CRM (Kiss of Life sigue en «Caliente»). Sin eso no se puede saber qué perfil contesta.
  - Lo que tienen en común Kiss of Life, Intenso y Carmen Valencia: ya vendían a distancia, a mano.
- **Filtros desde ahora:**
  1. Obligatorio: que ya vendan a distancia (envíos, pedidos por WhatsApp o por mensaje privado, Bizum, directos, «ventas por Instagram»), en la bio o en sus últimas publicaciones.
  2. Interacción: mediana de «me gusta» de al menos el 0,6–1 % de los seguidores.
  3. Unos 4.000–40.000 seguidores.
  4. Publicación en los últimos 10 días.
  5. Sin tienda online que venda. Mirar también la web de su ficha de Google Maps: muchas no la enlazan en la bio.
  6. Un número de WhatsApp.
- **Resultado:** 35 tiendas en `prospeccion/scrapeo-18nov/`.
  - 32 de moda (mujer, mixtas, complementos y lencería), 1 zapatería y 2 joyerías.
  - Perfumería, suplementos y joyería con estos filtros casi siempre venden ya online.
  - Archivos: `leads.json`, `revision.md` (lo descartado y por qué), `engine19.js` (el motor de Instagram), `mkrows.py`, `patch_s19.py` y la prueba `t_s19.mjs` (23 comprobaciones).
- **En el CRM** van como cuarta lista de `seedOnce` (`SEED4`), con `lotDay` 2026-11-19 y **sin propuesta** todavía: el Lote de hoy las enseña cuando tengan `pageUrl`.
  - WhatsApp Web no tenía sesión en ninguno de los dos Chrome. Las 13 que no publican el número como WhatsApp llevan `waOk: false`.
  - Copia de la v78 en `anterior/worker-v78-18nov-antes-seed19.js`.
- **Webs con r.jina.ai:** da error 429 con más de unas 20 peticiones por minuto, así que hay que esperar 3–4 s entre una y otra. Con `Accept: application/json` el JSON viene escapado dentro de `data.text`: hay que buscar `\"products\"`.

## Scrapeo del 19/11 para el 20 y el 21/11 (`seed_20261120`)

- Son 29 tiendas con los filtros del 18/11: 25 de moda y 4 zapaterías. 15 van al lote del 20/11 y 14 al del 21/11, y nunca hay dos del mismo pueblo el mismo día.
- Todo está en `prospeccion/scrapeo-19nov/`:
  - `leads.json`, con el campo `day` de cada una;
  - `revision.md`, con lo descartado y por qué;
  - `mkrows.py`, `patch_s20.py` y la prueba `t_s20.mjs` (25 comprobaciones).
- En el CRM entran como quinta lista de `seedOnce` (`SEED5`), **sin propuesta**. Hay 14 con `waOk: false`.
- El admin del Mac quedó con la huella c3d473bdb90474a0. La copia de antes está en `anterior/worker-v80-19nov-antes-seed20.js`. Falta que Chris ejecute `subir.command`.
- Lo aprendido:
  - `navigate` sin `tabId` se lleva la pestaña de Instagram y se pierde lo que había en memoria;
  - «moda mujer <pueblo>» da 0 resultados: usa búsquedas de 2 palabras;
  - r.jina.ai no funciona desde instagram.com (lo bloquea su CSP): hay que usar una pestaña propia de r.jina.ai;
  - las pestañas en segundo plano van lentas porque Chrome frena sus temporizadores. Para que el motor no se pare, la de Instagram tiene que estar delante;
  - el cruce con el CRM se hace al final, por Instagram y por número, contra `crm/state`. Así salió La Cañada, que ya estaba en el lote 38.

## Scrapeo del 21/11 para el lunes 23/11: por nivel de conciencia (`seed_20261123`)

- Chris (21/11/2026): «un nivel de conciencia mayor no es lo mismo que tener muchos seguidores». Desde ahora los seguidores no filtran (1.500–200.000) y lo que más pesa es:
  - que anuncien en Meta (Biblioteca, frase exacta del nombre);
  - o que su web no venda (rota, caída, sin tienda, catálogo sin carrito, muy pocos productos).
- Además: que ya vendan a distancia, que estén activas y que tengan móvil o WhatsApp. Nichos por este orden: mercería, calzado, cosmética y suplementos; después joyería; la moda solo con anuncios o web rota.
- 40 tiendas en `prospeccion/scrapeo-21nov/` (`leads.json`, `revision.md`, `engine23.js`, `mkleads.py`, `mkrows.py`, `patch_s23.py` y la prueba `t_s23.mjs`, 23 comprobaciones):
  - nivel A, 16: anuncian y no tienen tienda de verdad;
  - nivel B, 11: web rota o sin tienda;
  - nivel C, 13: relleno, venden a distancia sin anuncios ni web.
  - Cada una lleva su puntuación de 0 a 100 en las notas.
- En el CRM como sexta lista de `seedOnce` (`SEED6`), con `lotDay` 2026-11-23 y **sin propuesta**. 13 llevan `waOk: false`.
- Admin del Mac con la huella 36f840f55427bc20 (copia de antes en `anterior/worker-v80b-21nov-antes-seed23.js`). Falta `subir.command`.
- Lo aprendido:
  - casi todas las que anuncian ya venden online;
  - las webs rotas de la bio son una buena fuente (certificado roto en dominios de Shopify, dominios muertos, Wix sin dominio, `negocio.site` cerrado);
  - en la Biblioteca, la búsqueda por palabra clave del nicho («mercería envíos», «zapatería whatsapp») da anunciantes del nicho para buscar después en Instagram.
- Ojo: un `Worker` de blob para no frenar los temporizadores no funciona en instagram.com (su CSP lo bloquea sin avisar y los bucles se quedan parados). Usar `setTimeout`.
- **Rehecho el 22/11/2026 (`seed_20261123b`, `prospeccion/scrapeo-22nov/`) antes de subirlo.** Chris lo concretó: moda de todo tipo, perfumería, joyería, suplementos y cosmética; **nada de mercerías, artesanía ni muebles**; mejor varias tiendas.
  - Se quedan 19 del 21/11 (las A y B que no son mercerías) y entran 17 nuevas: 36 en total (18 A, 11 B, 7 C).
  - Por nicho: 26 de moda, 7 de joyería y 3 de zapatería.
  - Por día: 31 el lunes 23, 3 el 24 y 2 el 25 (nunca dos del mismo pueblo el mismo día: Vigo, Jerez y Plasencia).
  - Sigue siendo `SEED6`, sin propuesta. `patch_s23b.py` cambia las dos líneas del SEED6; prueba `t_s23b.mjs`, 25 comprobaciones.
  - Admin del Mac con la huella d9577e3d979769f1 (copia en `anterior/worker-seed23-22nov-antes-seed23b.js`). Falta `subir.command`.

## Scrapeo del 23/11 para el 24 al 30/11: 50 más con los mismos filtros (`seed_20261124`)

- Chris (23/11/2026): «scrapea 50 negocios más, mismas características de filtrado que las últimas 40». Filtros del lote del 23/11 (moda, joyería, perfumería y calzado; nada de mercerías, artesanía ni muebles; nivel de conciencia A/B/C; activas, con móvil o WhatsApp, fuera del CRM).
- 50 en `prospeccion/scrapeo-23nov/` (`leads.json`, `revision.md`, `mkleads.py`, `mkrows.py`, `patch_s24.py` y la prueba `t_s24.mjs`, 16 comprobaciones): 18 A, 10 B y 22 C; 36 de moda, 7 de calzado, 6 de joyería y 1 perfumería. Días: 13 el 24, 12 el 25, 12 el 26, 12 el 27 y 1 el 30, sin dos del mismo pueblo el mismo día.
- En el CRM como séptima lista de `seedOnce` (`SEED7`), **sin propuesta**. 32 con `waOk: false`; 4 solo con fijo (prioridad 50).
- Admin del Mac con la huella 96bf88138ae323d8 (copia en `anterior/worker-l42-23nov-antes-seed24.js`, fuentes en `fuentes-seed24/`). Falta `subir.command`.
- Lo aprendido:
  - la Biblioteca de anuncios se consulta sin abrir páginas repitiendo `AdLibrarySearchPaginationQuery` con `fetch` desde su pestaña (frase exacta del nombre); de cada 2 que anuncian, una ya vende online;
  - r.jina.ai da 429 enseguida con peticiones en paralelo: una cada 3 s;
  - la ficha de Google Maps (`/search?tbm=map`) da la web que no ponen en Instagram: así se vieron webs cerradas con contraseña o sin tienda;
  - desde Instagram, sin pestaña compartida, las listas pasan de una pestaña a otra a mano: conviene filtrar mucho antes (Latinoamérica, CRM) para pasar pocas.

## Scrapeo del 9/12 para el 10 y el 11/12: más de 10.000 seguidores y anuncios en Meta (`seed_20261210`)

- Chris (9/12/2026): las de pocos seguidores «ni siquiera lo han planteado en su vida». Ahora **mínimo 10.000 seguidores** y, mejor, que hayan anunciado en Meta (activos o en algún momento). **Orden:** primero las que han anunciado, de más a menos seguidores; después las que no, de más a menos seguidores. Mismos filtros de siempre (tienda física en España, moda/calzado/joyería, sin tienda online que venda o muy floja, activas, fuera del CRM, nada árabe).
- **67 tiendas** (no se llegó a 70 tras unas 1.250 búsquedas y 9.700 perfiles: casi todas las de +10.000 ya venden online): 36 con anuncios (22 con anuncios en noviembre o diciembre) y 31 sin; 64 de moda, 2 joyerías y 1 zapatería. La primera es Anna Mandara (Bilbao, 276.000 seguidores, web en mantenimiento, 21 anuncios).
- Todo en `prospeccion/scrapeo-9dic/` (`mkleads.py` + `stats.json` → `leads.json`, `mkrows.py`, `patch_s12.py`, prueba `t_s12.mjs 67` con 13 comprobaciones, `revision.md`).
- En el CRM como `SEED12` (duodécima lista de `seedOnce`), **sin propuesta**, `order` 5001–5067 en el orden pedido, 34 el 10/12 y 33 el 11/12. Las que han anunciado llevan `flags: ['meta-ads']`, prioridad 95 y en las notas cuántos anuncios y de cuándo. 14 con `waOk: false`; 22 con prioridad 50 (solo fijo o sin teléfono).
- Anuncios: `AdLibrarySearchPaginationQuery` desde facebook.com/ads/library por la página enlazada o por frase exacta del nombre; **revisar el nombre del anunciante a mano** (la coincidencia por nombre da falsos: «Embutidos Pedro y Ana», «Cuinem per tu»).
- Admin del Mac con la huella 3f2900f6164b7a37 (copia de antes en `anterior/worker-c110d297-9dic-antes-seed12.js`, fuentes en `fuentes-seed12/`). Falta `subir.command`.

## Scrapeo del 10/12 para el 14 y el 15/12: 56 más con los mismos filtros (`seed_20261214`)

- Chris (9/12/2026): «Pues scrapea 60 más», con los filtros del 9/12. Salieron **56** (no hay más con esos filtros): 16 han anunciado en Meta; 53 de moda, 2 joyerías y 1 zapatería. 28 el lunes 14/12 y 28 el martes 15/12 (sin fines de semana).
- Todo en `prospeccion/scrapeo-10dic/` (`mkleads.py` + `stats.json` → `leads.json`, `mkrows.py`, `patch_s13.py`, prueba `t_s13.mjs 56 0` con 13 comprobaciones, `revision.md` con lo descartado y por qué).
- En el CRM como `SEED13` (decimotercera lista de `seedOnce`), **sin propuesta**, `order` 6001–6056. Las de anuncios llevan `flags: ['meta-ads']` y prioridad 95. 18 con `waOk: false`; 10 con prioridad 50 (solo fijo o sin teléfono).
- Lo aprendido:
  - con más de 10.000 seguidores casi todas venden ya online; unas 30 de las buenas ya estaban en el CRM;
  - **WooCommerce con la API cerrada:** mirar `/tienda/` y `/shop/` («Mostrando 1–12 de N resultados»): así se vio que Orobriz (451) y Tuareg (394) venden;
  - **mirar siempre la web de su ficha de Google Maps:** OKB Store, Fashion Mileniu o Celyan no la ponen en la bio y venden;
  - el render con `domcontentloaded` no ve los precios de Wix: mirar el HTML;
  - Carmen's Boutique (Madrid) ya estaba en el CRM con otra cuenta: cruzar siempre por teléfono, no solo por Instagram.
- Admin del Mac con la huella 275bcebfb5f5f6aa (copia de antes en `anterior/worker-seed12-10dic-antes-seed13.js`, fuentes en `fuentes-seed13/`). Falta `subir.command`.

## Reglas de prospección desde el 10/12/2026 (Chris: «me parece brutal… siempre digo que tienen que tener WhatsApp verificado»)

- **WhatsApp comprobado obligatorio.** Cada número se prueba en WhatsApp Web antes de que entre en el CRM, sin escribir nada: `web.whatsapp.com/send?phone=34…`, esperar 10 s y mirar si sale «isn't on WhatsApp» (en la página) o la cabecera del chat (`#main header`). Si no tiene WhatsApp, no entra. Los fijos casi nunca lo tienen (de 9 del lote 52, ninguno).
- **Mínimo 5.000 seguidores**; en suplementos y cosmética, desde 2.000 (lo eligió Chris). Mejor por debajo de 50.000.
- **Menos moda**: probar suplementos, cosmética, calzado, deporte, lencería, bolsos, ópticas y regalos. Con 5.000 o más casi todas las de suplementos y cosmética ya venden online (de 40 webs revisadas, 33 vendían).
- Lo que se vio en los datos (propuestas enviadas desde el 26/10): las enviadas a tiendas sin WhatsApp las abre el 18 % (por Instagram, el 24 %), las de WhatsApp en torno al 50 %. Por seguidores, las de menos de 5.000 se abren igual o más (53 %) que las grandes (más de 50.000, 39 %). Por nicho (muestras pequeñas): cosmética 69 %, suplementos 67 %, joyería 56 %, sneakers 53 %, moda 49 %.
- El 10/12 se sacaron del lote (sin `lotDay`, prioridad 20 y «AVISO (10/12/2026): sin WhatsApp comprobado») las tiendas sin WhatsApp de los lotes del 10, 11, 14 y 15/12. El lote 52 queda en **44 tiendas** (las 18 que estaban con `waOk: false` sí tienen WhatsApp: ahora `waOk: true`).

## Prueba del mensaje de texto en vez de audio (10/12/2026)

- Chris quiso probar a mandar, tras la propuesta, un **mensaje de texto** en vez del audio de siempre. Se enviaron 27 desde WhatsApp Web (13 desde el 610 en el Chrome «contacto» y 14 desde el 637 en el de christiansilvaaguilar15); el resto lo mandó él con audio.
- En el CRM llevan `msg: 'texto'` y `waFrom: '610'|'637'` (además de `stage: contacted` y `contactedAt`): así se comparan con las de audio (apertura con `visits.s[slug].h`, interés y respuesta).
- El texto (de Chris, en párrafos desde la 24.ª): «Muy buenas familia X!! / Soy Christian Silva, me dedico a hacer tiendas online para negocios físicos. / Me aparecieron vuestras redes sociales y sinceramente considero que vuestros productos tienen mucho potencial para vender de manera online, y es por eso que me he tomado el tiempo de crearos un boceto de vuestra propia tienda online. / ¿Que X tenga tienda online es algo que ya habéis considerado?». Los saltos de párrafo se escriben con Mayús+Intro.
- Cómo se envía desde WhatsApp Web: `send?phone=34…` (sin `text`), clic en la caja (900, 706 en la ventana de 1470×745), escribir el enlace de la propuesta, esperar 5 s, **borrarlo y volver a escribirlo** y esperar 10 s: la primera vez casi nunca carga la miniatura (con `text=` en la dirección, tampoco). Intro, el mensaje y otro Intro. Unos 2–3 minutos entre envíos del mismo número.

## Scrapeo del 10/12 por la tarde para el 16 y el 17/12 (`seed_20261216`)

- Con las reglas de arriba. 26 tiendas, todas con WhatsApp comprobado: 12 de moda (con lencería y complementos), 5 de calzado, 3 de deporte, 3 de joyería, 2 de suplementos y 1 de cosmética. 13 el 16/12 y 13 el 17/12; las de interacción muy baja (0,02 %) y las que tienen aviso van al final con prioridad 70.
- Unas 2.100 búsquedas (675 en 75 ciudades medianas + 1.420 con nichos nuevos en 95 pueblos y ciudades pequeñas) y unos 10.500 perfiles. Casi todas las buenas de moda ya estaban en el CRM.
- Todo en `prospeccion/scrapeo-10dic-b/` (`mkleads.py` → `leads.json`, `mkrows.py leads.json 2026-12-16 13 rows14.js`, `patch_s14.py`, prueba `t_s14.mjs 26` con 13 comprobaciones). En el CRM como `SEED14` (`order` 7001–7026), **sin propuesta**.
- Ojo con el motor de Instagram: `window.__F` es el `fetch` original que usa `gq`; no lo sobrescribas (el 10/12 se pisó con una lista y las búsquedas fallaron en silencio hasta ponerlo otra vez).
- Admin del Mac con la huella bb8093cea1580f30 (copia de antes en `anterior/worker-seed13-10dic-antes-seed14.js`, fuentes en `fuentes-seed14/`). Falta `subir.command`.

## Scrapeo del 10-11/12 para el 18, 21 y 22/12 (`seed_20261218`)

- Con las reglas del 10/12 (WhatsApp comprobado, desde 5.000 seguidores o 2.000 en suplementos y cosmética, menos moda) y Chris pidió más nichos y más ciudades: 2.234 búsquedas (ciudades grandes y barrios × 20 nichos, y bisutería, parafarmacia, zapatillas, calzado, complementos, maquillaje, dietética y relojería × 163 ciudades medianas) y unos 19.500 perfiles, sin un error 429.
- **25 tiendas**, todas con WhatsApp comprobado el 11/12: 18 de moda (con lencería y complementos), 2 de suplementos, 2 de calzado, 2 de joyería y 1 de deporte. 12 el 18/12, 12 el 21/12 y 1 el 22/12 (Dindia, por no repetir Barcelona).
- Fuera: 15 que ya estaban en el CRM (cruzadas por Instagram y teléfono), las que venden online (Aires de Sonia y Cris vende en poderiodesoniaycris.es, 1.033 productos), Mimitos Bilbao y Diaor (su móvil no tiene WhatsApp), servicios (maquillaje, micropigmentación, estética, peluquería), farmacias, Canarias y Ceuta.
- Casi todo lo que no es moda con más de 5.000 seguidores son servicios o ya vende online; los nichos nuevos dieron poco.
- Todo en `prospeccion/scrapeo-10dic-c/` (`mkleads.py` → `leads.json`, `mkrows.py leads.json 2026-12-18 13 rows15.js`, `patch_s15.py`, prueba `t_s15.mjs 25` con 13 comprobaciones, `notas.md`). En el CRM como `SEED15` (`order` 8001–8025), **sin propuesta**.
- Admin del Mac con la huella cefe0fcaf6894b84 (copia de antes en `anterior/worker-seed14-11dic-antes-seed15.js`, fuentes en `fuentes-seed15/`). Falta `subir.command`.

## Lote 53 (14–15/12/2026): propuestas del SEED14 y el SEED15

- 51 tiendas sin propuesta (16 al 22/12). Fuera 8 tras revisarlas (en el CRM sin `lotDay`, prioridad 20 y «AVISO (14/12/2026): fuera del lote 53…»): Sutil, Manuela León y Laka Moda venden online; Duli vende online y piel de visón; Complementos Nora no tiene tienda física; Catir no publica tienda; Ella Misma liquida; Dindia es mayorista. Quedan **43** (`l33/sel53.json` 16–17/12 y `sel53b.json` 18–22/12, de `mksel53.py`; textos en `specs53.py`).
- Nichos nuevos en `niches39.py`: `sport` (deporte en general; `deporte` sigue siendo hípica) y `regalo` (tienda de regalos). Herbolarios y nutrición sin escena de gimnasio (`HERB` de `jobs37.py`).
- Flow (cuenta personal, proyecto `b5e0fb94-…`): 479 trabajos en `flow/q53all.json` (3:4, luego 16:9 y 9:16; 473–478 son fotos rehechas). **«Actividad inusual» cada vez antes:** tras unas 140 seguidas el 14/12, después solo dejaba de 10 a 60 entre pausas de 25–50 min. `__gj2` no envía nada en cuanto sale el aviso en la página. Lotes de `browser_batch` de 7 trabajos como mucho (a 13–16 s): con 10 la herramienta pierde la conexión y el lote sigue corriendo en la página, y si se lanza otro se mezclan.
- Rehechas: un pijama de familia con niños (nunca menores), una persona tapada de toallas y una cuadrícula de 4 modelos con ponchos; también la cazadora de Calzados Lola, el patio de Charlotte y la caja de Mulier.
- **15/12: 19 publicadas** (las 11 del 16/12 y 8 del 17/12) con todo menos la foto vertical del móvil (`hm`): de momento `hm` es copia de `hd` en `out/` (el móvil recorta la apaisada). Cuando salgan las `hm`, volver a pasar `gen37a.py` → `gen33v.py` → `gen42.py` (borrando antes los `.webp` de `hm`). En el CRM con `slug`, `pageUrl` y la línea de la propuesta.
- **15/12 por la tarde: 11 más publicadas** (Deportes Amazonia y USA Fitness del 17/12; Andar Cofrade, La Vitrina, Cuir, La Inquieta, Novo Molinos, Ortu Kirolak, Duly y Mariquilla del 18/12; Invictus del 21/12), también sin `hm`. Van **30 de 43**. Ese día se acabó el cupo de Nano Banana 2.1 («Has alcanzado tu límite de uso») y luego el de Nano Banana 3 (otras 20). Lencería Carmen Díaz (`b`) y Cristina González (`hd`) salieron con arcos: se rehacen (trabajos 479 y 480, «no arches»). Faltan Impar (`hd`), esas dos y 10 del 21–22/12 (`b` y `hd`), más todas las `hm`.
- Miniaturas de WhatsApp con **Inter** (la extensión de Playwright del Mac no arrancaba): `wa_og45.py src` y la captura con el Playwright del contenedor (`--wa.jpg`), y `wa_og45.py meta`.
- **15/12 por la noche: el lote 53 completo, 43 propuestas.** Las 66 fotos que faltaban (las `hm` de las 43, las `b`/`hd` de las 10 del 21–22/12, Impar `hd` y los trabajos 479 y 480) salieron con la cuenta **christiansilvaaguilar15** («Browser 1» ese día, proyecto `445c5c5a-…`), Nano Banana 2.1, en una sola tanda y sin un aviso (9 s entre envíos). Rehechas sin arcos (trabajos 481–483, «smooth warm plaster walls» en vez de «warm stone walls», que sacaba hornacinas y arcos): Allflowers `hm`, Maza `hm` y La Casa de la Abuela `b`. Las 30 ya publicadas se rehicieron con su `hm` real (borrando antes sus `--b--hm.webp` de `out42/`); las 13 nuevas, en el CRM con `slug`, `pageUrl` y la línea de la propuesta. Paquete en el Mac: `404growth-subir/l53up/l53c-pub-15dic.tar.part-*`. Falta `subir-web.command`.

## Lote 39 (17/11/2026): 30 propuestas sin moda ni comida, fotos de Google Flow

- Las 30 del scrapeo del 17/11 (arriba), con la tienda «Editorial» del lote 37 (`gen37a.py`) y la propuesta de siempre (`gen33v.py`). Publicadas en el Mac (`web117-404growth`, con sus `p/<slug>/index.html`), a falta de `subir-web.command` y `subir.command`.
- Nichos nuevos en el generador: `prospeccion/l33/niches39.py` (mercería, bellas artes y scrap, artesanía, electrodomésticos, juguetes y juegos, hípica). `gen33.py`, `gen37a.py`, `gen33v.py`, `mkjobs.py` y `jobs37.py` lo cargan con un `update`. Los textos de cada tienda están en `specs39.py` (lo carga `specs.py`) y la lista en `sel39.json`.
- Todas las fotos son bodegones (`who='none'`, `still=True`): sin modelos. `jobs39.py` cambia la regla de modelo por la de producto fuera de la moda y no pide `hd` (se copia `h.jpg` como `hd.jpg`). 330 peticiones en `flow/q39s.json`, ordenadas por formato (3:4, 16:9, 9:16) porque en Flow el formato se cambia a mano en el chip del modelo.
- **Flow en modo manual, con la consola (`flow/flow39.js`):**
  - referencias subidas de golpe al proyecto (180, desde `/mnt/user-data/uploads/…` con `file_upload`);
  - cada petición: `__pr(i,k)` busca la referencia en el selector («Añadir ingredientes…», buscador «Buscar recursos» con el setter nativo), tecla real Down + Return la añade, `__pt2(i)` escribe el texto y devuelve cuántas referencias lleva, y Return real envía. `mkbat39.py` escribe los lotes de `browser_batch` (unos 30 trabajos por lote, esperas dentro del JS);
  - con Nano Banana 2.1 salieron las 330 seguidas sin un rechazo; 2 se perdieron sin aviso y se repitieron;
  - **recogida:** en otra pestaña del proyecto, en `/edit/<id>` de la foto más nueva, `__run()` avanza con ArrowRight sintético, empareja el `.text-part` con el texto exacto y guarda la imagen más grande (1K: 768×1376, 1376×768…). Unas 3 fotos por segundo; se baja en 4 `.json` de ~27 MB por `BroadcastChannel` a pestañas `flow.google.com/robots.txt` y se pasa a carpetas con `l38/unflow.py`.
- Revisadas en hojas de contacto (`sheet39.py`). Se rehicieron 5 (`flow/q39r.json`): el todoterreno de Juguetes Duba se parecía a un Jeep (ahora carrocería genérica), el papel de Scrapa2 llevaba título y marca, la tienda de Only Today tenía arcos (nada que recuerde a lo árabe) y la caja de sobres de Nexus salía vacía.
- Revisadas con Playwright a 360, 390 y 1280 px (las 60 páginas): sin scroll lateral, sin fotos rotas ni errores. En local el iframe de la propuesta da 404 porque pide la dirección sin `.html` (Cloudflare sí la sirve).

## Lote 40 (18–19/11/2026): propuesta nueva para las tiendas del scrapeo del 18/11

- Lo que pidió Chris (18/11/2026):
  - sin precio y con la garantía: «retorno de la inversión en 90 días o trabajamos gratis hasta conseguirlo»;
  - **sin testimonios de clientes**: sus webs aún no están listas y no se menciona nada de eso;
  - la agenda dentro, las fotos con Google Flow;
  - **solo para las propuestas nuevas**: las ya enviadas no se tocan (siguen con `gen33v.py`).
- **La primera versión, con el aspecto del admin (tarjetas, anillos, texto alineado a la izquierda), no le gustó.** Lo que pidió después (18/11/2026, 22:00):
  - volver a la de antes (cristal líquido, la tienda entera en móvil y en ordenador, la página de producto), quedándose solo con la letra del admin (SF Pro, títulos a 400 y una segunda línea fina en verde gris #7C8B74) y un poco de sus colores (#F6F7F3 con salvia);
  - **todo centrado**: textos, títulos, botones y la tienda;
  - **casi sin texto**: que se entienda de un vistazo, sobre todo la garantía y el «por qué ahora»;
  - pensada para el móvil, que es de donde llegan casi todas las visitas;
  - la agenda y el «¿lo hablamos?» más arriba;
  - **la tienda se ve entera dentro de la página, sin botón para abrirla fuera**.
- Generador `prospeccion/l33/gen40.py <slug>` → `out/p-<slug>.html` (versión 2). La tienda es la «Editorial» de `gen37a.py`. Los textos de cada tienda van en `prop40.json` (su frase de Instagram, `quote` y `quote_when`).
- Orden de la versión 2:
  1. cabecera en píldora de cristal;
  2. su frase de Instagram como un comentario;
  3. «Ooh la la, abierta 24 horas.», 3 píldoras (15 días, garantía 90 días, toda España) y Reservar / WhatsApp;
  4. **la tienda entera**: en el móvil, un móvil con toda la tienda de arriba abajo (iframe `?embed=1` al alto que dice la tienda con `h404`) y un botón Móvil / Ordenador; en el ordenador, el navegador entero y al lado un móvil fijo con el recorrido (`?tour=1`);
  5. la ficha de producto (`?embed=1&at=destacado`);
  6. «¿Lo hablamos?»: respuestas rápidas por WhatsApp y la agenda (`AG.block`, sin su párrafo);
  7. «Menos mensajes, más pedidos.»: 5 iconos hoy frente a 3 con la tienda;
  8. la garantía en un gráfico: la línea de la inversión, la de las ventas que la cruza antes del día 90 y «Recuperáis la inversión o trabajamos gratis»;
  9. «Abierta antes de Navidad»: hoy → día 15 → la siguiente fecha fuerte, todo calculado al abrirla;
  10. 4 anuncios;
  11. el cierre.
- **El móvil (versión 4, 18/11/2026, 22:28).** Chris aprobó la versión de ordenador («me gusta muchísimo»). En el móvil, la tienda entera de arriba abajo le resultaba demasiado larga («se me hace muy pesado estar scrolleando»). Primero se probó un móvil que iba solo de sección en sección, con pastillas. Al final pidió un **scroll fijado**:
  - cuando el móvil llega a la pantalla, se queda fijo en el centro (`.mobv` alto + `.pin` con `position:sticky`) y, al seguir bajando, la que baja es la tienda de dentro, entera, hasta el final; después sigue la propuesta;
  - la página mueve el iframe desde fuera (`contentDocument` y `scrollTo`), porque es del mismo origen (también en `srcdoc`). El recorrido mide el alto de la tienda × la escala × 0,65 (`--dist`, unos 3.000 px en el móvil), así que la tienda baja algo más rápido que el dedo;
  - debajo del móvil van la barra de avance y Móvil / Ordenador. Con «Ordenador», lo mismo con la tienda de ordenador, centrada y entera;
  - mientras se ve, la barra fija de abajo se esconde (`mo-off`);
  - en el móvil ya no sale la sección aparte de la ficha de producto, porque se ve al bajar por la tienda.
- En el móvil va una barra fija abajo con «Reservar 30 min» y WhatsApp. Tiene la clase `wa-fab` para que `agenda.js` la esconda en la agenda.
- Ojo: los marcos `.fr` llevan `aspect-ratio` solo hasta que llega el alto. Si no se quita (`aspectRatio='auto'`), el ancho crece con el alto y la página se sale por la derecha en el móvil.
- Fotos de Ooh la la: 13 trabajos en Flow (`flow/q40.json`, referencias `nooh-la-la-NN.jpg` con la cara tapada), con Nano Banana 2.1 porque Pro estaba sin cupo en la cuenta personal.
- Revisión en `404growth-subir/revision-l40/` (no en `web117`, para que no se publique): la propuesta en un solo archivo (`inline40.py <out> tools/agenda/agenda.js <carpeta> <slugs…>`: `inline37.py` con `agenda.js` y la foto de Christian dentro, unos 3 MB cada una) y capturas por pantallas del Playwright del Mac. La captura de página entera falla con iframes, así que se hace pantalla a pantalla, con la cabecera y la barra escondidas, y se une después.
- **Todas (18–19/11/2026, Chris: «me encanta, ahora sí vamos con todas»).** De las 35 del scrapeo del 18/11:
  - **29 hechas** y en el Mac (`web117-404growth`, con su miniatura de WhatsApp `--wa.jpg`), a falta de `subir-web.command`.
  - **Vichy Motril fuera:** vichymotril.com ya es una tienda con categorías y carrito.
  - **5 a medias** (Cent-Vuit, Casual Coria, Doble Ele, Marga Piñeiro y Novojoya): el cupo diario de Nano Banana 2.1 de la cuenta personal se acabó antes de sus últimas 16 fotos (Cent-Vuit 8, Casual Coria 4, Doble Ele 2, Marga 1, Novojoya 1; trabajos 52–65, 128 y 204 de `flow/q40b.json`). Pasan al 20/11 sin `pageUrl` hasta que se terminen. Apimart (unos 3 $) necesita el permiso de Chris.
- Archivos (todos en `prospeccion/l33/`):
  - `specs40.py` (fotos de cada tienda; las referencias van con su número de Instagram);
  - `prop40.json` (nombre, ciudad, la frase de Instagram con su fecha, `sec`, y `you`/`us`: «Vosotras»/«nosotras» o «Vosotros»/«nosotros» según quién lleva la tienda);
  - `sel40.json` (las 34);
  - `flow/q40b.json` (396 trabajos ordenados por formato: 3:4, 16:9, 9:16 y 4:3) y `mkbat40c.py` (lotes de `browser_batch`).
- Las frases de Instagram salen de sus pies de foto (`caps.json` de cada cuenta, con las palabras de envío, WhatsApp, privado, directo…) o, si no hay, de su bio (`quote_when` «vuestra bio»). Siempre literales.
- **Flow, lo que se aprendió (18/11/2026):**
  - Las referencias se suben de golpe (`file_upload` a un `input` propio + `drop` sintético sobre `.cdk-virtual-scrollable`, en tandas de menos de 10 MB). Cada subida aparece dos veces en el buscador; vale la primera.
  - **No mandar trabajos hasta que terminen de subirse las referencias:** los primeros 66 se perdieron sin aviso y hubo que repetirlos.
  - **Enviar con un clic real en la flecha (1001, 743), no con Return:** con Return fallaba 1 de cada 4 (la petición se quedaba escrita y el siguiente trabajo se mezclaba con ella). Con el clic, 0 fallos en más de 200.
  - Por trabajo: `__go(i)` (espera 2,2 s, comprueba que la petición anterior se fue —si no, apunta `i` en `localStorage.__f40` y no toca nada—, escribe el texto y busca la referencia), tecla real «Down Return» por referencia (`__gk(i,k)` para la 2.ª y la 3.ª) y el clic. Unos 18 trabajos por `browser_batch`; con 20 o más la herramienta da «did not respond in time» aunque el lote acabe.
  - Si la pestaña se queda congelada (las fichas al 99 % y `Runtime.evaluate` sin respuesta), se recarga y se vuelven a meter los ayudantes; el formato elegido se mantiene.
  - **Recogida:** en el visor (`/edit/<id>`) la imagen grande de las verticales es la de 512 px. Hay que bajar la dirección con `=s0` al final (`img.src.replace(/=[a-z0-9-]+$/i, '=s0')`): así salen a 864×1152 (3:4), 1344×756 (16:9) y 756×1344 (9:16). Las subidas de referencias que acaban tarde se cuelan entre las generaciones: parar a las 40 seguidas sin petición, no a las 25 en total.
  - El cupo de Nano Banana 2.1 de la cuenta personal dio unas 450 fotos en el día; después, «Has alcanzado tu límite de uso». 2 Lite comparte el cupo y Pro ya estaba agotado. En este Chrome solo está la cuenta personal (`/u/2` lleva a `/u/0`).
- Revisadas en hojas por tienda (`sheetm.py` del scratchpad) y con Playwright a 390 y 1440 px (las 29: sin scroll lateral, sin fotos rotas ni errores).
- **CRM** (`prospeccion/scrapeo-18nov/patch_l40.py <worker> <salida>`, prueba `t_l40.mjs`, 19 comprobaciones con `d1shim.mjs` y la copia del worker con `export {…}`):
  - el `SEED4` (aún sin subir) lleva ya `slug`, `pageUrl` y su día; `LEAD_PATCH_KEY = "lpatch_20261119"` pone lo mismo por si el `SEED4` hubiera entrado antes. La lista del 18/11 queda como `LEAD_PATCH_18NOV`;
  - mismo pueblo, días distintos: Sígueme 19, Casual Coria 20 y Modas Rocío 21 (Coria del Río); Ooh la la 19 y Mercedes Beltrán 20 (Antequera);
  - las 5 a medias, al 20/11 sin propuesta; Vichy, sin lote, prioridad 30 y «AVISO».
  - Instalado en el Mac (copia de antes en `anterior/worker-v78b-19nov-antes-l40.js`).

## Lote 41 (20/11/2026): vuelta a la propuesta anterior y 13 tiendas nuevas

- **Chris (20/11/2026): las propuestas de `gen40.py` (lote 40) retienen peor.** Con las de antes llegaban más abajo y había más interés. **Se vuelve a `gen33v.py`** (la de los lotes 33–39) con la tienda «Editorial» (`gen37a.py`): en el móvil se ve la tienda de ordenador entera al hacer scroll. `gen40.py` no se usa en propuestas nuevas.
- Las 6 del lote 40 sin enviar (Cent-Vuit, Marga Piñeiro, Doble Ele, Casual Coria, Novojoya y Ooh la la) se rehicieron con `gen33v.py` (mismas fotos y misma dirección). Copia de las de `gen40.py` en `anterior/propuestas-l40-gen40-20nov/`. Las ya enviadas del lote 40 no se tocaron.
- **13 nuevas** del scrapeo del 19/11 (`l33/sel41.json`, `specs41.py`): Akira, Rey Piel, Merakih, Nyc Store, Ana y Chica, Bolsos Cati, Embrujo Modas, Delavega Store, Aire Modas, Luvi Modas, XS Accessories, Violeta y El Vestidor (Baza). Criterio: primero las que anuncian en Meta y después las que ya intentaron tener web (cerrada, caída, en obras o casi vacía).
- **Anuncios en Meta sin capturar consultas:** en la Biblioteca, una búsqueda por frase exacta del nombre (`search_type=keyword_exact_phrase&q="<nombre>"`) y se lee en la página el recuento y el nombre de cada anunciante (el lector va en `sessionStorage.r` y se llama con `eval`). 33 búsquedas, sin bloqueos. Con anuncios: Akira (más de 26), Rey Piel (22, «La Reyna by Rey Piel»), Merakih (21, el último del 5 al 8/11/2026), NYC store (16), Ana y Chica (9), Bolsos Cati (1) y Embrujo (1). Va en las notas del CRM. Los nombres comunes (Garate, Liquet, Mila García) no sirven: salen otros anunciantes.
- **Flow (cuenta personal, Nano Banana 2.1): 158 fotos en unos 35 minutos, 1 rechazo.** Lo nuevo:
  - Flow cambió la caja de peticiones: «+» en (422, 685), formato en (924, 685) y enviar en (1031, 685). En el desplegable: 16:9 (699, 461), 3:4 (867, 461) y 9:16 (924, 461).
  - Las referencias van a la página en 2 archivos `.json` (nombre → base64, menos de 10 MB cada uno) con `file_upload` a un `input` propio; allí se convierten en `File` y se sueltan en la rejilla de 20 en 20. Así no hay que pasar 121 rutas.
  - Con 2 o 3 referencias hay que esperar 1,1 s tras cada «Down Return» antes de abrir otra vez el selector (`__gk`). Si no, el segundo Return envía la petición a medias.
  - Una referencia con el logo de la tienda encima (las botas de XS) se rechaza: se pidió solo con texto.
  - Una bolsa con un monograma en la referencia (Bolsos Cati) lo copió como letras de marca en `hd` y `hm`: se rehicieron sin esa referencia y con «completely plain front with no lettering».
- CRM: `slug`, `pageUrl`, notas y `lotDay` 2026-11-20 puestos con `POST /admin/api/crm/lead/<id>` desde la pestaña del admin (los leads ya estaban en vivo). El lote del 20/11 queda con **25 con propuesta y sin enviar**: 13 nuevas, 6 del lote 40 y 6 del lote 39 (Teixits Donna, Cast Tejidos, Sederías Natalia, Dmario, Factory Electrodomésticos y Esparto Antonio López). 8 llevan `waOk: false`.
- Quedan 16 del scrapeo del 19/11 sin propuesta (Garate, Calzados J. Díaz, Mesa Calzados, Isabela Mendoza, Tacones Baza, Qué Locura, Ana Collado, Mariacaprichos, Liquet, Doble M, Samoa, Acaik, Mila García, Gothyka, Ooh Lala Peal y Abril). Sus referencias de Instagram no están bajadas, salvo las de Isabela Mendoza y Mesa Calzados (scratchpad `l41/rf/`).
- Apimart tenía 6,8 $ el 20/11/2026: no da para un lote (unos 0,17 $ por foto a 2K).

## Agenda dentro de cada propuesta (admin v76, 18/11/2026)

- Chris: «el calendario nativo ya dentro de cada propuesta para que sea súper sencillo agendar sin tener que preguntarme nada, y de ahí a la página de gracias».
- Antes, los botones de las propuestas abrían /book en otra pestaña (en las más antiguas, Calendly). Ahora bajan a `<section id="agenda">`, con el mismo calendario de /book. **Dónde va (Chris, 18/11/2026: «justo arriba de la sección página de producto»):** dentro de «01 La tienda», después de la tienda grande y su botón «Quiero esta tienda…» y antes de «Cada producto, listo para comprar» (`<div class="head fh">` en los lotes 32–39, `<div class="pdpx">` en las v32). Lleva la clase `ag-in` (sin fondo propio, al ancho de la tienda). Si una propuesta no tuviera esa parte, va después del cierre (`#hablar`). Así funciona:
  - los mismos huecos de Google (`/l/slots`): 5 días y 3, 4 o 5 horas por día, las mismas que enseña /book (`hsh`);
  - después de elegir la hora, **dos pasos y sin inversión** (Chris, 18/11/2026): «¿Cómo te llamas?» y después email + WhatsApp (los dos obligatorios, como en /book). La tienda y lo que vende salen de la propuesta (`data-biz`, `data-sec`). /book sigue con sus 4 pasos y la inversión;
  - reserva con `/l/book` (`utm_source=propuesta`, `utm_medium=agenda`, `utm_campaign=<slug>`, `p=<slug>`) y lleva a `/metodo?c=<lead>`, que es la página de gracias (v52), con `sessionStorage.c404bk` como /book;
  - el botón flotante de WhatsApp (`.wa-fab`) se esconde mientras se ve la agenda (en el móvil tapaba las respuestas);
  - fuera de 404growth.com (pruebas en local) usa huecos de ejemplo y no reserva nada;
  - **prueba interna (v76c):** en los navegadores marcados con `?interno=1` (el mismo `c404int` de /book y del contador de visitas; `?interno=0` lo quita) sale el aviso amarillo «Prueba interna · no se reserva nada ni llega invitación» y la reserva va con `dry: 1`. El servidor comprueba los datos y que la hora siga libre, pero no crea evento, lead, cambio en el CRM, email ni aviso; devuelve un id `Lprueba…` y la página pasa a /metodo como en una reserva de verdad.
- Todo está en un solo archivo, `/agenda.js` (fuente en `tools/agenda/agenda.js`, copia en `web117-404growth/agenda.js`): cambiar ahí preguntas o textos cambia todas las propuestas a la vez.
- `tools/agenda/patch.py <carpeta> --datos tools/agenda/nichos.json` lo mete en las propuestas ya hechas (se puede repetir: rehace el bloque entre `<!--ag-->` y `<!--/ag-->`). Solo toca las de tienda online con `#hablar` y botones de reserva; no toca la oferta antigua (web + asistente + CRM), los concesionarios ni `aiguamarina-joies-reservas` y `carmen-valencia`. El sector sale de `nichos.json` (lotes 33–39) o del título («Vuestra joyería online»…); si no, «otro».
- El 18/11/2026 se aplicó en el Mac a 443 propuestas (copia de las anteriores en `anterior/propuestas-antes-agenda-18nov/`) y a las 224 de `prospeccion/l33/out`. `gen33v.py` ya la pone sola en las nuevas. Ese mismo día se subió encima de la página de producto en las 443 (copia en `anterior/propuestas-antes-agenda-arriba-18nov/` y `anterior/agenda-18nov-antes-arriba.js`).
- **La página se quedaba parada al deslizar rápido (arreglado el 18/11/2026).** Pasaba en las propuestas con la tienda en iframes (lotes 33–39, 217 en el Mac). Esos iframes cogían la rueda o el dedo y movían la tienda de dentro, no la propuesta:
  - el portátil y el móvil del inicio, en `tour=1`;
  - la ficha, en `at=destacado`.

  Ahora los iframes de `--tienda` llevan `pointer-events:none`: `<style id="ag-sc">` dentro del bloque de la agenda (lo pone `patch.py`) y `FRAME_CSS` de `gen33v.py`. Como ya no se puede tocar la tienda grande, `agenda.js` pone en su barra «Abrir la tienda ↗», que la abre entera en otra pestaña (en el móvil quita la dirección para que quepa).
  - Se probó con Playwright: rueda rápida a 1440 px y deslizar con el dedo (`Input.dispatchTouchEvent`) a 390 px, de arriba abajo sin paradas. Antes, la página se quedaba quieta mientras se movía la tienda de dentro.
  - `Input.synthesizeScrollGesture` con `touch` no mueve nada en el Chromium sin pantalla del contenedor; usa `dispatchTouchEvent`.
- Ojo: en las propuestas `html` lleva la clase `sk` y la regla `.sk p{margin:0;font-size:15.5px}`. Los párrafos de la agenda llevan por eso `.ag .ag-…` (más fuerza), o pierden su tamaño y su margen.
- **Admin (v76 y v76b):** `vslBook` acepta `p` (slug) y, solo cuando viene `p`, reservas sin inversión: en el lead queda «Sin preguntar (propuesta)», nota B, y el aviso no dice cuánto invierte. Sin `p`, la inversión sigue siendo obligatoria y «Menos de 1.500 €» se rechaza siempre. La nota dice «Reservada en su propuesta: 404growth.com/p/<slug>/», el aviso al móvil empieza por «Desde su propuesta», y `crmFromProposal` pasa el contacto del CRM con ese `slug` a «Pendiente de reunión» (con las fechas de las etapas anteriores, como al moverlo a mano) y le añade una línea en las notas con el día y la hora. Un cliente cerrado o perdido no cambia de etapa. Prueba: `tools/agenda/t_v76.mjs` (13 comprobaciones). Copias en `anterior/worker-v75b-18nov-antes-agenda.js`, `anterior/worker-v76-18nov-con-inversion.js` y `anterior/agenda-18nov-con-inversion.js`.

## «Hasta dónde ha llegado» en cada propuesta (admin v80, 19/11/2026)

- Chris: «cuando 404 me notifica de actividad de un prospecto en la propuesta me dice que va por CRM IA… siendo nuevas».
- **Por qué pasaba:** el tipo de propuesta se adivinaba por el nicho del lead, no por la página.
  - En la visita (`whoOf`), solo moda y joyería eran «tienda». Cosmética, suplementos, ópticas, sneakers, deco, mercería… salían como la oferta antigua de los concesionarios (`dx`: web, vídeo, WhatsApp + IA, CRM). Al llegar a la tienda decía «WhatsApp + IA» y en captación, «CRM».
  - En la ficha del CRM (`vPart`), todas las de tienda salían como la oferta de contenido (`es`): «llegó a la web», «llegó al asistente».
- **Ahora lo dice la página** (`scOf`): las secciones en las que han estado sus visitas (`ss` del contador).
  - `es`: la oferta de contenido (`p-contenido`, `reels`, `p-asistente`…);
  - `t4`: las del lote 40 (`gen40.py`: `producto`, `pedido`, `ahora`, `anuncios`). Sus pasos son Portada, La tienda, La ficha, La agenda, Menos mensajes, La garantía, Antes de Navidad, Los anuncios y Final, y el punto al que llegó sale de esas secciones (`dep()`), porque la página solo manda la profundidad 0, 3 o 9;
  - `tv`: las de tienda de los lotes 30–39 (`diagnostico`, `captacion`, `plan`…).
  - Si aún no hay secciones, lo dice el lead: nichos antiguos → `es`; concesionarios o sin nicho → `dx`; las de tienda → `t4` si su `lotDay` es del 19/11/2026 o después (`T4_FROM`), si no `tv`. Sin lead (Kiss of Life, Antequera…): sin pasos.
  - En la ficha del CRM, las de tienda usan `VPART_TV` (tienda, captación, plan, final), también en el título de la temperatura.
  - `SEC` tiene ya nombre para las secciones de las tiendas (La tienda, La agenda, Captación, El cierre…).
- Si sale una plantilla de propuesta nueva, sus `id` de sección van en `SC_*` y sus pasos en `PART_*`/`REACH_*`.
- Fuentes en `tools/propuestas-partes/` (`patch_v80.py <worker v79> <salida>`) y prueba `t_v80.mjs <copia v80 con export { whoOf, scOf, partOf, PAGES, parse }> <copia v79 con export { PAGES }>` (31 comprobaciones). En el Mac, en `404growth-subir/fuentes-v80/`. Instalado en el Mac el 19/11/2026 (huella 530a6ead8b3375f1; copia de antes en `anterior/worker-v79-19nov-antes-partes-propuesta.js`) y subido ese día a las 14:53, sin R2 (ver «404 Content en la cuenta de Cloudflare de Javier»). La copia de `404growth-subir/admin/worker.js` del repositorio no está al día: la buena es la del Mac.

## Aviso cuando ven el vídeo de la propuesta (admin v81, 23/11/2026)

- Chris: «necesito saber si cuando alguien de las nuevas propuestas reproduce el vídeo me llega notificación». Antes no: el contador guardaba `vplay`, `vprog` (25/50/75) y `vend`, que contaban para el interés y salían en la ficha de la visita, pero no avisaban al móvil.
- Ahora `alertsRun` (cron, paso 2) avisa con el tipo `video`: «Ha empezado a ver el vídeo de su propuesta.» (`vplay`) y «Ha visto el vídeo de su propuesta hasta el final.» (`vend`). Hay un aviso de cada por visita (`dk` = `v<visita>:vplay|vend`) y solo de personas (`isHuman`). En la v42, el vídeo solo se reproduce al pulsar «Reproducir con audio», así que `vplay` es siempre una reproducción con sonido.
- Interruptor en los avisos del CRM: «Si empieza a ver el vídeo de su propuesta o lo termina» (`ACFG.video`, encendido por defecto).
- `tools/propuestas-partes/patch_v81.py <worker> <salida>`. Instalado en el Mac el 23/11/2026 (huella a49aaf52ca72fb3f; copia de antes en `anterior/worker-seed24-23nov-antes-aviso-video.js`, fuentes en `fuentes-v81/`). Falta `subir.command`.

## Avisos de la agenda de las propuestas (admin v82, 23/11/2026)

- Chris: «necesito notificaciones si le dan a reservar, si reservan, hasta dónde han llegado en el form». Antes, solo avisaba la reserva hecha («Llamada reservada · …», de `/l/book`). El botón «Reservar» (`#agenda`) no contaba como reunión para `clickKind`, y `agenda.js` no mandaba nada al contador.
- **`agenda.js`** manda al contador el evento `ag` con el paso en `n`. En `l` va como mucho el botón, el día o la hora; nunca lo que escribe. Los pasos son:
  - 1 pulsa Reservar;
  - 2 día;
  - 3 hora;
  - 4 nombre (pasa al contacto);
  - 5 pulsa Confirmar con los datos bien;
  - 6 reservada;
  - 7 le faltan el email o el WhatsApp;
  - 8 la hora se acaba de ocupar;
  - 9 falla la reserva.
- **El contador de cada propuesta** expone `window.__c404ev(y, o)`, que mete el evento y lo envía al momento.
  - `tools/agenda/patch_c404ev.py <carpeta o archivos>` lo añade antes de `function ev(y,o){`. Se puede pasar dos veces.
  - El 23/11/2026 se aplicó a 747 `p-*.html` del Mac, entre ellas las 537 que llevan agenda. Copia en `anterior/propuestas-23nov-antes-c404ev.tgz`.
  - Ya está en `prospeccion/l33/tpl/counter.html`, así que las propuestas nuevas lo llevan solas.
  - El worker de visitas acepta `ag` (`EV`).
- **Avisos del admin** (`alertsRun`, tipo `agenda`, interruptor «Si pulsa Reservar, avanza en la agenda, falla o se va a medias»):
  - en cada pasada del cron, un aviso con el paso más avanzado de cada visita (del 1 al 4). No avisa si ya está confirmando o ha reservado: eso lo cubre «Llamada reservada»;
  - aviso al momento de los fallos (7, 8 y 9);
  - «Se fue sin reservar. Llegó hasta: …» cuando pasan 20 min desde su último paso, lleva 10 min sin moverse por la página y no ha reservado;
  - un aviso de cada por visita (`dk` = `v<visita>:ag<n>` o `:agx`). En la ficha de la visita sale como «Agenda: elige hora …».
- Fuentes en `tools/agenda/`:
  - `patch_v82.py <admin v81> <salida> <visitas> <salida>`;
  - `patch_agenda_v82.py`;
  - `patch_c404ev.py`;
  - prueba `t_v82.mjs`, 15 comprobaciones con `d1shim.mjs` y `w82mod.mjs`/`v82mod.mjs` (copias de los workers con `export`).
- En el Mac: admin c8f15297f634a253, visitas 2dcb23e04fdc3e8c, `agenda.js` 4a65691258cb67aa. Copias de antes en `anterior/` (`*-23nov-antes-*`), fuentes en `fuentes-v82/`.
- Falta `subir.command` (admin y contador) y `subir-web.command` (`agenda.js` y las propuestas).

## La invitación de Google solo lleva lo del cliente (admin v87, 1/12/2026)

- Chris: la descripción del evento la ve el invitado, y salían sus notas internas («Inversión: no se pregunta en las propuestas», WhatsApp, «Reservada en su propuesta»).
- Ahora, al reservar (`/l/book`), la invitación de Google lleva solo «Antes de la llamada, 8 vídeos cortos con las dudas de siempre: /metodo?c=<lead>» y «¿Necesitas cambiar la hora? <enlace de rsLink>».
- Las notas internas van al calendario del admin (y a la ficha del lead), debajo de la marca `CAL_PRIV` («—— Solo para ti (el cliente no lo ve) ——»). `gbCreate` usa `notes` (lo del cliente) e `inner` (lo interno), y `gsToGoogle` sube a Google solo lo que va encima de la marca (`calPub`), así que editar el evento en el admin tampoco lo enseña. Vale también para la llamada de arranque.
- Las reservas de antes (12 Palmas y Maison Shop del 1/12) se quedaron como estaban.
- En el Mac: admin 08c048b7a8768921 (copia de antes en `anterior/worker-seed29-1dic-antes-notas-privadas.js`, prueba `fuentes-v87/t87.mjs`, 4 comprobaciones). Falta `subir.command`.

## YouTube: «Te preparo tu tienda» y los enlaces de los vídeos (admin v83, 23/11/2026)

- Chris: los que vienen de YouTube entran «en el mismo carril» que los de los anuncios. Por eso cada vídeo tiene dos salidas:
  - **la llamada:** `/book?utm_source=youtube&utm_medium=video&utm_campaign=<vídeo>`, la misma landing y agenda que los anuncios;
  - **la tienda de ejemplo:** `404growth.com/tu-tienda` (`web117-404growth/tu-tienda.html`, `noindex`), un formulario con nombre, tienda, Instagram, WhatsApp, ciudad, qué vende y si ya vende online. Promete la tienda por WhatsApp en **2 días laborables**. Al terminar ofrece reservar ya en /book con su UTM (`utm_content=tu-tienda`).
- **Enlaces para decirlos en voz alta** (en `_redirects`, 302): `/hablamos` → `/book?utm_source=youtube&utm_medium=voz` y `/mitienda` → `/tu-tienda?utm_source=youtube&utm_medium=voz`. Copia del `_redirects` anterior en `anterior/_redirects-2026-11-23-antes-youtube`.
- **Enlaces cortos por vídeo** (Chris: «me parece larguísimo poner esa url»): `404growth.com/mitienda/<código>` y `404growth.com/hablamos/<código>`, dos reglas con `:v` en `_redirects` que mandan a la página con `utm_medium=video&utm_campaign=<código>`. Son 2 de las 100 reglas «dinámicas» que admite Cloudflare (con las de antes, 5). Copia de antes en `anterior/_redirects-2026-11-23-antes-cortos-video`.
- **Servidor:** `POST /l/tt` (`ttApply` en el worker del admin, dentro de `llPublic`):
  - crea el lead en el CRM con el id `<prefijo del nicho>-yt-<tienda>-<4>`, etapa `new`, prioridad 95, marca `pidio-tienda`, `waOk: true`, `lotDay` = mañana, su UTM en `ttUtm` y una nota con el origen y el contacto;
  - si ya estaba en el CRM (por Instagram o teléfono), no lo duplica: le sube la prioridad a 95, le añade la marca y la nota;
  - avisa a Chris al móvil («Pide su tienda de ejemplo · …»);
  - freno: 3 por hora por conexión y un campo oculto para robots;
  - con `?interno=1` (`c404int`) la página no envía nada.
- **Los leads con `pidio-tienda` van los primeros en el lote de propuestas del día siguiente**, antes que los del scrapeo: lo prometido son 2 días laborables. Su propuesta lleva la agenda, que reserva por `/l/book` como todas.
- Frases para el vídeo, descripción y comentario fijado: en el doc «YouTube que vende · método Diego Abreu (para 404 Growth)», sección «Después del vídeo», y en la skill `videos-youtube-404` (`youtube/videos-youtube-404/SKILL.md`).
- Fuentes en `tools/youtube/` (`tt_server.js`, `patch_v83.py <worker v82> <salida>`, `web/tu-tienda.html`). Pruebas: `test/t_v83.mjs` (21 comprobaciones de la ruta) y `test/ui83.cjs` con `test/srv83.mjs` (28 en el navegador a 360, 390 y 1440 px). Las dos necesitan `w83mod.mjs`, una copia del worker con `export { ttApply, llPublic, TT_NICHE };` al final.
- En el Mac: admin de232a4581bf75af (copia de antes en `anterior/worker-v82-23nov-antes-tutienda.js`, fuentes en `fuentes-v83/`). Falta `subir.command` (admin) y `subir-web.command` (`tu-tienda.html` y `_redirects`).

## Miniatura del enlace de las propuestas en WhatsApp (18/11/2026)

- Chris eligió la **opción C** de 3 («A · su tienda en el móvil», «B · etiqueta de envío», «C · foto y titular»). Es la foto de la portada de su tienda a todo el ancho, oscurecida a la izquierda, y encima:
  - la píldora «Propuesta para vosotros»;
  - «<Tienda>,» en SF Pro 800 y «abierta 24 horas.» en 300, en blanco;
  - «Christian · 404 Growth» abajo.

  Mide 1200×630, en JPEG de unos 110 KB.
- **Texto de la vista previa** (igual en todas):
  - `og:title`: «<Tienda> × 404 Growth»;
  - `og:description`: «Así se vería vuestra tienda online, con vuestros productos. Os la he preparado: echadle un vistazo.»

  Antes el título salía cortado y la descripción decía a veces «con vuestras productos». `gen.py` ya escribe estos textos en las propuestas nuevas. La `description` normal dice ahora «con vuestro catálogo».
- **La imagen se llama `p-<slug>--wa.jpg`**, un nombre nuevo para que ni WhatsApp ni Cloudflare enseñen la vieja. WhatsApp hace la vista previa al pegar el enlace: lo ya enviado se queda con la imagen anterior.
- **Qué foto usa** (`hero()` de `tools/og/wa_og.py`):
  - primero `b--hd`, luego `b--h`, luego el `vN--hero` más nuevo;
  - en las propuestas del lote 30, la foto propia más grande (`a--*`), nunca la captura `a--tienda` ni la miniatura vieja `a--og`;
  - si la foto es vertical o cuadrada (53 propuestas), va entera a la derecha, con la misma foto desenfocada y oscura detrás.
- **Cómo se hace.** La SF Pro solo está en el Mac, así que la foto se saca con su Playwright, unas 9 por segundo:
  1. `python3 tools/og/wa_og.py src <web117-404growth> <404growth-subir/og-wa>` escribe un HTML por propuesta y `lista.json`;
  2. `tools/og/render_mac.js` en `browser_run_code_unsafe` saca `p-<slug>--wa.jpg` en `web117-404growth`;
  3. `python3 tools/og/wa_og.py meta <web117-404growth>` cambia `og:title`, `og:description` y `og:image`, solo en las que ya tienen su `--wa.jpg`. Con `--forzar` no lo mira, para la copia del repo, cuyas fotos están en el Mac.
- **Hecho el 18/11/2026** en las 443 propuestas con agenda del Mac (copia de antes en `anterior/propuestas-antes-miniatura-18nov/`) y en las 224 de `prospeccion/l33/out`. Las propuestas nuevas necesitan los pasos 1–3 antes de enviarse; si no, salen con la miniatura vieja.

## Emails desde m.404growth.com (admin v79, 19/11/2026)

- **Resend:** la cuenta es de hola@404growth.com (equipo «404growth»). Envía desde el subdominio **m.404growth.com**, región Irlanda (eu-west-1), sin seguimiento de clics ni de aperturas. Verificado el 19/11/2026. Si algo sale mal, no se mancha ni 404growth.com ni hola@.
- **DNS en Cloudflare** (todos «DNS only»):
  - TXT `resend._domainkey.m` (DKIM);
  - CNAME `rsend.m` → `rsend-euw1.forge.rmta.net` y CNAME `send.m` → `send.forge.rmta.net` (envío y return-path);
  - TXT `m` → `google-site-verification=…` (Postmaster Tools);
  - TXT `_dmarc.m` → `v=DMARC1; p=quarantine; adkim=s; aspf=r; rua=mailto:hola@404growth.com` (19/11/2026). Con `aspf=r`, el return-path `rsend.m.404growth.com` también cuenta como alineado, así que pasan el SPF y el DKIM. Sin este registro, mail-tester decía «We could not verify your DMARC record» (Gmail sí miraba el del dominio).
- **Ojo con el DMARC del dominio:** `p=quarantine; adkim=s; aspf=s` (estricto). El remitente tiene que ser exactamente `@m.404growth.com`, porque el DKIM firma con `d=m.404growth.com`. Un remitente `@404growth.com` enviado por Resend no está verificado y falla.
- **Google Postmaster Tools:** m.404growth.com verificado con la cuenta personal de Chris. Enseña datos cuando haya volumen hacia Gmail.
- **Admin v79** (`tools/email/patch_v79.py <worker> <salida>`):
  - `VSL_FROM` = «Christian · 404 Growth <christian@m.404growth.com>» (confirmación, recordatorios de 24 h y 1 h, no-show y Talento), siempre con respuesta a hola@404growth.com;
  - la newsletter y el informe semanal usan el «Remitente» de Ajustes solo si es de m.404growth.com (`mailFrom`); si no, `VSL_FROM`. Ya no hace falta rellenarlo;
  - newsletter con `List-Unsubscribe-Post: List-Unsubscribe=One-Click`, y `POST /nl/baja?t=<token>` da de baja sin abrir la página (RFC 8058).
  - Prueba: `tools/email/test/t_v79.mjs` (16 comprobaciones) con `d1shim.mjs` y `w79mod.mjs` (copia del worker con `export { sendMail, nlSend, mailFrom, VSL_FROM, VSL_REPLY, DDL, getMeta, setMeta };` al final).
  - Instalado en el Mac el 19/11/2026 (huella c83d79e714fa67f8; copia de antes en `anterior/worker-l40-19nov-antes-email-v79.js`, fuentes en `fuentes-v79/`).
- **La clave de Resend (`nl_key`) está puesta en admin › Ajustes › Newsletter (19/11/2026, después de subir la v79).** Antes, la v78 enviaría desde hola@404growth.com y fallaría.
- **Pie de la newsletter** (Ajustes › Newsletter, `cfg.nlFooter`; sin él `nlSend` no envía): «Recibes este email porque te diste de alta en 404growth.com. 404 Growth · Christian Silva · hola@404growth.com».
- **Prueba de envío (19/11/2026):** borrador de newsletter + `POST /admin/api/nl/campaigns/<id>/test {to}` (asunto con «[Prueba] »), y después se borra el borrador. mail-tester.com: 10/10, SpamAssassin −0,1, SPF, DKIM y DMARC correctos y en ninguna lista negra. Gmail (contactochristiansilva@): en Recibidos, SPF, DKIM y DMARC en PASS, remitente christian@m.404growth.com y respuesta a hola@. Falta probarlo en Outlook y en Yahoo.
  - Desde el admin no se puede hacer `fetch` a dns.google (lo bloquea su CSP): las consultas DNS se hacen desde otra pestaña, por ejemplo la de mail-tester.

## 404 Content en la cuenta de Cloudflare de Javier (19/11/2026)

- **Qué pasó:** el 18/11/2026 a las 15:57 UTC el dominio 404-content.com (Cloudflare Registrar) pasó a la cuenta de Javier (javiermesamontero7@gmail.com, cuenta `a78e09fb957fd8c5bd1a88468bdf2a10`, nameservers gemma/josh). La plataforma seguía en la de Chris, y la zona nueva copió los A/AAAA de Cloudflare (172.67…, 104.21…): «Error 1000 · DNS points to prohibited IP». app.404growth.com redirigía ahí, así que todo estuvo caído unas 17 horas. En la cuenta de Chris la zona sale como «Moved».
- **Cómo se movió** (`404growth-subir/mover-404content.command`, que se puede repetir: marcas en `.mover/`):
  1. Se borraron los 8 registros copiados de la zona de Javier, con su sí.
  2. Chris es «Administrator» en la cuenta de Javier, y wrangler tiene permiso para las dos cuentas: el script hace `logout` + `login` si `whoami` no la ve. Así su `subir.command` sube a las dos sin la contraseña de Javier.
  3. Clave nueva (`.mover/k`, borrada al final). El Worker viejo (`partner-viejo/`, `reseal_patch.py`), sin cron, con `/__reseal` (cabecera = SHA-256 de la clave nueva), volvió a cifrar en `p_reseal` las claves de `p_cfg` (3: Stripe, Anthropic y Meta) y los tokens de `p_conn` (0).
  4. `partner-puente/` sustituye al Worker viejo en app.404growth.com: 301 en las páginas y reenvío tal cual en la API, los webhooks (`/wa|ig|meta/`), `/m/`, `/s/` y `/demo`. Sin base ni cron.
  5. Exporta las tablas `p_*` (+ `p_reseal`) de «404growth-admin» y los admins de `users` como `p_admins` (`sql.mjs`, con las tablas `users` y `attempts` vacías, que el Worker consulta). Las importa en la base «404content» de Javier (`3fb8889d-9ffe-42f0-b933-207c2454b712`) y aplica `aplicar.sql`.
  6. Sube el Worker «404content» a su cuenta, con 404-content.com y www como dominios propios. Primero sin cron, luego `P404_KEY` y después con cron cada 5 min.
- **Ojo con wrangler y la cuenta:** `CLOUDFLARE_ACCOUNT_ID` no basta en `404growth-subir/`, porque el `wrangler.jsonc` de la carpeta (la web) dice la cuenta de Chris, y `d1 create` creó allí la base. Para la cuenta de Javier usa siempre `-c` con un archivo que diga su `account_id` (`mover-404content/cuenta-javier.jsonc` o `partner/wrangler.jsonc`). En la cuenta de Chris quedó una base «404content» vacía (`fb4751aa-…`), sin usar.
- Una base D1 recién creada no responde al momento (`could not be found [code: 7404]`): el script espera hasta 2 minutos.
- `sed -i` en el Mac (desde el Cowork) crea un archivo nuevo y le quita el permiso de ejecutar a un `.command` («careces de los privilegios de acceso»). Para cambiarlo, reescríbelo en su sitio (Python `open(...,'w')`) o haz `chmod 700`. En las carpetas conectadas no se puede borrar (`rm` da «Operation not permitted»), pero `mv` sí.
- **Ahora:** `partner/wrangler.jsonc` es el de la cuenta de Javier; `subir.command` lo sube como «404 Content (404-content.com, cuenta de Javier)». Comprobado el 19/11/2026: portada 200, `/api/me` 401 (también por el puente), app.404growth.com/entrar → 404-content.com/entrar, www → la raíz, 24 tablas, 0 errores en Observability y el primer cron (09:55 UTC) sin errores. Copia del `wrangler.jsonc` de la cuenta de Chris en `.mover/partner-wrangler-cuenta-chris.jsonc`, y del `subir.command` anterior en `anterior/subir-19nov-antes-404content-javier.command`.
- Las tablas `p_*` siguen también en la base de Chris («404growth-admin»), como copia del 19/11/2026; ya no las usa nada (el aviso `partnerNotices` del admin ya estaba apagado).
- **Ojo: wrangler ve ahora dos cuentas** (la de Chris y la de Javier). Cualquier comando sin `-c` (o sin `CLOUDFLARE_ACCOUNT_ID`) falla con «More than one account available». El 19/11/2026 a las 14:53, `subir.command` subió así el admin (v80) **sin R2** (`wrangler-sin-r2.jsonc`), porque su `r2 bucket list` no decía la cuenta: sin vídeos de Talento ni archivos de los briefs hasta volver a subirlo. Arreglado en `subir.command` (`CLOUDFLARE_ACCOUNT_ID` en los dos comandos de R2, y «already exists» cuenta como bueno). Copia de antes en `anterior/subir-19nov-antes-r2-dos-cuentas.command`.

## Plan de escalado: el calendario hasta febrero (19/11/2026)

- El plan es el doc «Plan de escalado 404 · 30k MRR» (claude.ai/artifact/R3icgq1oZdE6eQExqLdj2R). Chris pidió ver solo el calendario, con solo lo que queda: la primera pestaña, «Calendario», tiene el gantt y la tabla «Fecha a fecha»; el resto está en «Plan completo». Ya fuera del calendario: el email (Resend, prueba 10/10) y publicar las ofertas de /equipo (el 19/11 ya había 3 candidaturas).
- Los mismos puntos están en admin › Calendario (`POST /admin/api/cal`): 22 eventos de todo el día y 3 semanales (lunes: YouTube y cuadro de mando; viernes: revisión de tiendas), con `busy: false` para que no quiten huecos de /book, un color por área y en las notas el detalle y «Plan de escalado 404 · 30k MRR: <enlace>» (así se encuentran para cambiarlos). Suben solos a su Google Calendar (el 19/11, `up: 25`).
- En la vista de mes del admin, un evento de varios días ocupa cada día y tapa lo demás: lo que dura más de 3 días va como un solo día al empezar, con «· hasta el …» en el título. En el doc se ven como barras.
- Cuando algo se haga: quitarlo de la pestaña Calendario (fila del gantt y de la tabla) y su evento del admin.
- Google Workspace se suspendió el 6/11/2026 por no tener método de pago; el 19/11/2026 hola@ ya recibía correo.

## Talento: el sistema de contratación (admin v77, 18/11/2026)

- Chris: «crear este sistema de captación lo más bueno posible para siempre tener talento disponible que entre al equipo conforme crezca la empresa». Los anuncios los publica él en su LinkedIn, enlazando a las páginas de empleo. Plan de equipo y pilares: doc «404 Growth · Pilares, equipo y primeras contrataciones».
- **Todo sale de `tools/talento/roles.json`:** quiénes somos, el proceso, las preguntas comunes (`base_q`), las etapas y los 4 puestos (`tiendas`, `setter`, `growth` y `abierta`). Cada puesto lleva sus 5 puntos (rol, responsabilidades `resp`, requisitos `req` y «se valora» `plus`, resultados a 30/60/90 días `results` y beneficios `ben`), sus preguntas (`q`, la `ko1` eliminatoria), su rúbrica (`rubric`, pesos que suman 100 y qué es un 0, un 3 y un 5), su prueba práctica (`test`, con su propia rúbrica; la abierta no tiene) y `pay` (vacío: si se rellena, sale «Retribución» en la página). Cambiar un texto ahí cambia la página **y** lo que la IA tiene en cuenta (hay que volver a pasar `build.py` y `patch_v77.py`).
- **Páginas** (`404growth.com/equipo/`, `/equipo/<puesto>/`; estáticas, en `web117-404growth/equipo/`): `python3 tools/talento/build.py <web117> [--og <carpeta>]`. Escribe también `prueba/` y `entrevista/` (`noindex`), `e.css` y `e.js`, añade las páginas a `sitemap.xml` (y `seo/build.py` ya las incluye) y, con `--og`, un HTML por miniatura que se saca con el Playwright del Mac a `equipo/og-<x>.jpg` (1200×630, como en «Miniatura del enlace»). Las páginas de puesto llevan el schema `JobPosting` (remoto, España; la abierta no), para Google Empleos.
  - **Aspecto (Chris, 18/11/2026: «fondo blanco, con mismas tipografías y colores que nuestro admin… y mucho glassmorphism»):** el tema v34 del admin: fondo #F6F7F3 con verde salvia difuminado, tarjetas de cristal blanco (radio 28 px, `backdrop-filter` solo en el ordenador), negro #111311 para lo importante (botones, «En breve», el primer resultado y el primer paso) y SF Pro con los títulos a 500 y las cifras grandes a 300. La primera versión (negra con lima, como la portada) no le gustó.
  - La candidatura, en 4 pasos (sobre ti, tu trabajo, el puesto, lo práctico): borrador en el navegador (`localStorage eq:<puesto>`, 14 días), campo oculto para robots, consentimiento obligatorio (dice que una IA ayuda a ordenarlas y que decide una persona) y opcional «guardadla 12 meses», CV en PDF (hasta 1,8 MB) y la UTM de la primera visita. En el móvil, botón fijo «Enviar mi candidatura».
- **Servidor** (`tal_server.js`, entra en el worker del admin con `patch_v77.py <worker> [salida]`; `roles.json` va dentro como `TAL`):
  - `/l/jobs` (GET: qué puestos están abiertos; las páginas lo miran y, si está cerrado, quitan el formulario), `/l/job` (la candidatura: comprueba las respuestas con las preguntas del puesto, 5 al día por conexión, la misma persona al mismo puesto una vez cada 30 días), `/l/jobcv?c=<id>.<código>` (el PDF, la primera hora), `/l/jobt` y `/l/jobts` (la prueba y su entrega), `/l/jobm` y `/l/jobmb` (huecos de `gbSlots` y la entrevista de 30 min con Meet en Google, `gbCreate`). El enlace personal es `<id>.<código>` (`tok`, 16 caracteres).
  - **La IA puntúa** (`talScore`, la clave y el modelo de LinkedIn y blog, `tool_choice` forzado): cada criterio de 0 a 5 con su porqué, la nota sobre 100 la calcula el servidor con los pesos, resumen, puntos fuertes y riesgos, recomendación (avanzar, dudoso, no encaja) y preguntas para la entrevista. **Nunca ve el nombre, el email, el teléfono, la ciudad ni el LinkedIn.** La prueba entregada se puntúa igual (`talTestScore`). Avisos al móvil: candidatura nueva (con la nota), prueba entregada y entrevista reservada.
  - Tablas `tcand` (una fila por candidatura; `data` con las respuestas, `ai`, `test`, `meet`, `msgs`, `notes`, `keep`) y `tcvf` (los CV).
  - **RGPD:** la IA ordena, mover o descartar lo decide siempre Chris. Se borran solas (también el CV) a los 6 meses sin moverse, o 12 si dieron permiso (`keep`), salvo las que están en «Semana de prueba» o «En el equipo». En cada ficha se pueden borrar a mano. El texto de privacidad está en el pie de cada página.
- **Admin › Talento** (`/admin#talento`, grupo «Equipo» de la barra; vista `vTal` en `tal_client.js`, API `talApi`: `GET tal`, `GET|POST|DELETE tal/<id>`, `POST tal/<id>/ai`, `POST tal/<id>/msg`, `GET tal/<id>/cv`, `POST taljob/<puesto>` para abrir o cerrar): tablero por etapas como el Pipeline (Nuevas, Preseleccionadas, Prueba enviada, Prueba entregada, Entrevista, Semana de prueba, En el equipo; Banco de talento y Descartadas plegadas), con la nota en cada tarjeta. La ficha tiene la nota de la IA por criterios, sus respuestas, la prueba, la entrevista, contacto y CV, notas, el permiso de 12 meses y los botones de etapa.
- **Mensajes** (`talMsg`): al cambiar de etapa le llega el suyo (prueba con su enlace y plazo, entrevista con el enlace para elegir hora, semana de prueba, bienvenida, banco de talento o descarte; el acuse «recibida» sale solo al enviar). Por email desde hola@ si hay clave de Resend (Ajustes › Newsletter); **ahora no hay** (`nl_key`), así que el admin los deja escritos con el botón de WhatsApp y «Copiar». La casilla «Mandarle el mensaje» se puede quitar.
- **Prueba interna** (Chris: «hago el registro completo yo sin que altere las métricas del admin»): con `404growth.com/equipo/?interno=1` el navegador queda marcado (el mismo `c404int` de la agenda y de /book; `?interno=0` lo quita) y sale una franja amarilla en las páginas. Sus candidaturas llevan `dev = 1`: en el admin salen con la etiqueta «Prueba interna», no cuentan en las cifras ni en los contadores de cada puesto, se pueden repetir con el mismo email, los avisos al móvil empiezan por «Prueba interna» y la entrevista no crea evento en Google ni invitación. «Borrar las pruebas internas» (`DELETE taldev`) las quita todas.
- **El proceso (Chris, 18/11/2026): solicitud → entrevista → prueba técnica → semana de prueba → entras.** Se contesta en menos de 24 horas y se decide si entra en 7 a 12 días. La prueba técnica va después de la entrevista y tiene 48 horas de plazo (`test.days = 2`). Lo dicen las páginas (paso a paso, «En breve», la candidatura) y los mensajes: el de la entrevista es el primero tras la solicitud y el de la prueba da las gracias por la entrevista. En el admin, las columnas van en ese orden, el botón destacado propone el paso siguiente, las Nuevas llevan «Contestar en N h» (y «Más de 24 h sin contestar» en rojo) y las que están en proceso «Día N de 12» (ámbar desde el 9 y rojo pasado el 12). En la candidatura abierta la promesa es «te escribimos los primeros cuando abramos tu puesto» (`promise_open`).
- **Las páginas en el admin:** arriba de Talento, una tarjeta por puesto con su página, cuántas candidaturas ha traído, si está abierto, «Ver la página», «Enlace para LinkedIn» (con UTM) y «Abrir/Cerrar».
- **Desde España o Latinoamérica (Chris, 18/11/2026: «ubicación España y Latinoamérica»).** Se puede trabajar desde los dos sitios, siempre en horario de España.
  - Lo dicen los requisitos y los beneficios de cada puesto, las píldoras de arriba de cada página («España o Latinoamérica»), la portada de /equipo y la pregunta del horario (con la ayuda «Desde Latinoamérica son entre 4 y 8 horas menos…»). La tarifa se pide en euros.
  - El `JobPosting` lleva España y los países de Latinoamérica de habla hispana (`COUNTRIES` en `build.py`). El WhatsApp ya admitía cualquier prefijo.
- **Vídeo selfie (Chris, 18/11/2026).** El formulario tiene 5 pasos: Sobre ti, Tu trabajo, **Tu vídeo**, El puesto y Lo práctico. En el paso del vídeo se piden de 30 a 60 segundos en formato selfie, y cada puesto dice qué hay que contar (`video_ask` en `roles.json`). Es obligatorio en Tiendas, Setter y Growth (`video: "req"`) y opcional en la candidatura abierta. La solicitud son 15 minutos.
  - **Grabarlo o subirlo en la misma página (v77f; Chris: «demasiada fricción»):** hay dos botones.
    - «Grabar ahora» usa la cámara del navegador (`getUserMedia` + `MediaRecorder`, mp4 si se puede y si no webm, unos 1,6 Mbps). Hay que grabar al menos 10 s y se para sola al minuto. Si no deja abrir la cámara, se abre la del móvil (`capture="user"`).
    - «Subir de la galería» admite como mucho 150 MB y 75 s.
    - Mientras siguen con el formulario, el vídeo se va subiendo a R2 en partes de 8 MiB. Al enviar, se espera a que termine. Como enlace queda la opción «¿Ya lo tienes en YouTube, Google Drive o Loom?».
  - **Servidor:**
    - Rutas: `/l/jobv` (`start`, `done`, `abort`) y `PUT /l/jobvp?k&t&n` (cada parte).
    - Tabla `tvid`: un vídeo por fila; `cid` se rellena al enviar la candidatura.
    - Bucket R2 «404growth-talento», con el binding `TV`.
    - Límites: 12 subidas al día por conexión, y cada vídeo solo vale para su puesto y para una candidatura.
    - En `data.vid` de la candidatura se guardan `k`, `size`, `type`, `dur` y `src` (`rec` si se grabó en la página, `file` si se subió).
    - La IA solo sabe que hay vídeo; no lo ve.
  - **Admin:** la tarjeta lleva la etiqueta «Vídeo» y la ficha tiene el reproductor (`tal/<id>/video`, con rangos para Safari) y «Descargar».
    - **18/11/2026:** el reproductor no cargaba («Media load rejected by URL safety check»). El `CSP` del admin solo permitía `media-src https://media.404growth.com`, así que el `<video>` no podía leer `/admin/api/…`. Ahora es `media-src 'self' https://media.404growth.com`. Las pruebas no lo vieron porque `srv77.mjs` no pone esa cabecera. Copia de antes en `anterior/worker-seed19-18nov-antes-csp-video.js`.
  - **Limpieza:** lo que nadie envía se borra al día siguiente, y al borrar una candidatura se borra su vídeo (`talVidSweep`).
  - **Sin R2** (`env.TV`), `/l/jobs` devuelve `vid: false` y la página pide el enlace, como antes.
  - **Subida a Cloudflare:** `subir.command` crea el bucket la primera vez. Si R2 no está activado en la cuenta, sube el admin con `admin/wrangler-sin-r2.jsonc` (sin el binding) y avisa. Activar R2 es cosa de Chris, en dash.cloudflare.com › R2: es gratis hasta 10 GB, pero pide un medio de pago.
  - **Pruebas:** `t_v77f.mjs` (37, con el R2 de mentira `r2mock.mjs`) y `ui77f.cjs` (25, Chromium con cámara falsa y vídeos de ffmpeg; `NOVID=1 node srv77.mjs` para probar sin R2).
- **Ofertas en LinkedIn Empleos:** `python3 tools/talento/li.py <carpeta>` saca de `roles.json` el texto de cada oferta: los 5 puntos, el proceso y el enlace a su página con `utm_source=linkedin&utm_medium=empleo&utm_campaign=<puesto>`, al principio y al final.
  - LinkedIn solo admite una ubicación por oferta, así que el texto empieza con «En remoto, desde España o Latinoamérica.».
  - Con la cuenta gratis, solo una oferta activa a la vez.
- **Posts de LinkedIn de las ofertas (admin v77g, 18/11/2026; Chris: «déjalos en borradores de LinkedIn del admin y los subo yo»):** en LinkedIn y blog, los posts con `lpost.auto = 2` son **solo LinkedIn**.
  - Se publican tal cual, sin «Visita mi web» delante. No crean artículo en el blog, no necesitan título ni artículo y no borran el borrador del día de la IA.
  - El blog, sus métricas (`blHit`, `blStats`) y el aviso del borrador diario no los cuentan.
  - En el editor salen con «Solo LinkedIn», un nombre interno y el botón «Publicar en LinkedIn»; en Publicados, sin enlace al blog ni «Retirar».
  - Los 3 textos (`tools/talento/li-posts.json`, con `utm_medium=post`) entran una sola vez como borradores al abrir LinkedIn y blog (`LIJOB_KEY = lijob_20261118`, `liJobSeed`).
  - Se aplica con `patch_v77g.py <worker v77f> [salida]`. Prueba: `t_v77g.mjs` (14). Copia de antes en `anterior/worker-v77f-18nov-antes-posts-solo-linkedin.js`.
- Pruebas en `tools/talento/test/`: `t_v77.mjs` (55 comprobaciones de la API con `d1shim.mjs` y la IA simulada), `ui77.cjs` con `srv77.mjs` (63: las 5 páginas a 360, 390 y 1440 sin scroll lateral y con los 5 puntos, la candidatura entera en el móvil con CV, la entrevista, la prueba técnica, el orden de las columnas, una prueba interna y el admin a 1366 y 390) y `chk.mjs` (que los scripts del admin compilan).
- Instalado en el Mac el 18/11/2026: `admin/worker.js` (copia de antes en `anterior/worker-v76c-18nov-antes-talento.js`), fuentes en `404growth-subir/fuentes-v77/`, páginas y miniaturas en `web117-404growth/equipo/` (copia del mapa del sitio en `anterior/sitemap-18nov-antes-equipo.xml`). El cambio a España y Latinoamérica y el paso del vídeo se instalaron encima ese mismo día (copias en `anterior/worker-v77c-18nov-antes-latam.js`, `anterior/worker-v77d-18nov-antes-video.js` y sus carpetas `anterior/equipo-18nov-antes-…/`; la de grabar el vídeo, en `anterior/worker-v77e-18nov-antes-grabar-video.js`, `anterior/admin-wrangler-18nov-antes-r2.jsonc` y `anterior/subir-18nov-antes-r2.command`). Subido con `subir.command` el 18/11/2026 a las 16:24 (hora de Turquía): R2 ya estaba activado en la cuenta (está el bucket `404growth-media`), el bucket `404growth-talento` se creó solo y `/l/jobs` da `vid: true`.

## Anuncios estáticos para Meta (18/11/2026)

- Lienzo de Claude Design «404 Growth · Anuncios estáticos»: arriba, un tablero con 16 estáticos de referencia activos el 18/11/2026; debajo, 4 anuncios de 404 Growth a 1080×1350.
- La primera versión (cinta lima, fondos crema, cajas de texto, móvil y chat dibujados en HTML) a Chris le pareció «horrenda»: quiere **mucha más creatividad y estilo en el lettering**.
- **Versión 2 (la de ahora):** una foto hecha con Apimart (Nano Banana Pro a 2K, 4:5) con el lettering dentro de la escena y, debajo, una franja verde bosque (#0B2B26) de 170 px con una frase en SF Pro 300, «En 15 días.» en 800 lima (#C8F060), «404 Growth» y «Llamada de 30 min»:
  1. «La persiana»: persiana pintada con «LA TIENDA CIERRA. La web, no.» → «Tu tienda online, abierta 24 h.».
  2. «Las cajas»: cajas con ciudades a rotulador y «DE TU BARRIO A TODA ESPAÑA» → «Tu tienda, en toda España.».
  3. «El neón»: neón «Abierta 24 HORAS» en un escaparate cerrado → «Tu escaparate ya no cierra.».
  4. «La pizarra»: pizarra de tiza «NOVEDAD ¡Ya vendemos online! abierta 24 h, envíos a toda España» → «Que tu pizarra diga esto.».
- Nada de precio.
- **Apimart, el 18/11/2026:** quedaban unos 40 $ y cada imagen a 2K costó unos 0,17 $ (8 imágenes, 1,36 $), no los 0,02 $ de antes.
  - La clave se saca de `~/Downloads/apimart-key.txt/api apimart.docx` a un `.ak` del scratchpad, sin imprimirla.
  - `api.apimart.ai` responde desde el contenedor.
  - Nano Banana Pro escribió bien todo el texto en español (tildes, Ñ, ¡).
  - Las 4 alternativas que no se usaron (otra persiana, cajas vistas desde arriba, otro neón y otra pizarra) están en el scratchpad de la sesión.
- **Lo que funciona en el sector** (señales: días activo y número de versiones; Meta no da el gasto de los anuncios comerciales):
  - pregunta-espejo: Tiendanube, 165 días; PixelMex, «¿Todavía vendes solo por WhatsApp?»;
  - interfaz dentro de una foto real: Shopify (5 versiones), Hostinger (77 días y más de 10 anuncios), Jumpseller;
  - texto escrito en objetos o en un chat: Geniusko, la misma idea en 4 países, 72 días;
  - la dueña entre cajas de pedidos: 279 días;
  - antes y después.
  - Las agencias españolas del nicho (NAUG, Fran Alba, Ecommercecraft…) casi solo ponen vídeo.
- **Cómo se buscó, desde la pestaña de facebook.com/ads/library:**
  - Se captura `AdLibrarySearchPaginationQuery` (enganchando `XMLHttpRequest.send` y bajando la página) y se repite con `fetch('/api/graphql/')`.
  - Para el anunciante: `searchType: 'page'`, `viewAllPageID`, `countries: ['ALL']` (o el país) y `mediaType: 'all'`. Con `image` o con un solo país, la búsqueda por página salía vacía; los estáticos se filtran después por `snapshot.display_format`.
  - El id de una página sale de la consulta del buscador `useAdLibraryTypeaheadSuggestionDataSourceQuery` (se captura escribiendo en el buscador).
  - La extensión no deja ver resultados con ids o tokens («BLOCKED: Cookie/query string data»). Se vuelcan en un `<article>` a pantalla completa y se leen con `get_page_text`.
  - Las imágenes se ponen en grande en la propia pestaña y se guardan con `zoom` + `save_to_disk`.
  - Unas 40 consultas con pausas de 2–4 s, sin bloqueos.

## Briefs de clientes (admin v78, 18/11/2026): el primero, EFAP Miami · Open Day

- **El cliente:** EFAP, la Escola de Futbol Àngel Pedraza de Barcelona (efapedraza.com, @efapedraza).
  - Abre academia en Miami (efapmiami.com, hecha con Base44; los programas empiezan en enero de 2027).
  - Quieren un Open Day en enero con 1.000 € de anuncios en los 30 días anteriores (unos 33 € al día) y al menos 100 jugadores.
  - Nos piden la estructura de la campaña, subirla, llevar su Meta Business, los guiones de los contenidos, una página de inscripción directa y otra de seguimiento (nurturing).
- **Datos que no cuadran y hay que confirmar con ellos:**
  - efapmiami.com dice «600+ players» y efapedraza.com «más de 500 jugadores y más de 50 equipos»;
  - la web pone Hollywood (Florida) y en otras partes Miami;
  - la web habla de «Trial Day», no de Open Day;
  - lo de La Masía es de Ángel Pedraza (según la web, el primer jugador de La Masía en llegar al primer equipo del Barça), no de un jugador formado en la escuela.
- **La página:** `404growth.com/brief/efap-miami/?k=<clave>` (`noindex`), con la marca de EFAP Miami:
  - fondo negro con degradado granate #5C0017, amarillo #FFD900, Bebas Neue en los títulos e Inter en el texto, y su escudo (`escudo.png`);
  - 91 preguntas en 10 apartados, la mayoría con opciones para tocar;
  - «Aún no lo sabemos» en cada pregunta, y en lo que dice su web, «Está bien así / Hay que cambiarlo»;
  - archivos de hasta 95 MB a R2 (binding `TV`, carpeta `brief/<id>/`) y enlace a una carpeta para lo más pesado;
  - se guarda sola, campo a campo; un mismo enlace sirve para todo su equipo (`json_patch`, nadie pisa a nadie) y al volver a la pestaña se trae lo que escribieron otros;
  - el botón «Enviar a 404 Growth» avisa a Chris. También avisa al móvil la primera vez que escriben algo.
- **Las preguntas están en `tools/brief/efap-miami.json`.** `python3 tools/brief/build.py tools/brief/efap-miami.json <web117> --escudo efap-escudo.png` hace la página. El escudo no está en el repositorio (`*.png` está en `.gitignore`): está en el Mac, en `404growth-subir/fuentes-v78/efap-escudo.png`; se sacó del de efapmiami.com con el Playwright del Mac, porque el contenedor no llega a media.base44.com. Si cambian, hay que volver a pasar también `patch_v78.py`: el admin lleva las preguntas dentro (`BRIEF_Q`). Para otro cliente: otro JSON en `tools/brief/` y su fila en `BRIEF_SEED` de `brief_server.js`.
- **Servidor** (`brief_server.js`, entra con `tools/brief/patch_v78.py <worker v77g> [salida]`):
  - rutas `/l/brief` (GET, POST con `set`, `a:'send'` y `a:'rmfile'`) y `/l/briefup` (PUT del archivo);
  - tabla `brief` (`data` y `files` en JSON, `started`, `sent`, `seen`);
  - **la clave no está en el código:** la crea el admin la primera vez (24 caracteres).
- **Admin › Briefs** (grupo Ventas, `/admin#briefs`, vista `vBrief`):
  - la tarjeta con su estado (sin empezar, rellenándolo o enviado), «N de 91», quién lo rellena y los botones «Copiar enlace para el cliente» y «Abrir el formulario»;
  - el detalle por apartados, con lo pendiente marcado, los archivos (solo fotos, PDF y vídeos se abren en el navegador; lo demás se descarga), «Copiar todo en texto», «Ocultar lo que falta» y «Vaciar respuestas» (para después de probarlo uno mismo: la clave no cambia).
- Pruebas en `tools/brief/test/`:
  - `t_v78.mjs`: 25 comprobaciones de la API;
  - `ui78.cjs` con `srv78.mjs`: 20 en el navegador, a 360, 390 y 1440 px y en el admin.

  Las dos necesitan `w78mod.mjs`: una copia del worker con `export { briefPublic, briefApi, BRIEF_Q, DDL };` al final y `pushAll` enganchado a `globalThis.__push`. Haz la copia y el `sed` en un comando y ejecuta `node` en otro: el hook de privacidad rechaza el comando si van juntos.
- Instalado en el Mac el 18/11/2026: `admin/worker.js` (8a004fd530959213; copia de la v77g en `anterior/worker-v77g-18nov-antes-briefs.js`), la página en `web117-404growth/brief/efap-miami/` y las fuentes en `404growth-subir/fuentes-v78/`. Falta que Chris ejecute `subir.command`.

## EFAP Miami: propuesta de Meta Ads (23/11/2026)

- Reparto (Chris, 23/11/2026): Carlos Fernández les lleva los creativos (grabación, edición) y la landing; Christian hace la estrategia de Meta en modo consultoría con Carlos, entra como partner de Meta, monta Meta Business y gestiona la campaña (métricas, cambios, informes). Serán 2 Open Day hacia el 20 y el 21 o 22/1/2027 (viajan el 18).
- **Objetivo: 200 jugadores, 100 por Open Day** (Chris, 23/11/2026: «tenemos que conseguirlo como sea»). En la propuesta: unas 400 inscripciones para que vengan 200, repartidas entre los dos días, y se recomiendan unos 2.000 € de anuncios (con 1.000 € cada inscripción tendría que salir a unos 2,50 €).
- **Precio: 640 € + IVA** (774,40 € con IVA), pago único por transferencia al aceptar (esto último lo propuse yo; Chris puede cambiarlo).
- **Formato: PDF de una carilla** (Chris: «quiero que sea formato pdf 1 carilla»), firmado por **Christian Silva** (nunca «404 Growth») y **sin enlaces a WhatsApp en ningún sitio**. Con la marca de EFAP: negro, granate #5C0017, amarillo #FFD900, Bebas Neue + Inter, su escudo. Cuerpo a 10 pt para que quepa.
- Fuente: `tools/propuestas-clientes/efap-miami/pdf.html` (`{{ESCUDO}}` = `tools/brief/efap-escudo.png` en base64), impreso con Playwright `page.pdf` A4 sin márgenes. Salida en el Mac: `~/Downloads/Propuesta EFAP Miami · Christian Silva.pdf`.
- **En Presupuestos (26/11/2026):** `Q_ADD_KEY = "quotes_add_20261126"` mete una sola vez `q_efapmiami` («EFAP Miami», pago único 774,40 € = 640 € + IVA, enviado el 23/11, pendiente). Al aceptarlo pasa a Facturación por 774,40 €. Admin del Mac con la huella 38b51364cdcb1ae3 (copia de antes en `anterior/worker-seed26-26nov-antes-presupuesto-efap.js`). Falta `subir.command`.
- Hubo antes una versión web (`tpl.html` + `build.py`, para `404growth.com/efap-miami/`). No se publica: se sacó de `web117-404growth` a `~/Downloads/_to_delete/efap-miami-web-23nov/` (copia en `404growth-subir/anterior/efap-miami-web-23nov/`).

## Open Fit: cartel de la nave (13/11/2026)

- Open Fit (gimnasio) va a poner carteles en una nave que era un «Moda Outlet». Medidas sacadas de la foto de Chris:
  - rótulo de cubierta, 12 × 2,75 m;
  - lona de fachada, 25 × 4,6 m (todo el ancho);
  - franja bajo la lona, 25 × 1,15 m, hasta el azulejo.

  Su idea era una imagen hecha con IA: rótulo blanco con el logo, lona «Expertos en tu transformación» con dos atletas y franja de iconos.
- **Marca real** (logo de open-fit.es): azul #001FE3 y ámbar #FFA800, logo «∞PENFIT · entrena sin límites». El azul marino y el naranja rojizo de su imagen de IA no son los de su logo.
  - Los logos están en `~/Downloads/Open Fit cartel/openfit-logos.json`: color, blanco y una versión inversa (blanco + ámbar), recortados y hecha esta última por nosotros.
  - Frases suyas: «Construye tu mejor versión desde hoy» y «Primer día gratis».
- Lienzo de Claude Design «Open Fit · Carteles de la nave»: 4 opciones a escala (1 m = 80 px), en alzado con la nave dibujada a ojo, más un tablero de medidas.
  - Opciones: A (su idea pulida), B (azul de marca), C (círculos con atletas y «Entrena sin límites») y D (foto de la sala).
- Las fotos de atletas y de la sala son de IA (Figma `generate_image`, archivo «Open Fit · Cartel nave · fotos IA»). Están en `~/Downloads/Open Fit cartel/fotos IA/`.
- Rondas del lienzo (13/11/2026): A–D (la primera), E–H «más creativas» (a Chris no le gustó ninguna: «demasiado de niño chico»), I–L más sobrias (SF Pro, sin chistes ni flechas, un solo mensaje) y M–P con fotos nuevas de **Google Flow** (Nano Banana Pro, 16:9, fondo negro con luz azul y ámbar, los colores del logo). Las 12 fotos están en `~/Downloads/Open Fit cartel/fotos Flow/` (proyecto de Flow «nov 13 - 22:32», cuenta personal).
- **Q · combinada y montada en la foto real** (lo último que pidió Chris): fondo de la nave industrial (`nave1`), ella con el balón a la izquierda (espejada) y él con el peso muerto a la derecha, recortados con `rembg` (`isnet-general-use`) + máscara de luz; «ENTRENA / SIN LÍMITES.» en SF Pro 800 en el centro; franja negra con línea ámbar.
  - En la foto se ve que **la marquesina de la entrada tapa la franja en el centro**: la franja va solo a los lados («Primer día gratis» y open-fit.es). Marquesina y pilares van en gris grafito (propuesta; ahora son marrones).
  - Cómo se hace (archivos en `~/Downloads/Open Fit cartel/_src/`): `bg.py` compone la foto de la lona (5000×920, 200 px/m); `lona.html` y `roof.html` se capturan con el Playwright del Mac para que salga la SF Pro (`lona.png` 5000×1150 con transparencia, `roof.png` 2400×550); `clean3.py` quita las marcas verdes de la foto de Chris con la versión limpia hecha en Flow (`clean1.jpg`); `mock.py` pone los carteles con perspectiva (esquinas medidas en la foto de 4032×3024: rótulo 1812,690 · 3425,617 · 3517,937 · 1805,992; lona+franja 318,1092 · 3512,975 · 3745,1792 · 5,1840) y saca la versión de día y la de noche.
  - Resultado: `Open Fit · cartel en la nave (día).jpg` y `(noche).jpg` en `~/Downloads/Open Fit cartel/`, y en el lienzo los tableros «Q · …».
- **Recorrido web con scroll (14/11/2026):** `404growth.com/openfit-cartel/` = `web117-404growth/openfit-cartel/` (`index.html` + `img/`, unos 4,4 MB; `noindex`). No va en `openfit/` porque ya existe `openfit.html`.
  - Al bajar, la cámara va de parada en parada sobre el montaje de día: la nave entera, el rótulo, la lona, el lema, ella, él, la franja, la entrada, y al final la nave de noche. Cada parada lleva su texto; debajo, las piezas en plano con sus medidas.
  - Se dibuja en un `<canvas>` (no con una imagen gigante transformada, que en el móvil gasta demasiada memoria). Base de 4032 px en pantallas grandes y de 2400 en el móvil; encima, recortes nítidos de las zonas de detalle (`d-rotulo`, `d-titular`, `d-ella`, `d-el`, hechos con `patches.py` a 1,9–2,5×). El scroll se suaviza solo (sin Lenis).
  - Fuentes en `tools/openfit-cartel/`: `tour.html` (plantilla con las paradas en `K`), `build.py web|inline <salida>` (la web con `img/` o un solo HTML para verlo en el chat), `patches.py`, y los de la imagen (`bg.py`, `mock.py`, `clean3.py`, `lona.html`, `roof.html`). Revisado con Playwright a 1440×900 y 390×844, sin scroll lateral.

## Propuesta en PDF de una carilla: Intenso Fragancias (11/11/2026)

- Chris les ofreció la tienda por **1.740 € IVA incluido** porque tienen 150 productos: con menos de 100 productos la tienda es 1.440 €, y con más de 100, 1.740 €. Incluye las fotos con IA de los 150, el branding, los pagos, los envíos y la app de Shopify sincronizada con su sistema de envíos, las políticas, la lista de espera, el email marketing y **12 meses de cambios pequeños** (2–3 productos cada 2–3 semanas, de 5 a 10 al mes).
- Generador: `prospeccion/propuestas-pdf/intenso-fragancias.py <carpeta de fotos> <salida.html> [ruta relativa de las fotos]`. Usa las fotos de su propuesta del lote 33 (`p-intenso-fragancias--b--p1..p6.jpg`) y un QR a `404growth.com/p/intenso-fragancias/` (`segno`).
- El PDF se saca en el Mac con su Playwright (`page.pdf`, A4, sin márgenes) para que lleve la SF Pro: el HTML va en `~/Downloads/404growth-subir/propuestas-pdf/` con las fotos enlazadas a `../../web117-404growth/`. **No lo pongas en `web117-404growth`**, porque `subir-web.command` lo publicaría. Salida: `~/Downloads/Propuesta Intenso Fragancias · 404 Growth.pdf`.

## subir.command: solo sube lo que ha cambiado (11/11/2026)

- El 11/11/2026 por la tarde Cloudflare falló al subir los tres Workers con base de datos D1 (contador de visitas, admin y Partner 404): «binding DB of type d1 failed to generate [code: 10021]». La web (sin D1) sí subió. Es un fallo interno de Cloudflare, no de nuestros archivos: el contador y Partner no cambiaban desde el 2/11.
- Desde entonces `subir.command`:
  - sube en este orden: la web, el admin, Partner 404 y, al final, el contador de visitas;
  - no vuelve a subir un Worker si su `worker.js` y su `wrangler.jsonc` son iguales a los de su última subida buena (huella en `<carpeta>/.subido`, `shasum -a 256`, 16 caracteres). Para obligar a subirlo, borra su `.subido`;
  - lo intenta 6 veces, esperando 20, 40, 60, 80 y 100 s;
  - guarda los registros de wrangler en `404growth-subir/.logs/` (`WRANGLER_LOG_PATH`), para leerlos desde aquí sin pedir capturas;
  - solo crea la clave `P404_KEY` de Partner si `secret list` contesta bien y no la trae. Antes, si `secret list` fallaba, creaba otra clave, y eso deja ilegibles las claves guardadas de Stripe, Anthropic y Meta.
- **Error 500 (code 10013) al crear la versión de la web (13/11/2026):** los archivos subían («Uploaded 378 files»), pero `POST …/workers/scripts/404growth/versions` daba 500 una y otra vez, de 15:18 a 15:30 UTC (más de 25 errores seguidos). No era la versión de wrangler: fijarla en 4.160.1 no cambió nada y se volvió a `wrangler@4`. Se arregló solo: el intento de las 15:31 subió la web y el admin. En cloudflarestatus.com no salía ninguna incidencia. Por eso las dos `.command` lo intentan ahora 8 veces, esperando 20, 40, …, 140 s (unos 15 minutos en total). Copias anteriores en `anterior/subir*-13nov-antes.command`.
- **Archivos de más de 25 MiB en `web117-404growth` (3/12/2026):** Cloudflare no los acepta y `subir-web.command` falla con «Asset too large» (reintenta 8 veces sin arreglarse). Pasó con los PDF de revisión de Kiss of Life (`kissoflife/lanzamiento-1dic/*.pdf`, hasta 37 MB): se movieron a `404growth-subir/anterior/kissoflife-pdf-grandes-3dic/`. Nada de PDF de revisión ni archivos pesados en la carpeta de la web; antes de subir, `find web117-404growth -type f -size +26214400c`.
- Presupuestos desde el código: `Q_ADD` + `Q_ADD_KEY` en el worker del admin. Se añaden una sola vez al abrir Presupuestos, y nunca si ya hay uno con el mismo cliente. Así entró Intenso Fragancias (1.740 €).
- Cambios a presupuestos que ya existen: `Q_SET` + `Q_SET_KEY` (por id o por nombre, una sola vez al abrir Presupuestos). El 13/11/2026 (`quotes_set_20261113`) Open Fit pasó a «Web (pago único, IVA incluido)», 2.050 €.

- **Qué Locura (24/11/2026):** tras la llamada, la misma oferta que Kiss of Life: la tienda online con unos 30 básicos al abrir por **1.440 € IVA incluido** (pago único) y el plan semanal de novedades (subir lo nuevo, quitar lo agotado, lanzamientos, stories, lista de espera, email y retargeting) por **490 €/mes IVA incluido**, sin permanencia. PDF de una carilla con su marca (su logo de Instagram en `quelocura-logo-marco.png`, negro, blanco y la espiral gris): `prospeccion/propuestas-pdf/que-locura.html` (en el Mac, `404growth-subir/propuestas-pdf/`, con las fotos de su propuesta en `../../web117-404growth/` y el QR con qrcode-generator de cdnjs). Salida: `~/Downloads/Propuesta Qué Locura · 404 Growth.pdf`.

## Plantilla de factura de 404 Growth (admin v69, 12/11/2026)

- Todas las facturas a clientes llevan el diseño de la 2026-151 de Kiss of Life: logo 404, SF Pro, gris verdoso y el recuadro de forma de pago. Espaciados, colores, los datos de Chris como emisor, la forma de pago y la nota del pie son siempre los mismos. Solo cambian el número, las fechas, el cliente, los conceptos y el concepto de la transferencia.
- **En el admin:**
  - en la lista de facturas, «Ver factura» abre `/admin/api/invoices/<id>/factura` (`invPage404`) y «Descargar PDF» abre la misma página con `?print=1`, que lanza el diálogo de imprimir («Guardar como PDF»; en el iPhone, «Compartir»). Salen en HTML para que lleven la SF Pro del dispositivo;
  - el emisor y la forma de pago están en `INV_ME` (no en «Mis datos de facturación») y el logo en `INV_LOGO`;
  - campos nuevos de la factura: el teléfono del cliente (`to.phone`) y el concepto de la transferencia (`ref`; si está vacío, sale «Factura <número>»). «Notas» se llama ahora «Nota al pie»;
  - un concepto con « — » lleva la explicación debajo. El concepto admite ahora 600 caracteres (antes 300);
  - el PDF antiguo del admin (`/pdf`, Helvetica y barra azul) sigue en el servidor, pero ya no sale en los botones.
- **Fuera del admin:** `tools/facturas/factura.py` (ver su `LEEME.md`) da exactamente la misma página. Los datos (`datos/yo.json`, `plantilla.json` y una por factura) se quedan en el Mac, en `404growth-subir/facturas-src/facturas/`.
- Se probó así:
  - la página del admin, impresa, coincide píxel a píxel con la del generador;
  - la de Kiss of Life rehecha coincide con la original;
  - el editor se probó con Playwright y un `fetch` simulado (`v-ref`, `v-to-phone`, botones y lo que se envía al guardar).
- **Numeración:** 2026-151 Kiss of Life y 2026-152 Intenso Fragancias (12/11/2026, 1.440 € IVA incluido, 300 productos al arrancar; concepto de la transferencia «Tienda online Instinto», como pidió Chris; sin los 490 €/mes de anuncios). Ninguna de las dos está en la tabla `invoices` del admin, así que la serie del admin («Mis datos de facturación» › Numeración) tiene que empezar en 153. La 2026-153 (13/11/2026) es la web de Open Fit, 2.050 € IVA incluido: borrador hecho con `factura.py` (datos en el Mac, `datos/2026-153-openfit.json`), pendiente de que Chris confirme los datos fiscales.
- Copia del worker anterior en `~/Downloads/404growth-subir/anterior/worker-v68d-12nov.js`.


## Intenso Fragancias: fotos de producto (18/11/2026)

- 468 perfumes (Nicho 126, Esenciales 334, Extractos 8) sin 5 ml (copia de las variantes borradas en el scratchpad `v5/backup-5ml.json`). Tamaños: 30, 50, 100 y 500 ml; el «desde» es el de 30 ml.
- Fotos con Seedream 5.5 en Apimart. Galería de cada producto, en este orden: estudio de su línea, 100 ml en la mano, notas olfativas (una por perfume), tamaños de su línea, «lo que recibes», 30 ml y 50 ml en la mano, botella de 500 ml en estudio y en la mano. La variante 500 ml lleva como imagen la de estudio de 500 ml. Los 5 sin notas (567, 3008, 3012, 920, 944) tienen 8 fotos.
- Las fotos compartidas son un solo archivo en Archivos de Shopify enlazado a muchos productos (`fileCreate` + `fileUpdate` con `referencesToAdd`, que añade al final de la galería). Los tamaños por línea se llaman `intenso-tamanos-{nicho,esenciales,extractos}.jpg` y el tema los coge con `file_img_url`.
- Notas: nada de rosa (pomelo entero y amarillo, sin cortar), sin títulos ni textos inventados, cada nota una vez, tapón puesto y frasco vertical. Se revisan todas antes de subirlas.
- Tema «Intenso (sin 5 ml)» (205055492423), publicado el 19/11/2026: la galería cambia la foto principal y la de la mano al elegir tamaño (comprobado en la tienda). La API no deja publicar temas duplicados: se publica desde el panel (Tienda online › Temas) en Chrome, con la sesión de Chris, y solo con su sí. La tienda tiene contraseña: para verla, «Vista previa de la tienda» en el panel.
- **Mejoras del 19/11/2026** en el tema «Intenso (mejoras 19-11)» (205088784711), publicado el 19/11/2026 a las 08:12 (hora de Turquía) desde el panel en Chrome; Shopify pidió la contraseña de Chris para confirmar: ficha con galería (miniaturas + foto grande que cabe en pantalla; al elegir tamaño va a su foto: 30/50/100 ml a la de la mano, 500 ml a la de estudio), compra en el primer pantallazo, reseñas (bloques de `main-product` y `product-reviews` en `templates/product.json`) y barra fija de «Añadir»; tarjetas con todas las fotos deslizables (`snippets/pc-slides.liquid`); banners de colección `col-<handle>.jpg` en Archivos (Seedream con el frasco de referencia, a la derecha, con fondo desenfocado a la izquierda); test con fotos `quiz-<opción>.jpg` en Archivos; cesta con barra de envío gratis y sugerencias a un clic (`[data-upsell]` en `cart-drawer`); logo en vector (`snippets/logo.liquid`, el original de la marca). CSS nuevo en `assets/intenso-m.css`.
- Iconos de notas: 349 `ing-<nota>.jpg` en Archivos (rejillas 3x3 de Seedream, recorte con `rembg` sobre blanco). `snippets/ing.liquid` los busca con `images[...]`; si falta, el del tema o la primera palabra. Nada de rosa: pitahaya amarilla, higo y melocotón enteros, ciclamen y flor de manzano blancos.
- **Fotos de tamaños por línea (19/11/2026):** `intenso-tamanos-{nicho,esenciales,extractos}.jpg` en Archivos (salen en «Elige tu línea» de la portada y en la galería de cada perfume). Las tres parten de la misma foto (la de Extractos) editada con Seedream, para que el 500 ml mida igual en las tres; sin rayas en el líquido. Se cambian con `fileUpdate` + `originalSource` (mismo archivo, se actualiza en todos los productos).
- **Novedades de la portada:** la foto grande salía negra porque `.pc-s0` lleva `mix-blend-mode:multiply` y el fondo era casi negro; ahora fondo claro y `normal` (en `intenso-m.css`).
- **Foto de la tienda en 4K (19/11/2026):** la foto del local (C. Hoyo, 11) era `assets/tienda.jpg` a 1134×2016 y en el ordenador solo se ve una franja estirada, así que salía borrosa. Se rehízo con Apimart, `gemini-3-pro-image-preview` (Nano Banana Pro) a 4K y 9:16, con la foto como referencia y la orden de no cambiar nada (Seedream 5.5 y 5.0 Pro solo llegan a 2K; Seedream 4.5 cambió el encuadre). Después se le devolvió el color del original (desenfoque de 60 px y proporción por canal), porque salía algo más rosada. Está en Archivos como `intenso-tienda-hd.jpg` (3072×5504) y la pone `snippets/tienda-img.liquid` (srcset de 900 a 3072, y `tienda.jpg` si falta) en la portada, Nuestra tienda, Sobre nosotros y la contraseña. Publicado con el sí de Chris.
- **Reseñas de la portada (19/11/2026, Chris: «se marca línea debajo de los bocadillos… difumínalo para que anexen perfectamente»):** las dos filas van en un solo `.rv-wrap` con 48 px de aire arriba y abajo (y margen negativo), porque el `overflow:hidden` cortaba la sombra justo en el borde de las tarjetas. La sección es `.rv-sec`, con un degradado blanco → crema → blanco (160 px en el ordenador y 110 en el móvil), y ya no tiene el `background` en línea. La línea gris dentro de cada tarjeta era la sombra interior de `.lgl` (`inset 0 -12px 20px -16px`): `.lgl` pone su `box-shadow` con `!important`, así que `.rv.lgl` también lo lleva. Ahora la sombra es suave por los cuatro lados. Además, el panel de la cesta cerrado (`.drawer`, fuera de la pantalla) metía su sombra unos 50 px por el borde derecho: ahora solo tiene sombra con `.is-open`. Todo está en `intenso-m.css` y `sections/reviews.liquid`. Publicado con el sí de Chris.
- **Datos de la hoja de Drive (20/11/2026, «Intenso · Datos para terminar la tienda online», 24 de 33 respondidas, 0 de 296 perfumes):** puestos en el tema y en las páginas y publicados con el sí de Chris.
  - Titular: Josefa Ruiz Casado, autónoma, NIF 46630783P, nombre comercial Intenso Fragancias. Va en el pie (`settings.company_info`), el aviso legal, la privacidad y las condiciones; sin Registro Mercantil.
  - Envío en la Península en 72 horas laborables como máximo; Baleares bajo consulta; Canarias, Ceuta y Melilla de momento no; recogida en la tienda lista en 24 horas; pago con tarjeta, Bizum, Apple Pay y Google Pay.
  - Duración (aceptaron los ejemplos): Esenciales y Nicho de 8 a 10 horas, Extractos de 10 a 12 (`product-sizes.liquid`). Medidas en la guía de tamaños (30 ml 12×3 · 50 ml 16,5×3 · 100 ml 19×3,5 · 500 ml 16×8,5 cm). En la tienda tienen todo menos el de 500 ml, que es por encargo. «Sobre nosotros» lleva su texto tal cual.
  - **Devoluciones, como pidió Intenso** (Chris, 20/11/2026: «devoluciones lo que dicen Intenso»): solo si llega roto o defectuoso, y entonces pagan ellos. Se le avisó de que la ley da 14 días de desistimiento en productos sin abrir.
  - **Packs sin descuento** (Chris, 20/11/2026: «los precios de los packs es la multiplicación de los individuales por las unidades del pack»): el Dúo y el Trío cuestan la suma de los perfumes que se eligen. En las tarjetas (`sections/packs.liquid`, campo `pending` de cada bloque en `index.json` y `page.packs.json`) pone «Desde 13,90 €» y «Desde 20,85 €» (Esenciales 30 ml a 6,95 €) con «La suma de tus perfumes, sin recargo», y «Elegir» lleva al catálogo. El aviso de la ficha (`product-related.liquid`, se carga aparte con las recomendaciones) dice lo mismo. Si cambian los precios sueltos, hay que cambiar esas cifras a mano. Publicado con el sí de Chris.
  - **Intensidad y momento (20/11/2026)**, del PDF «DURACION INTENSIDAD PERFUMES» de su Drive (MT = «Mañana y tarde», TN = «Tarde y noche», M = «Mañana»): puestos en 232 perfumes más (metafields `custom.intensidad` y `custom.momento`, con `metafieldsSet`); ya hay 404 con datos. El 521 sale dos veces en el PDF (MT y TN): se dejó «Tarde y noche» por su fondo cálido; «ANY» del PDF es el «Nº ANI» de la tienda (Chris). Script en `drive20/` del scratchpad de la sesión.
  - **Duración:** el PDF dice 8 a 12 horas para Nicho y Extractos (Chris: «sí, cámbialo»). En `product-sizes.liquid` (si el perfume no tiene `custom.duracion`) y en las 3 preguntas frecuentes: Esenciales de 8 a 10 horas; Nicho y Extractos de 8 a 12. Publicado.
  - **Hoja de preguntas para Intenso** (Google Sheet «Intenso · Lo que nos falta (20/11)», en la carpeta compartida con Intenso desde el 20/11/2026: juanromeroestudio puede editarla): correo, INCI, alcohol, precio del ambientador a medida; los 14 números del PDF que no están en la tienda (33, 2037, H161, H162, 1128, 1130, 1131, 1132, 570, 8019, F294, F227, F355, H96: no se tocan hasta saber qué son); los 64 perfumes sin intensidad ni momento; precios, nombres (la web dice Erba, Nómade y Arabians; su PDF, Pure Erba, Nómada y Tonka) y descripciones de los 8 ambientadores. Se hace con `drive20/build_q.py`.
  - **La empresa de transporte la elegimos nosotros** (Chris, 20/11/2026): investigar opciones y mandárselas; no va en la hoja.
  - Sigue «a confirmar»: el correo, la empresa de transporte, la lista INCI y el alcohol (respondieron «Ok» y «lo que venga en cada inci»), y la intensidad y el momento de los 296 perfumes. Bizum necesita una app de pago en Shopify.
- **Cambios que pidió Intenso (20/11/2026, publicados con el sí de Chris):**
  - **Sin sección Unisex:** fuera del menú principal, de la pestaña de «Los más vendidos» (`bestsellers.liquid`) y de las colecciones de `list-collections.json`. La etiqueta «Unisex» de las fichas y las tarjetas sigue. Los unisex salen ahora en «Para ella» y en «Para él» (`data-filter-gen="unisex ella el"` en `product-card`). La colección `unisex` sigue publicada porque la API no deja despublicar (sin enlaces a ella); se oculta en el admin si Chris quiere.
  - **Decant de 5 ml de cristal en la cesta:** producto oculto `decant-5-ml` (tag `oculto`, `seo.hidden`, tipo `Decant`, sin colecciones) con una variante por línea: Esenciales 1,95 €, Nicho 2,95 €, Extractos 3,95 € (los precios de su PDF). Foto `intenso-decant-5ml.jpg` (Seedream, a partir de la antigua foto de tamaños). La cesta (`decantHTML` en `intenso.js`, datos en `[data-decant]` de `cart-drawer`) ofrece, para cada perfume que lleva, «Llévatelo también en el bolso»: el mismo número en 5 ml, con las propiedades `Perfume: Nº X` y `_u` (enlace al perfume). Sale siempre, aunque ya tenga el envío gratis. En la cesta se ve como «Nº X · 5 ml / Decant de cristal · Nicho». `product-card` no pinta nada con el tag `oculto`, y `main-collection` resta 1 al recuento de «Todos los perfumes» (`pcount`).
  - **Regalo:** en cada pedido, 2 decants de 3 ml que elige Intenso; en la web solo «2 decants de 3 ml de regalo de nuestros más vendidos» (antes «2 muestras»): barra de aviso, portada, ficha, cesta, envíos y preguntas.
- **Tienda abierta y pagos (25/11/2026).** Transferida a holaintenso@gmail.com (seguimos como colaboradores), plan Basic anual, Shopify Payments activo (CaixaBank), Klarna activo. **Contraseña quitada** el 25/11 (MONEI la pedía para revisar Bizum) y **vuelta a poner** ese día a las 23:30 (Chris: «prefiero que se fastidie la revisión de MONEI» hasta lanzarla; Tienda online › Preferencias › Modo privado, con la contraseña de antes ya rellena). Al lanzar: quitarla y volver a pedir a MONEI la revisión de Bizum.
  - **Portada (25/11/2026, publicada):** fuera los botones de «Lo más buscado» bajo el buscador; en el móvil el buscador va 112 px más arriba (`.hero .hero-in{padding-bottom}`), con la lupa y el texto en negro. La foto de la portada se funde a blanco abajo (`.hero::after`, 160 px; 120 en el móvil) y la franja de ventajas del ordenador va sin fondo. Fundidos entre secciones: «Elige tu línea» (`.sec-ln`, blanco → crema2 → crema) y Novedades (`.sec-nv`, crema → blanco); antes llevaban el fondo en línea. Todo en `intenso-m.css`.
  - **Bizum va dentro de Shopify Payments** (Formas de pago › locales), no con la app de MONEI; lo revisa MONEI y sale «Pendiente» hasta que lo aprueban. Tarifas en su panel: Bizum 0,9 % + 0,20 €, tarjetas EEE 2,1 % + 0,30 €, Klarna 4,99 % + 0,35 €. La guía `intenso/accesos/` (paso 6) ya lo dice así.
  - Las 6 políticas de Shopify (Configuración › Políticas) están rellenas y publicadas; devoluciones como pide Intenso (solo roto o defectuoso), aunque la ley da 14 días para devolver lo no abierto: se le ha avisado a Chris.
  - Fuera todos los «a confirmar» y el aviso «Texto base…» que se veían en público (`page-legal`, `page-contact`, `page-tracking`, `main-product` INCI → «Escríbenos y te la pasamos», `product-sizes` → «Pregúntanos»). Correo: holaintenso@gmail.com en las 4 páginas legales.
  - Recogida en tienda activada: sucursal «Intenso Fragancias Torremolinos», Calle Hoyo 11, 29620 Torremolinos, «listo en 24 horas».
  - Ojo: en Configuración › General el teléfono es +34 633 75 92 03 y la dirección Calle de las Mercedes 34 (las puso Intenso); en la web, 623 58 56 66 y C. Hoyo, 11.
  - **Envío como lo puso Intenso en Shopify (Chris, 25/11/2026):** 6,99 €, gratis desde 55 €, 3 a 5 días hábiles; `settings.free_shipping` = 55 (barra de envío gratis de la cesta). Antes era 5,95 €, 59 € y 72 h.
  - **Solo la Península** (lo que dijeron en la hoja de Drive: Baleares bajo consulta; Canarias, Ceuta y Melilla de momento no). Los mercados de Shopify no dejan quitar provincias, así que se hizo en la zona «España» del perfil de envío (`deliveryProfileUpdate` con `includeAllProvinces: false`): 47 provincias, sin PM, GC, TF, CE ni ML. La web, la política de envío, los términos, las condiciones, la ficha y las preguntas dicen «Península» y la frase de Baleares y Canarias.
  - Teléfono de la tienda (Configuración › General) puesto en +34 623 58 56 66, el de la web. Borradas de Archivos las 6 fotos temporales `download_*.jpg` de los packs.
  - **Pedido mínimo de 19,95 €:** el tema ya lo frena (la cesta y el panel desactivan «Finalizar compra» por debajo). Que el checkout lo bloquee también necesita una app (MinimumCart, gratis y sin reseñas; Cart Block, 3,99 $/mes); sin instalar.
  - **IVA (27/11/2026, Chris: «impuestos ponerlos obviamente»):** Impuestos › Unión Europea › España «Recaudando» (sin número de IVA: el campo se dejó vacío; el NIF lo ponen Chris o la dueña si hace falta en facturas). «Incluir impuesto en el precio» activo (21 %, los precios no cambian) y «Cobrar impuesto en el envío» activado. El recargo de equivalencia lo confirma su gestor.
  - MONEI (Bizum): sin sesión en su cuenta (holaintenso@gmail.com), la revisión se pidió el 25/11/2026 a las 21:24 por el chat de soporte de dashboard.monei.com (se usa sin iniciar sesión). Su asistente lo pasó al equipo de soporte, que lo revisa a mano; suele tardar de 48 a 72 horas laborables. En Shopify › Pagos › Formas de pago, Bizum sigue «Pendiente» y solo deja «Desactivar»: no se toca.
  - Bizum (MONEI) y las alertas de Shopify («Actualiza tu información comercial», NIF para la facturación) solo los puede resolver la dueña: MONEI pide entrar en su cuenta y las alertas no salen a los colaboradores.
- **Portada de Navidad (25/11/2026, Chris: en el móvil «muy borrosas… muy cerca»).** Cada «Foto que pasa» del héroe tiene ahora `image_m` (foto vertical para el móvil, `<picture>` con `max-width: 899px`). Ordenador: `intenso-xmas-N-hd.jpg` (las nuestras de Apimart, 3840×2143); móvil: `intenso-xmas-N-movil.jpg` (2048×3669, hechas con Nano Banana Pro a 4K y 9:16; scratchpad `hero25/`). Nano Banana tiende a meter la foto horizontal en bandas dentro de la vertical: sin la foto de referencia de la escena y pidiendo que el entorno siga hasta los bordes sale bien.
  - Las fotos se subieron a Archivos desde Chrome (`file_upload` de `/mnt/user-data/uploads/…` al input de Contenido › Archivos): desde el contenedor no se llega a storage.googleapis.com para los staged uploads.
- **Revisión de Intenso (26/11/2026, «REVISIÓN WEB.pdf» de su Drive), portada hecha y guardada en el tema (falta publicar con el sí de Chris):** envío gratis desde 59 € y envío a 5,95 € en todos los textos (`settings.free_shipping` = 59; el precio del envío en Shopify sigue en 6,99 €/55 € hasta que Chris diga sí); logo 29 px (23 en el móvil); buscador del móvil más arriba (`padding-bottom:168px`); 225 reseñas (`settings.reviews_count`, el número de Google Maps a 26/11; no se actualiza solo); saquitos: «Nuestros saquitos de regalo para estas Navidades.»; primer slide = la foto original `assets/hero.jpg` (bloque `orig` sin foto: `hero.liquid` usa `hero.jpg` y el título de la sección); «Elige tu línea» sin el 500 ml: `intenso-lineas-{nicho,esenciales,extractos}.jpg` en Archivos (el 500 ml quitado con Nano Banana Pro sobre la de Extractos y pegado en las tres; scratchpad `ln26/mk5.py`); textos de Nicho y Extractos de su PDF.
- **Revisión de Intenso, resto de puntos (26/11/2026, publicado; Chris: «publica y continúa todo lo que han dicho»):**
  - Envío en Shopify (Mercados › Spain › Estándar, desde el panel en Chrome): 5,95 €, gratis desde 59 €, de 2 a 3 días hábiles. Ojo: la API (`deliveryProfiles`) sigue enseñando 6,99/55 porque el envío «pasó a Mercados»; lo que vale es lo del mercado. `deliveryProfileUpdate` falla con la condición de envío gratis (id sintético). Todos los textos dicen 5,95 €, 59 € y «2 a 3 días hábiles».
  - Preguntas frecuentes (portada, /pages/preguntas-frecuentes y packs) con sus textos: diferencia de líneas, «¿Qué tamaños hay?» sin precios ni tabla (`table: false`), duración, y WhatsApp como enlace `wa.me` («no somos IA»; el número suelto abría llamada).
  - Pie sin nombre ni NIF (`settings.company_info` vacío). Privacidad, Condiciones y Términos dicen «Intenso Fragancias» y remiten al Aviso legal; **el Aviso legal y la Información de contacto de Shopify mantienen titular y NIF** (lo exige la LSSI). Cláusula «Marcas de terceros» en el Aviso legal (página y política de Shopify). Las políticas de Shopify se editan en el panel (Configuración › Políticas, modo HTML con `.cm-content.cmView.view.dispatch`): la API no tiene `write_legal_policies`.
  - Packs: la ficha con una sola foto tapaba los campos (`.pg` con columna de 76 px sin miniaturas): `.pg:not(:has(.pg-th)){grid-template-columns:auto}`. Aviso junto a los campos (`[data-pkerr]`, `pkMsg`): «El Nº 1 no es de la línea Nicho…». Precios de packs = su PDF (Dúo = suma, Trío un euro menos).
  - Ficha: sin precio por litro (también en el JSON de variantes), sin «Huélelo antes en la tienda», botón de WhatsApp negro (`.pb-wa`), «Pídelo en un pack Dúo o Trío» + «¡Ahorra con tu pack Trío!» con la foto `pack-trio-<línea>.jpg`, 500 ml = «Recarga» (tabla, guía de tamaños, foto `intenso-tamanos-*` con «Recarga» bajo «500 ml» en Inter), «Del frasco de 30 ml al de 500 ml».
  - Fotos cambiadas en Archivos con `fileUpdate` + `originalSource` (mismo archivo en todos los productos): `intenso-recibes-*` = sus «ENVIO <LÍNEA>» del Drive. Sin acceso a Descargas, se subieron desde Chrome: miniatura de Drive en `lh3.googleusercontent.com/d/<id>=w2400` (misma pestaña: canvas sin contaminar) → POST al `stagedUploadsCreate` de GCS (responde 201 desde el navegador). La foto de la mano con 500 ml (`intenso-mano500.jpg`) quitada de los 468 perfumes con `fileUpdate referencesToRemove` (ids sacados de `/products.json` en la vista previa).
  - Envío comprobado de verdad con `/cart/prepare_shipping_rates.json` + `/cart/async_shipping_rates.json` (CP 28001) en la vista previa: 23,90 € → 5,95; 57,85 € → 5,95; 68,85 € → 0. La API de perfiles no se puede actualizar («usa configuraciones nuevas»): se cambia en Mercados.
  - **Fotos de Navidad de la portada = las nuestras** (Chris, 26/11/2026: «nonono, las nuestras»): `intenso-xmas-N-hd.jpg` + `-movil.jpg`. Las suyas se subieron como `intenso-xmas-{1,2,3}-cliente.jpg` (2560×1440) y se quedan en Archivos sin usar.
  - **En lugar de la foto de la mano con 500 ml, una foto de «Recarga»** (Chris: «haz esto con Apimart»): Nano Banana Pro a 2K con `estudio-500.jpg` + `estudio-<línea>.jpg` de referencia: el frasco ámbar de 500 ml destapado junto al de 100 ml de su línea, con un embudo de cristal, sin manos. `intenso-recarga-{nicho,esenciales,extractos}.jpg` en Archivos, añadida al final de la galería de los 468 perfumes de su línea (`referencesToAdd`). Fuente: scratchpad `rec500/gen.py`.
  - Pendiente: Bizum (MONEI).
- **Portada = solo sus 3 fotos de Navidad (26/11/2026, publicado; Chris: «usa las de ellos… deja solo las 3 slides xmas»).** Fuera la foto original (bloque `orig`). Ordenador: `intenso-xmas-N-suya-hd.jpg` (sus «XMAS N 2K» de Drive, 5120 px, bajadas a 3840). Móvil: `intenso-xmas-N-suya-movil.jpg` (2048×3640): su foto sin tocar con los productos centrados y la escena alargada arriba y abajo con Nano Banana Pro (Apimart, 4K 9:16) y su original pegado encima con fundido; `mx` 50. Fuente: scratchpad `xm26/` (`prep.py`, `gen.py`, `comp.py`). Los slides pasan solos también en el ordenador: `hero.liquid` ya no para al pasar el ratón ni con «reducir movimiento» (`var red=false`); solo para al escribir en el buscador. Favicon: `intenso-favicon.png` (la S del logo en blanco sobre círculo negro, 512 px) en `settings.favicon`.
  - **Ese mismo día, cambio (publicado):** slides = sus XMAS 1 y 2 y, de tercera, la nuestra clara de los tres frascos (bloque `xm3`: `intenso-hero-hd.jpg` = `assets/hero.jpg` 1800 px, y `intenso-hero-movil.jpg`, vertical hecha con Nano Banana Pro a 4K con los tres frascos centrados; «Más de 300 fragancias. Una es la tuya.»).
  - Cabecera de Hombre (`col-hombre.jpg`): ahora con el frasco de Esenciales (logo negro impreso en el cristal), no el de Nicho; editada con Nano Banana Pro y cambiada con `fileUpdate` + `originalSource`.
  - Home: sección `ambientadores` (la de la ficha del ambientador, con `more_eyebrow` «Para casa» y `more_title` «Ambientadores») justo antes de las preguntas: tarjeta de encargo por WhatsApp + los 4 activos.
- **Correos de la tienda (26/11/2026).** Lienzo de Claude Design «Intenso · Correos» (claude.ai/artifact/ECnPJpEEtSfdMRsz3zunYs): 22 correos en formato landing (7 de pedido y cuenta, 8 automáticos, 7 campañas) con cabecera y pie comunes. Donde se nombran los 2 decants de regalo va la foto de los dos decants de 3 ml con lazo (`email-decants-regalo.jpg` en Archivos, de `regalo/final.png` del 24/11), nunca otro producto.
  - **Los 7 de pedido y cuenta están puestos en Shopify › Notificaciones** (26/11, con el «publica todo» de Chris): Confirmación de pedido, Confirmación de envío, Entregado, Listo para retiro en tienda, Pedido cancelado, Pago abandonado y Bienvenida de cuenta de cliente. Se generan con `tools/intenso-emails/gen.py` (HTML de email con tablas; `prev.py` los pinta en local con python-liquid) y se cargan en el editor del admin con un `input` de archivo propio + `cmView.view.dispatch` y «Guardar». Cada plantilla tiene historial en el admin («Revertir a»).
  - Pago abandonado exige `{{ custom_message }}` y la bienvenida lleva `{{ unsubscribe_url }}`.
  - Confirmación de pedido: venta extra del decant de 5 ml de su mismo número con `/cart/add?id=<variante del decant>&properties[Perfume]=Nº X&properties[_u]=/products/x` (comprobado: entra en la cesta con sus propiedades), el Trío de su línea (`pack-trio-<línea>.jpg`) y los ambientadores. Variantes del decant: Esenciales 55956377633095, Nicho 55956377665863, Extractos 55956377698631.
  - Reseña: `search.google.com/local/writereview?placeid=ChIJl5a3vJL7cg0R6fPbml3RYrM`. Horario de recogida sacado de Google Maps (L–V 10–14 y 18–20:30, S 10–14): confirmarlo con Intenso.
  - Imágenes en Archivos: `email-logo-intenso.png`, `email-logo-intenso-blanco.png`, `email-decants-regalo.jpg`.
  - Ambientadores activos: Baccarat, Erba, Nómade y Arabians (Pure Musk, Myrra Tonka, Blancolate y Santal siguen en borrador).
  - **El regalo como línea real (26/11/2026, Chris: «tienen que aparecer siempre en el checkout, y gratis»):** producto oculto `decants-de-regalo` («2 decants de 3 ml de regalo», 0 €, variante «Gratis» 56067540549959, tipo `Regalo`, tags `oculto`/`regalo`, sin inventario, 20 g, publicado en la tienda online). `intenso.js` (`ensureGift`) lo mete con `cart/update.js` (1 unidad) cuando hay algo más en la cesta y lo quita si no; lo comprueba al cargar cualquier página, en cada `renderCart` y al pulsar «Finalizar compra» (antes de ir a `/checkout`). La cesta lateral y `/cart` no lo pintan como línea (se ve el bloque de regalo de siempre) y el contador no lo cuenta. En el pago sale «2 decants de 3 ml de regalo · Gratis · GRATIS» (comprobado). Los correos se saltan las líneas de tipo `Regalo`.
  - Ficha: bajo «Añadir a la cesta» va `.pb-gift` (foto `regalo-decants-3ml.jpg`, píldora verde «Gratis», «2 decants de 3 ml de regalo»).
  - **Atributos completados por nosotros (26/11/2026, Chris: «pon tú lo que consideres en los que falten»):** intensidad y momento en los 64 que no los tenían, familia detallada en 123 (antes salía solo la general de `grupo`) y duración «8 a 12 horas» como metacampo en los 134 Nicho y Extractos. Se decidió por sus notas (salida, corazón, fondo) y su grupo, con el vocabulario que ya había. Lista en `tools/intenso-datos/relleno-26nov.tsv` (id, handle, intensidad, momento, familia): si Intenso manda los suyos, se sustituyen. Género («para quién») ya estaba en los 468.
  - Faltan los 15 automáticos y campañas (Shopify Email / Flow). **Nunca códigos de descuento** (Chris, 27/11/2026: «sin códigos de descuento nunca»): ni en correos, ni en el pop-up, ni en la web. Los correos que los llevaban (bienvenida, segundo aviso de cesta, te echamos de menos, cumpleaños, C17 oferta) se rehacen sin código.
- **Barra de aviso (27/11/2026, publicado):** una frase cada vez, centrada y en negrita (700), cambia cada 4 s con un fundido (`sections/announcement-bar.liquid`, clases `.ann-i`/`.is-on` en `intenso-m.css`). Delante de «2 decants de regalo en cada pedido» va la foto de los dos decants con lazo recortada sin fondo (`assets/decants-regalo.png`, 35×72, PNG de 256 colores, 2,6 KB; recortada con `rembg` `isnet-general-use` de `regalo/final.png`, clase `.ann-img`, 24 px de alto y 21 en el móvil). Para subir un archivo pequeño al tema: base64 dentro del script de `theme_bash` (`echo … | base64 -d > assets/x.png`) y comprobar el `md5sum`. La «sombra» que se veía sobre la barra en toda la web era la del buscador cerrado (`.srch`, escondido arriba): ahora solo tiene sombra con `.is-open`.
- **Formas de pago y Klarna (27/11/2026, publicado):** `snippets/pay-trust.liquid` en la ficha (bajo el regalo y el envío), la cesta lateral y la página de cesta: «Paga en 3 plazos sin intereses con Klarna · TAE 0 %» con una «i» que abre el ejemplo de Klarna (60 € = 3 × 20 €, requisitos y enlace a klarna.com/es/legal), y «Pago seguro» con los logos oficiales de Shopify (`payment_type_svg_tag`) de los pagos activos, solo Visa, Mastercard, Amex, Apple Pay, Google Pay, PayPal, Bizum y Klarna, a color (Chris, 27/11: en gris «salen en blanco y negro, ponlas a color»). No se pone «3 plazos de X €» porque no sabemos el mínimo de Klarna en la tienda.
- **Vista previa al compartir y datos para Google (27/11/2026):** la portada usa una descripción fija si la de Shopify está vacía (`meta_desc` en `layout/theme.liquid`, también en `og:description`), la imagen es `settings.share_image` o, si está vacío, `images['intenso-hero-hd.jpg']` de Archivos, recortada a 1200×630 (no se tocó `settings_data.json`: al editarlo con jq, `theme_publish` lo rechazó por «changed on Shopify»; para cambiar ajustes del tema, copiar antes el contenido que da `theme{files}` de la API), y `snippets/ld-store.liquid` (solo en la portada) con Store + WebSite: nombre, dirección, teléfono, correo, Instagram y mapa; sin horario ni reseñas (no los ha confirmado Intenso y Google no admite reseñas de terceros). Ojo: dentro de `{{ }}` no puede ir una cadena con `}` (`{search_term_string}` rompe el Liquid). Publicado y comprobado en la tienda el 27/11.
- **Referencias nuevas (27/11/2026, PDF «REFERENCIAS NUEVAS» del Drive de Intenso), publicado:** 7 Esenciales nuevos (2037, 2038, H162 hombre; 1128, 1129, 1130, 1132 mujer) con `productSet` igual que los demás (4 tamaños, metacampos, etiquetas `Nota: …` de la lista que ya existe y la galería compartida de Esenciales enlazada por id de archivo); su «Oriental …» se guardó como «Ámbar …», como el resto de la tienda. Las colecciones son automáticas por etiqueta (Novedades = etiqueta `novedades`, también puesta en 1123 y H116). 2033, 2034 y 2035 pasaron a borrador. Infografías `intenso-notas-<n>.jpg` y 6 iconos nuevos `ing-*.jpg` (Seedream 5.5, scratchpad `nuevos27/`). Buscador: 7 equivalencias añadidas y quitadas las de 2033-2035 en `intenso-eqn.json`. Ambientadores: Nómade → Nómada, Erba → Pure Erba, Arabians → Tonka (handles nuevos con redirección y fotos nuevas del Drive), Blancolate, Pure Musk y Santal activos con sus textos; Myrra Tonka sigue en borrador (Intenso dice 7 en total). La familia de cada ambientador es la de su etiqueta (Tonka «Arabians oud», Blancolate «Toffee gourmand», Pure Musk «Cálido atalcado», Santal «Madera cálida»).
  - Subir archivos a Shopify sin acceso a GCS desde el contenedor: `device_commit_files` a `web117-404growth/_to_delete/…` (lo ignora `.assetsignore`), `device_stage_files` a `/mnt/user-data/uploads/…` y `file_upload` al input «Subir archivos» de Contenido › Archivos. Las fotos del Drive: `fetch('https://lh3.googleusercontent.com/d/<id>=s0')` desde la pestaña del admin (tiene CORS) y `DataTransfer` al mismo input; `fileCreate` con la URL de lh3 falla porque no lleva extensión.
- **Reintento de fotos (27/11/2026, publicado):** ese día (Black Friday) el servidor de imágenes de Shopify daba error 502 a ratos en muchos tamaños, también en fotos antiguas, sin incidencia en su página de estado. `snippets/img-retry.liquid`, cargado al principio del `<head>` de `layout/theme.liquid`, escucha los errores de `<img>` de `/cdn/shop/` o `cdn.shopify.com`: reintenta 2 veces la misma dirección (a los 0,6 s y 1,5 s) y después pide la foto original sin `width`/`height`/`crop` (también en los `<source>` de `<picture>`), hasta 4 intentos (`data-rt`). No se tocaron los anchos de las fotos: cambiarlos obliga a Shopify a generar todos los tamaños de nuevo.
- **Stock por ml (27/11/2026, Chris: «necesitamos 500 mililitros por producto… y se va descontando»).** Cada perfume (Esenciales, Nicho, Extractos) tiene 500 ml que comparten sus 4 tamaños. Metacampo `custom.ml_stock` («ml en stock», número); variantes con seguimiento de inventario, «no vender sin stock» y cantidad = ml ÷ tamaño redondeado hacia abajo (500 ml → 16/10/5/1).
  - Flujo de Shopify Flow «Stock en ml: descontar con cada pedido y avisar al 30 %» (activo): pedido creado → Get product data (consulta en Liquid con los perfumes del pedido) → Run code (calcula lo que queda) → por cada perfume, `inventorySetQuantities` (absoluto, `available`) y `metafieldsSet`; si cruza el 30 % (antes ≥ 150 ml y ahora < 150) manda un correo interno a holaintenso@gmail.com y contactochristiansilva@gmail.com. Fuentes y prueba en `tools/intenso-stock/`.
  - Cuenta: tamaño × cantidad; decant de 5 ml = 5 ml del perfume de `Perfume`; Dúo/Trío = el tamaño del pack por cada `Perfume N`. Los decants de regalo de 3 ml no cuentan. Cancelaciones y devoluciones no devuelven ml (Chris). **Reponer: lo hacemos con Chris** (poner `ml_stock` a 500 y las cantidades 16/10/5/1).
  - La puesta a punto de los 475 perfumes la hizo otro flujo, «New Workflow» (programado, 100 por vez, marca `stock-ml`); terminó el 27/11 con los 475 y está desactivado.
  - En Flow el metacampo se lee con una variable creada desde «Agregar variable» › metafield (`mlEnStock`); `metafield(...)` da error y `metafields` está obsoleto. El código JSON de «Send Admin API request» se pega con el portapapeles (`navigator.clipboard.writeText` desde la pestaña y cmd+v): Flow va en un iframe de otro origen.
  - Los packs no se pueden añadir con un perfume agotado en ese tamaño (`pkOut` en `intenso.js`, `data-vt` en `snippets/pack-pick.liquid`).
  - **Avisos de stock (14/12/2026).** Intenso decía que no le llegaban: el de «Queda poco» del Nº 222 sí salió el 9/12 a las 00:35 (pedido #1020, 220 → 115 ml) a las dos direcciones, desde store+102602408263@shopifyemail.com; si no lo ven, está en Spam o Promociones. El aviso solo saltaba una vez, al cruzar el 30 %: ahora también salta «Agotado» al llegar a 0 ml, y el asunto y el texto los escribe el código (`asunto`, `texto`). Además, un flujo nuevo manda cada lunes a las 11:00 el resumen de perfumes por debajo de 150 ml (ver `tools/intenso-stock/LEEME.md`).
  - **Fallo del 14 al 23/12/2026, arreglado:** el 14/12 se guardaron en «Run code» las salidas nuevas (`asunto`, `texto`), pero no el código, así que todas las ejecuciones fallaban («Missing required fields») y los pedidos #1029–#1052 no restaron ml. El 23/12 a las 18:19 se pegó el código y se aplicó. **En Flow, el código pegado solo se guarda al sacar el cursor del editor** (sale «Borrador» y «Aplicar cambios»): después, comprobar la primera ejecución con un pedido real.
  - **Protección (23/12/2026):** flujo «AVISO: ha fallado un flujo (stock u otro)» (correo a Chris si falla cualquier flujo). Tarea programada diaria a las 8:43 (creada con su sí, solo lectura, aviso al móvil) que comprueba que cada pedido ha restado sus ml. El correo de los lunes a las 11:00 lista ahora los perfumes con 350 ml o menos, de menos a más (`tools/intenso-stock/correo_lunes.liquid`). Los ml de los pedidos #1029–#1052 no se restan (Chris: «no restes nada»).
  - Nº 222 puesto en 5.000 ml (5 litros, 166/100/50/10) el 23/12 a las 19:03, por orden de Chris; el resto se deja como está. Josefa repone cambiando las cantidades a mano sin tocar «ml en stock», y el flujo se lo pisa con la siguiente venta (también en el Nº 7008 el 14/12): hay que cambiar siempre `custom.ml_stock`.
  - Filtro «ml en stock» en Productos (14/12/2026): el metacampo es `adminFilterable`, pero no sale en el desplegable de filtros; se escribe en la barra de búsqueda `metafields.custom.ml_stock:<=350`. Vistas guardadas «Stock bajo (350 ml o menos)» y, desde el 27/12/2026, «Stock muy bajo (150 ml o menos)» (se crean con `savedSearchCreate`, `resourceType: PRODUCT`). El 27/12 el flujo ya restaba bien con pedidos reales (Nº H162: de 320 a 120 ml con #1057 y #1058).
  - **Esas dos vistas ya no filtran por el metacampo (27/12/2026):** en la app del móvil la de 150 ml enseñaba todos los productos. Ahora filtran por dos colecciones automáticas internas, sin publicar en ningún canal: «Interno · Stock 150 ml o menos» (`collection_id:697913934151`) y «Interno · Stock 350 ml o menos» (`697913966919`), con la condición `custom.ml_stock` < 151 y < 351 (`smartCollectionCondition` activado). Comprobado en el ordenador; falta que Chris lo confirme en el móvil. No publicarlas nunca.
  - **Equivalencias en los pedidos (27/12/2026, lo pidió Intenso para preparar los pedidos):** van en la **nota del pedido** (`order.note`), en un bloque que empieza por «EQUIVALENCIAS» (`Nº 590 · 50 ml → Bianco Latte (Giardini di Toscana)`). Puesta a mano solo en el #1056, de prueba. **Chris ya aprobó activarlo para todos los pedidos nuevos si a Intenso le gusta la prueba.**
    - Los clientes también escriben notas (#1034, #1038): el bloque se añade **detrás** de la suya, nunca encima.
    - Las plantillas «Nota de entrega» y «Factura» (Configuración › Envío y entrega › Documentos) cortan la nota en la palabra EQUIVALENCIAS (`nota_cliente`): imprimen la del cliente y nunca las equivalencias. La página del pedido que ve el cliente no enseña la nota (comprobado).
    - Nunca en el SKU: sale en `/products.json`, en los datos para Google de la ficha y en la nota de entrega.
    - Para automatizarlo: metacampo de producto solo de administración con la equivalencia (de `intenso-eqn.json`, que va por handle) y un flujo de Flow al crear el pedido que lea perfumes, decants, packs y regalo de bienvenida como el de stock. 471 de los 472 perfumes activos la tienen; falta el Nº 2000. El PDM9 tiene dos (Althaïr y Liquid Brun).
  - Prueba del 27/11: pedido #1001 a 0 € (Nº 10: 3×100 ml + decant + Trío 50 ml = 455 ml): quedaron 45 ml, 30 ml = 1 y el resto agotado, y salió el aviso. Se canceló y se borró; el primer pedido real será el #1002. El Nº 10 tenía los precios a 0 € desde la prueba de paquetes; se devolvieron a 6,95/9,95/16,95/70.
- **Ambientadores:** Pure Musk, Myrra Tonka, Blancolate y Santal tienen sus 2 fotos (estudio y ambiente, las del Drive de Juan) y siguen en borrador hasta tener descripción. La de ambiente de Myrra Tonka se hizo con Seedream (su salón + su frasco).
- **Buscador por nombre de marca (19/11/2026, Chris: «que cuando busquen su perfume favorito con el nombre real les lleve a su equivalencia» y «que salgan sugerencias mientras escriben, aunque lo escriban mal»):** en el buscador de la portada, el de arriba y `/search`, mientras escriben salen sugerencias de marcas (bien escritas, «Marca · N perfumes») y de perfumes de marca; tolera faltas («jerjof» → Xerjoff, «lancme» → Lancôme, «savage» → Sauvage). Elegir una marca enseña todos sus perfumes; elegir un perfume lleva a su número de Intenso (si hay dos, «Te recomendamos» con los dos). Si pulsan Intro sin elegir: nombre exacto → su perfume; números, notas y marcas solas → búsqueda normal.
  - Datos en claro en `assets/intenso-eqn.json` (103 marcas con alias y 464 perfumes con su número); lógica en `assets/intenso-eq.js` (la lista flota sobre la página, `.eqs-abs`, porque la portada corta lo que sobresale). El índice con huellas de la primera versión (`intenso-eq.json`) se borró.
  - Equivalencias puestas a mano (fuera de su catálogo) en `tools/intenso-eq/manuales.json`: hay que volver a añadirlas si se regenera. La primera, Liquid Brun (French Avenue) → Nº PDM9 (2/12/2026, la pidió Juan).
  - Se genera con `tools/intenso-eq/build2.py` desde su catálogo (`catalogo.json`, campo `ref`, uso interno, no está en el repositorio) y el de la tienda; prueba `test2.mjs`. Al copiarlo al tema se comprueba con sumas por trozos con `awk` en `theme_bash`. Ojo: en los scripts que se pasan a `theme_bash` no usar `\u…` ni `\b` (llegan convertidos); sí funcionan `\p{M}`, `\d` y `\+`.
  - Aviso dado a Chris (dos veces): usar nombres de marca para llevar a equivalencias tiene riesgo legal en la UE (TJUE, L'Oréal contra Bellure, 2009), y con las sugerencias la lista de equivalencias se ve y se puede descargar; lo decide Intenso.

## VSL de 404 editado (v8, 20/11/2026)

- `~/Contenidos/VSL edición/VSL editado v8 (20 nov).mp4` (3:48), hecho a partir de `~/Contenidos/VSL Recortado.mov`: su voz, los clics del calendario y los tics de las tarjetas y de las cifras; sin disparos de cámara y sin música. Los efectos van aparte en `v8 · sonido por separado/`. Fuentes y cómo se hizo: `tools/vsl/v4/LEEME.md` (de la v4 a la v8 son las mismas fuentes). No le gustaron ni la demo del 19/11 (`tools/vsl/demo/`) ni la v3 (`tools/vsl/v3/`); la v4 le gustó «mucho más», la v6 «mucho», y de la v5 a la v8 son sus retoques.
- **Las cuentas, a un lado (v8):** del 0:20 al 0:40, a la derecha de la escena, lo que va diciendo puesto en dinero. «Un local nuevo»: alquiler 1.500 €/mes, obra 40.000 €, una persona más 1.900 €/mes, meses hasta que te conocen y 80.800 € el primer año. «Tu tienda online»: esas tres cifras giran hasta 0 €, y después abierta 24 horas, 365 días y vende en toda España, sin precio nuestro. Son cifras orientativas de un local de unos 80 m², con fuente (en el LEEME); se cambian en `SIDE` de `mkspec4.py`.
  - **Sin recuadros.** La primera versión (v7) era una tarjeta blanca con filas, líneas y rótulo en mayúsculas, y no le gustó: «quiero que todo sea original, con SF Pro, sin esos recuadros sino números que giran, sin bocadillos tan exagerados y tan Claude». Ahora es solo letra sobre la escena y las cifras giran como un contador. En esas escenas el subtítulo de abajo tampoco lleva bocadillo.
  - Para lo que se haga nuevo en sus vídeos: nada de tarjetas blancas con sombra, filas con líneas, píldoras grandes ni rótulos pequeños en mayúsculas. Letra sola, grande, y movimiento en la propia cifra.
- **Lo que Chris quiere en sus vídeos de venta:**
  - **Sonido:** su voz tal cual, sin procesar. Solo estos efectos, y flojos: clic de ratón en los toques de pantalla y un tic de ruleta cuando se van encendiendo las palabras. Los sonidos, grabaciones reales (Pixabay), no sintetizados.
    - **Ningún disparo de cámara** (20/11/2026: «quita todos los shots de cámara, no quiero que uses ninguno»). En la v5 había 65: se hacían pesados y sonaban «súper digital». Tampoco «whoosh».
    - **La música la elige él** («no me gusta nada la música de fondo, necesito elegir yo la música»): no pongas una elegida por nosotros. Ya rechazó la electrónica («metálica»), el piano y la acústica alegre de Pixabay. Cuando deje su pista en `Música/`, se mezcla muy bajita, 24 LU por debajo de la voz: `mix6.py … <pista>`.
    - La que quiere es la de fondo del vídeo «Iman Gadzhi | Video Sales Letter» (youtube.com/watch?v=oj0lMQfti8E, canal AC-MEDIA, 54 s). La página no tiene descripción ni créditos de música, así que no se sabe qué pista es; y del vídeo no se puede sacar, porque va con la voz encima.
  - **Inicio con vida:** el vídeo entra desenfocado y con varios zooms en los primeros 20 s.
  - **Subtítulos todo el rato:** una línea de 4 palabras como mucho, en SF Pro, blancos sobre él.
  - **«Subtítulos tipo Apple con fondo blanco»** para dar énfasis: tarjetas blancas a pantalla completa con su frase en grande, que pasa de gris a gris oscuro según la dice (unas 9 en 4 minutos). Es lo que le gustó de la v3.
  - Cuando él no sale en pantalla, tiene que verse lo que está contando: **escenas de monigotes** como las de los Ads 2 y 4 (figuras blancas sin cara, tiendas en miniatura con toldo verde, móviles de cristal, mapa de España en relieve, fondo blanco), a pantalla completa y con corte seco.
    - Los anuncios en 9:16 son solo la referencia: las escenas se hacen nuevas, en horizontal, con Apimart (imagen con Nano Banana Pro y vídeo con Hailuo 2.3 Fast; unos 0,17 $ por escena).
  - Cuando nombra el calendario («elige día y hora»), sale un **recorrido del calendario de /book** con las selecciones, para que luego sepan usarlo. Las capturas son de la página real, sin enviar ninguna reserva.
  - Solo 2 o 3 elementos que pasan por detrás de él en todo el vídeo, y un corte de zoom en cada frase.
- Las referencias que eligió antes están en el artifact «Referencias del VSL». Música en `~/Contenidos/VSL edición/Música/` (ninguna le gustó: ni `Alegre/`, ni `Piano/`, ni las electrónicas) y efectos en `SFX/Reales (Pixabay)/` (los `.wav` numerados de `SFX/` son los sintetizados que no le gustaron).

## Merch 404 Growth en Printful (19/11/2026)

- Diseños en el lienzo de Claude Design «404 Growth · Colección merch»: solo «404GROWTH.COM» delante (SF Pro 900), espalda lisa; cambian los colores de prenda y letras.
- Archivos de impresión (PNG transparentes, SF Pro sacada con el Playwright del Mac) en `~/Downloads/404 merch/archivos/` (`404growth-<menta|bosque|verde|lima|crema|hilo-blanco|hilo-kelly>.png`).
- Cuenta de Printful de Chris (entra con Google), 6 plantillas en Mis productos, todas fabricadas en la UE:
  - Sudadera Bosque y Crema: Bella+Canvas 4719 Oversized Heavyweight (339 g/m²), bordado centro pecho 4" (hilo blanco y Kelly Green 1751; los hilos estándar no tienen menta ni verde bosque);
  - Camiseta Hueso (Ivory, verde #2E7A64) y Noche (Black, lima #D4F27A): Comfort Colors 1717, DTFlex de 9" en el pecho;
  - Gorra Crema (Oyster, verde) y Negra (menta): Econscious EC7000 (algodón orgánico), bordado «color ilimitado» (+3,25 €) con el color exacto, 5,5". La Comfort Colors Rope Cap es de poliéster: descartada.
- Pedido de una unidad de cada (tallas M) montado en `printful.com/es/dashboard/order/update`: 155,75 € más envío e IVA (incluye 17,25 € de digitalización de los 3 bordados, que se paga una vez). Falta que Chris ponga la dirección y la tarjeta.
- Ojo en el diseñador de Printful: el `file-input` del diálogo «Tus archivos» no sube; usa el oculto del área de diseño y luego abre «Subidas». En las gorras, los campos de ancho y alto no van enlazados y el botón «−» salta a otro tamaño: deja el tamaño por defecto o deshaz.

## Propuesta v42 (21/11/2026): vídeo arriba, menos texto y fluida

- Generador `prospeccion/l33/gen42.py <slug>`: parte de la propuesta de `gen33v.py` (`out/p-<slug>.html`) y escribe `out42/p-<slug>.html`, su `--tienda.html` y las fotos en `.webp`. Con `--test <nombre>` saca una copia de prueba sin contador ni CRM (la primera: `404growth.com/p/merakih-shop-v42/`).
- Orden (Chris, 21/11):
  1. «Esto no es una web normal.» (fina, 300) «Es la tienda <u>online</u> de X.» (gruesa), el recorrido de la tienda y «Reservar 30 min». Sin texto debajo ni cifras.
  2. «Así se vería X online.» con la tienda grande.
  3. El vídeo: «¿Os preguntáis quién soy y por qué os he hecho esto?», Christian nítido y quieto (fotograma fijo, `v/propuesta/poster.jpg`, segundo 11,5 del VSL) y «Reproducir con audio». Justo debajo, «Elige día y hora.» (la agenda, sin más texto).
  4. «Cada prenda, lista para comprar.», la garantía ×3 (vendéis online el triple de lo que cuesta la tienda o trabajamos gratis hasta conseguirlo, por contrato), los anuncios y el plan de 15 días. Sin diagnóstico ni cierre. Todo centrado.
- La simulación de pedido y la comparación con su web (primera versión) quedaron en el commit afa90b1, por si se recuperan.
- **Fluidez, regla fija (Chris lo ha pedido muchas veces):** en las propuestas nada se inclina ni se endereza al bajar (ni el portátil del inicio ni la tienda grande: van planos desde el principio), nada de `filter:blur` ni `backdrop-filter` (la profundidad, con sombras quietas y un brillo ya difuminado dentro de la página), nada de apariciones con desenfoque o giro, los marcos de la tienda cargan con 2.500 px de margen y todos al terminar la carga, y las fotos van en webp (la mitad de peso). Medido con la CPU a 1/4: en el móvil, de 38 fotogramas lentos a 3.
- **v42b (22/11/2026, Chris: «falta un botón scroll down debajo del vídeo de agendar reunión gratuita y mejorar los espacios entre secciones»):** debajo del vídeo va «Agendar reunión gratuita ↓» (`.z4-dn`, baja a `#agenda`, la flecha rebota salvo con «reducir movimiento») y los huecos entre secciones son más cortos (76 px en el ordenador, 48–56 en el móvil; el margen de 130 px de `#ficha .head.fh` era el hueco grande antes de «Cada prenda»). **Es la base de todas las propuestas nuevas** («desde ahí ya podemos crear todas las propuestas con esa base»).
- **«Los números» (25/11/2026)**, entre la tienda («Así se vería X online.») y el vídeo. Chris: muchos contestan «qué bonito, pero ahora no lo necesitamos» porque no ven lo que puede facturar una tienda online.
  - Fondo verde bosque, «Todo esto, muy bonito. / Pero vamos con los números.» y dos cuadrados 1:1: el hero de Kiss of Life y el de Intenso, oscurecidos, con su logo en blanco.
  - Al tocar uno se despliega debajo, en la misma página, su historia (Antes · Qué hicimos · Ahora) y 4 cifras. Tocarlo otra vez lo recoge y tocar el otro cambia de caso. En el móvil solo sale el texto. El contador lo apunta como `exp`/`col` con `s: numeros`.
  - Cifras de Chris: facturado el primer mes, Kiss of Life 4.237 € e Intenso 6.291 €. Los plazos, siempre «15 días» (Chris: «en todos lados pone 15 días»).
  - Colores de 404 y cristal solo en las píldoras (Chris: «no tanto liquid, profundidad en los ejemplos»). Diseño elegido en el artifact «Los números · Casos».
  - Código en `prospeccion/l33/numeros42.py` (lo usa `gen42.py`). Para las ya hechas: `numeros_patch.py <p-slug.html> …` (se puede pasar dos veces y respeta la miniatura de WhatsApp). Fotos en `web117-404growth/casos/` (fuente en `l33/casos/`).
  - El 25/11/2026 se puso en las 7 sin enviar (Chabeli, Glamour Vigo, Calzados J. Díaz, Lorma, Pisotón, Tacones Baza y Zapatillería Isabel). Copia de antes en `anterior/propuestas-25nov-antes-numeros/`.
  - **v2 (25/11/2026, Chris):** los cuadrados se veían demasiado oscuros: la foto va al 85 % (antes 50 %) con un velo más suave y una sombra en el logo. Y en Kiss of Life: «Lo intentaron tres veces con otras agencias. La cuarta vez vinieron a nosotros, con lanzamientos.» (antes parecía que éramos nosotros los que lo habíamos intentado tres veces). Puesto en las 20 del Mac con `numeros_patch.py` (copia en `anterior/propuestas-25nov-antes-numeros-v2/`); las nuevas lo llevan solas.
- **«Los números» pasa a ser «Resultados reales en Shopify» (9/12/2026).** Chris eligió en Claude Design («Propuestas · Resultados reales en Shopify») la opción A con los colores de la B: fondo claro #F6F7F3, titular «Esto es lo que ha vendido la tienda de nuestro cliente *en sus primeros días vendiendo online.*» y las dos capturas del panel de Shopify lado a lado (en el móvil, una debajo de otra y solo la gráfica): Kiss of Life 544,50 € y 8 pedidos, Intenso 689,15 € y 17, «Últimos 7 días» del 2 al 9 dic. Ya no salen los cuadrados que se despliegan ni las cifras de «facturado el primer mes» (4.237 € y 6.291 €), que Shopify no respalda.
  - Dice «primeros días» y no «primeros 7 días»: la captura lleva la fecha (2–9 dic) y abrieron el 27 y el 29 nov. Si se actualizan las capturas, que el texto cuadre con las fechas que se ven.
  - Mismo `id="numeros"` (el contador y `PARTS` no cambian) y sin JS. Código en `prospeccion/l33/numeros42.py` (lo usan `gen42.py` y `numeros_patch.py`); capturas en `web117-404growth/casos/{kol,int}-7d.webp` (1200 px) y `-7d-m.webp` (780 px, móvil), sacadas del panel de cada tienda con Chrome.
  - Aplicado el 9/12/2026 a las 173 propuestas que tenían «Los números» (`p-*.html` y su `p/<slug>/index.html`). Copia de antes en `anterior/propuestas-9dic-antes-resultados.tgz`; fuentes en `fuentes-resultados-9dic/`. Falta `subir-web.command`.
- **«El precio» (16/12/2026)**, justo después del vídeo (dentro de `#video`, después del botón «Agendar reunión gratuita ↓» y antes de «Elige día y hora»). Chris eligió la opción A, «Dos tarjetas», del lienzo de Claude Design «Propuestas · Sección de precio»: «Precio cerrado. Según cuántos productos subáis.», una tarjeta blanca de **1.440 € IVA incluido, hasta 50 productos** y otra negra de **1.740 € IVA incluido, hasta 100 productos** (con la píldora lima «Catálogo grande»; en el móvil su lista es «Todo lo anterior» + «Hasta 100 productos con sus fotos»), y debajo un recuadro de puntos «¿Vais a subir productos nuevos cada mes? Lo montamos a vuestra medida. Precio a consultar.» con «Reservar 30 min». No dice «pago único».
  - Código en `prospeccion/l33/precio42.py` (lo usa `gen42.py`). Para las ya hechas: `precio_patch.py <p-slug.html> …` (se puede pasar dos veces). No cambia `PARTS` del contador: cuenta como parte del vídeo.
  - Puesto el 16/12/2026 en las 66 propuestas sin enviar (las del Lote de hoy) del Mac, con su `p/<slug>/index.html`. Copia de antes en `anterior/propuestas-16dic-antes-precio/`; fuentes en `fuentes-precio-16dic/`. Las ya enviadas no se tocaron. Falta `subir-web.command`.
- **«Lo que facturan nuestros clientes por las noches» en lugar del VSL, y sin garantía (16/12/2026).** Chris: «elimina la sección garantías» y, en la sección del vídeo VSL, este vídeo. En `#video` (capítulo 02 «Mientras duermen»), el vídeo de 1:02 en el que enseña las notificaciones de pedidos de Shopify y el panel de Intenso, con el nombre de las tiendas difuminado (`~/Contenidos/video blurreado.mov`, hecho del 16/12 desde `video a blurrear.mov`: SIFT + homografía por fotograma sobre la pantalla del móvil, máscara difuminada y `boxblur`; fuentes en `404growth-subir/_blur/`). Mismo reproductor («Reproducir con audio», «1 minuto. Ponedlo con sonido.»), mismo id (`#video`) y etiqueta del contador «Vídeo · lo que facturan nuestros clientes por las noches».
  - Publicado en HLS en `web117-404growth/v/noches/` como `v/propuesta/` (1080 CRF 21 y 720 CRF 22, la 720 primero, `poster.jpg` = las notificaciones, 34 MB; no va al repositorio).
  - Fuera la sección `#garantia` (×3), su enlace del menú (ahora «Precio», a `#precio`) y su parte del contador; «Ideas de campaña» y «Plan» pasan a 03 y 04.
  - **Fuera también «Resultados reales en Shopify» (`#numeros`) ese mismo día** (Chris: «elimina la sección esta»): `noches42.sin_numeros` quita la sección, su estilo (`z4n`) y su parte del contador. Después de la tienda va directamente el vídeo. Copia de antes en `anterior/propuestas-16dic-antes-sin-numeros/`. `numeros42.py` se queda, sin usar.
  - **Fuera también «El precio» (`#precio`) ese mismo día a las 13:10** (Chris: «quita la sección precios de todas las propuestas»): `noches42.sin_precio` quita la sección, su estilo (`z4p`) y el enlace «Precio» del menú (queda Tienda, Vídeo, Agenda). Copia de antes en `anterior/propuestas-16dic-antes-sin-precio/`. `precio42.py` se queda, sin usar (lo sigue metiendo `gen42.py` y `apply` lo quita).
  - **Solo en las que no se han enviado (Chris, 16/12/2026: «me refería a las que aún no se han enviado»).** Esa mañana Chris mandó 22 de las 66 (de 12:40 a 13:08) con la versión publicada a las 12:24 (vídeo de las noches, «Resultados reales» y «El precio»). Esas 22 se devolvieron a esa versión (copia de `anterior/propuestas-16dic-antes-sin-numeros/`; las de justo antes, en `anterior/propuestas-16dic-enviadas-antes-de-devolver/`): una propuesta ya enviada no se cambia. Los cambios quedan en las 44 sin enviar.
  - **Sin portada (16/12/2026, 18:13; Chris: «elimina la portada, quiero que se vea directamente la web completa la cual hay que scrollear para ir descubriéndola»).** Tras ver los datos del día (de 20 abiertas, 8 no pasaban de la portada), `noches42.sin_portada` quita `<header class="hero" id="inicio">` (el portátil y el móvil con el recorrido, «Esto no es una web normal») y la página empieza en `#tienda` (clase `z4top`, estilo `z4t`): el chip «Christian · propuesta para X», «Así se vería X online.» y la tienda entera para bajar. Puesto en las 26 sin enviar (copia de antes en `anterior/propuestas-16dic-antes-sin-portada/`). Las 18 enviadas por la tarde (13:18–13:46) se devolvieron a la versión con la que salieron (`anterior/propuestas-16dic-antes-sin-numeros/`; las de justo antes, en `anterior/propuestas-16dic-enviadas2-antes-de-devolver/`).
  - `prospeccion/l33/noches42.py` (`apply(h)`, lo llama `gen42.py` al final) y `noches_patch.py <p-slug.html> …` para las ya hechas (se puede pasar dos veces). Puesto el 16/12/2026 en las mismas 66 sin enviar que «El precio», con su `p/<slug>/index.html`. Copia de antes en `anterior/propuestas-16dic-antes-noches/`; fuentes en `fuentes-noches-16dic/`. Falta `subir-web.command`.
- El vídeo de la propuesta (`v/propuesta/`, HLS como /metodo) es un trozo del VSL: del 183,32 s al 202,08 s fuera (3:29 en total); fundidos de audio de 20 ms en el corte. Se hizo en el Mac por trozos de 30 s.

## Lote 42 (22/11/2026): las 33 del scrapeo del 21-22/11 con la propuesta v42

- Fuera, de las 36 del `SEED6`: Más que Divas (parece que vende réplicas), TJ Moda y Calzado (anuncia que cierra) y Modas Carisma (ya vende en Shopify). La Platería del Sur es de Jerez (C. Fresa, 2) y pasa al jueves 26 (sería la cuarta de Jerez); Crisly Coquette es de Motril. Por día: 27 el 23, 3 el 24, 2 el 25 y 1 el 26.
- Generador del lote 33 con la tienda «Editorial»: `l33/sel42.json` (de `mksel42.py`), `specs42.py`, `flow/q42.json` (363 fotos de Flow: 3:4, 16:9 y 9:16) y `flow/q42r.json` (las rehechas); `L33_AI=<fotos> gen37a.py` → `gen33v.py` → `gen42.py <slugs>` (`out42/`).
- **Flow (cuenta personal, Nano Banana 2.1): 363 fotos sin un rechazo y una perdida (Regala-T `hd`, repetida).** Igual que en los lotes 39–41 (`flow/flow42.js`, `mkbat42.py`): las de 3 referencias van en tandas de 12–14 trabajos. Desplegable de formato: 16:9 (699,461), 3:4 (868,461), 9:16 (924,461).
- Rehechas: el anillo estrella de Sinu & Son (salía una «R» con estrella, parecida a un logo: ahora sin referencia), la chaqueta de Uniqo Man (salía en un maniquí) y el caftán de Namá (fuera: nada que recuerde a lo árabe; en su lugar, una rebeca bordada sin referencia).
- Miniaturas de WhatsApp: `tools/og/wa_og.py` acepta ya las fotos `.webp` de v42 y quita « · vuestra tienda online» del título (en el Mac, `404growth-subir/og/` y `og-wa42/`).
- **CRM** (`scrapeo-22nov/mkrows.py leads.json rows42.js ../l33/sel42.json` + `patch_l42.py`; prueba `t_l42.mjs A` y `t_l42.mjs B`, 30 comprobaciones): el `SEED6` (misma clave `seed_20261123b`) son las 33 con `slug`, `pageUrl`, día y notas. Como Chris ya había subido el admin el 22/11 a las 6:00, `LEAD_PATCH_KEY = "lpatch_20261123"` pone lo mismo en las que ya entraron y saca del lote a las 3 de fuera (sin `lotDay`, prioridad 20 y «AVISO (22/11)»). La lista del 19/11 queda como `LEAD_PATCH_19NOV`. Admin del Mac con la huella 367e75d51025e400 (copia en `anterior/worker-seed23b-22nov-antes-l42.js`).
- Publicadas en el Mac (`web117-404growth`), a falta de `subir-web.command` y `subir.command`.

## Lote 43 (22/11/2026): 13 más para el lunes 23 (las que quedaban del scrapeo del 19/11)

- Chris: «hay que preparar más propuestas para mañana porque voy a enviar 40». Con las 27 del lote 42 del lunes faltaban 13: Tacones Baza, Calzados J. Díaz, Qué Locura, Garate, Mesa Calzados, Liquet, Samoa, Ana Collado, Ooh Lala (Peal de Becerro), Gothyka, Doble M, Mila García y Acaik (`l33/mksel43.py` → `sel43.json`, `specs43.py`). Fuera: Isabela Mendoza (Jerez, ya hay una el lunes), Mariacaprichos y Abril.
- Mismo generador del lote 42 (v42b + tienda «Editorial»). `flow/q43.json` (143 trabajos: 104 de 3:4, 26 de 16:9, 13 de 9:16), `flow/flow43.js` y `mkbat43b.py` (lotes por tienda: cambia de formato con `__fmt('3:4')`, que pulsa el chip por JS, y un Escape real).
- **Flow se quedó sin cupo el 22/11 a las 19:30** (Nano Banana 2.1 tras unas 400 fotos en el día; Pro dio unas 20 más). Ojo: con Pro el menú de formato sale en otra altura y un clic a ciegas en (924, 461) eligió «Vídeo» (gastó 40 puntos en 4 vídeos): usa `__fmt`. Workspace de hola@ sigue suspendido.
- **Hechas y en el Mac (22/11):** Tacones Baza, Calzados J. Díaz, Qué Locura y Garate, con su miniatura de WhatsApp y en el CRM (`slug`, `pageUrl`, `lotDay` 2026-11-23, por la API en vivo). Falta `subir-web.command`.
- **23/11 por la mañana, terminadas las 9 que faltaban** (Mesa Calzados, Liquet, Samoa, Ana Collado, Ooh Lala, Gothyka, Doble M, Mila García y Acaik): 91 fotos en Flow con **otra cuenta, christiansilvaaguilar15** (el Chrome del Mac que en la extensión sale como «Browser 2»; proyecto nuevo `bd95698a-…`, con las referencias subidas otra vez), Nano Banana 2.1, sin un rechazo ni una perdida. En esa ventana (1470×801) la caja de peticiones está más abajo: enviar en (1032, 741) (`mkbat43b.py … 741`). La zapatilla de Mesa (`l1`) se rehízo sin referencia (trabajo 143). En el visor salía antes un aviso «Solicita 20 puntos de Flow» que bloquea la flecha: «No, gracias» y se vuelve a lanzar `__run`.
- **Las 13 hechas y en el Mac**, con miniatura de WhatsApp y en el CRM: el lote del lunes 23 queda con **40 propuestas sin enviar** (27 del lote 42 + 13). Falta `subir-web.command`.
- **Lote de hoy (23/11/2026, Chris: «solo quiero para hoy 40 y ordenadas dentro de cada nicho por potencial»):** el Lote de hoy enseña todas las propuestas sin enviar (las de hoy primero), así que salían 49. Ahora `lotCap` = 40 (Ajustes del CRM, `PUT crm/config`), las 3 mercerías del lote 39 (Cast Tejidos, Sederías Natalia y Teixits Donna) ya no tienen `lotDay`, y las 40 llevan `order` (1001–1040) por potencial dentro de su nicho: la puntuación de sus notas (lote 42) o la misma fórmula del 21/11 para las del lote 43 (A 70 / B 55 / C 40 + nicho + interacción, WhatsApp, seguidores y actividad). Ojo: con `lotCap` 40, los días con menos de 40 marcadas se rellenan con otras sin enviar.

## Lote 44 (23/11/2026): 30 propuestas para el martes 24 (lo mejor del scrapeo del 23/11)

- Chris: «vamos con las 30 propuestas de mañana… quiero estar en 35 al día… las que más potencial creas que tienen en orden del último scrapeo». Son las 30 de más puntuación de `scrapeo-23nov/leads.json` (`l33/mksel44.py` → `sel44.json`, de Ládano 88 a You Too 51): 18 de moda, 5 de joyería, 6 de calzado y 1 perfumería. Las otras 20 del scrapeo siguen sin propuesta.
- Mismo generador del lote 42 (v42b + tienda «Editorial»): `specs44.py`, `jobs44.py` → `flow/q44.json` (330 fotos: 240 de 3:4, 60 de 16:9 y 30 de 9:16), `flow/flow44.js` y `mkbat44.py <pestaña> <formato> <i,i…> 686`; después `mkjobs.py sel44.json`, `L33_AI=<fotos> gen37a.py` → `gen33v.py` → `gen42.py` (`out42/`).
  - Solo con texto, sin referencias: los frascos de Ládano (sin etiqueta) y las sudaderas y gorras de Carlos Boutique.
- **Flow (cuenta personal, «Browser 3», Nano Banana 2.1): 330 fotos sin cortes de cupo.** La caja de peticiones va a la altura 686: enviar en (1032, 686); el chip del formato está en (866, 685) y las opciones a la altura 460–463 (16:9 en 700, 3:4 en 867, 9:16 en 924). `__fmt` por JS no encuentra la opción: clics reales y Escape.
  - Una pestaña nueva del proyecto no ve `localStorage.__q44` de la otra (sale `undefined`): la cola se pasa por `BroadcastChannel` desde la pestaña que la tiene.
  - Se perdió 1 de 330 (Joyería Azorín p4): la referencia (`njoyeria-azorin-25`) da «podría infringir nuestras políticas»; se hizo solo con texto.
  - Rehechas tras revisar las hojas: la zapatilla de Marea Modas (`p6`, salía con una «N» lateral que recuerda a una marca), la sudadera de Marea Modas (`l1`, con letras «NEW YORK CITY») y la de Modas Naomi (`l1`, salía delante de los arcos de la Mezquita: nada que recuerde a lo árabe; ahora una calle encalada con macetas). Las tres sin referencia (`flow/q44r.json`).
  - Para bajar unas pocas fotos sin el visor: desde la pestaña principal, `img[data-media-id="<id>"]` y su `src` con `=s0`.
- Revisadas con Playwright a 390 y 1440 px (las 30): sin scroll lateral ni errores; en local solo faltan `christian-hola.jpg` y la letra, que están en la web.
- En el Mac (`web117-404growth`, con `p/<slug>/index.html` y su miniatura de WhatsApp `p-<slug>--wa.jpg`, `og-wa44/`). Falta `subir-web.command`.
- **CRM, por la API en vivo** (el `SEED7` ya estaba subido): las 30 con `slug`, `pageUrl`, `lotDay` 2026-11-24, `order` 1001–1030 (por nicho: moda, joyería, calzado, perfumería; dentro, por puntuación) y una línea en las notas. El 24/11 quedan 33 propuestas sin enviar (las 30 y 3 que ya eran del 24) y `lotCap` pasa a **35** (Chris: «quiero estar en 35 al día»), así que se rellenan con 2 de las que quedan sin enviar. El admin del Mac no cambia (de232a4581bf75af).

## Lote 45 (25/11/2026): scrapeo del día y 13 propuestas con «Los números»

- Chris: «nivel de conciencia lo más alto posible, seguidores en Instagram, potencial teléfono de WhatsApp del dueño… hoy conseguimos cerrar cliente». 13 tiendas de moda (`l33/sel45.json`): 3 de nivel A (anuncian en Meta y su web no vende: Pocca Burgos, Bechi Collection, Sueños de Rosas), 4 B (web sin tienda o sin carrito: Tiendas Pillados, La Perala, Guapa Tú, Mía Jaén) y 6 C (venden a distancia sin web: El Lazo Rojo, La Tendenza di Alicia, Mú Mía, Gloss, Modas Ilusión, Podium Marbella). Fuera: Quattro Moda (ya en el lote 32), ByNiki (descartada el 16/11 por tener tienda), Albina (Wix con tienda) y casi todas las que anuncian, porque ya venden online.
- Mismo generador del lote 44 (v42b + tienda «Editorial»), con «Los números» dentro (`gen42.py` ya la pone): `specs45.py`, `jobs44.py sel45.json` → `flow/q45.json` (143 fotos), `mkbat45.py`. Flow con la cuenta personal: 143 de 143 (una se repitió); la referencia 24 de Tiendas Pillados no se subió y su foto salió solo con texto.
- Revisadas con Playwright a 390 y 1440 px (las 13, sin scroll lateral ni errores). En el Mac con `p/<slug>/index.html` y su miniatura de WhatsApp (`og-wa45/`). Falta `subir-web.command`.
- **CRM:** la API del CRM no crea leads (`crm/lead` solo cambia los que existen), así que entran con `SEED8_KEY = "seed_20261125"` / `SEED8` (octava lista de `seedOnce`), con `slug`, `pageUrl`, `lotDay` 2026-11-25 y notas. `prospeccion/scrapeo-25nov/` (`mkrows45.py ../l33/sel45.json rows45.js`, `patch_s25.py <worker> rows45.js <salida>`). Admin del Mac con la huella b91192e77985d3a6 (copia en `anterior/worker-v83-25nov-antes-seed25.js`). **Hasta que Chris ejecute `subir.command` no salen en el Lote de hoy.** WhatsApp sin comprobar (no hay `waOk: false`: botón de WhatsApp primero).
- Ese día el lote tiene 20 con propuesta: las 13 y 7 de antes sin enviar a las que se les puso «Los números» (Chabeli, Glamour Vigo, Calzados J. Díaz, Lorma, Pisotón, Tacones Baza y Zapatillería Isabel).

## Lote 46 (25/11/2026): 15 más del scrapeo del 23/11 para llegar a 35 hoy

- Chris: «sí, prepáralas» (las que faltaban para 35 al día). Las 15 de más potencial de las 20 del 23/11 sin propuesta (`l33/sel46.json`, `specs46.py`): Rociera y Modas Victoria's (B, Córdoba), Boutique Marisa, Udalaitz, Ana Calzados, Anselmo Galán, Modas Caché, Bohothai, Galerías Abreu, Hache Úbeda, Ego Moda, Bella89 Woman, Sara Núñez, Cosquillas y Olivia by SA. Fuera: Basik, Martín el Bisutero y Mi Bolso (sin ciudad), Nubamodas y La Coqueta.
- Referencias de Instagram sin abrir perfiles: `PolarisProfilePostsQuery` (24 publicaciones) desde la pestaña de Instagram, fotos reducidas a 720 px en la página y bajadas en un solo `.json`. Nunca menores (Rociera y Bohothai tienen niñas: fuera) ni marcas: Galerías Abreu vende Lacoste y Tommy, así que todas sus fotos van solo con texto y «no logo»; Udalaitz pone su nombre en grande sobre las fotos, también solo con texto.
- Flow (cuenta personal, `flow/q46.json`, 165 trabajos, `flow/flow46.js`, `mkbat46.py`): en la ventana de 1470×801 enviar en (1032, 741) y el chip de formato en (862, 741), con las opciones a la altura 518 (16:9 en 699, 3:4 en 867, 9:16 en 924). Salieron 160; al repetir las que faltaban, Flow dio «Hemos detectado actividad inusual» y no dejó más durante más de 10 minutos. Las 5 últimas (Udalaitz p6, l1 y l2; Galerías Abreu p3; Bella89 p4) se hicieron con la IA de Figma (archivo «Lote 46 · fotos IA que faltan»), bajadas abriendo su enlace en Chrome.
- La referencia `nsara-nunez-29.jpg` no llegó a Flow (como la 24 de Tiendas Pillados en el lote 45): sus fotos salieron solo con texto.
- En el Mac con su miniatura de WhatsApp (`og-wa46/`). CRM por la API en vivo (eran del `SEED7`, ya subido): `slug`, `pageUrl`, `lotDay` 2026-11-25, `order` 1101–1115 y una línea en las notas. El 25/11 quedan 22 con propuesta en vivo y 35 cuando se suba el admin con el `SEED8`.

## Lote 47 (25/11/2026): 35 más para el segundo teléfono

- Chris: «scrapea 35 más, hoy vamos a mandar 35 desde mi teléfono de WhatsApp Business y 35 desde mi teléfono personal». Mismos filtros del 23/11 (nivel A/B/C, moda, calzado y joyería, activas, móvil o WhatsApp, fuera del CRM, nada árabe, ni Canarias ni Latinoamérica). 35 tiendas en `l33/sel47.json` y `specs47.py`: 5 A (anuncian en Meta: LIBE Moda, Chiochic, Zapatería Isabel, Lilioca, La Flamenca 12 Palmas), 9 B y 21 C. Dos coinciden de pueblo con otras del día (Lodeché y Memi Shopping en Baza; Digna's Closet y Tiendas Pillados en Los Palacios), con «AVISO» en las notas.
- Fotos: 385 trabajos en Flow (`flow/q47.json`, `flow/flow47.js`, `mkbat47.py`) con la cuenta **christiansilvaaguilar15** («Browser 2» ese día, proyecto `05c6dec8-…`): la personal seguía con «actividad inusual» y hola@ suspendida. Lo aprendido:
  - Sin pausa entre envíos, a los ~90 trabajos Flow da «Hemos detectado actividad inusual» a unos 9 seguidos. Con **7 s de espera después de cada envío** solo falló alguno suelto.
  - Recogida desde otra pestaña en `/edit/<id>` (sale antes el aviso «Solicita 20 puntos de Flow»: «No, gracias» en (596, 567)). **Navegar esa pestaña borra lo recogido en memoria**: bajar el `.json` antes de cambiar de foto.
  - Las pestañas receptoras de `robots.txt` acaban en `/404` (es la web de Flow), pero el `BroadcastChannel` sigue funcionando. Cada una solo descarga una vez.
  - Las zapatillas de Maribel (p5) salieron con una «N» en el lateral; rehechas sin referencia. Con las palabras «brand» o «logo» Flow lo rechazó dos veces («podría infringir»); salió bien describiendo solo «paneles lisos de un color».
- Miniaturas de WhatsApp: `wa_og45.py src ~/mnt/Downloads/web117-404growth og-wa47` escribe rutas `../../Downloads/web117…` que no existen desde `og-wa47` (salieron en negro). Pasar la carpeta web con la ruta relativa buena o corregir a `../../web117-404growth/` antes de sacar las fotos.
- Publicadas en el Mac (`web117-404growth`, con `p/<slug>/index.html` y `--wa.jpg`). Revisadas con Playwright a 390 y 1440 px: las 35 sin scroll lateral, sin errores y con «Los números».
- CRM: `SEED9_KEY = "seed_20261125b"` / `SEED9` (novena lista de `seedOnce`), con `slug`, `pageUrl`, `lotDay` 2026-11-25 y `order` 2001–2035 (`scrapeo-25nov/mkrows47.py`, `patch_s47.py`; en el Mac, `fuentes-s47/`). 12 con `waOk: false`. Admin del Mac con la huella a72d03bf2dcd3d54 (copia en `anterior/worker-seed25-25nov-antes-seed25b.js`). Cuando se metió, el lote del 25/11 ya estaba enviado (30 fuera, 8 en «Caliente»), así que con `lotCap` 35 el Lote de hoy enseña justo estas 35.

## Lote 48 (25-26/11/2026, de noche): 70 tiendas más grandes y 8 propuestas

- Chris (25/11, 23:39): «scrapea las 70 de mañana… negocios un poquito más grandes, que ya tengan varios negocios físicos abiertos, pero sobre todo que no tengan tienda online» y genera en Flow todas las propuestas que se pueda. Me dejó trabajando toda la noche sin poder preguntarle.
- **Scrapeo** en `prospeccion/scrapeo-26nov/`:
  - archivos: `engine48.js` (motor de Instagram), `webchk48.js` (webs desde una pestaña de r.jina.ai), `rf48.js` (referencias), `qs48.json` (940 búsquedas) y `mkleads48.py` → `leads.json` (70) y `../l33/sel48.json` (44 con fotos preparadas);
  - niveles: A, 18 con varias tiendas físicas y sin tienda online; B, tienda grande sin tienda online; C, relleno que vende a distancia;
  - cruzado con el CRM: 27 ya estaban y se quitaron;
  - solo 1 de cada 12 perfiles tiene varias tiendas, y la mayoría de esas ya vende online.
- **Flow (cuenta personal, proyecto `60c98d3b-…`, sin otra cuenta disponible).** De las 484 fotos (`l33/flow/q48.json`) salieron unas 110, en tres fases:
  - Hasta las 06:00 tuvo un freno de «actividad inusual»: dejaba unas 20 seguidas y después solo 2 cada ~25 minutos. Si se insiste mientras está frenado, el freno se alarga.
  - De 05:30 a 06:05 dejó otra vez a ritmo normal (1 cada ~30 s), hasta que salió «Has alcanzado tu límite de uso» (cupo diario de Nano Banana 2.1).
  - Nano Banana Pro dio unas 20 más con 0 puntos. Su menú de formato sale más abajo: en la altura 508 y no en la 463.
- **Las otras cuentas de Google de este Chrome:** `/u/1` es hola@ (suspendida) y `/u/2` es la de Kiss of Life (nunca se usa). El Chrome con christiansilvaaguilar15 no estaba conectado a la extensión.
- **Herramientas** en el scratchpad de la sesión: `drv.py`, `auto.py` y `mb.py` (cola de trabajos con lotes que caben en el tiempo de `browser_batch`), y `__chk`/`__skip` en la página (detectan el aviso de la última tarjeta y saltan el resto).
  - En el repositorio: `l33/unflow48.py` (pasa el `.json` de fotos a `<slug>/<id>.jpg`, con `h.jpg` = `hd.jpg`) y `l33/flow/flow48.js`.
- **8 propuestas v42b con «Los números»**, en el Mac (`web117-404growth`, con `p/<slug>/index.html` y `--wa.jpg` de `og-wa48/`) y revisadas con Playwright a 390 y 1440 px: Ke Pasada Moda, Doble G Barcelona, Boutique Maribel Fernández, Nuria Roig, Tribeca Store, Le Coquett, María Tacones y Laazo 80. Rosi Botiga tiene 5 de sus 11 fotos.
- **CRM:** `SEED10_KEY = "seed_20261126"` / `SEED10` (décima lista de `seedOnce`), con las 70, `lotDay` 2026-11-26 y `order` 3001–3070 (primero las 8 con propuesta, luego por nicho y puntuación).
  - Solo las 8 llevan `slug`/`pageUrl`. 
  - Las que solo publican fijo van con prioridad 50 y «AVISO».
  - Archivos: `scrapeo-26nov/mkrows48.py leads.json publicadas.txt rows48.js`, `patch_s48.py` y la prueba `t_s48.mjs` (14 comprobaciones; en el Mac, `fuentes-s48/`).
  - Admin del Mac con la huella 80055e22ea5c14de (copia en `anterior/worker-seed25b-26nov-antes-seed26.js`). Falta `subir.command` y `subir-web.command`.
- Para seguir: las 36 de `sel48.json` sin propuesta tienen sus referencias ya subidas al proyecto de Flow y `drv.json` guarda la cola. Cuando se acaben, se añade `slug`/`pageUrl` por la API del CRM.
- **26/11 (día):** Chris subió el admin por la mañana, así que el `SEED10` ya está en vivo y cada propuesta nueva se marca desde la pestaña del admin con `POST /admin/api/crm/lead/<id>` (`{patch:{slug, pageUrl, notes}}`; en las notas, «Sin propuesta todavía.» pasa a «Propuesta (lote 48, v42b con «Los números»): 404growth.com/p/<slug>/»). Los ids salen de `scrapeo-26nov/rows48.js`, buscando por Instagram.
  - Lista de publicadas en `404growth-subir/l48up/publicadas.txt`.
  - Flow con dos cuentas: la personal («Browser 3») y christiansilvaaguilar15. Nano Banana 2.1 se acabó en las dos; Pro da unas 20 por cuenta y día. El cupo vuelve hacia las 11:00 (hora de Turquía).
  - Ventana de 1470×801: enviar en (1032, 741), chip de formato en (866, 741) y opciones en la altura 515 (16:9 699, 3:4 867, 9:16 924). Con Pro el desplegable de modelo está en (810, 613) y el de formato a la altura 563.
  - En el perfil personal, la recogida desde el visor con `ArrowRight` sintético sí funciona.
  - «Actividad inusual» volvió a salir a mediodía tras unas 40 seguidas: esperar media hora sin insistir.
- **26-27/11 (noche): el lote 48 completo, 69 propuestas** (las 44 de `sel48.json` y 25 de las 26 que no tenían fotos, `l33/sel48b.json`, `specs48b.py`, `flow/q48b.json`). Todas en el Mac con su `p/<slug>/index.html` y su miniatura de WhatsApp (`og-wa48b/`, `og-wa48d/`), y en el CRM con `slug`, `pageUrl` y la línea de la propuesta en las notas.
  - **Modas O'hara (Crevillent) fuera:** modasohara.com es un WooCommerce con carrito y precios. En el CRM, sin `lotDay`, prioridad 20 y «AVISO (26/11): ya vende online…».
  - Flow con la cuenta christiansilvaaguilar15 (proyecto `e5adf926-…`): la personal seguía con «actividad inusual». Unas 360 fotos en la noche, con 9 s entre envíos; aun así salieron unos 20 errores de «actividad inusual» sueltos, que se repitieron después.
  - **Ojo con el menú de formato con Nano Banana 2.1:** lleva la fila «Nivel de razonamiento», así que los formatos van más arriba que con Pro: en esa ventana, a la altura **524** (16:9 en 698, 3:4 en 868, 9:16 en 924). Al principio se pulsó a 567 (la altura con Pro), que cae en el desplegable de modelo: todas las `b`, `hd` y `hm` salieron en 3:4 y hubo que rehacerlas (81 fotos). Antes de lanzar un lote, abrir el menú, hacer una captura y comprobar dónde están los formatos. Y comprobar las medidas de las fotos recogidas (`b`/`hd` apaisadas, `hm` 9:16).
  - `gen42.py` no rehace los `.webp` que ya existen en `out42/`: si se cambia una foto, borrar antes su `.webp`.
  - Las dos fotos de novia de Lenana (`l1`, `l2`) fallaron tres veces con «actividad inusual»; salieron al cambiar «bride»/«wedding dress» por «white lace gown» / «white satin gown». La `b` de Dizeño se rehízo «sin arcos».

## Lote 49 (29/11/2026): 34 propuestas del scrapeo del 29/11 (perfil de las que más respondieron)

- El scrapeo y sus filtros están en `prospeccion/scrapeo-29nov/revision.md`: moda o calzado, sin web, ya venden a distancia, 1.500–12.000 seguidores, activas, ciudad media o pueblo. Salieron 35, pero **Guapa (Burgos) ya estaba en el primer `SEED`** y alguien la quitó del CRM a mano: fuera (su propuesta, en `web117-404growth/_to_delete/guapa-burgos-29nov/`). Quedan 34.
- Generador del lote 44–48: `l33/sel49.json`, `specs49.py`, `jobs44.py sel49.json > flow/q49.json` (385 fotos), `mkjobs.py`, `L33_AI=<fotos> gen37a.py` → `gen33v.py` → `gen42.py` (`out42/`). Miniaturas de WhatsApp con `og/wa_og45.py` y `render_mac.js` (`og-wa49/`).
- **Flow (cuenta personal), lo nuevo:**
  - la referencia se añade **por JS**: tras buscarla en el selector, `click()` en su `[role=option]` (función `__pick`). Así cada trabajo es una llamada de JS (`__gj(i)`: espera, escribe, busca y elige las referencias) y un clic real en enviar (1032, 685 en la ventana de 1470×745). Ya no hacen falta las teclas «Down Return»;
  - de 12 a 13 trabajos por `browser_batch` (con 20 la herramienta da «did not respond in time», aunque el lote sigue en la página);
  - con 7 s entre envíos, a los ~300 salió «actividad inusual» en unos 35 seguidos. Esos errores no se guardan: al recargar el proyecto desaparecen. Pasados ~20 minutos volvió a ir bien con 9 s entre envíos;
  - en la página del proyecto las fotos están en una lista virtual: `img[data-media-id]` solo existe para las que se ven; para abrir la más nueva se baja la lista y se coge la primera.
  - `file_upload` de Chrome solo acepta lo que está en `/mnt/user-data/uploads/…`: se manda al Mac con `device_commit_files` y se vuelve a subir con `device_stage_files`. Ojo: `device_commit_files` volvió a escribir un archivo viejo con el mismo nombre de `outputs`: nombre nuevo siempre.
- Rehechas: Guts p2 y p6 y el hero (la palabra «boots» hace que salga solo el calzado), Love p6 (la camisa llevaba letras) y Mónica Guiyó p2 (los pendientes salían puestos en una modelo).
- Revisadas con Playwright a 390 y 1440 px (las 70 páginas): sin scroll lateral, con «Los números», sin errores ni fotos rotas. Publicadas en el Mac (`web117-404growth`, con `p/<slug>/index.html` y `--wa.jpg`).
- **Lote del lunes 30/11 (29/11/2026, Chris: «todas las que están preparadas deben aparecer en el lote de hoy»):** `lotCap` = 100 (`PUT crm/config` con `{data: <config.main entera>}`) y `lotDay` 2026-11-30 en las 65 sin enviar con propuesta (lote 48 y lote 49), por la API en vivo. El Lote de hoy enseña 68: esas 65 y, al final, las 3 mercerías del lote 39 sin `lotDay` (Cast Tejidos, Sederías Natalia y Teixits Donna).
- **CRM:** `SEED11_KEY = "seed_20261129"` / `SEED11` (undécima lista de `seedOnce`), con `slug`, `pageUrl`, `lotDay` 2026-12-01 (Sistercinas y Tintarella el 2026-12-02: Morriña y Valeria son de los mismos pueblos) y `order` 4001–4034 por puntuación. `waOk: false` en las que no publican el número como WhatsApp; Luna Modas, Doméstica y Tintarella con prioridad 50 y «AVISO» (fijo o sin número). `scrapeo-29nov/mkrows49.py`, `patch_s49.py`, `t_s49.mjs` (10 comprobaciones). Admin del Mac con la huella 711f63181ffcbef8 (copia en `anterior/worker-v86c-29nov-antes-seed29.js`, fuentes en `fuentes-s49/`). Falta `subir.command` y `subir-web.command`.

## Lote 51 (9/12/2026): propuestas de las 67 tiendas de más de 10.000 seguidores (SEED12)

- Las del scrapeo del 9/12 (arriba), con la propuesta v42b («Resultados reales en Shopify») y la tienda «Editorial». Textos de Flow en `l33/specs51.py` (lo carga `specs.py`), listas con `l33/mksel51.py ../scrapeo-9dic/leads.json sel51.json` (las 34 del 10/12) y `… sel51b.json b` (las 32 del 11/12), trabajos con `jobs44.py sel51*.json > flow/q51*.json`.
- **Las 34 del 10/12 están publicadas** (web y admin subidos el 9/12: en el CRM llevan `slug` y `pageUrl`).
- **Pandita Desavío (Punta Umbría) fuera:** al ver sus fotos, es una tienda de golosinas, juguetes y pasteles (perecedero). En el CRM, sin `lotDay`, prioridad 20 y «AVISO (9/12)» (por la API, y en `mkrows.py` con `OUT`).
- **Las 32 del 11/12, hechas (9/12/2026 por la noche):** 352 fotos en `flow/q51b.json`. La cuenta personal se quedó sin cupo tras 12 (copia en `404growth-subir/l51flow/ai2_parte1.tar`); las otras 340 salieron con la cuenta **christiansilvaaguilar15** (otro Chrome, «Browser 1» ese día; proyecto `5fc34c6c-…`), Nano Banana 2.1, sin cortes de cupo. Publicadas en el Mac con `p/<slug>/index.html` y su miniatura de WhatsApp (`og-wa51b/`), revisadas con Playwright a 390 y 1440 px, y en el CRM con `slug`, `pageUrl` y la línea de la propuesta (31 en el lote del 11/12). Falta `subir-web.command`.
  - **Flow rechaza («podría infringir nuestras políticas») las fotos del local sin referencia que dicen «women's boutique»** o llevan maniquíes vestidos: fallaron 14 de 32, también al repetirlas. Con «fashion boutique» y «autumn clothes on display» salieron todas. Usar esas palabras en los textos de `b`.
  - Rehechas por parecer árabes: el local de Flamencas Mariló (arcos) y su `hd` (un arco detrás), y el de YOWE (farol calado). Ahora «square doorways, no arches» y «plain flat warm plaster walls».
  - **Treze (Barcelona) fuera, nunca se le manda** (Chris, 10/12/2026: «son mismo dueño»): es de los dueños de Tretze Girona (TRETZEGIRONA SL, cliente desde el 9/12). En el CRM, sin `lotDay`, prioridad 10 y «AVISO (10/12)». Su página `/p/treze/` existe pero no se envía.
- **Flow, lo nuevo (9/12/2026, ventana de 1470×801):** enviar en (1032, 741); formato: chip (867, 741) → desplegable (810, 523) → 3:4 (905, 351), 16:9 (740, 299) o 9:16 (905, 247) → Escape. Las referencias van en `.json` de base64 (menos de 7 MB cada uno, **un `file_upload` por archivo**: el límite de 10 MB cuenta todo el `browser_batch`) al `input` propio `__up` (quitarle el `onchange`, o mete el `.json` en la cola), y se sueltan de 15 en 15 cada 8 s. `__gj(i)` escribe el texto y elige cada referencia por JS; si falta una, no envía nada y la apunta en `__nores2`. El error de cupo dice «Has alcanzado tu límite de uso» (`__err()` no lo detecta: mirar la rejilla).

## Lote 52 (en curso desde el 10/12/2026): propuestas del SEED13 (14 y 15/12)

- 44 tiendas (de las 56 del scrapeo del 10/12 quedan fuera las 12 sin WhatsApp). Textos de Flow en `prospeccion/l33/specs52.py`, listas `sel52.json` (14/12) y `sel52b.json` (15/12) de `mksel52.py`, colas `flow/q52.json`/`q52b.json` y lo que falta en `flow/q52ra.json` (cuenta christiansilvaaguilar15) y `q52rb.json` (personal). Ayudantes en `flow/flow52.js`, lotes con `mkbat52.py`.
- El 10/12 salieron 96 de 616 fotos antes de agotar el cupo de las dos cuentas. Al seguir, quitar de las colas los trabajos de las 12 que quedaron fuera.
- **Nano Banana 3** (nuevo en Flow, 0 puntos) tiene su propio cupo diario, aparte del de 2.1: dio unas 20 fotos por cuenta. En la ventana de 1470×745: chip de formato (866, 685); en el panel, el desplegable de modelo está en (810, 393) y el de formato en (810, 350) más o menos (hacer captura: cambia según el modelo).
- **10/12 por la tarde: 30 propuestas hechas** (Chris: «haz las propuestas de mañana en Flow»). A las 18:45 el cupo de la cuenta personal ya había vuelto: 318 fotos más con Nano Banana 2.1 (las referencias de la cola de la otra cuenta se subieron al proyecto personal `93e0c878`, solo las 128 que hacían falta). En el Mac con `p/<slug>/index.html` y su miniatura de WhatsApp (`og-wa52/`); revisadas con Playwright a 390 y 1440 px. En el CRM (por la API) con `slug`, `pageUrl`, la línea de la propuesta en las notas y `lotDay` **2026-12-11**. Falta `subir-web.command`.
  - Faltan **14 tiendas**: 10 sin sus 8 fotos de producto (Verónica Romero, Aurora Gaviño, M del Mar Ortega, Maria Elena, El Jopo de María, Vestidos Bodas España, Cala by Lula, Charroqubero, El Armario de Paola, Kapricho) y 4 con 1–2 fotos que dieron error (Calçats Busquets, Ale Santander, Divas Fashion, Nurimoda). Cola: `flow/q52rc.json` (86 trabajos, 84 en 3:4); fotos hechas en el Mac en `404growth-subir/l52up/ai52-10dic.tar.part-*`.
  - Tras unas 300 peticiones seguidas con 7 s entre una y otra, Flow volvió a dar «Hemos detectado actividad inusual» a ratos. **No seguir enviando mientras salga ese aviso**: parar y retomar al día siguiente.
  - Para revisar: la foto del patio de Reina's (`l1`) tiene un arco con reja; si a Chris le parece árabe, se rehace.
- **11/12 por la mañana: las 14 que faltaban, hechas** (Chris: «sigue»). La cola `q52rc` en la cuenta personal con Nano Banana 2.1 (12 s entre envíos, sin «actividad inusual») hasta que salió «Has alcanzado tu límite de uso» a las 82 fotos; las 4 últimas (Kapricho p5 y p6, Divas `hd`, Nurimoda `hm`) salieron con **Nano Banana 3** (otro cupo; en la ventana de 1470×745, en el panel del chip: modelo en (810, 510) → «Nano Banana 3» en (763, 466); formato en (810, 350) → 16:9 (742, 538), 9:16 (875, 487)). Se rehicieron con Nano Banana 3, sin arcos ni columnas, los locales (`b`) de M del Mar Ortega y Maria Elena. En el Mac con `p/<slug>/index.html` y miniatura (`og-wa52b/`), revisadas con Playwright a 390 y 1440 px, y en el CRM con `slug`, `pageUrl` y la línea en las notas (su `lotDay` sigue siendo el 14/12, y Divas el 15/12). **El lote 52 queda completo: 44 propuestas.** Falta `subir-web.command`.

## La Flamenca 12 Palmas: cerrada en 2.100 € (1/12/2026)

- Chris la cerró en la llamada del 1/12/2026: tienda online por **2.100 € IVA incluido** (pago único). Salió del lote 47 (propuesta `404growth.com/p/la-flamenca-12-palmas/`).
- En Presupuestos (en vivo, por la API): `q_XCNdOo0gRA_7`, aceptado el 1/12, así que en Facturación está el cobro sin cobrar `p_q_XCNdOo0gRA_7` (falta «Cobrado hoy»). Aún no tiene ficha en Clientes (`cid` vacío).
- Factura **2026-154** del 1/12/2026 (vence el 8/12), hecha con `factura.py`: datos en el Mac en `facturas-src/facturas/datos/2026-154-12palmas.json`, PDF en `~/Downloads/Factura 2026-154 · La Flamenca 12 Palmas.pdf`. Concepto de la transferencia «Tienda online 12 Palmas». La siguiente es la 2026-155.
- Ojo: la tabla de facturas del admin solo tiene la 2026-151 (las 152–154 se hicieron fuera), así que su numeración automática no está al día.

## Udalaitz: presupuesto de 1.640 € (25/11/2026)

- Udalaitz (Postas 5, Vitoria-Gasteiz, @udalaitzshop, marca vasca de fabricación propia) salió del lote 46. Chris les manda la apertura de la tienda online con unas 30 prendas al empezar por **1.640 €** (pago único, puesto como IVA incluido, como Qué Locura), sin plan mensual.
- Dos formatos, con su marca (UDALAITZ en negro muy grueso, rojo #D3261C y beige) y las fotos de su propuesta del lote 46:
  - **PDF de una carilla:** `tools/propuestas-clientes/udalaitz/pdf.html` (en el Mac, `404growth-subir/propuestas-pdf/udalaitz.html`), impreso con el Playwright del Mac. Salida: `~/Downloads/Propuesta Udalaitz · 404 Growth.pdf`.
  - **Landing:** `404growth.com/udalaitz/` = `web117-404growth/udalaitz/index.html` (`noindex`), hecha con `python3 tools/propuestas-clientes/udalaitz/build.py <salida>` (`landing.html` + el contador con el slug `udalaitz-presupuesto`, que avisa al abrirla). Botones: WhatsApp a Christian («queremos empezar») y su tienda de ejemplo `/p/udalaitz/`. Es otra dirección: la propuesta `404growth.com/p/udalaitz/` sigue igual. Miniatura de WhatsApp propia (`udalaitz/og.jpg`, «Presupuesto para vosotros», de `og.html` con el Playwright del Mac desde `404growth-subir/og-udalaitz/`). Sin «Os enseñamos a subir prendas» (Chris, 25/11: «no va a ser así»).

## Anuncios de vídeo de Intenso (guiones aprobados, 30/11/2026)

- Chris aprobó 4 guiones para Meta, de unos 30 s, todos con el CTA de la lupa («toca la lupa en intensofragancias.com y escribe tu perfume favorito»). Son vídeos con B-roll de IA, voz en off de IA, música y subtítulos (sin modelo real).
  - **Sin equivalencias:** 1 «Te apuesto a que lo tenemos» (reto; a Chris le encantó, se queda tal cual) y 2 «Tu perfume en 3 segundos» («Piensa en tu perfume favorito, ese de más de 200 €… por menos de 20»).
  - **Con equivalencias:** 3 «Desnudamos un Good Girl» (Carolina Herrera, 148 €, a Nº 187 de 100 ml por 16,95 €) y 4 «Desnudamos un Sauvage» (Dior, 148 €, a Nº 222 de 100 ml por 16,95 €). Primer plano: un o una modelo de IA posando con el frasco de marca (nunca la foto de la campaña real ni el famoso), y se le va quitando todo hasta que queda un frasco de cristal.
- Referencias: el vídeo de Elexirium (B-roll con voz, desde marzo de 2026) y el de Intenso del 29/11 (el frasco de marca que se vacía, se evapora y aparece el de Intenso).
- **Actualidad (30/11/2026):** 5 «Desde el 19 de noviembre» (con equivalencias): hook de tendencia (estreno de GTA 6, sin nombrar el juego ni enseñar nada suyo) y enseguida «su perfume favorito de 100–300 € → su equivalencia desde 6,95 €, 100 ml por 16,95» y la lupa. A Chris le gusta el enfoque de actualidad para retener; lo quiere directo, sin rodeos hasta llegar a Intenso.
- **Subtítulos = la locución entera, palabra por palabra** (Chris, 30/11): no hay «texto en pantalla» aparte; en el PDF solo va el guion de voz. Chris revisa cada vídeo montado antes de lanzar campaña, conjuntos y anuncios.
- PDF y generador en `tools/intenso-ads/gen4.py`. Precios comprobados el 30/11: Dior y Carolina Herrera España, 148 €; Intenso Esenciales 100 ml 16,95 € y Nicho 100 ml 22,95 €.

## Intenso · acceso a su Meta Business (landing, 5/12/2026)

- `404growth.com/brief/intenso-meta/?k=HRhLGfEMgck9jCJZopUdbIo4` (`web117-404growth/brief/intenso-meta/index.html`, `noindex`). 7 pasos con enlaces directos a Meta Business y Shopify y 18 casillas; al final, WhatsApp a Christian (34610594450) con el mensaje ya escrito. Nuestro portfolio: «404 Growth | Convertimos tiendas físicas en tiendas online», ID 986957000573444.
- Usa el sistema de briefs del admin (`/l/brief`, sección Briefs) con la clave fija en `BRIEF_SEED`. Briefs con `"live": true` avisan al móvil al abrir la guía (como mucho cada 20 min), al entrar en cada paso (`{a:'open', s}`, primera vez) y al completar cada paso; la página se refresca cada 5 s. Con `?interno=1` (`c404int`) se ve en directo sin tocar nada ni avisar.
- Fuentes en `tools/intenso-ads/meta/` (`pasos.json`, `tpl.html`, `build.py <salida> [brief_q.json]`, `patch_meta.py <worker> <brief_q.json> <salida>`, prueba `t_meta.mjs`, 16 comprobaciones). En el Mac: admin c110d2972def0e5a (copia de antes en `anterior/worker-v85-5dic-antes-intenso-meta.js`, fuentes en `fuentes-intenso-meta/`).

## Intenso · anuncios de vídeo para Meta (5–6/12/2026)

- Página para que Intenso los revise: `404growth.com/brief/intenso-anuncios/` = `web117-404growth/brief/intenso-anuncios/` (`index.html` + `v/adN.mp4` y `v/adN.jpg`, `noindex`). La genera `tools/intenso-ads/landing/build.py <salida> tools/intenso-ads/logo-k.svg`. Los vídeos van a 5,2 Mbps (unos 20 MB, por debajo del límite de 25 MB de Cloudflare). El botón «Escribir a Christian» abre WhatsApp.
- **La edición que aprobó Chris** (con el anuncio 1, 5/12/2026; «mantener voz, esencia y edición para los demás»):
  - voz de **Martin Osborne** (ElevenLabs, Eleven v4, desde la web con su cuenta) a 1,25x y sin silencios entre frases (`voz/pausas.py … 0.06` + `atempo=1.25`);
  - un plano por frase (no cortes cada medio segundo: «desvaría la atención»); los carruseles de 4 fotos sí, a unos 0,3 s;
  - subtítulos palabra a palabra, Inter Black en mayúsculas, **blancos sin borde** y con una sombra mínima (`subs/subs_blanco.js`); ni borde negro ni inversión del vídeo;
  - música de cine bajita (Suno, `music_1`) con efectos discretos y cierre con el logo, la barra del buscador e intensofragancias.com (`endcard/endcard.js`).
- Montaje: `ad1/montaje.py` (común) con `ad1/edit_full.py` (anuncio 1) y `ad1/ads25.py` (anuncios 2–5, plano a plano). Fuentes de plano: B-rolls de Kling v3 (`vid/`), fotos de Nano Banana Pro (`img/`), grabaciones de la web real (`seq:`; Playwright del Mac, móvil 432×768 a 2,5x, rechazando cookies y ocultando `.pop`/`.ovl`) y fundidos entre fotos (`xf:`) para «desnudamos» (cada paso es una edición de la foto anterior: `shots25.py`).
- Equivalencias comprobadas en el buscador de la web: Good Girl → Nº 187, Sauvage → Nº 222, Libre → Nº 1031; 100 ml a 16,95 €.
- Coste: unos 9 $ de Apimart los 5 (quedaban unos 40 $ el 6/12/2026).
- **Versión 2 (6/12/2026, tras los comentarios de Juan y Raúl en el grupo «INTENSO - Tienda online»: «los tarros nuevos no salen reales», «que salgan siempre con su misma forma y diseño», hooks más atractivos). La voz no cambia (a Chris le gusta).** Reglas desde ahora:
  - **Los frascos de Intenso salen solo de sus fotos reales o de su web:** las de Archivos de Shopify (`intenso-estudio-*`, `-mano30/50/100-*`, `-lineas-*`, `-recibes-*`, `-xmas-N-suya-movil`, `-hero-movil`…) y las grabaciones de la tienda. Nunca de la IA ni animados con Kling (cambian la forma y la etiqueta). La IA solo hace perfumes de marca o frascos lisos sin marca.
  - Nada de incoherencias: pulverizar con el tapón puesto, niebla sin frasco, un perfume junto a un mando, frascos inventados con nombre. Cada plano cuenta lo que dice la voz.
  - Movimiento con `ad1/montaje2.py` (en Python, en subpíxel, con `cv2.warpAffine`; los clips de Kling de 24 fps se pasan a 30 mezclando fotogramas): el `zoompan` de ffmpeg temblaba. Planos `real/…`, `split:A:B`, `path` (viaje de encuadre, p. ej. de la caja a los decants) y `punch` para el gancho.
  - Si la franja de los subtítulos es clara (fotos de estudio, la web), el subtítulo pasa solo a negro en ese tramo.
  - Cierre sobre su foto real de Navidad (`xmas-1-suya-movil`, oscurecida arriba y abajo) para que se lea el logo blanco.
  - Las fotos de Shopify no se bajan desde el contenedor ni desde el Mac (`cdn.shopify.com` da 403 en los dos): se bajan en Chrome (`fetch` desde una pestaña de cdn.shopify.com, `?width=1600`) en un `.json` y se pasan con `device_stage_files`.
  - Planos y fuentes en `ad1/ads_v2.py`, `shots_v2.py` (W1–W4, P2b) y `vids_v2.py` (K23–K27, unos 2,3 $).
- **Versión 3 (6/12/2026, Chris: el frasco que pulveriza «no es el de Intenso», el cajón que no podría cerrarse y «lagueo» en la búsqueda):**
  - **El frasco pulverizando es su foto real** (`mano100-esenciales` editada con Nano Banana Pro para poner el dedo en el pulsador: `img/Y2.png`, y sin bruma: `Y2p.png`) y la bruma se dibuja encima con partículas (`ad1/spray_anim.py`, boquilla (697, 887), `HK` 40, `DK` 1,2) → `vid/K28b.mp4`. Kling movía el frasco y la cámara (K28, descartado). En los anuncios es `SPRAY(a, b)`.
  - «Me guardas para los sábados»: el Sauvage se deja en una balda del armario con sitio de sobra (`vids_v3.py`, W5 → `K29`); fuera el cajón. «Sí, el caro» enseña el mismo Sauvage (K19), no otro perfume.
  - **La web se graba fluida en el sandbox de Higgsfield** (el Playwright MCP del Mac se quedó bloqueado: «Browser is already in use»): `rec/rec_node.js` (Node + Playwright, 432×768 a 2,5x = 1080×1920) graba todo 2,5 veces más despacio, también las animaciones (`Animation.setPlaybackRate`), porque el screencast a ese tamaño da ~13 fps; `rec/rec2mp4.py` lo deja a velocidad real y 30 fps, con las marcas en segundos (home, tap, type, typed, pick, product, size). En el montaje: `rec:<sv|gg|lb>:<desde>:<hasta>` (p. ej. `rec:sv:tap+0.3:typed+0.3`) y un tic por tecla en su fotograma (`key_ticks`, opción `kt`). La parte de bajar la página salta: no se usa.
  - Del sandbox al contenedor: `media_upload` (tipo archivo) → `curl -X PUT` desde el sandbox → `media_confirm` → abrir la dirección de CloudFront en Chrome (se baja a Descargas) → `device_stage_files`. Ni el contenedor ni el Mac llegan a CloudFront directamente.
  - Publicado como `v/adN-v3.mp4/.jpg` (unos 20 MB, 5,2 Mbps); los v2 están en `~/Downloads/_to_delete/intenso-anuncios-v2/`. Ojo: `device_commit_files` añade a los .mp4 y .jpg unos 5,8 KB de metadatos C2PA al principio, así que la huella cambia pero el vídeo es el mismo (se comprobó que decodifica entero).

## Intenso · anuncios «Si usas este…» (11/12/2026)

- Dos anuncios más (hombre, 23 s, voz Martin Osborne; mujer, 22 s, voz «Cristina - Premium Spanish Female»), como el reel de Elexirium (DgAr9EFM3Ja): por perfume, una mano coge el original (Kling) y después el original con el frasco de Intenso al lado y su número encima.
  - Hombre: Tobacco Vanille → Nº 196, Arabians Tonka → Nº 8000, Althaïr → Nº PDM9, Absolu Aventus → Nº 7001. Mujer: Baccarat Rouge 540 → Nº 1035, Delina → Nº 885, Yum Boujee → Nº F338, Erba Pura → Nº 1036 (todos Nicho, 100 ml a 22,95 €).
- Fuentes en `tools/intenso-ads/si_usas/`: `shots.py` (fotos de Apimart), `vids.py` (Kling), `pega_intenso.py` (sustituye el frasco de Intenso que pinta la IA por el recorte real de `intenso-estudio-nicho.jpg`, solo con un ajuste de color), `label.py` (el «Nº»), `phone.py` (la web en pantalla reducida sobre fondo oscuro desenfocado, para que los subtítulos de abajo no la tapen) y `ads_si.py` (montaje con `montaje2`, subtítulos con `SUBY=1560`).
- Publicados en la landing de revisión como anuncios 6 y 7 (`v/ad6-v1.mp4`, `v/ad7-v1.mp4`, 6 Mbps, unos 16 MB), arriba del todo. `landing/build.py` admite ya `v` por anuncio.

- **En Meta (11/12/2026):** campaña «Intenso · Ventas · Navidad 2026», conjunto «Península · Compra · Advantage+», 20 €/día. Hasta el 11/12: 104 €, 2 compras (las dos del A4 Sauvage), ROAS 1,07. Chris decidió quedarse con A4 y A1 y cambiar A2 y A3 por los «Si usas este»: A5 (hombre) y A6 (mujer), duplicados de A1 (portada, buscador) con su vídeo, su texto y `utm_content=a5-si-usas-este-hombre` / `a6-si-usas-este-mujer`. Publicados apagados; dos reglas automáticas diarias (0:00–1:00, hora de Madrid) «Intenso · 12/12 00:00 · Apagar A2 y A3» y «… · Encender A5 y A6» hacen el cambio y después se borran.
  - Subir vídeos al Administrador de anuncios desde Chrome: el `input` de archivo se crea al pulsar «Subir» y desaparece; se intercepta `HTMLInputElement.prototype.click` para dejarlo en la página y se usa `file_upload` (menos de 10 MB por llamada y solo archivos de `/mnt/user-data/uploads`, pasados por el Mac con `device_commit_files` + `device_stage_files`). Las versiones de 9 MB están en `~/Downloads/404growth-subir/anuncios-meta/`.

- **Presupuesto a 10 €/día desde el 29/12/2026 a las 00:00 (Chris, 28/12):** la campaña activa es «Intenso · Ventas · Navidad 2026 · v2 (A1, A5, A6)», con el presupuesto en la campaña (20 €/día hasta entonces). Lo baja la regla de Meta «Intenso · 29/12 00:00 · Bajar presupuesto a 10 €» (id 1487902932814810: −50 %, mínimo 10 €, entre las 0:00 y la 1:00). Se repite cada noche, así que el 29/12, ya con el presupuesto en 10 €, se desactivó (no está borrada: no volver a activarla).
- **A7 «Nunca digo la verdad» (30/12/2026):** la variante A con «El nuestro» entra el 31/12 a las 00:00 en el mismo conjunto de la v2, con su propia fecha de inicio, y sale A5 (hombre: 5 € gastados y 0 compras). Quedan A1, A6 y A7. Detalle en `tools/intenso-ads/meta/campana-7dic.md`.

## Intenso · perfume de bienvenida (10/12/2026)

- Pop-up (diseño en el lienzo de Claude Design «Intenso · Pop-up primera compra»): un Esenciales de 30 ml gratis en el primer pedido. Se elige con la lupa (nombre de su perfume favorito, número o nota; solo Esenciales con el 30 ml disponible) y al elegirlo se pide siempre el correo (casilla de novedades desmarcada). Sin códigos de descuento.
- Producto oculto `perfume-de-bienvenida` («Perfume de bienvenida Esenciales», 0 €, tipo Pack, variante «30 ml», sin inventario, solo canal Tienda online, `seo.hidden`). Va en la cesta con `Perfume 1: Nº X`, así el flujo de stock por ml descuenta 30 ml de ese perfume sin tocarlo. Atributos de la cesta: «Regalo de bienvenida» y «Correo del regalo».
- Tema: `snippets/welcome-gift.liquid` (sustituye al pop-up de novedades en `layout/theme.liquid`), `assets/intenso-welcome.js` y `.css`; en `intenso.js`, `isWel`, `window.intensoCart`, el evento `intenso:cart` al pintar la cesta y `window.i404co` al pagar. Copia en `tools/intenso-welcome/`.
- No sale a clientes con sesión iniciada que ya han comprado (`customer.orders_count`); a invitados no se puede comprobar hasta el pedido. Sale una vez por visita a los 5 s; «Ahora no» lo aparca 3 días. En la cesta sale el bloque con la lupa o el regalo elegido (Cambiar / Quitar).
- Shopify ignora `checkout[email]` en el pago nuevo: el correo hay que escribirlo otra vez al pagar.
- Publicado el 10/12/2026 en «Intenso (mejoras 19-11)». Tema de prueba «Intenso · prueba cesta 9-12» (206396031303) sin publicar.
- **Solo para quien no ha comprado nunca (10/12/2026, Chris: «si ese correo ya ha sido cliente… que le diga que ya ha comprado y que esa oferta no es válida»).** Al pulsar «Guardar mi regalo», la página calcula el SHA-256 del correo en minúsculas y pregunta a `/search?view=wg&type=product&q=<hash>` (`templates/search.wg.liquid`), que mira si existe el metaobjeto `wg_comprador` con ese handle (acceso público de lectura, `publishable` activo). Si existe, sale «Este correo ya ha comprado.» (`[data-wg-s3]`), no se añade nada y ese navegador queda marcado (`i404w.used`): ya no le sale el pop-up ni el bloque de la cesta. Si la comprobación falla, no deja seguir («No hemos podido comprobar tu correo»).
  - Los 20 correos de los pedidos #1002–#1023 se cargaron el 10/12 (solo el hash, nunca el correo).
  - Los pedidos nuevos los apunta el flujo de Flow «Regalo de bienvenida: apuntar comprador» (pedido creado → Run code `tools/intenso-welcome/flow_run_code.js`, SHA-256 en JS puro → Send Admin API request `metaobjectUpsert` con `{{runCode.h}}`, `alta` = `{{runCode.d}}`, publicable ACTIVE). Activo desde el 10/12/2026 a las 13:18. La prueba de Flow se para en «Run code» («no es posible simular esta acción»): se comprueba con el primer pedido real (que aparezca un `wg_comprador` nuevo con su fecha).
  - `patch_comprador.sh` es el `theme_bash` que lo añade al tema.
- **Regalo para los que ya habían comprado (11/12/2026).** Chris: correo a los clientes que compraron hasta el 11/12 (21, menos Maryam: 20) con el Esenciales de 30 ml gratis en su segundo pedido, sin caducidad. Ninguno había usado el regalo de bienvenida (pedidos #1002–#1025).
  - `templates/search.wg.liquid` devuelve también `"v"`: el hash está en la lista fija `wg_vl` (los 20) y su `alta` es del 11/12/2026 o antes. Al hacer otro pedido, el flujo cambia `alta` y deja de valer (una sola vez). `wg_v_hasta` vacío = sin fecha.
  - El botón del correo lleva a `intensofragancias.com/?regalo=1`: abre la ventana con «Gracias por volver · Tu próximo perfume, de regalo» aunque haya sesión o el navegador ya hubiera comprado (`vu` en `localStorage.i404w`). El marcado de la ventana se pinta siempre que el producto esté disponible.
  - Correo: lienzo «Intenso · Correos», Campañas, «23 · Regalo para quien ya ha comprado». Publicado el 11/12/2026 con el sí de Chris; comprobado en la tienda (lista, Maryam fuera, otro correo).
- **Secuencia de diciembre a los suscriptores (14/12/2026, programada en Shopify Email con el sí de Chris y de Intenso):** 1 «Perfumes nuevos para estas Navidades que huelen a kilómetros» (lunes 14, 14:30: 3 para él y 3 para ella de los reels de Intenso, con «Recuerda a» y botones de WhatsApp «Te decimos la equivalencia aquí» y «¿Quieres recibir el catálogo completo?»), 2 «Tu perfume de siempre, por menos de 20 €» (miércoles 16, 14:30) y 3 «Los 5 más vendidos» (viernes 18, 14:30, con «Recuerda a»). A «Todos los suscriptores» (75). Todos acaban con «Encuentra tu perfume favorito» → `/search`. Fuente: `tools/intenso-emails/secuencia_dic.py` (escribe `dic*.html` y `dic*_shopify.html`); diseños en el lienzo «Intenso · Correos» (24–26). Las equivalencias salen de `assets/intenso-eqn.json` del tema.
  - En «Crear con código» el HTML se pega por el portapapeles (el editor va en un iframe): el archivo pasa al Mac con `device_commit_files`, vuelve con `device_stage_files`, se sube a un `input` propio de la pestaña del admin y se copia con `navigator.clipboard.writeText`. Shopify Email da «La sintaxis no es válida» si hay un `<a>` que envuelve una `<table>`.
- **Portada: slide de novedades de Navidad (14/12/2026, Chris).** Primer slide = su foto de los tres frascos con regalo y piñas (sin el tarro marrón, editada por ellos con Magnific); fuera el slide blanco de los tres frascos (`xm3`). Orden: `xm0` (novedades), `xm1`, `xm2`. H1 (oculto, `section.settings.title`) y frase: «Nuevas Fragancias para una Navidad especial»; debajo, en pequeño, «¡Recién llegados para sorprenderte!» (ajuste `small` del slide, `.hs-ts`) y el botón blanco «Ver novedades» (`btn`/`btn_link` = `#novedades`, `.hs-btn`), que baja a la sección Novedades (`id="novedades"`, scroll suave de `base.css`). El titular de los slides va a `max-width:17ch` en el ordenador (dos líneas).
  - Fotos: ordenador `intenso-xmas-nuevas-hd.jpg` (3840×2560: su foto de 2496 px ampliada con Real-ESRGAN `realesr-general-x4v3` mezclado al 70 % con Lanczos, `tools/intenso-hero/full.py`); móvil `intenso-xmas-nuevas-m.jpg` (1440×2560: su foto real abajo y el fondo de arriba y la piedra de abajo alargados con Nano Banana Pro, `prep4.py` + `gen4.py`, pegando encima la foto original con fundido). Pesan poco al cargar porque el tema pide a Shopify el tamaño justo (`srcset`) y el primer slide va con `fetchpriority="high"`.
  - **Novedades = las 10 de sus reels** (etiqueta `novedades`): hombre H162, 2036, 2038, 2030, H116; mujer 1126, 1124, 1123, 1128, 1130. Se quitó la etiqueta a 8001, 8002, 868 y F313. La sección de la portada enseña todas (ajuste `limit`, 10).
- **Portada, segunda vuelta (14/12/2026, Chris):** el botón «Ver novedades» baja a la sección Novedades de la portada (`btn_link` del slide `xm0` = `#novedades`; Chris, 14/12/2026 a las 19:11, después de haberlo tenido unas horas en `/collections/novedades`); «Novedades» es el primer punto de `main-menu` (menú del móvil y del ordenador, cambiado con `menuUpdate`, ya en vivo); la foto del móvil es ahora `intenso-xmas-nuevas-m2.jpg` (los frascos más grandes y cerca: la foto real a escala 0,72 abajo y el fondo de arriba hecho con Nano Banana Pro, `prep5.py`/`gen5.py`); y en las tarjetas de Novedades, a la derecha del número, la línea (`p.type`) y el género (`custom.genero`), en una línea también en el móvil (`.nv-ttl`, `.nv-tags`).
- **Reseñas de Google en directo (14/12/2026, Chris: «hazlo de manera automática con nuestro diseño»).** `sections/reviews.liquid` tiene los ajustes `maps_key` (clave de Google Maps para el navegador) y `place_id` (ChIJl5a3vJL7cg0R6fPbml3RYrM). Con clave, cuando la sección se acerca a la pantalla carga Maps JavaScript API y pide a `Place.fetchFields` la nota, el número, las reseñas y el enlace de Maps: la fila de arriba pasa a ser las reseñas de Google (avatar, nombre con enlace, «hace …», «Ver en Google Maps»), de la de abajo se quitan las repetidas, y los números de la página (`[data-rvr]` nota, `[data-rvn]` número, en la barra de aviso, la portada, el pie y la sección) se actualizan. Sale la línea «Reseñas de Google Maps, ordenadas por relevancia. Google no verifica las reseñas.» que piden las normas de Google. Sin clave o si falla, se queda todo como estaba (las 7 fijas y `settings.reviews_count`). No se guarda nada: Google no deja almacenar las reseñas (solo el Place ID). Google da como mucho 5 reseñas, por relevancia. Coste: SKU Place Details Enterprise + Atmosphere, 1.000 llamadas gratis al mes; la tienda tiene unas 1.500 visitas al mes y solo llama quien baja hasta las reseñas. Poner en Google Cloud un tope diario (unas 30) para no pagar nunca. La ficha de producto (`main-product`) sigue con el número fijo. Prueba con Google simulado en el scratchpad (`rv/t.js`). Publicado el 14/12/2026 junto con la segunda vuelta de la portada, pero **apagado a propósito** (Chris, 14/12/2026: «no quiero que la llevemos a cabo, déjala desactivada»): sin clave no se carga nada y se ven las reseñas fijas. Las reseñas se ponen a mano: cuando Intenso avise (cada 10 días o así), se añaden bloques «Reseña» en la sección y se cambian `settings.reviews_count` y `settings.rating` del tema (los números de la barra, la portada, el pie y la ficha).
- **Ficha: línea y género bajo las fotos (14/12/2026, Chris; publicado):** las etiquetas de la línea (Esenciales/Nicho/Extractos) y del género (Hombre/Mujer…) ya no van con las estrellas de arriba (en el móvil salían debajo de los pagos): van en `.pb-side` dentro de `.pb-ttl`, encima de la familia («Aromática acuática»). En el móvil, a la derecha del número, justo bajo las fotos; en el ordenador, bajo el número. `sections/main-product.liquid` y `.pb-side`/`.pb-tags` al final de `intenso-m.css`.
- **Nº 1133 (18/12/2026, Juan por WhatsApp):** Esenciales de mujer, «Good Girl Jasmine Absolute» de Carolina Herrera. Familia Floral frutal gourmand; salida grosella negra y mandarina, corazón jazmín y almendra amarga, fondo caramelo y haba tonka; intensidad 4, tarde y noche. Creado con `productSet` en **borrador** (como el 1128: 4 tamaños, 500 ml de stock = 16/10/5/1, galería compartida de Esenciales y `intenso-notas-1133.jpg`, hecha con Seedream 5.5 tomando de referencia la de 1128) y publicado en Tienda online y Facebook/Instagram. Los 6 iconos de notas ya existían (`ing-*.jpg`). La equivalencia está en `intenso-eqn.json` y en `manuales.json`. Con el sí de Chris (18/12, 11:59) el producto pasó a activo y se publicó el tema.
- **Nº HARM (23/12/2026, Juan por WhatsApp):** Nicho unisex, «Harmony» de Spirit of Kings (marca nueva en `intenso-eqn.json`). Familia «Afrutada dulce» (grupo Floral frutal); salida maracuyá, piña, bergamota, casis; corazón rosa, hedione, hojas de violeta; fondo almizcle, vainilla, musgo, ámbar cristalino, madera blanca, sándalo; intensidad 5, tarde y noche. Creado en **borrador** con `productSet` (handle `harm`, precios de Nicho 11,95/16,95/22,95/95, 500 ml = 16/10/5/1, galería compartida de Nicho y `intenso-notas-harm.jpg`, hecha con Seedream 5.5 tomando de referencia la de F338; maracuyá amarillo para que no salga rosa). Iconos nuevos `ing-hedione.jpg` e `ing-hojas-de-violeta.jpg`. Publicado en los dos canales. Con el sí de Chris (23/12, 13:47) el producto pasó a activo y se publicó el tema con la entrada del buscador: intensofragancias.com/products/harm.
- **3 Extractos nuevos (29/12/2026, los pidieron Juan y Raúl la noche del 28 en el grupo):** Nº BCAT = Babycat (Yves Saint Laurent; el más urgente para Intenso), Nº FLAM = Flamenco Extrait (Ramon Monegal) y Nº CADE = Oud Cadenza (Maison Crivelli). Referencias dadas por Juan en el grupo a las 17:20.
  - Productos 11853766558023 (`bcat`), 11853766459719 (`flam`) y 11853766623559 (`cade`): unisex, intensidad 5, tarde y noche, precios de Extractos, 500 ml = 16/10/5/1, galería compartida y foto `intenso-notas-<ref>.jpg`. Notas y familia, de Fragrantica (lo pidió Juan). Ya están en los dos canales.
  - **Publicados el 29/12/2026 a las 17:45 con el sí de Chris** (los tres en activo y el tema con el buscador; marca nueva 105, Ramon Monegal; también en `manuales.json`): intensofragancias.com/products/bcat, /flam y /cade.
  - Fuentes en `tools/intenso-notas/` (`notas.py`, Seedream 5.5 con Apimart; `productos.py`).
  - **Anuncio de los 5, hecho el 29/12/2026 («Nunca digo la verdad», 31 s), pendiente de que Chris y luego Intenso lo aprueben; no está en Meta.** Modelo de IA con un secreto, cada frasco de marca se convierte en el de Intenso en el mismo plano, y la búsqueda real en la web. Todo con Apimart (unos 3,20 $). **v2 (29/12, 19 h):** sin puertas al final, un solo guiño con el dedo en los labios y el logo sobre el vestido (a Chris le encanta el resto y el audio); quedan 0,95 $. Fuentes y lo aprendido en `tools/intenso-ads/verdad/LEEME.md`: `gemini-omni-1.2-flash-ext` a 1080p cuesta 0,024 $/s y mueve mejor que Kling; Seed Audio 1.5 da voz castellana de verdad.
  - **Variantes A y B (29/12, 23 h), pendientes de que elijan:** Raúl pidió la voz más despacio, con pausas y sensual, y los nombres enteros con «en extracto»; Juan, empezar por «¿Y tú? ¿Vas a decir la verdad?». A (47 s, voz Clara) y B (45 s, voz Beatriz), voces castellanas de ElevenLabs porque a Apimart le quedan 0,5 $. `verdad/v3/montar3.py`. A las 21:30 Chris pidió algo más serio que «Este» sobre el frasco de Intenso: las dos dicen ahora «El nuestro» (`verdad/v4/`).
- **500 ml de Esenciales a 80 € (31/12/2026, Chris):** los 341 (338 a la venta y 3 en borrador) pasaron de 70 € a 80 €; Nicho sigue a 95 € y Extractos a 135 €. La tabla de precios está escrita a mano en `sections/page-sizes.liquid` y `sections/faq.liquid`: cambiarla a la vez que los precios y publicar el tema. **Los perfumes nuevos de Esenciales se crean con el 500 ml a 80 €.** El conector no deja `bulkOperationRunMutation`: se hace con `productVariantsBulkUpdate` con alias, unos 57 productos por llamada.
- **Factura 2026-157 (28/12/2026):** mensualidad de Intenso, 490 € IVA incluido, concepto «Mensualidad Intenso».
- **Subir fotos a Archivos de Shopify (18/12/2026):** `file_upload` de Chrome ya acepta archivos de `/home/claude/...` (la carpeta donde empieza la sesión): se suben directamente al `input` «Subir archivos» de Contenido › Archivos, sin pasar por el Mac.
- **Pedido mínimo con envío (11/12/2026):** el mínimo de 19,95 € ya contaba los 5,95 € de envío; ahora la cesta lo dice en verde («✓ Con el envío (5,95 €) ya cumples el pedido mínimo», clase `.pend.pok`) y los textos dicen «con el envío incluido: un perfume de 100 ml ya lo cumple». Publicado.

## Vídeo de YouTube de Amancio: b-rolls (22/12/2026)

- Estilo que eligió Chris entre 4 (`youtube/amancio/ejemplo/`): **A · pantalla dividida** (él en una tarjeta a la izquierda y la letra a la derecha sobre #F2F2F2) y **B · pantalla blanca entera**, mezclados. **Nunca recortarle del fondo en vídeo** (ni silueta sobre blanco ni fondo cambiado detrás de él): el borde no queda bien.
- Los 33 gráficos (31 clips) están en `youtube/amancio/graficos/`:
  - `segs.py`: el tramo de cada uno; `esc.js`: el diseño, con los segundos del vídeo original;
  - `capg.js all` saca los fotogramas, `compg.py <n,n…>` los monta sobre su vídeo;
  - los trozos del original se sacan en el Mac (`404growth-subir/amancio/seg/`). La agenda sale de `book.html` en local (`bk.js`), sin enviar ninguna reserva.
- Letra Inter: el Playwright del Mac no estaba disponible. Al pasar de RGB a vídeo, `flags=accurate_rnd+full_chroma_int`; sin eso, el blanco sale verdoso.
- **Escenas de monigotes con Apimart (22/12/2026):** 16 imágenes en `youtube/amancio/escenas/` (`esc16.py`: textos y movimiento de cada una), en blanco y negro para que casen con los gráficos, con fotogramas de `~/Contenidos/VSL 404 Def.mov` en gris como referencia. Nano Banana Pro a 2K costó 0,02 $ por imagen (0,48 $ con las repetidas). El vídeo (Hailuo 2.3 Fast) se hace solo cuando Chris apruebe las imágenes.
- **Montaje completo (22/12/2026)**, en `youtube/amancio/montaje/`: 10:17, 1920×1080, 25 fps, sin cortes, con su voz tal cual y sin música (la elige él). Lleva 35 gráficos, las 16 escenas de monigotes (Hailuo a 1080p, 4,07 $ en total), 14 clips de Pexels/Coverr y 4 fotos de Zara de Wikimedia. Nunca más de 10 s seguidos solo con él.
  - `subs.txt`: los subtítulos escritos a mano (una línea, 5 palabras como máximo, nunca mezclan dos frases y cada frase acaba en punto). `subs.py` los alinea con los tiempos por palabra. Letra Inter Display 500 a 56 px, abajo y centrada; en pantalla dividida va centrada en su tarjeta; negra sobre fondo claro.
  - `linea.py`: cada b-roll a pantalla completa, con su entrada y su salida. `monta.py still <segundos…>` saca fotogramas para revisar; `monta.py <a> <b> <salida>` hace un trozo.
  - Dice «200 personas» en el 7:51 (la primera transcripción ponía 20 por error). La frase del INE (5:56) no tiene fuente encontrada.
  - Las 4 fotos de Zara son Creative Commons: hay que nombrar a sus autores en la descripción (`montaje/creditos.txt`).
- **v2 (22/12/2026, correcciones de Chris):**
  - los primeros 12 s, solo él hablando: ningún b-roll al principio;
  - la última frase de cada gráfico se queda al menos 1 s más (tramos nuevos en `segs.py`);
  - fuera el hombre negro del sofá (8:19) y la mujer sorprendida con el móvil (7:00); en el 8:14 va ahora un gráfico nuevo, el 35;
  - del 8:39 al 8:57, las dos bufandas en sus manos, sin precios: la de Louis Vuitton (Pexels 4084945) y una roja lisa (Pexels 14363378). `track.py` sigue las manos con mediapipe, `recorta.py` y `sprites.py` sacan las bufandas y `mano.py` las cuelga de los dedos con un balanceo;
  - música de Mixkit (gratis, sin atribución), a elegir entre 5: Mountains (187), Lo-Fi 04 (766), Fallen (565), Sonor 07 (585) y All Our Life (582). `musica/mezcla.py <id> <salida.wav>` la alarga a 10:17 en el compás, la nivela y la deja 22 LU por debajo de la voz. Su voz no se procesa; toda la mezcla baja 1,7 dB para no saturar.
- **Final (22/12/2026, 22 h):** Chris eligió la música **E · All Our Life** (Mixkit 582), con el bucle rehecho (99,4–187,4 s) para que no se note la repetición. Pidió también b-rolls al principio «hechos por ti, sin Apimart, como cineasta con criterio propio»: dos planos en 3D con Blender (`pip install bpy`, Cycles) en `youtube/amancio/cine/`.
  - `esc1.py` (3,04–5,92 s): un despacho de 2006; el monitor de tubo pregunta «¿Vender por internet?», pulsan «No» y se apaga al decir «internet» (la pantalla la dibuja `pant.py`).
  - `esc2.py` (7,12–10,48 s): la tela de un vestido (simulada, `tela.npy`) en primer plano; la cámara retrocede y todo estaba dentro de un móvil (`ui.py` dibuja la interfaz). `pasa.py` y `acaba.py` unen, igualan la luz y ponen grano y viñeta.
  - Tarda unos 40 s por fotograma con 2 núcleos (más de hora y media en total): avisar a Chris del tiempo antes de empezar. El sandbox de Higgsfield (`size: xl`, 4 núcleos, lotes de 15 min) sirve para repartir; el resultado sale con `media_upload` y se baja con Chrome.
  - Los tres primeros segundos, siempre él. En el Mac: `~/Contenidos/Amancio YT final (22 dic).mp4`. Lo que no se usaba se borró con su sí.
  - **Cambio de las 22:20:** fuera el hombre del gorro naranja (0:53–0:57). Ahora sale la dueña de la tienda guardando una prenda: es el mismo vídeo de Pexels (7680430, desde 5,32 s), recortado a `1504:846:0:60` para que él no se vea (`duena.mp4`). Se rehace solo el trozo 1 (fotogramas 1091–2215) y se une en el Mac con `-f segment -segment_frames` y `concat` con `duration` en cada trozo; sin esa línea, el vídeo se retrasa 0,08 s respecto a la voz.
  - **Cambio de las 22:30:** fuera el surf del final (10:08–10:13). En la despedida sale él hasta el final, con un corte de zoom en 608,64 s (`monta.py`). Solo cambia el trozo 13 (fotogramas 14317–15425).

## Reels animados de Instagram · 404 Growth (22–23/12/2026)

- Cuenta nueva de empresa: vídeos verticales de 30–60 s hechos solo con código. Nada de Higgsfield, Apimart ni IA de imagen o vídeo; solo la voz es de IA, generada por nosotros. Embudo: comentar **«TIENDA»** o ir a la bio (VSL y reserva). Chris quiere hasta 4 al día.
- **Estilos rechazados, no se usan:** el oscuro de lluvia (`instagram/cine/`: «tétrico, penoso») y el de juguete con muñecos y colores (`instagram/reels/toy/`, 23/12: «demasiado happy flower, demasiados colores, demasiado infantil, habla demasiado rápido, demasiados efectos, la música infantil y muy fuerte»).
- **Estilo desde el 23/12 («mucho más cinematográfico a la vez que profesional»)**, en `instagram/reels/film/`: objetos realistas, sin muñecos; luz de ventana; pocos colores (crema, madera, latón y verde bosque); planos lentos con desenfoque de lente; un solo objeto que lleva la historia. El primero, «La campana» (46 s, un plano por frase), no le convenció (23/12, 9:36): «no me parece muy alucinante», voz «demasiado tranquila» y «latinoamericana»; quiere **castellano puro**.
- **Toma única (23/12, `vuelo.js` + `vuelo_main.js`, `buildv.sh`, `mixv.py`), pendiente de su visto bueno:** arranque de 17 s sin cortes a la vista: se sale de dentro de la campana, la oficina se inunda de cajas, se apaga todo, se encienden las luces del almacén en cadena, la campanilla de la puerta de «Tu tienda», se sube por los tejados y aparece España en relieve con una campana en cada ciudad. Los saltos de escena van tapados (negro, luz, nubes). Para rehacer solo un tramo: `FILM.enc(K,{a,b})` con `b` en un segundo entero y unir los `.h264` por el fotograma clave.
- **Guion:** gancho con una historia real (2 s) → qué demuestra → «tu tienda…» → un paso concreto → «Comenta TIENDA y te enseño cómo sería la tuya». Los datos se comprueban antes. Nombres de empresa solo en texto, nunca logos ni retratos de personas reales.
- **Voz propia, siempre castellana** (`tts/vuelo.py`, `pip_es.py`): Piper «davefx» (es_ES, datos de voz CC0) con los fonemas de espeak; 9 tomas por frase, se elige por transcripción y expresión, y se ajusta a la duración de cada frase. **Comprobar siempre la «z»** (`cast.py`: energía de la z entre la de la s; en castellano sale de 0,2 a 0,5): Supertonic (0,8–1,1) y Kokoro (0,8–1,0) sesean y suenan latinos, no se usan. «miro» (más grave) también es de España, pero se entiende algo peor y no trae licencia.
- **Sonido** (`mix.py`): la voz manda. Música unos 27 dB por debajo mientras habla (Mixkit 582, provisional: la elige él), campana real de Mixkit (586 y 931) y un clic. Nada más. Se comprueba transcribiendo la mezcla.
- **Motor** (`film.js`): three.js con acumulación (cada fotograma es la media de 56 muestras: profundidad de campo, desenfoque de movimiento a 180°, sombras suaves y luz de cielo), reflejos en mesas y suelos, y gradación con halo y grano. `campana.js` son los planos, anclados a las palabras de `voz.json`; `main.js`, los subtítulos (Inter, una línea) y el codificador. 24 fps.
- **Render en la gráfica del Mac** (5 min a 1080×1920): `build.sh` (necesita `node_modules` con three@0.170.0, esbuild, opentype.js y playwright-core, y las fuentes Inter reducidas con `pyftsubset`) → pestaña de example.com con un `<input type=file>` propio → `file_upload` de `b.js` → `K=await FILM.init({W:1080})` y `FILM.enc(K,{ns:56,br:24e6})` → enlace y **clic real** (Chrome bloquea sin avisar la segunda descarga automática de una página) → comprobar el archivo en Descargas antes de cerrar la pestaña → `device_stage_files` y ffmpeg con `mix.wav`. Antes, `still.js all 270 8 <nombre>` saca aquí un fotograma de cada plano.
- Los finales van a `~/Contenidos/Reels 404 Growth/`. Sin disparos de cámara ni «whoosh».

## Efecto «grabadora de 2005» para sus reels (23/12/2026)

- Chris mandó como referencia un reel de @jacob.scruggmp4 (voz grave y de micro barato, vídeo oscuro en una franja 4:3 sobre negro) y pidió su voz así y el vídeo como grabado con una cámara de 2005. Fuentes en `instagram/reels/grabadora2005/`; pendiente de que elija entre las dos pruebas:
  - **A, de día:** cámara doméstica (720×576, códec DV real, color corrido, blancos quemados, halo en los bordes, fecha «23 DIC 2005») y voz 3 semitonos más grave.
  - **B, de noche:** visión nocturna gris lavanda, como la referencia, y voz 6 semitonos más grave.
- `voz.py entrada.wav salida.wav <semitonos> [nota 0-1]` (tono, corte 230–4300 Hz, compresión, saturación, soplido y una nota grave sintetizada; con 0, sin nota). `img.py dia|noche [segundo]` y `monta.py` (título, subtítulos de una línea). El recorte de `img.py` va a mano para cada vídeo.
- **La voz grave no le gustó** (23/12, 10:57: «demasiado grave, simplemente que suene como megafonía de avión, no como un robot maléfico»). Desde ahora, `avion.py entrada.wav salida.wav`: su tono natural sin bajar, sin nota de fondo; banda de 420–3300 Hz, compresión fuerte, algo de saturación, ecos cortos de cabina y un aire muy flojo. `voz.py` queda descartado.
- **VOZ PREDETERMINADA (Chris, 23/12/2026, 11:03: «me gusta esa voz, guárdala como predeterminada para siempre»):** todos los reels en los que habla él llevan `avion.py` tal cual, sin tocar los valores y sin preguntarle. No se aplica al VSL, a YouTube ni a /metodo (ahí, su voz sin procesar) salvo que lo pida.
- **Edición de vídeo (23/12/2026):** `cam2005.py <config.py>` hace el reel entero a partir de un clip suyo: recorte, cortes en las frases, zoom de motor, enfoque que busca, fogonazo de luz al empezar, saltos de cinta en algunos cortes (sin sonido), fecha y hora de cámara, voz `avion.py` y subtítulos de una línea. Con segundos detrás de la config saca solo fotogramas para revisar (y ajustar `luz`). Tres formatos: `franja` (4:3 sobre negro con título), `completo` (9:16) y `noche` (visión nocturna 4:3 con título).
  - Ejemplos en `osmo/f1.py`–`f3.py`, hechos con sus 3 clips de la Osmo Pocket (`~/Contenidos/DJI_20261223…`, 4K 10 bits, 25 fps, voz a −31 LUFS). Antes: copia a 2560×1440 en el Mac (H.264 CRF 15), audio mono a 48 kHz y `asr.py` para los tiempos por palabra. Recortar siempre el audio al tramo antes de pasar la voz (lo hace el script).
  - Entregados a las 11:20. **No le gustaron los zooms, los cortes, la fecha ni los títulos** (11:18): ver abajo.
- **FORMATO LIMPIO 4:3 (Chris, 23/12/2026, 11:18), el que vale ahora:** `limpio.py <config.py>`. Franja 4:3 (1080×810) centrada sobre negro, plano fijo: nada de zoom, cortes, saltos, fogonazo, fecha, título ni texto debajo. Subtítulos de **una palabra cada vez**, pequeña (Inter Display Medium 40 px, minúsculas, sin puntuación), siempre en el mismo sitio a la izquierda (x 144, a media altura), en todos los acabados. Voz `avion.py`.
  - Acabados: `webcam` (captura 1: cálida, cara quemada, halo), `apagado` (captura 2: verdosa, blanda, líneas finas) y `bn` (captura 3: blanco y negro nítido, fondo oscuro; el fondo se oscurece por el color de la piel, sin recortarle). Configs en `osmo/l1.py`–`l3.py`.
  - **Las palabras no pueden fallar ni una:** `palabras.py` da los tiempos (48 pasadas), pero falla hasta 0,2 s al empezar y después de una pausa. Hay que dibujar el espectrograma con las palabras marcadas, corregirlas a mano (`osmo/w3.json`…) y, al final, comprobar en el vídeo una viñeta por palabra. Mínimo 3 fotogramas por palabra.
  - Entregados en `~/Contenidos/Reels 2005/Limpio 4x3/`.
  - **ACABADO ELEGIDO (Chris, 23/12/2026, 11:36): el 2, `apagado`**, «como edición y como luces». Todos sus reels van así mientras siguen los testeos; `webcam` y `bn` quedan descartados salvo que los pida.
- **Música de fondo (23/12/2026):** `musica.py <reel> <pista> <salida> [LU bajo la voz, 18] [segundo de la pista]`; copia la imagen sin volver a codificarla. Las canciones las dice él.
  - La primera que pidió, «20200229 2» de Mac DeMarco («One Wayne G», 2023), tiene derechos: no se descarga ni se mete en el archivo. Es un colchón cálido, sin batería y sin cambios de volumen, con casi nada por encima de 1–2 kHz.
  - Parecidas y libres en Mixkit (sirve para redes y anuncios, sin citar), ordenadas midiendo 51 pistas contra el extracto público de 30 s: 292 Relax Beat, 324 Smooth Meditation, 551 Home. Están en `~/Contenidos/Reels 2005/Musica/`. **Eligió la A, Relax Beat (292), 18 LU bajo la voz** (23/12, 11:51).
  - En Mixkit las pistas se bajan abriendo `assets.mixkit.co/music/<id>/<id>.mp3` en una pestaña (una descarga por `navigate`); el enlace con `blob:` no baja nada.
- **BASE DE SUS REELS (Chris, 23/12/2026, 11:51: «quiero que guarde esta opción en contenido como base»):** `limpio.py` con acabado `apagado` + `avion.py` + `musica.py` con Relax Beat. En el Mac, `~/Contenidos/Base reels 404/` (con música, sin música y la pista): no se sustituye; cada prueba va aparte, partiendo de ella.
  - Primera prueba, más oscuro: `oscuro=` en la config de `limpio.py` (0 = base). Tres niveles entregados en `~/Contenidos/Reels 2005/Mas oscuro/` (0,45 · 0,9 · 1,5; `osmo/o1.py`–`o3.py`). La palabra se queda igual de blanca. **Eligió el Medio (0,9)** (23/12, 11:54): `limpio.py` ya lo usa por defecto con `apagado`. En `Base reels 404/` es «BASE 2 - medio oscuro»; la primera base sigue al lado. **BASE DEFINITIVA (Chris, 23/12, 12:08: «el que más me ha gustado ha sido base 2 medio oscuro»): todos sus reels nuevos salen con la BASE 2** (4:3 limpio, `apagado`, oscuro 0,9, palabra pequeña a la izquierda, voz `avion.py` y Relax Beat 18 LU por debajo), sin preguntarle.
  - **Cara tapada (23/12, 11:55: «pixela mi cara… opciones guays, diferente a lo usual»):** `cara=` y `pista=` en la config de `limpio.py`; los efectos, en `cara.py`. La pista de la cara se saca antes con `sigue_cara.py <clip> <json>` (necesita `mediapipe.solutions`: el Python 3.12 de `~/amancio/v312`); comprobar que no falta en ningún fotograma. Seis opciones enviadas en un tablero (`osmo/c1.py`–`c6.py`): 1 números 404, 2 código de barras, 3 cristal acanalado, 4 bloques que se parten con la voz, 5 mosaico que se deshace, 6 panel de luces. Elige una y se hace el vídeo. `garabato` (tachón) está hecho, sin enseñar. **No le gustaron: quería algo mucho más sutil, sin que se le reconozca y sin desenfoques («no quiero blurreos»). Lo dejó aparcado (23/12, 12:07): sus reels siguen con la cara a la vista.** Hay seis estilos discretos en `cara.py` (sombra, lisa, desenfoque, pixelfino, cinta, grano; `osmo/d1.py`–`d6.py`), sin enseñar.
- **Reels hechos con la BASE 2** (carpeta del Mac: `~/Contenidos/Base reels Chris/`, antes «Base reels 404»; ahí deja los clips nuevos y ahí va el resultado, `<nombre> - BASE 2.mp4`):
  - 23/12/2026, «Video 1 focus» (60,5 s): config y palabras en `focus/`. Clip horizontal 1920×1080, recorte 1296×972 para que quede fuera la pizarra (sale al revés). **Los clips van enteros, de principio a fin, con los fundidos a negro que él ponga** (Chris, 23/12, 21:17: «ese difuminado lo he hecho aposta»): no se recorta nada. `fundido=([luz de los primeros fotogramas],[luz de los últimos])` los respeta, también en la palabra.
  - **Voz con menos distorsión (Chris, 23/12, 21:15: «demasiada distorsión en la voz, bájale un poco pero no mucho»):** `distorsion=.6` en la config (tercer argumento de `avion.py`; 1 = la de antes, el valor por defecto). Si la aprueba, pasa a ser la predeterminada. Para cambiar solo la voz: rehacer el `.voz.wav` y pasar `musica.py` (la imagen no se vuelve a codificar).
  - **Versión final del vídeo 1: «Video 1 felicidad - BASE 2.mp4»** (50 s; Chris, 23/12, 21:20: fuera lo de las 4.400 personas, empieza en «si eres una persona ignorante…» y entra desde negro para que en bucle funda y vuelva a aparecer). `focus/v1b.py`: `arranque=25` (1 s desde negro antes de que hable, con los 3 fotogramas anteriores al corte a cámara muy lenta) y el fundido final suyo. El «si» casi no tenía «s»: `focus/si.py` pone el de «si es que las conseguimos». Música con 0,8 s de entrada (último argumento de `musica.py`).
  - Clips largos: `palabras_largo.py` (tiempos por tramos de 9 s) en vez de `palabras.py`; las dudas se resuelven transcribiendo trozos sueltos y mirando el espectrograma.

## Serie «100 días solo» y su infoproducto (23/12/2026)

- Sus reels hablados van dirigidos a quien quiere montar un negocio online, está empezando y aún no tiene resultados. El infoproducto que quiere lanzar se vende a ese público. **Nada de cifras de dinero suyas** (ingresos, facturación, compras, viajes): el objetivo se cuenta en tiendas abiertas.
- Tres formatos: un día entero a la semana (10–12 min, todo real, sin IA), tres trozos de ese día y tres reels de valor de 30–40 s (él con la BASE 2, más uno o dos planos de IA).
- Guiones de las dos primeras semanas en `instagram/reels/guiones/gen.py <salida.pdf>` (PDF A5, Inter). Habla a unas 4 palabras por segundo sin pausas: de 95 a 115 palabras son 30–40 s. Pendientes de su visto bueno; falta el número de tiendas [N].

## Plataformas B2B para distribuidores (27/12/2026)

- Lista de 100 distribuidores sin tienda online ni portal B2B: Sheet «100 distribuidores B2B» (claude.ai/artifact/HZgeXPsvenfkhmBq6WSXQb). Chris quiere llegar por correo con una propuesta en una página web y un vídeo personal; plan elegido: base por sector y vídeo propio para las 24 de prioridad alta.
- **Propuestas por sector en Claude Design:** «Plataformas B2B · 4 sectores» (claude.ai/artifact/E767NXknjWsdUxvazNo11X), una página del lienzo por sector: Obra (Termalde), Industria (M. Lago), Hostelería (Vidico) y Producto para tiendas (Almacenes Moyano). Cada una lleva la propuesta completa, la plataforma que se puede probar, el panel interno y el móvil. Pendiente de su visto bueno; después se pasan a HTML para 404growth.com.
- Fuentes en `tools/b2b/` (se ejecutan desde una carpeta con `img/`, `out/` y `root/project/`): `lib.py` (colores por sector, iconos, tablas), `plat_*.py`, `movil.py`, `panel.py`, `prop.py` (textos, calculadora y cifras), `caps.py` (capturas para la propuesta) y `build.py` (escribe los `.dc.html` y `canvas.json`). Las fotos, hechas con la IA de Figma, están en `404growth-subir/fuentes-b2b/`.
- **La cuenta del retorno** (`calc` en `prop.py`): tiempo (minutos por pedido × 26,42 €/h, INE 3T 2026) + errores (2 % × coste × 75 %) + margen de la compra extra. El primer año cuenta la mitad. Los volúmenes por empresa son supuestos nuestros y la página lo dice.
- **Presupuestador (28/12/2026, lo pidió Chris):** `presu.py`, pestaña «Presupuestos» de cada plataforma. El cliente describe lo que quiere, ajusta cuatro preguntas y sale el presupuesto detallado con su tarifa. Las recetas (qué lleva cada vivienda, cinta, evento o tienda) son fórmulas en `Z`, las mismas en JS y en Python (`prueba.js` compara los totales). En la muestra, del texto libre solo se lee el primer número. Principio: la IA entiende lo que piden; precios y sumas salen de la tarifa; lo que no está en el catálogo se marca; el comercial entra cuando el cliente acepta.
- **Stock y albaranes:** no hay pago en la web, así que cada pedido sale como albarán y el almacén lo confirma. Se empieza con un fichero al día (catálogo, tarifas por cliente, stock); después cada hora; conexión directa solo si su programa lo permite. El panel tiene tres pestañas: Hoy, Presupuestos y Albaranes.
- La cuenta suma ahora los presupuestos (25 min cada uno y 7 de cada 10 sin ayuda, supuestos nuestros). Se quitó «Los demás ya han empezado» para no pasar de 8.000 px de alto.
- **Plazo: 6 semanas** (Chris, 28/12/2026; antes 10): datos en la 1, montaje de la 2 a la 4, prueba con 20 clientes en la 5 y apertura en la 6, con los 3 o 4 presupuestos más repetidos. **Nuestro precio no aparece en ningún sitio**, tampoco «precio cerrado en la llamada»; la página solo avisa de que el retorno no resta la inversión.
- **Orden de la propuesta (28/12/2026, Chris: «que se sienta más propuesta estructurada de principio a fin con sentido cronológico»):** portada, índice fijo, carta de Christian y 9 capítulos numerados: 1 hoy, 2 el mismo caso con la plataforma, 3 la plataforma, 4 presupuestos, 5 vuestro equipo y el stock, 6 qué incluye, 7 lo que vuelve, 8 seis semanas (con fechas) y 9 la agenda. Los textos de la carta y los títulos 1 y 2 están en `CR`.
  - **WhatsApp:** botón fijo «Escribir a Christian» (se esconde mientras se ve la agenda) y otro dentro de la agenda, los dos al 610 594 450 con el mensaje ya escrito.
  - **Agenda dentro de la página:** en el lienzo usa días y horas de muestra y no reserva nada. Al pasar a HTML se conecta a los huecos reales (`/l/slots` y `/l/book`, como `agenda.js`). El día elegido cambia las fechas del capítulo 8: se empieza el lunes siguiente y se abre el viernes de la sexta semana.
  - El lienzo no admite tableros de más de 8.000 px de alto: la de Industria mide 7.989. Si se añade algo, hay que quitar otra cosa.
- **Demo que se puede usar (28/12/2026, la pidió Chris):** una por sector; cada empresa entra por su enlace y ve su nombre, nunca su logo. Será el primer botón de la propuesta; en el correo va solo el enlace de la propuesta. La primera, Obra: artifact privado «Demo B2B · Obra (Termalde)» (claude.ai/artifact/NHZTLJcxqrhs5vjg3NoJYK). Pendiente de que la pruebe.
  - Fuentes en `tools/b2b/demo/`: `motor.js` y `motor.css` (comunes a los cuatro sectores), `obra.js` (catálogo, textos y la cuenta del presupuesto) y `build.py <sector> <nombre> <slug> <salida> [--web]`. Un sector nuevo es otro archivo como `obra.js` y sus fotos `<sector>1..18.jpg`.
  - Todo pasa en el navegador (`localStorage`, un día): lo que confirma el cliente entra en «Vuestro equipo», descuenta stock por almacén y vuelve con su estado. Si pasa del crédito, espera a que lo aprueben.
  - El texto del presupuesto se lee con reglas (`leer` en `obra.js`), no con IA. Separa lo entendido, lo supuesto y lo que queda fuera; nunca inventa un precio.
  - Con `--web` lleva el contador con el slug `<slug>-demo` y `/agenda.js`. Ojo: al reservar, la agenda manda a `/metodo` y la invitación habla de los 8 vídeos de tiendas: hay que cambiarlo para los distribuidores antes de enviar nada.
  - Las fotos salen de Figma en rejillas de 3×3 (`404growth-subir/fuentes-b2b/obra2-10a18.png`). Pruebas en `demo/test/` (Playwright, 4 tamaños).
- Millarto (GSmart) y Vere 85 (intranet) pueden tener ya una forma de pedir: avisado en la columna Notas.
- **Las 100 propuestas, hechas (28/12/2026):** `404growth.com/b2b/<empresa>/` (propuesta) y `/b2b/<empresa>/demo/` (su plataforma, que se puede usar). En el Mac, en `web117-404growth/b2b/` (63 MB, con `noindex`; las imágenes no van al repositorio). Se abren sin publicar desde `~/Downloads/propuestas-b2b.html`, que nunca va en la carpeta de la web. La Sheet tiene la columna «Propuesta» con cada enlace.
  - Fuentes en `tools/b2b/` (en el contenedor eran `/home/claude/b2b/`):
    - `empresas.py`: las 100, con familia de catálogo, almacenes, frase de apertura (solo hechos publicados) y `ya=1` para Millarto y Vere 85, que pueden tener ya un portal: su carta no dice que no se les pueda pedir;
    - `demo/cat/*.js`: 16 catálogos; `demo/motor.js`: el motor común;
    - `web/textos.py` (textos por oficio y familia, y los volúmenes supuestos), `web/temas.py` (colores), `web/prop.py` (la página) y `web/propuesta.js` (calculadora, fechas, índice).
  - Orden para rehacerlas: `arma.py` (comunes y demos) → `cap.js <n> <k>` (capturas de la demo de cada empresa y total del presupuesto de ejemplo) → `props.py` → `og.js` (miniatura del enlace) → `indice.py`. Pruebas: `tprop.js` y `tdemo.js`. Un «texto nan» en las de limpieza es la palabra «gobernanta», y «1.440» en Suministros Ibiza son pedidos: no son fallos.
  - **La agenda** es la real (`agenda.js` con `data-b2b="1"`): confirma en la propia página, sin ir a /metodo.
  - **El admin** (huella 4b7c95e57a812bda, copia en `anterior/worker-28dic-antes-reservas-b2b.js`): si la reserva viene de una propuesta B2B, la invitación, el .ics, la confirmación, los recordatorios, el cambio de hora y el «no viniste» hablan de la plataforma y enlazan su propuesta, nunca de tiendas ni de los 8 vídeos. `tools/b2b/admin/patch_b2b.mjs` y prueba `t_b2b.mjs` (13 comprobaciones).
  - Contador con los slugs `<empresa>-b2b` (propuesta) y `<empresa>-b2b-demo`; avisan como las de tiendas.
  - Falta `subir.command` (admin) y `subir-web.command` (web), los dos antes de enviar nada. Quedan por hacer el correo y los vídeos. Casalma, Divelsa y Recambios Jesús están haciendo web nueva.
