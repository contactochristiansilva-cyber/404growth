"""Une cada línea de subs.txt con el momento en que se dice (w.json, tiempos por palabra) -> subs.json [[t0,t1,texto]]"""
import json,re,difflib,unicodedata,sys
W=json.load(open('/home/claude/amancio/w.json'));L=[l.strip() for l in open('subs.txt') if l.strip()]
n=lambda s:re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
mx=max(len(l.split()) for l in L);bad=[l for l in L if len([w for w in l.split() if n(w)])>5]
print('líneas',len(L),'máx palabras',mx,'pasan de 5:',bad)
ws=[(n(w),i) for i,l in enumerate(L) for w in l.split() if n(w)]
A=[n(w[0]) for w in W];B=[w for w,_ in ws];T=[None]*len(B)
for o,a0,a1,b0,b1 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if o=='equal':
        for k in range(a1-a0):T[b0+k]=(W[a0+k][1],W[a0+k][2])
    else:
        print(o,'|',' '.join(W[i][0] for i in range(a0,a1)),'=>',' '.join(B[b0:b1]),W[min(a0,len(W)-1)][1])
        if b1>b0:
            x=W[a0][1] if a1>a0 else (W[a0-1][2] if a0 else 0);y=W[a1-1][2] if a1>a0 else W[min(a0,len(W)-1)][1]
            for k in range(b1-b0):T[b0+k]=(x+(y-x)*k/(b1-b0),x+(y-x)*(k+1)/(b1-b0))
S=[]
for i,l in enumerate(L):
    k=[T[j] for j,(w,q) in enumerate(ws) if q==i];S.append([k[0][0],k[-1][1],l])
O=[]
for i,(a,b,l) in enumerate(S):
    e=S[i+1][0] if i+1<len(S) else b+.6
    if e-b>.7:e=b+.4
    O.append([round(a,2),round(e,2),l])
json.dump(O,open('subs.json','w'),ensure_ascii=False)
sh=[(round(b-a,2),l,a) for a,b,l in O if b-a<.45];print('cortos',sh)
print('largos',[(round(b-a,2),l) for a,b,l in O if b-a>3])
