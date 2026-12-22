import bpy,math,random,sys
from mathutils import Vector
def nueva(samples=32,w=1920,h=1080):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=samples;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03
    s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3;s.cycles.transmission_bounces=3;s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False;s.cycles.sample_clamp_indirect=4;s.cycles.use_animated_seed=True
    r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=100;r.fps=25;r.use_persistent_data=True;r.threads_mode='AUTO'
    r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB'
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True
    return s
def mundo(s,c,f):
    n=s.world.node_tree.nodes.get('Background') or s.world.node_tree.nodes.new('ShaderNodeBackground');n.inputs[0].default_value=(*c,1);n.inputs[1].default_value=f
def mat(n,c,r=.5,metal=0,spec=.5,coat=0,sheen=0,emi=None,ef=1,bump=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];i=b.inputs
    i['Base Color'].default_value=(*c,1);i['Roughness'].default_value=r;i['Metallic'].default_value=metal;i['Specular IOR Level'].default_value=spec;i['Coat Weight'].default_value=coat;i['Sheen Weight'].default_value=sheen
    if emi:i['Emission Color'].default_value=(*emi,1);i['Emission Strength'].default_value=ef
    if bump:
        t=m.node_tree;z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=bump[0];z.inputs['Detail'].default_value=4;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump[1];u.inputs['Distance'].default_value=.002
        t.links.new(z.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],i['Normal'])
    return m
def madera(n,c1,c2,r=.4,esc=3,eje=(1,12,1)):
    m=mat(n,c1,r);t=m.node_tree;b=t.nodes['Principled BSDF'];co=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=eje;z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=esc;z.inputs['Detail'].default_value=8;z.inputs['Distortion'].default_value=1.2
    q=t.nodes.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.35;q.color_ramp.elements[0].color=(*c1,1);q.color_ramp.elements[1].position=.68;q.color_ramp.elements[1].color=(*c2,1)
    l=t.links.new;l(co.outputs['Object'],mp.inputs[0]);l(mp.outputs[0],z.inputs[0]);l(z.outputs[0],q.inputs[0]);l(q.outputs[0],b.inputs['Base Color']);u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.15;u.inputs['Distance'].default_value=.001;l(z.outputs[0],u.inputs['Height']);l(u.outputs[0],b.inputs['Normal']);return m
def obj(n,v,f,m=None,liso=False):
    d=bpy.data.meshes.new(n);d.from_pydata(v,[],f);d.update();o=bpy.data.objects.new(n,d);bpy.context.scene.collection.objects.link(o)
    if m:d.materials.append(m)
    if liso:d.shade_smooth()
    return o
def caja(n,p,t,m,b=.003,seg=3,rot=(0,0,0)):
    x,y,z=[k/2 for k in t];v=[(i,j,k) for i in(-x,x) for j in(-y,y) for k in(-z,z)]
    o=obj(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,True);o.location=p;o.rotation_euler=rot
    if b:
        q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=seg;q.limit_method='ANGLE';q.harden_normals=True
    return o
def cil(n,p,r,h,m,seg=48,r2=None,rot=(0,0,0),b=.0015):
    r2=r if r2 is None else r2;v=[];f=[]
    for k in range(seg):
        a=2*math.pi*k/seg;v+=[(r*math.cos(a),r*math.sin(a),-h/2),(r2*math.cos(a),r2*math.sin(a),h/2)]
    for k in range(seg):
        j=(k+1)%seg;f.append((2*k,2*j,2*j+1,2*k+1))
    f.append(tuple(2*k for k in reversed(range(seg))));f.append(tuple(2*k+1 for k in range(seg)))
    o=obj(n,v,f,m,True);o.location=p;o.rotation_euler=rot;q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=2;q.limit_method='ANGLE';q.harden_normals=True;return o
def luz(n,p,a,e,c,t,ty=None,spread=math.pi):
    d=bpy.data.lights.new(n,'AREA');d.energy=e;d.color=c;d.size=t
    if ty:d.shape='RECTANGLE';d.size_y=ty
    d.spread=spread;o=bpy.data.objects.new(n,d);bpy.context.scene.collection.objects.link(o);o.location=p;mira(o,a);o.visible_camera=False;return o
def mira(o,a):o.rotation_euler=(Vector(a)-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
def camara(lente,fst):
    d=bpy.data.cameras.new('c');d.lens=lente;d.dof.use_dof=True;d.dof.aperture_fstop=fst;d.dof.aperture_blades=0;d.clip_start=.005;o=bpy.data.objects.new('c',d);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o;return o
def ease(t):t=min(1,max(0,t));return t*t*(3-2*t)
