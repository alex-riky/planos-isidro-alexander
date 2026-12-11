import bpy,json,math
from mathutils import Vector
from pathlib import Path
P=Path('/workspace/scratch/5044c8950e9d/output/revision31');B=P/'Cabana_modelo_REV31.blend';bpy.ops.wm.open_mainfile(filepath=str(B));bpy.context.window.scene=bpy.data.scenes['03_Completo'];bpy.context.view_layer.update();D=json.loads((P/'redes_coordinacion.json').read_text());checks=[]
def bb(o):
 v=[o.matrix_world@Vector(p) for p in o.bound_box];return {'min':[min(q[i] for q in v) for i in range(3)],'max':[max(q[i] for q in v) for i in range(3)]}
def ck(n,ok,detail):
 checks.append({'item':n,'ok':bool(ok),'detail':detail})
 if not ok:raise ValueError((n,detail))
bank=[o for o in bpy.data.collections['RB30_Recinto_tecnico_seco'].objects if o.name.startswith('BAT') and o.type=='MESH']
ck('Ocho módulos de referencia',len(bank)==8,[o.name for o in bank])
ck('Capacidad nominal aritmética',D['whole_house_backup']['module_count']*4.8==38.4,D['whole_house_backup'])
clear=[]
for o in bank:
 b=bb(o);roof=min(2*b['min'][0]+.7,2*b['max'][0]+.7);gap=roof-b['max'][2];clear.append({'name':o.name,'minimum_geometric_gap_m':gap})
ck('Módulos dentro del perfil del recinto',all(q['minimum_geometric_gap_m']>.20 for q in clear),clear)
obj=next(o for o in bpy.data.collections['01_Base'].objects if o.name.startswith('Closet exterior CL1'));c=bb(obj);ck('Guardado en extremo derecho de terraza frontal',abs(c['min'][0]-5.05)<.001 and abs(c['max'][0]-6.05)<.001 and abs(c['min'][1]+1.9)<.001 and abs(c['max'][1]+.1)<.001,c)
ck('Respaldo en huella anterior de guardado',D['whole_house_backup']['bounds_m']['x']==[.1,1.1] and D['whole_house_backup']['bounds_m']['y']==[-1.3,-.1],D['whole_house_backup']['bounds_m'])
ck('Solo reparto espacial0.60 y1.20 sin aprobación técnica',abs(D['front_service_layout']['gas_length_m']+D['front_service_layout']['electrical_length_m']-1.8)<.000001,D['front_service_layout'])
ck('CL1 separado del giro nominal D1',c['min'][0]-4.85>.19,{'nominal_gap_m':c['min'][0]-4.85,'status':'Holgura de modelo; carpintería y tolerancias por confirmar'})
q=bb(bpy.data.objects['Closet estudio']);ck('Clóset alto sigue alineado a gradas',abs(q['max'][0]-5.45)<.001,q)
routes={q['id']:q for q in D['routes']};pts={q['id']:q for q in D['points']}
ck('Entrada de red hasta INV1',routes['E-EM1-INV1']['points'][0]==pts['EM1']['xyz'] and routes['E-EM1-INV1']['points'][-1]==pts['INV1']['xyz'],routes['E-EM1-INV1']['points'])
ck('Salida respaldada hasta TE1',routes['E-INV1-TE1']['points'][0]==pts['INV1']['xyz'] and routes['E-INV1-TE1']['points'][-1]==pts['TE1']['xyz'],routes['E-INV1-TE1']['points'])
ck('Bomba desde tablero general',routes['E-BP1']['points'][0]==pts['TE1']['xyz'],routes['E-BP1']['points'][0])
tv=bb(bpy.data.objects['TV suspendida bajo faldon']);tops=[bb(o) for o in bpy.data.collections['02_Planta_baja'].objects if o.name.startswith('Mueble multimedia tablero')];back=min(q['min'][0] for q in tops);front=max(q['max'][0] for q in tops);top=max(q['max'][2] for q in tops)
ck('Mueble con nuevo fondo bajo faldón',abs(back-.2)<.002 and abs(front-.95)<.002 and abs(front-back-.75)<.002,{'rear_x':back,'front_x':front,'depth':front-back})
ck('TV no apoyada sobre tablero',tv['min'][2]-top>.22,{'screen_bottom':tv['min'][2],'cabinet_top':top,'vertical_gap':tv['min'][2]-top})
supports=[o.name for o in bpy.data.collections['02_Planta_baja'].objects if o.name.startswith('TV soporte rígido')]
ck('Se retira bastidor grande de TV',len(supports)==0,supports)
ck('Brazo articulado compacto de dos tramos',len([o for o in bpy.data.objects if o.name.startswith('TV31 brazo articulado')])==4,'Dos brazos a distinta altura, con dos tramos cada uno; herrajes de referencia Q')
ck('Nicho posterior abierto',not any(o.name.startswith('Mueble multimedia remate trasero') for o in bpy.data.objects),'Ventilación final según consola')
avail=38.4*.8*.8*.9-1.44;ck('Presupuesto de24h bajo hipótesis',avail>=18,{'available_conservative_ac_kwh':avail,'assumed_daily_ac_kwh':18,'not_guaranteed':'Requiere medición, estado de carga, temperatura y equipo real'})
report={'revision':31,'scope':'Comprobaciones limitadas de geometría y coherencia. No proyecto estructural, de gas o eléctrico; no garantiza autonomía ni aprueba recinto de baterías.','checks':checks,'scenes':[s.name for s in bpy.data.scenes if s.name!='Scene']}
(P/'Comprobacion_REV31.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
readme='''CABAÑA TIPO A / REVISIÓN31 / 28 NOV2026
Actualiza la propuesta con cocina a gas y reserva exterior para cilindro. Agua caliente eléctrica presupuestada; equipos reales pendientes.
Respaldo general de vivienda, no solo bomba: banco de referencia8x4.8=38.4kWh e inversor/cargador12kW propuestos. Objetivo24h condicionado a consumo máximo de estudio18kWh AC/día, carga inicial y equipo real. No garantiza encender todos los aparatos simultáneamente. No hay paneles solares.
Huella técnica total1.80x1.00 en antigua ubicación del guardado: gas0.60 y respaldo1.20 de largo. Es solo un esquema de ocupación solicitado; no aprueba proximidad gas/electricidad ni sustituye separaciones exigidas. No instalar sin aprobación de fabricantes, instalador de gas y autoridad. RB1 ocupa x0.10-1.10,y=-1.30 a-0.10. Carcasa inclinada bajo faldón. Los módulos de referencia IP20 necesitan ambiente interior seco controlado dentro de recinto aprobado por proveedor; no exposición directa. Solo módulos suman317.6kg: base independiente, suelo, encuentros con fachada, protección térmica y salida deben verificarse antes de instalar.
CL1 vuelve al extremo derecho de terraza frontal: x=5.05-6.05,y=-1.90 a-0.10; bajo faldón principal sin cubierta adicional.1.80 largo x1.00 fondo, altura trasera0.60 y frontal2.60. Puertas corredizas hacia el centro;0.20 geométricos desde giro nominal D1. Holguras, herrajes y seguridad por verificar.
GAS1 ocupa los0.60m restantes de la envolvente1.80x1.00, con recinto no comunicante y ventilación independiente en la propuesta. Esto no acredita cumplimiento de distancias ni permite instalar junto a baterías sin aprobación. Si no se aprueba, separar las ubicaciones. No se diseña ni se modela tubería de gas.
TV con brazo articulado compacto como fotografía del usuario. Placa VESA y base vertical con refuerzo local bajo faldón; se elimina por completo el bastidor grande. Seleccionar soporte por peso, VESA y alcance y verificar anclajes en estructura real, no en lámina o revestimiento. Mueble independiente1.50x0.75x0.65m. Vistas26 y27 muestran lateral y perfil.
Se mantienen ancho6.80, franja central6.00, piso alto+2.80 y cumbrera+6.80. Clóset alto alineado a gradas bajo lucarna; cocina, comedor y escritorio mantienen ajustes deREV29. Depósitos de agua bajo sofás posteriores sin cambios.
El PDF conserva detalle arquitectónico del archivo adjunto. Cotas P propuestas, G geométricas, Q por confirmar. Perfiles, cimentación, cableado, protecciones, gas, pendientes y aparatos reales requieren proyecto y validación antes de construir. Los textos previos son historial; este LEEME y datosREV31 prevalecen.
'''
(P/'LEEME_REV31.txt').write_text(readme)
for name,body in [('LEEME',readme),('REDES_COORDINACION_REV31',json.dumps(D,ensure_ascii=False,indent=2)),('COMPROBACION_REV31',json.dumps(report,ensure_ascii=False,indent=2))]:
 t=bpy.data.texts.get(name) or bpy.data.texts.new(name);t.clear();t.write(body)
for s in bpy.data.scenes:s['Revision']='31 / 28 NOV2026 / servicios en zona frontal y TV soportada'
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(B));print('VERIFICACION_REV31_OK',len(checks),flush=True)
