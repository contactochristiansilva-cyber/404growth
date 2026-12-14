from PIL import Image, ImageFilter
F=Image.open('final_3840.png').convert('RGB')
x0=1287; s=1440/(3840-x0)
R=F.crop((x0,0,3840,2560)).resize((1440,round(2560*s)),Image.LANCZOS); R.save('R4.png')
W,H=1440,2560; top=920
print(R.size, top+R.size[1])
can=Image.new('RGB',(W,H))
ph=R.crop((0,0,W,top)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(30))
can.paste(ph,(0,0)); 
b=H-(top+R.size[1]); phb=R.crop((0,R.size[1]-b,W,R.size[1])).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(20))
can.paste(phb,(0,top+R.size[1])); can.paste(R,(0,top)); can.save('ref4.jpg',quality=92)
