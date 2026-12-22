# lo que se ve en el monitor de 2006: una ventana que pregunta, el puntero que pulsa «No» y el tubo que se apaga
import cairocffi as K,math,os
W,H=1280,960;os.makedirs('crt',exist_ok=True)
def txt(c,s,x,y,t,g=(0,0,0),f='Liberation Sans',b=False,cen=True):
    c.select_font_face(f,0,1 if b else 0);c.set_font_size(t);e=c.text_extents(s);c.move_to(x-(e[2]/2+e[0] if cen else 0),y);c.set_source_rgb(*g);c.show_text(s)
def bot(c,x,y,w,h,s,on=False):
    c.set_source_rgb(.83,.82,.78);c.rectangle(x,y,w,h);c.fill();a,b=((.35,)*3,(1,)*3) if on else ((1,)*3,(.35,)*3);c.set_line_width(5)
    c.set_source_rgb(*a);c.move_to(x,y+h);c.line_to(x,y);c.line_to(x+w,y);c.stroke();c.set_source_rgb(*b);c.move_to(x+w,y);c.line_to(x+w,y+h);c.line_to(x,y+h);c.stroke();d=4 if on else 0;txt(c,s,x+w/2+d,y+h/2+20+d,58,b=True)
T0=3.04
def ez(t):t=max(0,min(1,t));return t*t*(3-2*t)
for k in range(76):
    t=T0+k/25;s=K.ImageSurface(K.FORMAT_RGB24,W,H);c=K.Context(s);c.set_source_rgb(.10,.33,.36);c.paint()
    x,y,w,h=130,220,1020,520;c.set_source_rgba(0,0,0,.25);c.rectangle(x+14,y+14,w,h);c.fill();c.set_source_rgb(.83,.82,.78);c.rectangle(x,y,w,h);c.fill();c.set_line_width(5);c.set_source_rgb(1,1,1);c.move_to(x,y+h);c.line_to(x,y);c.line_to(x+w,y);c.stroke();c.set_source_rgb(.3,.3,.3);c.move_to(x+w,y);c.line_to(x+w,y+h);c.line_to(x,y+h);c.stroke()
    g=K.LinearGradient(x,0,x+w,0);g.add_color_stop_rgb(0,.05,.14,.42);g.add_color_stop_rgb(1,.42,.60,.83);c.set_source(g);c.rectangle(x+10,y+10,w-20,66);c.fill();txt(c,'Consulta',x+32,y+58,42,(1,1,1),b=True,cen=False)
    txt(c,'¿Vender por internet?',W/2,y+230,88)
    clic=4.86;pul=clic<=t<clic+.2
    bot(c,x+190,y+330,280,120,'Sí');bot(c,x+550,y+330,280,120,'No',pul)
    p=ez((t-3.5)/1.2);px=820+(850-820)*p-190*(1-p);py=900+(645-900)*p-20*math.sin(p*math.pi)
    c.save();c.translate(px,py);c.scale(2.9,2.9);c.move_to(0,0)
    for q in((0,17),(4,13.4),(7,19.6),(9.6,18.4),(6.7,12.3),(12,12.3)):c.line_to(*q)
    c.close_path();c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(0,0,0);c.set_line_width(1.1);c.stroke();c.restore()
    off=5.28
    if t>=off:   # la imagen se aplasta en una línea, la línea en un punto y el punto se apaga
        u=(t-off);im=s;s=K.ImageSurface(K.FORMAT_RGB24,W,H);c=K.Context(s);c.set_source_rgb(0,0,0);c.paint();sy=max(.007,(1-ez(u/.13)));sx=1 if u<.13 else max(.006,1-ez((u-.13)/.16));al=1 if u<.30 else max(0,1-(u-.30)/.22)
        c.save();c.translate(W/2,H/2);c.scale(sx,sy);c.translate(-W/2,-H/2);c.set_source_surface(im);c.paint_with_alpha(al);bl=min(1,u/.09)*al;c.set_source_rgba(.93,1,1,bl);c.rectangle(0,0,W,H);c.fill();c.restore()
    s.write_to_png(f'crt/{k:03d}.png')
