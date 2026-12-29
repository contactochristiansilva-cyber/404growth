from api import *
import base64, concurrent.futures as cf
L=["Siempre me preguntan qué perfume llevo.","Y nunca digo la verdad.","Creen que es uno de más de doscientos euros.","¿Usas Harmony? Prueba este.","¿Flamenco? Este.","¿Babycat? Este.","¿Oud Cadenza? Este.","¿Absolu Aventus? Este.","Son las equivalencias de Intenso. Desde once noventa y cinco.","Entra en intensofragancias punto com, toca la lupa y escribe el nombre del tuyo.","En tu primer pedido, te regalamos un perfume.","¿Y tú? ¿Vas a decir la verdad?"]
ref='data:audio/wav;base64,'+base64.b64encode(open('vo/p_a.wav','rb').read()).decode()
def one(k):
    P=("Usa la voz de @音频1, con su mismo acento de España (la «z» y la «c» de zeta, distintas de la «s»). Es la locución de un anuncio de perfume de cine: una mujer cuenta un secreto, muy cerca del micrófono, con voz baja, segura y con media sonrisa irónica. Ritmo ágil, sin pausas largas; los «este» son rápidos y rotundos. Estudio seco, sin música ni efectos. Dice: “"+' '.join(L)+"”")
    j=post('/audios/generations',{'model':'seed-audio-1.5','prompt':P,'audio_urls':[ref],'output_format':'wav','audio_config':{'speech_rate':12}}).json(); d=task(j['data'][0]['task_id']); u=d['result']['audios'][0]['url']; save(u[0] if isinstance(u,list) else u,f'vo/v{k}.wav'); return k,d['cost']
with cf.ThreadPoolExecutor(2) as ex:
    fs=[ex.submit(one,k) for k in (1,2)]
    for f in fs:
        try: print(f.result())
        except Exception as e: print('ERR',str(e)[:300])
