"""2006: un despacho al atardecer, un monitor de tubo que pregunta si vender por internet. python3 esc1.py <a> <b> [escala] [muestras]"""
from com import *
a,b=int(sys.argv[1]),int(sys.argv[2]);paso=int(sys.argv[5]) if len(sys.argv)>5 else 1;pc=int(sys.argv[3]) if len(sys.argv)>3 else 100;sm=int(sys.argv[4]) if len(sys.argv)>4 else 32
s=nueva(sm);s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=2;s.cycles.transmission_bounces=0;s.cycles.adaptive_threshold=.05;s.render.resolution_percentage=pc;mundo(s,(.10,.16,.28),.12);R=random.Random(4)
bg=mat('beige',(.60,.55,.44),.42,bump=(900,.12));bo=mat('oscuro',(.05,.05,.055),.45);te=mat('tecla',(.68,.63,.52),.45);pap=mat('papel',(.80,.78,.72),.8)
# mesa y pared
caja('mesa',(0,.15,-.02),(2.6,1.3,.04),madera('nogal',(.09,.035,.014),(.24,.11,.05),.28,2.2,(1.2,9,1)),.006)
caja('pared',(0,1.15,.8),(6,.05,3.2),mat('pared',(.46,.43,.38),.9,bump=(60,.1)),0)
# monitor: marco con hueco, cristal curvo y cuerpo que se estrecha hacia atrás
B=.215;A=.195;cx,cz=0,.255
import bmesh
def marco():
    n=24;v=[];f=[];hw,hh,r=.170,.1275,.018;Wb,Hb=B,A
    def rr(w,h,r,q=6):
        o=[]
        for (sx,sy,a0) in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
            for k in range(q+1):
                g=math.radians(a0+90*k/q);o.append((sx*(w-r)+r*math.cos(g),sy*(h-r)+r*math.sin(g)))
        return o
    L=[(rr(Wb,Hb,.022),0,.10),(rr(Wb,Hb,.022),0,.012),(rr(Wb-.006,Hb-.006,.020),0,.0),(rr(hw+.016,hh+.016,.026),.012,.004),(rr(hw,hh,r),.012,.022),(rr(hw-.002,hh-.002,r),.012,.04)]
    for P,dz,y in L:v+=[(x,y,z+dz*1.4) for x,z in P]
    m=len(L[0][0])
    for i in range(len(L)-1):
        for k in range(m):j=(k+1)%m;f.append((i*m+k,i*m+j,(i+1)*m+j,(i+1)*m+k))
    # cuerpo de atrás
    P=rr(Wb-.03,Hb-.03,.03);v+=[(x,.16,z) for x,z in P];P=rr(.12,.11,.03);v+=[(x,.36,z-.01) for x,z in P];i0=len(L)*m
    for k in range(m):j=(k+1)%m;f.append((j,k,i0+k,i0+j));f.append((i0+j,i0+k,i0+m+k,i0+m+j))
    f.append(tuple(i0+m+k for k in range(m)));o=obj('marco',v,f,bg,True);return o
G=bpy.data.objects.new('mon',None);s.collection.objects.link(G)
o=marco();o.parent=G
nx,ny=40,30;v=[];f=[];uv=[]
for j in range(ny+1):
    for i in range(nx+1):
        x=-1+2*i/nx;z=-1+2*j/ny;v.append((x*.172,.030+.014*(x*x*.9+z*z*.7),z*.1295+.0168));uv.append((i/nx,j/ny))
for j in range(ny):
    for i in range(nx):q=j*(nx+1)+i;f.append((q,q+1,q+nx+2,q+nx+1))
m=bpy.data.materials.new('tubo');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.012,.016,.015,1);p.inputs['Roughness'].default_value=.08;p.inputs['Specular IOR Level'].default_value=.6
im=t.nodes.new('ShaderNodeTexImage');I=bpy.data.images.load('//'+'x') if 0 else None
im.image=bpy.data.images.load(bpy.path.abspath(__import__('os').path.abspath('crt/000.png')));im.image.source='SEQUENCE';im.image_user.frame_duration=76;im.image_user.frame_start=1;im.image_user.frame_offset=-1;im.image_user.use_auto_refresh=True;im.extension='CLIP'
t.links.new(im.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=2.1
o=obj('cristal',v,f,m,True);l=o.data.uv_layers.new()
for q in o.data.loops:l.data[q.index].uv=uv[q.vertex_index]
o.parent=G
for k in range(5):q=cil('bt',(.075+.022*k,-.001,-.168),.0055,.008,bg,24,rot=(math.pi/2,0,0),b=.001);q.parent=G
q=cil('led',(-.18,-.001,-.168),.0028,.004,mat('led',(.1,.9,.3),.3,emi=(.15,1,.35),ef=6),16,rot=(math.pi/2,0,0),b=.0005);q.parent=G
G.location=(cx,.10,cz);G.rotation_euler=(math.radians(-4),0,math.radians(-9))
cil('pie',(cx,.24,.03),.125,.03,bg,64,.10);cil('cuello',(cx,.24,.05),.07,.05,bg)
# teclado
K=bpy.data.objects.new('kb',None);s.collection.objects.link(K);q=caja('kb',(0,0,.010),(.45,.155,.018),bg,.006);q.parent=K
filas=[(13,0),(13,.004),(12,.008),(11,.012)]
for r,(n,d) in enumerate(filas):
    for c in range(n):q=caja('t',(-.195+d+c*.0205,.045-r*.0205,.024),(.0172,.0172,.011),te,.0025,2);q.parent=K
q=caja('esp',(-.065,-.037,.024),(.115,.0172,.011),te,.0025,2);q.parent=K
for r in range(4):
    for c in range(4):q=caja('t',(.105+c*.0205+.02,.045-r*.0205,.024),(.0172,.0172,.011),te,.0025,2);q.parent=K
K.location=(-.03,-.19,0);K.rotation_euler=(math.radians(3),0,math.radians(-4))
q=caja('raton',(.30,-.17,.016),(.058,.10,.030),bg,.014,6,(0,0,math.radians(8)))
# papeles, taza, teléfono fijo sugerido y archivadores al fondo
for k in range(9):caja('pp',(-.47+R.uniform(-.008,.008),-.05+R.uniform(-.008,.008),.002+k*.0022),(.21,.297,.0018),pap,0,rot=(0,0,math.radians(12+R.uniform(-4,4))))
cil('taza',(.47,-.02,.048),.040,.095,mat('loza',(.72,.70,.66),.18,coat=.4),64,.042);cil('cafe',(.47,-.02,.0945),.036,.002,mat('cafe',(.02,.008,.003),.08))
bpy.ops.mesh.primitive_torus_add(location=(.515,-.02,.05),rotation=(math.pi/2,0,0),major_radius=.026,minor_radius=.0055);bpy.context.object.data.materials.append(bpy.data.materials['loza']);bpy.context.object.data.shade_smooth()
cols=[(.06,.10,.13),(.22,.06,.04),(.10,.12,.07),(.30,.22,.12),(.05,.05,.06)]
ms=[mat('a%d'%i,c,.55) for i,c in enumerate(cols)];x=-1.15
caja('balda',(-.1,.98,.60),(2.6,.30,.03),bpy.data.materials['nogal'],.004)
while x<1.1:
    w=R.choice([.055,.075,.075]);h=.30+R.choice([0,.02]);caja('ar',(x+w/2,.96,.615+h/2),(w-.004,.24,h),R.choice(ms),.003);caja('et',(x+w/2,.838,.615+h*.62),(w*.6,.002,.09),pap,0);x+=w
    if R.random()<.12:x+=.09
# luces: persiana con sol bajo, un flexo cálido y la luz fría del monitor
d=bpy.data.lights.new('sol','SUN');d.energy=5.5;d.angle=.006;d.color=(1,.56,.26);so=bpy.data.objects.new('sol',d);s.collection.objects.link(so);so.rotation_euler=Vector((.74,.56,-.36)).to_track_quat('-Z','Y').to_euler()
D=Vector((.74,.56,-.36)).normalized();P0=Vector((-.1,1.12,.55))-D*2.6
e1=Vector((D.y,-D.x,0)).normalized();ne=mat('ne',(.02,.02,.02),.9)
for k in range(-14,15):
    q=caja('lama',(0,0,0),(2.1,.055,.002),ne,0);q.location=P0+Vector((0,0,1))*k*.085;q.rotation_euler=(0,0,math.atan2(e1.y,e1.x));q.visible_camera=False
for sg in(-1,1):q=caja('jamba',P0+e1*sg*1.75,(1.6,.02,6),ne,0,rot=(0,0,math.atan2(e1.y,e1.x)));q.visible_camera=False
for sg in(-1,1):q=caja('dintel',P0+Vector((0,0,sg*2.2)),(6,.02,2),ne,0,rot=(0,0,math.atan2(e1.y,e1.x)));q.visible_camera=False
luz('relleno',(-1.4,-1.1,1.2),(0,.1,.2),7,(.45,.62,1),1.2);luz('contra',(1.3,.7,.9),(.1,.1,.25),9,(1,.62,.34),.5)
c=camara(58,2.0)
def pon(k):
    u=k/72;e=u*.85+.15*ease(u);p=Vector((.46,-1.28,.40)).lerp(Vector((.27,-1.02,.33)),e);c.location=p;c.data.dof.focus_distance=(Vector((.0,.12,.27))-p).length*.985;mira(c,Vector((.02,.10,.215)).lerp(Vector((.005,.10,.243)),e))
s.render.use_motion_blur=False
import os,time;os.makedirs('r1',exist_ok=True)
for k in range(a,b,paso):
    if pc==100 and os.path.exists(f'r1/{k:03d}.png'):continue
    s.frame_set(k+2);pon(k);s.render.filepath=os.path.abspath(f'r1/{k:03d}_{pc}.png' if pc<100 else f'r1/{k:03d}.png');t0=time.time();bpy.ops.render.render(write_still=True);print('F',k,round(time.time()-t0,1),flush=True)
