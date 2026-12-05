import sys, os, json, base64, requests, subprocess
K=open(os.environ['AK']).read().strip()
f=sys.argv[1]
subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-t','20','-ar','16000','-ac','1','/tmp/_j.wav'])
b=base64.b64encode(open('/tmp/_j.wav','rb').read()).decode()
body={'model':'gpt-audio-mini','modalities':['text'],'stream':True,'messages':[{'role':'user','content':[
 {'type':'text','text':"Eres fonetista. Escucha esta locución en español. ¿El acento es de ESPAÑA (castellano peninsular: distinción con θ en palabras como 'diferencia', 'pulverización', 'cien' o 'cinco'; s apical) o LATINOAMERICANO/neutro (seseo)? Responde en una línea: 'ESPAÑA' o 'LATAM', seguido de tu nivel de seguridad 0-100 y la pista concreta que oyes."},
 {'type':'input_audio','input_audio':{'data':b,'format':'wav'}}]}]}
r=requests.post('https://api.apimart.ai/v1/chat/completions',headers={'Authorization':'Bearer '+K},json=body,timeout=300,stream=True)
t=''
for line in r.iter_lines():
  if line.startswith(b'data:') and line[5:].strip()!=b'[DONE]':
    try: j=json.loads(line[5:])
    except: continue
    for c in j.get('choices',[]): t+=(c.get('delta') or {}).get('content') or ''
print(f, r.status_code, t.strip()[:300])
