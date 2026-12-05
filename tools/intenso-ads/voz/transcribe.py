import sys, os, json, requests
K=open(os.environ['AK']).read().strip()
f, out = sys.argv[1], sys.argv[2]
r=requests.post('https://api.apimart.ai/v1/audio/transcriptions',headers={'Authorization':'Bearer '+K},
  files={'file':(os.path.basename(f),open(f,'rb'),'audio/wav')},
  data={'model':'whisper-1','language':'es','response_format':'verbose_json','timestamp_granularities[]':'word'},timeout=300)
j=r.json(); json.dump(j,open(out,'w'),ensure_ascii=False); print(r.status_code, j.get('text'))
