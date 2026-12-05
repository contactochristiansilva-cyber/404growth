# Voz en off de los anuncios de Intenso (castellano)

- `voz.py <voz> <salida.wav> ["texto"]`: locución con `gpt-audio-mini` de Apimart (chat completions con audio, `stream: true` y `pcm16`, 24 kHz). Sin texto, lee el guion del anuncio 1. `gpt-4o-mini-tts` salía con acento latino aunque se le pidiera castellano: no usarlo.
- **Voz elegida (5/12/2026): Martin Osborne de ElevenLabs** (biblioteca, español peninsular, «Anuncio»), modelo Eleven v4, en la cuenta de ElevenLabs de Chris. Se genera en la web y se dejan las pausas en 0,06 s (`pausas.py … 0.06`, Chris: «quita los silencios entre frases») y se acelera a 1,25x con `atempo` (Chris: «va muy lento»). Anuncio 1: 28,5 s. Las voces de OpenAI (cedar, ash…) a Chris le sonaban latinas aunque la IA de `acento.py` dijera España: no fiarse de esa comprobación.
- `acento.py <audio>`: pregunta a `gpt-audio-mini` si el acento es de España o latino (en frases con z/c). Con la voz antigua dijo «LATAM», como Chris.
- `transcribe.py <audio> <salida.json>`: Whisper con tiempos por palabra. Comprobar palabra a palabra: la primera toma decía «parando» en vez de «pagando» y se rehízo esa frase.
- `pausas.py <entrada> <salida> [0.12]`: deja las pausas en 0,12 s; después `atempo=1.07`. El anuncio 1 queda en 30,3 s.
