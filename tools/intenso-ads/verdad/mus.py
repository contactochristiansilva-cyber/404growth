from api import *
b=am.balance()
j=post('/music/generations',{'model':'suno','version':'v6.1','custom':True,'instrumental':True,'title':'Secreto','style':'dark sensual cinematic perfume commercial, 96 bpm, plucked double bass ostinato, tight finger snaps, warm analog sub bass, pizzicato strings, breathy cello, sparse piano, suspenseful and elegant, starts immediately, no vocals','negative_tags':'vocals, choir, arabic, oud, edm drop, whoosh, distorted'}).json()
d=task(j['data'][0]['task_id'],'/music/tasks/',900); 
for i,m in enumerate(d['result']['music']): u=m['audio_url']; save(u[0] if isinstance(u,list) else u,f'aud/mus{i}.mp3'); print(i,m.get('duration'))
print('gastado',b-am.balance())
