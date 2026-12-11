import bpy,bmesh,json,math
from pathlib import Path
from mathutils import Vector
R=Path('/workspace/scratch/5044c8950e9d');P=R/'output/revision31';bpy.ops.wm.open_mainfile(filepath=str(R/'output/revision30/Cabana_modelo_REV30.blend'));bpy.context.window.scene=bpy.data.scenes['03_Completo'];base=bpy.data.collections['01_Base'];room=bpy.data.collections['02_Planta_baja'];detail=bpy.data.collections['TV30_Componentes_perfil']
# Restore the right-hand porch footprint: it is opposite the services, under
# the existing main A roof, rather than a separate left-side enclosure.
for o in list(base.objects):
 if o.name.startswith(('CL1 cubierta propia','CL1 base exterior')):bpy.data.objects.remove(o,do_unlink=True);continue
 if not o.name.startswith(('Closet exterior CL1','Hoja corrediza CL1','Tirador CL1','Altillo CL1')):continue
 M=o.matrix_world.copy();inv=M.inverted();o.data=o.data.copy()
 for v in o.data.vertices:
  q=M@v.co;q.x=3.65-q.x;q.y-=2.55;v.co=inv@q
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(o.data);bm.free();o.name=o.name.replace('lateral izquierdo','frontal derecho');o.data.update()
s=bpy.data.scenes['18_Guardado_lateral_izquierdo'];s.name='18_Guardado_frontal_derecho';s.camera.data=s.camera.data.copy();s.camera.location=(2.7,-4.1,2.6);s.camera.rotation_euler=(Vector((5.55,-1,1.3))-s.camera.location).to_track_quat('-Z','Y').to_euler();s.camera.data.ortho_scale=4.4
# Remove every piece of the large previous TV frame, including its shared
# references in the profile scene. Keep the screen and media furniture.
for o in list(bpy.data.objects):
 if o.name.startswith(('TV soporte rígido','TV secundario','TV travesaño','TV placa VESA','TV separador VESA')):bpy.data.objects.remove(o,do_unlink=True)
black=bpy.data.materials['Acero grafito'];wood=bpy.data.materials['Madera miel']
def box(n,p,d,m=black):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=bpy.context.object
 for c in list(o.users_collection):c.objects.unlink(o)
 room.objects.link(o);detail.objects.link(o);o.name=n;o.dimensions=d;o.data.materials.append(m);return o
def beam(n,a,b,w=.032,h=.032):
 a,b=Vector(a),Vector(b);o=box(n,(a+b)/2,(w,h,(b-a).length));o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();return o
def hinge(n,p,h=.07):
 bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.026,depth=h,location=p);o=bpy.context.object
 for c in list(o.users_collection):c.objects.unlink(o)
 room.objects.link(o);detail.objects.link(o);o.name=n;o.data.materials.append(black);return o
# Local reinforced vertical backing inside the low roof zone. It represents
# concealed blocking, not a certified connection or a large exposed frame.
profile=[(.075,.93),(.30,1.38),(.50,1.38),(.50,.93)];verts=[(x,y,z) for y in [1.30,1.90] for x,z in profile];faces=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)];me=bpy.data.meshes.new('TV refuerzo local bajo faldon');me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new('TV31 respaldo vertical y refuerzo local Q',me);room.objects.link(o);detail.objects.link(o);me.materials.append(wood)
box('TV31 placa base de brazo compacto',(.518,1.60,1.15),(.030,.18,.36))
for z in [1.05,1.25]:
 a=(.55,1.60,z);b=(.83,1.46,z);c=(1.13,1.60,z)
 beam('TV31 brazo articulado tramo1',a,b,.035,.035);beam('TV31 brazo articulado tramo2',b,c,.035,.035)
 for j,p in enumerate([a,b,c]):hinge('TV31 articulacion'+str(j),p)
box('TV31 placa VESA compacta',(1.155,1.60,1.15),(.025,.28,.25))
for y in [1.50,1.70]:
 for z in [1.05,1.25]:box('TV31 separador VESA',(1.175,y,z),(.025,.020,.020))
for n in ['26_TV_lateral','27_TV_perfil']:
 s=bpy.data.scenes[n];s.camera.data=s.camera.data.copy();target=Vector((.72,1.60,1.13));s.camera.location=(2.5,-1.2,1.9) if n.startswith('26') else (.72,-5,1.13);s.camera.rotation_euler=(target-s.camera.location).to_track_quat('-Z','Y').to_euler();s.camera.data.ortho_scale=3.0 if n.startswith('26') else 2.9
# One shared source of dimensions for drawings and checks.
D=json.loads((P/'redes_coordinacion.json').read_text());D['revision']=31;D['external_closet'].update(bounds_xy=[5.05,6.05,-1.90,-.10],position='Extremo derecho de terraza frontal, visto desde el frente, bajo faldón principal; hojas hacia centro de terraza',height_back_front_m=[.60,2.60],door_margin_nominal_x_m=.20,status='Reubicación solicitada. Dimensiones nominales; verificar holguras, cerradura, acabado exterior y giro D1 antes de fabricar.')
D['media_furniture'].update(tv_support='Brazo articulado compacto tipo VESA como foto del usuario; placa sobre base vertical con refuerzo local bajo faldón. Modelo y anclajes por seleccionar; no hay marcos triangulados expuestos.',mount_reference='upload/IMG_F6259719-68E0-4DEC-8788-15CCFC1E599E.jpeg',mount_projection_m=.665,mount_base_xyz=[.518,1.6,1.15])
# Avoid carrying contradictory old placement/support decisions as current data.
D['assumptions']=[q for q in D['assumptions'] if not any(k in q for k in ['CL1','triangulad','TV triangulada'])]
D['assumptions'].append('REV31: guardado seguro CL1 al extremo derecho de terraza frontal x5.05-6.05,y=-1.90 a-0.10 bajo faldón principal, sin cubierta adicional. Gas0.60 y respaldo1.20 permanecen iguales en huella izquierda1.80x1.00. TV con brazo articulado compacto y refuerzo local oculto, según imagen del usuario. Soporte por seleccionar y verificar con equipo real.')
(P/'redes_coordinacion.json').write_text(json.dumps(D,ensure_ascii=False,indent=2));(R/'output/instalaciones/redes_coordinacion.json').write_text(json.dumps(D,ensure_ascii=False,indent=2))
for s in bpy.data.scenes:s['Revision']='31 / 28 NOV2026 / guardado frontal derecho y brazo TV compacto'
t=bpy.data.texts.new('DECISION_REV31');t.write(D['assumptions'][-1]);bpy.context.window.scene=bpy.data.scenes['03_Completo'];bpy.ops.wm.save_as_mainfile(filepath=str(P/'Cabana_modelo_REV31.blend'));print('MODELO_REV31_ACTUALIZADO')
