# «Nunca digo la verdad» · anuncio de las 5 equivalencias (29/12/2026)

31 s, 9:16. Harmony → HARM, Flamenco → FLAM, Babycat → BCAT, Oud Cadenza → CADE, Absolu Aventus → 7001. Todo con Apimart (unos 2,40 $).

- **Ángulo:** «Siempre me preguntan qué perfume llevo. Y nunca digo la verdad.» Bucle abierto que se cierra con «¿Y tú? ¿Vas a decir la verdad?».
- **Voz:** Seed Audio 1.5 (`vo2.py`), voz creada por texto y reutilizada como referencia. Comprobada la zeta (caza/casa: 0,58 frente a 2,28). Los modelos `gpt-4o-mini-tts` sesean: no usarlos.
- **Imágenes:** Nano Banana Pro a 2K (0,02 $). La modelo es de IA (`C0`), sin parecido buscado con nadie. Frascos de marca con las fotos que mandó Raúl.
- **Vídeo:** `gemini-omni-1.2-flash-ext`, 1080p, 0,024 $/s (`vid.py o`): mejor que Kling v3 y cuatro veces más barato. Con «locked-off static camera» el frasco no se mueve ni un píxel.
- **Frascos de Intenso:** la escena los copia de su foto de estudio y la etiqueta real se pega encima en cada fotograma con la luz de la escena (`reallab`).
- **Música:** Suno v6.1 (`mus.py`), 95,7 pulsos por minuto; todos los cortes van a compás. Efectos hechos por código, sin disparos ni «whoosh».
- **Web:** grabación real de la búsqueda «babycat», puesta en el móvil (pantalla verde).
- `montar.py still` saca fotogramas para revisar; `montar.py r` hace el vídeo; `audio.py`, la mezcla. Los materiales no están en el repositorio.

## Cierre v2 (29/12/2026, Chris: «que solo guiñe un ojo manteniendo lo del dedo»)

- Sin puertas de ascensor: ella guiña un ojo una vez con el dedo en los labios y se queda en pantalla; el logo, el buscador y la web salen sobre el vestido. El audio es exactamente el mismo (`-c:a copy`).
- Omni no sabe guiñar si se le pide con texto: cierra también el otro ojo. Lo que funciona: una foto del guiño con Nano Banana Pro (`wk.py`), animarla abriendo el ojo (`vidK.py`, toma KB) y montarla hacia atrás y hacia delante (`guino` en `montar.py`), saltando el parpadeo de los fotogramas 17–25 con flujo óptico.
- `montar.py r <fotograma> cola.mp4` rehace solo el final; `fin2.sh` lo une.

## Variantes A y B (29/12/2026, tras los audios de Raúl y Juan en el grupo)

- **Lo que pidieron.** Raúl: más despacio, con más pausas, más sensual, y los nombres enteros («Flamenco de Ramón Monegal, en extracto», «Babycat de Yves Saint Laurent, en extracto», «Oud Cadenza, en extracto»). Juan: empezar por el final («¿Y tú? ¿Vas a decir la verdad?»). Chris les prometió variantes para decidir una.
- **A (47 s):** empieza con el guiño y «¿Y tú? ¿Vas a decir la verdad?»; voz Clara; termina en «shhh» y enlaza con el principio.
- **B (45 s):** empieza con «Cuando te pregunten qué perfume llevas… ¿vas a decir la verdad?»; voz Beatriz, más susurrada; «Este. En extracto.» sobre el frasco de Intenso; cierra con el guiño.
- **Voz:** ElevenLabs (Eleven v4, cuenta de Chris), «Clara - Elegant, Sultry and Soft» y «Beatriz - Breathy, Sultry and Warm». `seed-audio-1.5` ya no deja con menos de 1 $ de saldo. Castellano comprobado (z/s de «decir» y «once»: 0,2 a 0,5).
- **Montaje:** `v3/montar3.py` con `VA=A|B`: cada plano lleva sus frases con su segundo en la toma, y el corte cae en el medio pulso siguiente (Suno, 143,55). Cámara lenta con flujo óptico solo donde hay movimiento y los dos sentidos cuadran; en lo quieto, mezcla simple (el flujo solo inventaba manchas en el líquido).
- **Hacer el vídeo:** un archivo por plano (`v3/segA/NN.mp4`), se retoma donde se quedó. Dos montajes a la vez con todo en memoria la agotaron (8 GB): la grabación de la web se carga solo en su plano. Unos 15 min los dos.
- Tomas nuevas: N1 (cuello), N2 (labios; solo los primeros 1,3 s, luego el humo hace una espiral) y N3 (pasillo de espaldas), con Omni.

## «El nuestro» en lugar de «Este» (29/12/2026, 21:30)

- A Chris le encanta la intro y el vídeo; lo único que no: que la voz diga «Este» al salir el frasco de Intenso («quiero algo mucho más serio, por ejemplo, el nuestro»). Ahora: «¿Usas Harmony?… Prueba el nuestro. ¿Flamenco…?… El nuestro.» en las dos variantes (en B, «El nuestro. En extracto.»).
- `v4/montar4.py` y `v4/audio4.py` con `VA=A|B`: tomas nuevas de la misma voz (`nc1`, `nb1`) solo para esas frases; ningún corte se mueve, así que solo se rehacen los 5 planos B1–B5 (unos 4 min).
