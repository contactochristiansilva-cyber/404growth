from api import *
import numpy as np, soundfile as sf
def words(f):
    r=requests.post(am.B+'/audio/transcriptions',headers=am.H,files={'file':open(f,'rb')},data={'model':'whisper-1','language':'es','response_format':'verbose_json','timestamp_granularities[]':'word'},timeout=180).json()
    return r
if __name__=='__main__':
    for f in sys.argv[1:]:
        r=words(f); json.dump(r,open(f+'.json','w'),ensure_ascii=False); print(f,r.get('text',r)); 
        print([ (w['word'],round(w['start'],2),round(w['end'],2)) for w in r.get('words',[])][:30])
