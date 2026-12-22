"""La prenda: satén en primer plano; la cámara retrocede y todo estaba dentro de un móvil. python3 esc2.py set|movil <a> <b> [escala] [muestras] [paso]"""
from com import *
import os,time,json
modo=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3]);pc=int(sys.argv[4]) if len(sys.argv)>4 else 100;sm=int(sys.argv[5]) if len(sys.argv)>5 else 24;paso=int(sys.argv[6]) if len(sys.argv)>6 else 1
N=84;YP=-1.4;s=nueva(sm);s.render.resolution_percentage=pc;s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2;s.cycles.adaptive_threshold=.05
cam=camara(40,2.8)
def pon(k):
    u=k/(N-1);e=u*u*u*(u*(u*6-15)+10);e=.93*e+.07*u;d=math.exp(math.log(.35)*(1-e)+math.log(5.25)*e)
    z=.66*(1-ease(u*1.4))+(.60-.105*ease((u-.45)/.5))*ease(u*1.4);x=-.004*(1-ease(u*1.25));cam.location=(x,-d,z);cam.rotation_euler=(math.pi/2,0,0);foco=(d-.05) if modo=='set' else d+YP
    cam.data.dof.focus_distance=max(.2,foco);cam.data.dof.aperture_fstop=1.1+1.4*min(1,d/3) if modo=='set' else .42
if modo=='set':
    mundo(s,(1,.95,.9),.10)
    # vestido lencero: dos paños cosidos por los lados, colgados de los tirantes
    import numpy as np
    U,V=110,130;top=lambda u:.90+.12*max(0,1-((abs(u)-.60)/(.22 if abs(u)<.6 else .34))**2)
    def wv(z):return float(np.interp(z,[0,.35,.70,.90,1.02],[.33,.275,.185,.185,.165]))
    v=[];f=[];idx={}
    for sd in(0,1):
        for j in range(V+1):
            for i in range(U+1):
                u=-1+2*i/U
                if sd and i in(0,U):idx[sd,j,i]=idx[0,j,i];continue
                z=j/V*top(u);y=(-1 if sd==0 else 1)*.045*math.sqrt(max(0,1-u*u));idx[sd,j,i]=len(v);v.append((u*wv(z),y,z))
    uvq=[]
    for sd in(0,1):
        for j in range(V):
            for i in range(U):
                q=(idx[sd,j,i],idx[sd,j,i+1],idx[sd,j+1,i+1],idx[sd,j+1,i]);f.append(q if sd==0 else q[::-1])
    sat=mat('saten',(.012,.115,.082),.33,sheen=.15);t=sat.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Anisotropic'].default_value=.55;p.inputs['Specular IOR Level'].default_value=.75
    co=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(900,900,2400);wv2=t.nodes.new('ShaderNodeTexNoise');wv2.inputs['Scale'].default_value=1;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.10;bu.inputs['Distance'].default_value=.0006
    t.links.new(co.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],wv2.inputs[0]);t.links.new(wv2.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],p.inputs['Normal'])
    o=obj('vestido',v,f,sat,True)
    vg=o.vertex_groups.new(name='pin');pins=[]
    for sd in(0,1):
        for i in range(U+1):
            u=-1+2*i/U
            if abs(abs(u)-.60)<.045:
                for j in(V,V-1):vg.add([idx[sd,j,i]],1,'REPLACE')
    if os.path.exists('tela.npy') :
        T=np.load('tela.npy')
        zt0=T[0][:,2].max();g=1-T[:,:,2]/zt0;T=T.copy();T[:,:,0]*=1.40*(1+.62*np.clip(g,0,1.1)**1.1);T[:,:,1]*=1.25*(1+.5*np.clip(g,0,1.1));T[:,:,2]=zt0-(zt0-T[:,:,2])*1.24
        def tela(k):
            q=T[k].copy();g=np.clip(1-q[:,2]/zt0,0,1.3);t=k/25;q[:,0]+=.020*g**1.3*np.sin(2*math.pi*.42*t+.4-1.6*g)+.004*g*np.sin(2*math.pi*1.1*t+9*q[:,0]);q[:,1]+=.016*g*np.sin(2*math.pi*.55*t+7*q[:,0]-2*g)
            o.data.vertices.foreach_set('co',q.ravel());o.data.update()
    else:
        m=o.modifiers.new('tela','CLOTH');c=m.settings;c.quality=9;c.mass=.22;c.tension_stiffness=22;c.compression_stiffness=12;c.shear_stiffness=6;c.bending_stiffness=.08;c.tension_damping=6;c.compression_damping=6;c.shear_damping=4;c.bending_damping=.6;c.air_damping=1.4;c.vertex_group_mass='pin';c.pin_stiffness=1
        m.collision_settings.use_self_collision=False;m.point_cache.frame_start=1;m.point_cache.frame_end=260
        s.frame_start=1;s.frame_end=260
        bpy.ops.object.effector_add(type='WIND',location=(-1.5,-.8,.3),rotation=(math.pi/2,0,math.radians(-62)));w=bpy.context.object.field;w.strength=1.1;w.noise=1.6;w.flow=.3
        bpy.ops.object.effector_add(type='TURBULENCE',location=(0,0,.4));w=bpy.context.object.field;w.strength=1.6;w.size=.55;w.noise=.6;w.flow=.2
        bpy.ops.mesh.primitive_plane_add(location=(0,.22,.5),rotation=(math.pi/2,0,0),size=4);pl=bpy.context.object;pl.hide_render=True
        G=[]
        # los tirantes se acercan un poco: así caen pliegues verticales
        o.scale=(1,1,1);sk=o.shape_key_add(name='b');sk2=o.shape_key_add(name='junto');cos=np.empty(len(v)*3);sk2.data.foreach_get('co',cos);cos=cos.reshape(-1,3);cos[:,0]*=.80;sk2.data.foreach_set('co',cos.ravel());sk2.value=0;sk2.keyframe_insert('value',frame=1);sk2.value=1;sk2.keyframe_insert('value',frame=70)
        t0=time.time()
        for k in range(1,261):
            s.frame_set(k)
            if k>260-N-2:
                e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();q=np.empty(len(e.vertices)*3);e.vertices.foreach_get('co',q);G.append(q.reshape(-1,3).copy())
        T=np.array(G,np.float32);np.save('tela.npy',T);print('tela',T.shape,round(time.time()-t0));sys.exit()
    sm2=o.modifiers.new('g','SOLIDIFY');sm2.thickness=.0012;ss=o.modifiers.new('s','SUBSURF');ss.levels=0;ss.render_levels=1
    # tirantes, percha y barra
    P0=T[0];iz=[idx[0,V,i] for i in range(U+1) if abs((-1+2*i/U)+.60)<.045];xt=abs(P0[iz,0].mean());zt=P0[iz,2].mean()
    la=mat('laton',(.75,.52,.24),.24,1);md=madera('haya',(.36,.20,.09),(.52,.33,.17),.35,6,(1,8,8))
    def curva(n,pts,r,m,cy=False):
        d=bpy.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=4;d.resolution_u=16;q=d.splines.new('NURBS');q.points.add(len(pts)-1)
        for z,P in zip(q.points,pts):z.co=(*P,1)
        q.use_endpoint_u=True;q.order_u=3;x=bpy.data.objects.new(n,d);s.collection.objects.link(x);d.materials.append(m);return x
    zh=zt+.135
    for sg in(-1,1):
        for y in(-.012,.012):curva('tir',[(sg*xt,y*1.6,zt-.004),(sg*xt,y*1.4,zt+.05),(sg*xt*1.01,y,zh+.006),(sg*xt*1.01,0,zh+.012)],.0026,sat)
    curva('percha',[(-.25,0,zh-.040),(-.15,0,zh-.004),(-.045,0,zh+.038),(0,0,zh+.05),(.045,0,zh+.038),(.15,0,zh-.004),(.25,0,zh-.040)],.0105,md)
    curva('gancho',[(0,0,zh+.05),(0,0,zh+.10),(.002,0,zh+.115),(.026,0,zh+.135),(.022,0,zh+.168),(-.004,0,zh+.176),(-.022,0,zh+.158)],.0028,la)
    cil('barra',(0,0,zh+.160),.012,6,la,48,rot=(0,math.pi/2,0),b=0)
    # ciclorama cálido con sombra suave
    n=24;cv=[];cf=[]
    for k in range(n+1):
        g=math.pi/2*k/n;cv+=[(-6,1.0+.8*math.sin(g)-.8+.0,-.35+.8-.8*math.cos(g)),(6,1.0+.8*math.sin(g)-.8,-.35+.8-.8*math.cos(g))]
    cv=[(-6,-8,-.35),(6,-8,-.35)]+cv+[(-6,1.0,6),(6,1.0,6)]
    cf=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(len(cv)//2-1)];obj('ciclo',cv,cf,mat('yeso',(.60,.50,.41),.95,bump=(14,.06)),True)
    luz('ventana',(-2.0,-1.3,1.7),(0,0,.6),95,(1,.86,.70),.9,1.5);luz('borde',(1.9,.35,1.3),(0,0,.6),42,(1,.72,.46),.35,1.4);luz('lleno',(1.6,-2.6,.6),(0,0,.5),9,(.75,.84,1),1.6)
    os.makedirs('r2s',exist_ok=True)
else:
    mundo(s,(.12,.18,.34),.16)
    os.makedirs('r2m',exist_ok=True)
    H,W2=1.47,.68;mt=mat('titanio',(.10,.10,.105),.32,.9);ng=mat('bisel',(.004,.004,.005),.12)
    cz=.60
    import bmesh
    def rr(w,h,r,q=10):
        o=[]
        for (sx,sy,a0) in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
            for k in range(q+1):
                g=math.radians(a0+90*k/q);o.append((sx*(w-r)+r*math.cos(g),sy*(h-r)+r*math.sin(g)))
        return o
    def aro(n,L,m):
        v=[];f=[]
        for P,y in L:v+=[(x,YP+y,cz+z) for x,z in P]
        q=len(L[0][0])
        for i in range(len(L)-1):
            for k in range(q):j=(k+1)%q;f.append((i*q+k,i*q+j,(i+1)*q+j,(i+1)*q+k))
        return obj(n,v,f,m,True)
    w,h=W2/2,H/2
    aro('canto',[(rr(w+.030,h+.030,.118),.085),(rr(w+.036,h+.036,.124),.075),(rr(w+.036,h+.036,.124),.012),(rr(w+.030,h+.030,.118),.0),(rr(w+.022,h+.022,.110),-.001)],mt)
    aro('bisel',[(rr(w+.022,h+.022,.110),-.001),(rr(w,h,.088),-.0005)],ng)
    for z in(.42,.24):caja('bt',(-w-.038,YP+.045,cz+z),(.012,.03,.13),mt,.005)
    # pantalla: el plano del vestido, visto por la ventana (coordenadas de cámara), con la interfaz encima
    P=rr(w,h,.088);v=[(x,YP,cz+z) for x,z in P];o=obj('pantalla',v,[tuple(range(len(P)))]);l=o.data.uv_layers.new()
    for q in o.data.loops:x,_,z=v[q.vertex_index];l.data[q.index].uv=((x+w)/W2,(z-cz+h)/H)
    m=bpy.data.materials.new('p');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(0,0,0,1);p.inputs['Roughness'].default_value=.05;p.inputs['Specular IOR Level'].default_value=.35
    tc=t.nodes.new('ShaderNodeTexCoord');im=t.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(os.path.abspath('r2s/%03d.exr'%a));im.extension='EXTEND';ui=t.nodes.new('ShaderNodeTexImage');ui.image=bpy.data.images.load(os.path.abspath('ui.png'));mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA'
    t.links.new(tc.outputs['Window'],im.inputs[0]);t.links.new(tc.outputs['UV'],ui.inputs[0]);t.links.new(ui.outputs['Alpha'],mx.inputs[0]);t.links.new(im.outputs[0],mx.inputs[6]);t.links.new(ui.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=1.25;o.data.materials.append(m)
    # mesilla, libro y habitación a oscuras con luces lejanas
    ns=madera('mes',(.05,.022,.010),(.13,.06,.03),.30,1.1,(1,7,1));caja('mesa',(0,YP-.6,cz-h-.036-.06),(9,4.8,.12),ns,.02)
    caja('soporte',(0,YP+.27,cz-h-.036+.05),(.50,.30,.10),mat('sop',(.03,.03,.032),.4),.03,5)
    li=mat('tela',(.24,.05,.035),.75,bump=(200,.2));caja('libro',(1.45,YP+.25,cz-h-.036+.075),(1.25,.95,.15),li,.02,rot=(0,0,math.radians(-17)));caja('hojas',(1.45,YP+.23,cz-h-.036+.075),(1.24,.96,.11),mat('hj',(.62,.57,.47),.9),.0,rot=(0,0,math.radians(-17)))
    caja('muro',(0,7.5,2),(30,.1,14),mat('muro',(.10,.12,.17),.95),0)
    R=random.Random(9)
    for k in range(34):
        c=R.choice([(1,.50,.18),(1,.66,.34),(1,.36,.12),(.45,.62,1)]);x=R.uniform(-6,6);z=R.uniform(-.2,4.6);q=cil('bk',(x,6.5+R.uniform(-1,.6),z),R.uniform(.03,.055),.01,mat('e%d'%k,(0,0,0),1,emi=c,ef=R.uniform(3.5,11)),16,rot=(math.pi/2,0,0),b=0);q.visible_diffuse=False
    luz('pared',(4.2,5.2,1.2),(3.4,7.5,.6),260,(1,.50,.22),.8);luz('pared2',(-5,4.8,3.4),(-4.4,7.5,2.6),150,(.32,.46,1),1.2);luz('filo',(1.5,YP+1.1,1.3),(0,YP,.75),26,(1,.62,.32),.3,1.4);luz('filo2',(-1.5,YP+1.1,1.1),(0,YP,.7),16,(.42,.58,1),.3,1.4);luz('lampara',(3.4,YP+1.2,2.3),(0,YP,.2),60,(1,.55,.25),.6);luz('noche',(-4,-3.5,3.5),(0,YP,.4),42,(.40,.55,1),1.6);luz('brillo',(0,YP-.02,cz),(0,YP-3,cz-.8),6,(.9,.75,.6),.66,1.4)
s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5
for k in range(-1,N+1):pon(k);cam.keyframe_insert('location',frame=k+1);cam.data.dof.keyframe_insert('focus_distance',frame=k+1);cam.data.dof.keyframe_insert('aperture_fstop',frame=k+1)
for k in range(a,b,paso):
    if pc>=80 and os.path.exists(('r2s/%03d.exr' if modo=='set' else 'r2m/%03d.png')%k):continue
    s.frame_set(k+1);pon(k);t0=time.time()
    if modo=='set':
        tela(k);r=s.render;r.image_settings.file_format='OPEN_EXR' if pc>=80 else 'PNG'
        # al final solo hace falta lo que cabe en la pantalla
        d=-cam.location.y+YP
        if d>.9:
            mg=.03;hw=.36/(.9*d);hh=.76/(.9*d)*16/9;r.use_border=True;r.use_crop_to_border=False;r.border_min_x=max(0,.5-hw-mg-abs(cam.location.x)/d);r.border_max_x=min(1,.5+hw+mg);oy=(.60-cam.location.z)/(.9*d)*16/9;r.border_min_y=max(0,.5+oy-hh-mg);r.border_max_y=min(1,.5+oy+hh+mg)
        else:r.use_border=False
        r.filepath=os.path.abspath(f'r2s/{k:03d}.exr' if pc>=80 else f'r2s/{k:03d}_{pc}.png')
    else:
        im.image=bpy.data.images.load(os.path.abspath('r2s/%03d.exr'%k),check_existing=False);s.render.filepath=os.path.abspath(f'r2m/{k:03d}.png' if pc>=80 else f'r2m/{k:03d}_{pc}.png')
    bpy.ops.render.render(write_still=True);print('F',k,round(-cam.location.y,2),round(time.time()-t0,1),flush=True)
