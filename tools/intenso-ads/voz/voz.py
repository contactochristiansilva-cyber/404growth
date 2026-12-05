import json, sys, base64, requests, os
K=open(os.environ['AK']).read().strip()

TXT0=("Tenemos que hablar. Soy tu perfume. Sí, el caro. Llevamos años juntos, y te lo he puesto difícil: más de cien euros cada vez que me acabo. "
"Me echas una sola pulverización para que no me vaya, y me guardas para los sábados. Y ahora hay una web que me tiene muy nervioso: intensofragancias punto com. "
"Tocas la lupa, escribes mi nombre, y me encuentras. Pero desde seis con noventa y cinco euros. ¿Que dura? De ocho a doce horas. Tanto como yo. "
"Y encima, en cada pedido te regalan dos decants. Yo solo te regalaba la caja. Haz la prueba. Y si no notas la diferencia, es que me estabas pagando el nombre. "
"Intenso. Fragancias para cada día.")
SYS=("Eres un locutor profesional ESPAÑOL, nacido y criado en Madrid. Hablas SIEMPRE castellano de España: distinción entre z/c y s "
"(pronuncia 'pulverización', 'cinco', 'decants', 'precio', 'hace' con el sonido θ, como 'zeta' en España), la 'j' y la 'g' fuertes y raspadas del castellano, "
"la 's' apical castellana, entonación peninsular. Jamás acento latinoamericano, mexicano ni neutro. Voz masculina grave, cálida, segura, de anuncio de perfume de lujo, "
"íntima y con un punto irónico. Ritmo rápido de anuncio de redes sociales, sin pausas largas. Lee el texto exactamente como está, sin añadir ni quitar nada: NO digas ninguna introducción ni comentario (nada de 'claro', 'vamos allá', 'aquí va'); empieza directamente por la primera palabra del texto y termina en la última. Pronuncia 'pagando' con g clara.")
v=sys.argv[1]; out=sys.argv[2]; TXT=sys.argv[3] if len(sys.argv)>3 else TXT0
body={'model':'gpt-audio-mini','modalities':['text','audio'],'audio':{'voice':v,'format':'pcm16'},'stream':True,
 'messages':[{'role':'system','content':SYS},{'role':'user','content':TXT}]}
r=requests.post('https://api.apimart.ai/v1/chat/completions',headers={'Authorization':'Bearer '+K},json=body,timeout=600,stream=True)
print(v,r.status_code)
pcm=bytearray(); tr=''
for line in r.iter_lines():
  if not line or not line.startswith(b'data:'): continue
  d=line[5:].strip()
  if d==b'[DONE]': break
  try: j=json.loads(d)
  except: print(d[:200]); continue
  if 'error' in j: print(j); break
  for c in j.get('choices',[]):
    a=(c.get('delta') or {}).get('audio') or {}
    if a.get('data'): pcm+=base64.b64decode(a['data'])
    tr+=a.get('transcript','') or ''
import wave
w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(bytes(pcm)); w.close()
print(v,len(pcm)/48000,'s',tr[:120])
