import sys; sys.path.insert(0,'/home/claude/b2b/gen')
from lib import T as T0
def m(b,**k): return dict(T0[b],**k)
T={
'clima':m('obra'),
'elec':m('obra',ac='#FFC21A',aci='#17213D',ink='#17213D',mut='#515B73',line='#DADFE8',bg='#F2F4F9',dk='#17213D',dk2='#253158',dkm='#C2CADD',soft='#FFF3CC',lk='#7A5600',tile='#ECEEF3'),
'mat':m('obra',ac='#E07A45',aci='#241A15',ink='#241F1C',mut='#645A53',line='#E3DCD6',bg='#F7F4F1',dk='#2C2420',dk2='#3D332D',dkm='#D3C8C0',soft='#FBE9DE',lk='#9A3F16',tile='#ECEDF0'),
'auto':m('ind',ac='#D42A25',aci='#FFFFFF',ink='#1B1D21',mut='#565B63',line='#DCDEE2',bg='#F4F4F6',dk='#1B1D21',dk2='#2B2E34',dkm='#C3C7CE',soft='#FBE5E3',lk='#B3201B',tile='#ECEDF1',r=6),
'ind':m('ind'),
'beb':m('host'),
'ali':m('host',ac='#B23A22',aci='#FFFFFF',ink='#2B1D18',mut='#665750',line='#E8DED5',bg='#F9F5EF',dk='#35201A',dk2='#4B3028',dkm='#DCCBC2',soft='#F9E6DD',lk='#9C2F1A',tile='#F0EDE8'),
'mar':m('host',ac='#0B6E99',aci='#FFFFFF',ink='#0B2636',mut='#4C6270',line='#D3E0E7',bg='#F0F5F8',dk='#0A2C40',dk2='#15435E',dkm='#B9CFDB',soft='#DDEFF7',lk='#0A5F85',tile='#EBF0F4'),
'lim':m('host',ac='#0F7F78',aci='#FFFFFF',ink='#122B2A',mut='#4F6462',line='#D3E2E0',bg='#F0F6F5',dk='#0E3735',dk2='#1A4F4C',dkm='#BAD2D0',soft='#DCF1EE',lk='#0B6660',tile='#EBEFF1',r=12),
'men':m('host',ac='#A3561A',aci='#FFFFFF',ink='#25201C',mut='#625850',line='#E2DAD1',bg='#F6F3EE',dk='#26211D',dk2='#3A332D',dkm='#D2C8BE',soft='#F6E8DB',lk='#8A4713',tile='#EDECE9',r=8),
'mob':m('host',ac='#5B6A34',aci='#FFFFFF',ink='#23261B',mut='#5C6150',line='#DEDFD0',bg='#F6F5EE',dk='#2A2E1F',dk2='#3E442F',dkm='#CDD1BE',soft='#ECEFDB',lk='#4D5930',tile='#EDECE7',r=10),
'gol':m('tien'),
'ele':m('tien',ac='#1F5FE0',aci='#FFFFFF',ink='#101B33',mut='#4D5A75',line='#D7DFEE',bg='#F2F5FB',dk='#101B33',dk2='#1F2E52',dkm='#BECAE3',soft='#E0E9FD',lk='#1B50BD',tile='#E9EDF4',r=14),
'dro':m('tien',ac='#CB3563',aci='#FFFFFF',ink='#2E1420',mut='#6B5560',line='#EEDCE2',bg='#FDF6F7',dk='#3A1826',dk2='#542538',dkm='#E0C5CF',soft='#FCE3EA',lk='#B02A54',tile='#EEEBEA',r=18),
'fer':m('tien',ac='#F26B1D',aci='#1F1A16',ink='#23211F',mut='#5F5A55',line='#E1DED9',bg='#F5F4F1',dk='#26282B',dk2='#393C40',dkm='#CACCCF',soft='#FDE8DA',lk='#A8430A',tile='#ECEDEF',r=8),
'souv':m('tien',ac='#0B7A88',aci='#FFFFFF',ink='#0E2B31',mut='#4C6369',line='#D2E5E6',bg='#F2F9F8',dk='#0B3A44',dk2='#17525E',dkm='#B8D3D7',soft='#DAF1F2',lk='#0A6672',tile='#EEEDE9',r=18),
}
SKIN=dict(clima='obra',elec='obra',mat='obra',auto='ind',ind='ind',beb='host',ali='host',mar='host',lim='host',men='host',mob='host',gol='tien',ele='tien',dro='tien',fer='tien',souv='tien')
FOTO={f:'h-'+dict(clima='obra',beb='host',gol='tien').get(f,f) for f in T}
VARS=('ink','mut','line','bg','ac','aci','dk','dk2','dkm','soft','tile','lk','acd')
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; c=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def con(a,b):
    a,b=sorted((lum(a),lum(b)),reverse=True); return (a+.05)/(b+.05)
def mix(a,b,w): return '#'+''.join('%02X'%round(int(a[i:i+2],16)*w+int(b[i:i+2],16)*(1-w)) for i in (1,3,5))
for _t in T.values():
    _w=1.0
    while con(mix(_t['ac'],'#FFFFFF',_w),_t['dk'])<6 and _w>.2: _w-=.05
    _t['acd']=mix(_t['ac'],'#FFFFFF',_w)
def css(f):
    t=T[f]; return ':root{'+''.join(f'--{k}:{t[k]};' for k in VARS)+f"--r:{t['r']}px}}"
if __name__=='__main__':
    for f,t in T.items(): print(f,'ac/aci %.1f lk/soft %.1f lk/bg %.1f mut/bg %.1f ink/soft %.1f ac/dk %.1f dkm/dk %.1f'%(con(t['ac'],t['aci']),con(t['lk'],t['soft']),con(t['lk'],t['bg']),con(t['mut'],t['bg']),con(t['ink'],t['soft']),con(t['ac'],t['dk']),con(t['dkm'],t['dk'])))
