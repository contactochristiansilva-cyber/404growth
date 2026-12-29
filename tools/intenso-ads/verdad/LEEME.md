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
