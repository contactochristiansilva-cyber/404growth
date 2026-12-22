import cairocffi as K
W,H=680*2,1470*2;s=K.ImageSurface(K.FORMAT_ARGB32,W,H);c=K.Context(s);c.scale(2,2)
def t(x,y,q,z,f='Inter',b=0,g=(.1,.1,.1),cen=False,al=1):
    c.select_font_face(f,0,b);c.set_font_size(z);e=c.text_extents(q);c.move_to(x-(e[2]/2+e[0] if cen else 0),y);c.set_source_rgba(*g,al);c.show_text(q)
def rr(x,y,w,h,r):
    import math;c.new_sub_path()
    for a,b,q in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(a,b,r,math.radians(q),math.radians(q+90))
    c.close_path()
c.set_source_rgba(.0,.0,.0,1);rr(255,28,170,48,24);c.fill()          # cámara
t(80,66,'9:36',30,'Inter SemiBold')
c.set_line_width(3.2);c.set_source_rgba(.1,.1,.1,1)
for k in(0,1):c.move_to(52,150+k*13);c.line_to(52+(38 if k==0 else 26),150+k*13);c.stroke()
rr(592,142,34,30,4);c.stroke();c.arc_negative(609,144,9,0,3.1416);c.stroke()   # bolsa
c.set_source_rgba(1,1,1,.96);rr(0,1240,680,260,34);c.fill()
t(48,1306,'Vestido lencero satinado',33,'Inter Medium')
c.set_source_rgba(.07,.07,.07,1);rr(48,1340,584,78,39);c.fill();t(340,1390,'Añadir a la cesta',30,'Inter Medium',0,(1,1,1),True)
for k in range(4):
    c.set_source_rgba(.1,.1,.1,1 if k==0 else .28);c.arc(304+k*24,1208,5,0,6.3);c.fill()
c.set_source_rgba(.07,.07,.07,1);rr(245,1446,190,7,3.5);c.fill()
s.write_to_png('ui.png')
