import bpy,os,math
s=bpy.context.scene;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=math.log2(1.25);os.makedirs('f2',exist_ok=True)
for k in range(0,48):
    i=bpy.data.images.load(os.path.abspath(f'r2s/{k:03d}.exr'));i.save_render(os.path.abspath(f'f2/{k:03d}.png'),scene=s);bpy.data.images.remove(i)
