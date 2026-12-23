import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
D='/usr/share/fonts/opentype/inter/'
F=lambda n,s:ImageFont.truetype(D+n+'.otf',s)
w=json.load(open('../amancio/w.json'))
subs=['En 2006','un gestor de fondos','que estaba estudiando Inditex','escuchó de la propia empresa','que ellos no querían','vender por internet','El argumento de Inditex','era básicamente','que la gente quiere','probarse la ropa','no verla','desde una pantalla']
g=[];i=0
for s in subs: n=len(s.split());assert [x[0].strip('.,').lower() for x in w[i:i+n]]==s.lower().split(),(s,w[i:i+n]);g.append((w[i][1],s));i+=n
END=10.6;Y0=510
base=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(base)
d.text((540,Y0-150),'Inditex no quería',(255,255,255),F('Inter-Light',74),anchor='ms');d.text((540,Y0-62),'vender por internet',(255,255,255),F('Inter-Bold',74),anchor='ms');base.save('tit.png')
for k,(t,s) in enumerate(g):
  im=Image.new('RGBA',(1080,1920),(0,0,0,0));ImageDraw.Draw(im).text((540,Y0+810+120),s,(255,255,255),F('Inter-Medium',58),anchor='ms');im.save(f'sub{k}.png')
lst=open('subs.txt','w')
for k,(t,s) in enumerate(g):
  e=g[k+1][0] if k+1<len(g) else END;lst.write(f"file 'sub{k}.png'\nduration {e-t:.3f}\n")
lst.write(f"file 'sub{len(g)-1}.png'\n");lst.close()
for m,a,o in [('dia','a3','A - Camara 2005 de dia'),('noche','a6','B - Camara 2005 de noche')]:
  subprocess.run(['ffmpeg','-v','error','-y','-i',f'{m}.avi','-i','tit.png','-f','concat','-i','subs.txt','-i',f'{a}.wav','-filter_complex',
  f'[0:v]crop=704:564:8:6,scale=1080:810:flags=bicubic:in_color_matrix=bt601:out_color_matrix=bt709,setsar=1,pad=1080:1920:0:{Y0}:black[b];[b][1]overlay[c];[2]fps=25[s];[c][s]overlay=eof_action=repeat,format=yuv420p[v]',
  '-map','[v]','-map','3:a','-t',str(END),'-r','25','-c:v','libx264','-preset','medium','-crf','17','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',o+'.mp4'],check=True)
