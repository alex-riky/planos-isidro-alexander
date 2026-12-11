import bpy,math
from mathutils import Vector
from pathlib import Path
P=Path('/workspace/scratch/5044c8950e9d/output/revision31');F=P/'video_frames';F.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(P/'Cabana_modelo_REV31.blend'))
s=bpy.data.scenes['03_Completo'];bpy.context.window.scene=s
s.render.engine='BLENDER_WORKBENCH';s.display.render_aa='8';s.display.shading.background_type='VIEWPORT';s.display.shading.background_color=(.94,.95,.95)
s.render.resolution_x=1280;s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=93
target=Vector((3,3.9,2.5));s.camera.data.type='ORTHO';s.camera.data.ortho_scale=20.5
for i in range(96):
    a=math.radians(-65+i*360/96);s.camera.location=target+Vector((19*math.cos(a),19*math.sin(a),11));s.camera.rotation_euler=(target-s.camera.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=str(F/f'{i:04d}.jpg');bpy.ops.render.render(write_still=True)
    if i%24==0:print('ORBITA',i,flush=True)
print('ORBITA_LISTA',flush=True)
