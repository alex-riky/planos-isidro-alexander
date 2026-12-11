import bpy
import math
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parent
for sub in ('Modelo','Vistas_modelo'):(root/sub).mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.name='01 Completo'
s.unit_settings.system='METRIC'
def col(name):
 c=bpy.data.collections.new(name);s.collection.children.link(c);return c
pb=col('01 Planta baja');pa=col('02 Planta alta');st=col('03 Escalera');roof=col('04 Cubierta y lucarna');ex=col('05 Fachadas y terrazas')
def material(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.44
 if n=='Vidrio':b.inputs['Transmission Weight'].default_value=.85
 return m
w=material('Madera',(.51,.29,.12));g=material('Grafito',(.065,.075,.083));p=material('Tablaroca',(.82,.79,.71));v=material('Vidrio',(.32,.54,.59));sw=material('Sanitario',(.93,.91,.85));sal=material('Salvia',(.37,.47,.38));stone=material('Base',(.30,.34,.30))
def mesh(n,vs,fs,mat,c):
 d=bpy.data.meshes.new(n);d.from_pydata(vs,[],fs);d.update();d.materials.append(mat);o=bpy.data.objects.new(n,d);c.objects.link(o);return o
def face(n,vs,m,c):
 return mesh(n,vs,[tuple(range(len(vs)))],m,c)
def box(n,a,b,m,c=pb):
 return mesh(n,[(x,y,z) for z in (a[2],b[2]) for y in (a[1],b[1]) for x in (a[0],b[0])],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,c)
def rod(n,a,b,d,m,c):
 a,b=Vector(a),Vector(b);r=(b-a).length/2;t=d/2
 o=box(n,(-t,-t,-r),(t,t,r),m,c);o.location=(a+b)/2;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
 return o
def panel(n,x0,x1,y0,y1,z0,z1,m,c=pb):return box(n,(x0,y0,z0),(x1,y1,z1),m,c)
box('Huella cerrada 6 × 8',(0,0,-.20),(6,8,0),w)
box('Terraza frontal 6 × 2',(0,-2,-.20),(6,0,0),w)
box('Terraza posterior 3 × 2',(1.5,8,-.20),(4.5,10,0),w)
for x in (.18,3,5.82):
 for y in (.2,4,7.82):box('Apoyo de referencia',(x-.12,y-.12,-.50),(x+.12,y+.12,-.20),stone,ex)
for i in range(2):
 y=-2.56+i*.28; box('Grada acceso',(3.92,y,-.50),(5,y+.28,-.34+i*.17),w,pb)
for n,a,b in [
 ('Suite | frente izquierdo',(.82,4.99,0),(2.22,5.05,2.12)),('Suite | frente derecho',(3.02,4.99,0),(3.10,5.05,2.12)),
 ('Suite | lado del paso',(3.075,5.03,0),(3.125,6.91,2.12)),('Suite | jamba nicho',(3.075,7.71,0),(3.125,8,2.12)),
 ('Baño | frente',(3.9,4.895,0),(5.95,4.95,2.12)),('Baño | muro posterior',(3.1,6.15,0),(5.95,6.21,2.12)),
 ('Baño | jamba sur',(3.875,4.92,0),(3.925,5.08,2.12)),('Baño | jamba norte',(3.875,5.88,0),(3.925,6.18,2.12))]:
 box(n,a,b,p)
box('Cama principal',(1.05,5.59,.08),(2.4,7.49,.50),sw)
for x in (1.14,1.77):box('Almohada principal',(x,7.02,.50),(x+.54,7.36,.60),p)
box('Tina | base',(4.22,7.23,.02),(5.82,7.93,.15),sw)
for a,b in [((4.22,7.23,.15),(4.29,7.93,.48)),((5.75,7.23,.15),(5.82,7.93,.48)),((4.29,7.23,.15),(5.75,7.30,.48)),((4.29,7.86,.15),(5.75,7.93,.48))]:box('Tina | pared',a,b,sw)
box('Ducha común .90 × 1.20',(5.03,4.95,0),(5.93,6.15,.06),sw)
box('Mampara',(5.02,4.955,.06),(5.045,5.48,1.95),v)
box('WC',(4.02,5.51,0),(4.41,6.10,.46),sw)
box('Lavabo',(4.47,4.96,.79),(5.01,5.36,.95),sw)
for i in range(4):
 y=2.33+.60*i;box('Módulo cocina',(.49,y,0),(1.11,y+.58,.90),sal)
box('Encimera',(.46,2.31,.90),(1.14,4.76,.95),sw)
box('Barra',(1.69,1.83,.73),(2.10,2.91,.78),w)
for x in (1.72,2.05):
 for y in (1.88,2.84):box('Pata barra',(x,y,0),(x+.025,y+.025,.73),g)
box('Sofá | base',(3.38,.105,.12),(4.19,1.53,.45),sal)
box('Sofá | respaldo',(4.02,.105,.45),(4.19,1.53,.89),sal)
for y in (.105,1.41):box('Sofá | brazo',(3.38,y,.45),(4.03,y+.12,.65),sal)
box('Mueble TV',(.47,.51,.08),(1.01,1.60,.43),w)
box('TV',(.81,.58,1.10),(.855,1.56,1.66),g)
rod('Soporte de TV',(.43,1.085,1.36),(.82,1.085,1.36),.044,g,pb)
for x in (3.28,4.075):box('Lavandería | costado',(x,4.025,.02),(x+.025,4.82,1.24),w)
box('Lavandería | cubierta',(3.305,4.025,1.21),(4.075,4.82,1.24),w)
box('Lavasecadora',(3.39,4.055,.03),(4.02,4.695,.88),sw)
face('Lavasecadora | puerta',[(3.705+.19*math.cos(i*math.tau/40),4.052,.47+.19*math.sin(i*math.tau/40)) for i in range(40)],g,pb)
for x in (.42,4.55):
 box('Banco posterior',(x,8.09,.28),(x+1.03,9.68,.35),w)
 box('Reserva de depósito',(x+.05,8.13,-.38),(x+.98,9.62,-.02),v)
def rail(n,pts):
 for a,b in zip(pts,pts[1:]):rod(n,(a[0],a[1],a[2]+.91),(b[0],b[1],b[2]+.91),.034,g,st)
 for x,y,z in pts:rod(n,(x,y,z),(x,y,z+.91),.025,g,st)
for i in range(4):
 y=2.915+.27*i;z=.175*(i+1);box('T1 | huella '+str(i+1),(5.05,y,z-.072),(5.95,y+.27,z),w,st)
box('D1 +0.875',(5.05,3.995,.795),(5.95,4.895,.875),w,st)
for i in range(8):
 x=5.05-.26*(i+1);z=.875+.175*(i+1);box('T2 | huella '+str(i+1),(x,3.995,z-.08),(x+.26,4.895,z),w,st)
box('D2 +2.45 | paso libre',(2.07,3.995,2.37),(2.97,4.895,2.45),w,st)
box('T3 | última huella',(2.07,4.895,2.545),(2.97,5.155,2.625),w,st)
rail('Baranda T1',[(5.08,2.94+.27*i,.175*(i+1)) for i in range(5)])
rail('Baranda T2',[(5.02-.26*i,4.021,1.05+.175*i) for i in range(9)])
rail('Baranda D2',[(2.94,4.021,2.45),(2.11,4.021,2.45),(2.11,4.86,2.45),(2.11,5.13,2.625)])
for a,b in [((1.65,4.57,2.64),(2.07,5.155,2.8)),((2.97,4.895,2.64),(4.32,5.155,2.8)),((1.65,5.155,2.64),(4.32,8,2.8))]:box('Entrepiso',a,b,w,pa)
box('Balcón posterior',(1.8,8,2.64),(4.2,9.5,2.8),w,pa)
box('Cama secundaria',(1.94,6.08,2.8),(2.84,7.98,3.25),p,pa)
box('Escritorio',(3.73,5.77,3.46),(4.28,7,3.51),w,pa)
box('Rack RK1',(3.62,7.16,2.9),(4.07,7.71,3.27),g,pa)
def br(n,a,b):
 rod(n,(a[0],a[1],3.72),(b[0],b[1],3.72),.035,g,pa)
 for i in range(7):
  x,y=[x0+(x1-x0)*i/6 for x0,x1 in zip(a,b)]
  rod(n,(x,y,2.80),(x,y,3.72),.023,g,pa)
for a,b in [((1.8,8),(1.8,9.5)),((1.8,9.5),(4.2,9.5)),((4.2,9.5),(4.2,8)),((2.97,4.895),(4.32,4.895)),((1.65,4.57),(2.07,4.57))]:br('Baranda planta alta',a,b)
L,R=1.65,7.85
def cap(x):return 6.8-2*abs(x-3)
def faldon(n,x0,x1,y0,y1):
 face(n,[(x0,y0,cap(x0)),(x1,y0,cap(x1)),(x1,y1,cap(x1)),(x0,y1,cap(x0))],g,roof)
faldon('Faldón izquierdo',-.4,3,-2,10)
for a,b,c,d in [(3,4.65,-2,10),(4.65,6.4,-2,L),(4.65,6.4,R,10),(5.975,6.4,L,R)]:faldon('Faldón derecho',a,b,c,d)
face('Pestaña de lucarna',[(4.65,L-.12,3.50),(6.01,L-.12,3.25),(6.01,R+.12,3.25),(4.65,R+.12,3.50)],g,roof)
for y in (L,R):face('Mejilla lucarna',[(4.65,y,3.50),(5.975,y,3.25),(5.975,y,.85)],w,roof)
for a,b in [(L,2.48),(3.38,3.56),(4.46,6.91),(7.71,R)]:panel('Paño de lucarna',5.945,5.975,a,b,1.01,2.10,w,roof)
for a,b in [(2.48,3.38),(3.56,4.46),(6.91,7.71)]:panel('Ventana de lucarna',5.95,5.975,a,b,1.01,2.10,v,roof)
panel('Antepecho de lucarna',5.945,5.975,L,R,.85,1.01,w,roof)
panel('Paño alto de lucarna',5.945,5.975,L,R,2.10,3.25,w,roof)
for x in (0,5.95):box('Cierre bajo faldón',(x,0,0),(x+.05,8,.8),w,ex)
face('Vidrio frente',[(0,0,0),(6,0,0),(6,0,.8),(3,0,6.8),(0,0,.8)],v,ex)
for x in (1.10,3,3.95,4.85):rod('Montante frontis',(x,0,0),(x,0,cap(x)),.042,g,ex)
def rear(n,xa,xb,za,zb,m):
 face(n,[(xa,8,za),(xb,8,za),(xb,8,min(cap(xb),zb)),(xa,8,min(cap(xa),zb))],m,ex)
for a,b in [(0,1.25),(2.75,3.28),(4.18,4.38),(5.30,6)]:rear('Madera fachada baja',a,b,0,2.80,w)
for a,b,z0,z1 in [(1.25,2.75,.85,1.95),(3.28,4.18,0,2.10),(4.38,5.30,.85,1.95)]:
 if z0:rear('Antepecho posterior',a,b,0,z0,w)
 rear('Vano posterior',a,b,z0,z1,v);rear('Dintel posterior',a,b,z1,2.8,w)
for a,b in [(1,2.65),(3.55,5)]:rear('Gablete posterior madera',a,b,2.8,4.90,w)
rear('Puerta alta D5',2.65,3.55,2.80,4.90,v)
face('Remate gablete posterior',[(2.05,8,4.9),(3.95,8,4.9),(3,8,6.8)],w,ex)
for a,b,za,zb,n in [(.10,1.10,.72,2.76,'Módulo gas/respaldo'),(4.90,5.90,2.76,.72,'Guardado seguro')]:
 for y in (-1.90,-.10):face(n,[(a,y,0),(b,y,0),(b,y,zb),(a,y,za)],g,pb)
 x=b if a<1 else a
 face(n+' | frente',[(x,-1.9,0),(x,-.1,0),(x,-.1,2.76),(x,-1.9,2.76)],g,pb)
 face(n+' | tapa',[(a,-1.9,za),(b,-1.9,zb),(b,-.1,zb),(a,-.1,za)],g,pb)
s['Origen']='Reconstrucción separada a partir del PDF Plan B R23; geometría no acotada aproximada.'
s['Alcance']='Anteproyecto. No representa la R24/R25 ni un modelo certificado para obra.'
def setup(scene,collections,name,location,target,scale,file):
 for c in collections:
  if c.name not in scene.collection.children:scene.collection.children.link(c)
 scene.unit_settings.system='METRIC';scene.render.engine='BLENDER_WORKBENCH'
 sh=scene.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_cavity=True;sh.background_type='WORLD'
 scene.world=bpy.data.worlds.new(name);scene.world.color=(.84,.86,.84)
 camera=bpy.data.objects.new(name,bpy.data.cameras.new(name));scene.collection.objects.link(camera);scene.camera=camera
 camera.location=location;camera.rotation_euler=(Vector(target)-camera.location).to_track_quat('-Z','Y').to_euler();camera.data.type='ORTHO';camera.data.ortho_scale=scale
 scene.render.resolution_x=1350;scene.render.resolution_y=950
 scene.render.filepath='//../Vistas_modelo/'+file
setup(s,[pb,pa,st,roof,ex],'Exterior',(15,-16,11),(3,3.8,2.8),16,'01_Exterior.png')
pa_scene=bpy.data.scenes.new('02 Ambas plantas sin techo')
setup(pa_scene,[pb,pa,st],'Ambas plantas',(-5,-7,13),(3,4,1.25),15,'02_Ambas_plantas.png')
pb_scene=bpy.data.scenes.new('03 Planta baja y circulación')
setup(pb_scene,[pb,st],'Planta baja',(6,-3,22),(3,4,.2),14,'03_Planta_baja.png')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Modelo/Cabana_Plan_B_R23_reconstruccion.blend'))
for scene in (s,pa_scene,pb_scene):bpy.ops.render.render(scene=scene.name,write_still=True)
