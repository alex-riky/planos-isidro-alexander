import bpy,json,math
from pathlib import Path
from mathutils import Vector
R=Path('/workspace/scratch/5044c8950e9d');P=R/'output/revision31';V=P/'vistas';V.mkdir(exist_ok=True);B=P/'Cabana_modelo_REV31.blend'
bpy.ops.wm.open_mainfile(filepath=str(B));D=json.loads((R/'output/instalaciones/redes_coordinacion.json').read_text())
# Refresh every scene directly from this same geometry.
views=[]
for s in bpy.data.scenes:
 if s.name=='Scene':continue
 bpy.context.window.scene=s
 if s.name in ['01_Primera_planta','02_Dos_plantas_sin_techo','04_Planta_alta','15_Aerea_planta_baja','16_Aerea_planta_alta']:
  for lc in s.view_layers[0].layer_collection.children:
   if lc.name=='12_Cubiertas_terrazas':lc.exclude=True
 s['Revision']='31 / 28 NOV2026 / respaldo de vivienda y TV bajo faldon';s['Aviso']='Coordinacion preliminar; equipos comerciales y bases por verificar'
 s.render.engine='BLENDER_WORKBENCH';s.display.render_aa='8';sh=s.display.shading;sh.color_type='MATERIAL';sh.light='FLAT' if s.name.startswith('MEP') else 'STUDIO';sh.show_shadows=False;sh.show_cavity=False;sh.background_type='WORLD';s.world.color=(.92,.94,.94)
 s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=.5 if not s.name.startswith('MEP') else 0;s.view_settings.gamma=1
 
 if s.name in ['19_Acceso_estudio','11_Interior_sala','21_TV_y_multimedia','20_Sofas_terraza','22_Respaldo_vivienda','25_Ubicacion_respaldo','26_TV_lateral','27_TV_perfil','28_Gas_ubicacion']:sh.show_cavity=True;sh.cavity_type='BOTH';sh.show_object_outline=True
 s.render.resolution_x=1600;s.render.resolution_y=1200;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
 s.view_layers[0].update();ca=s.camera
 if ca and ca.data.type=='ORTHO' and not s.name.startswith(('18_','22_','25_','26_','27_')):
  if s.name.startswith('MEP'):
   systems={'MEP01_Electricidad':['E'],'MEP02_Agua':['AF','AC'],'MEP03_Sanitario':['DS','VS'],'MEP04_Pluvial':['PL'],'MEP05_Coordinadas':['E','AF','AC','DS','VS','PL']}[s.name]
   pts=[Vector(p) for r in D['routes'] if r['system'] in systems for p in r['points']]+[Vector(p) for p in [(0,-2,0),(6,-2,0),(0,9.8,0),(6,9.8,0)]]
   if s.name=='MEP04_Pluvial':pts += [Vector((3,-2,6.8)),Vector((3,9.8,6.8))]
   margin=1.6
  else:
   pts=[]
   for lc in s.view_layers[0].layer_collection.children:
    if lc.exclude or lc.name in ['Collection','08_Entorno'] or lc.name.startswith(('MEP','Iluminacion')):continue
    for o in lc.collection.objects:
     if o.type=='MESH' and not o.hide_render:pts += [o.matrix_world@Vector(v) for v in o.bound_box]
   margin=.8
  if pts:
   right=ca.rotation_euler.to_matrix()@Vector((1,0,0));up=ca.rotation_euler.to_matrix()@Vector((0,1,0));u=[(p-ca.location).dot(right) for p in pts];v=[(p-ca.location).dot(up) for p in pts];ca.location += right*((min(u)+max(u))/2)+up*((min(v)+max(v))/2);ca.data.ortho_scale=max(max(u)-min(u)+margin,(max(v)-min(v)+margin)*4/3)
 fn=s.name+'.png';s.render.filepath=str(V/fn);bpy.ops.render.render(write_still=True);views.append({'scene':s.name,'file':fn,'revision':31});print('VISTA31',s.name,flush=True)
(P/'vistas.json').write_text(json.dumps(views,ensure_ascii=False,indent=2))
t=bpy.data.texts.get('RESERVA_AGUA');t.write('\nREV31: todas las escenas regeneradas desde modelo comun. AF0 parte de BP1 posterior; entradas, colector equilibrado y reserva electrica C10 incluidas en JSON. Gabinete lateral anterior eliminado. Espesores MEP graficos ampliados; no diametros de obra.\n')
bpy.context.window.scene=bpy.data.scenes['AGUA03_Posterior'];bpy.ops.wm.save_as_mainfile(filepath=str(B));print('TODAS_VISTAS31_LISTAS',flush=True)
