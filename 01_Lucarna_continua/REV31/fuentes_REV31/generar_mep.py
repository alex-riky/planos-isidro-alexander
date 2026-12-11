import fitz,json,math,io
from PIL import Image
from pathlib import Path
P=Path('/workspace/scratch/5044c8950e9d/output/revision31');D=json.loads((P/'redes_coordinacion.json').read_text());src=P.parent/'pdf/Cabana_tipo_A_plano_actualizado.pdf'
base=fitz.open(src);doc=fitz.open();W,H=1190.55,841.89
C={'E':(.92,.40,.03),'AF':(.03,.31,.9),'AC':(.88,.08,.06),'DS':(.40,.19,.07),'VS':(.52,.08,.70),'PL':(.02,.52,.30)};INK=(.10,.257,.25);GRAY=(.55,.59,.58);WHITE=(1,1,1)
S=1000/60*72/25.4;OX=100;OY=664
X=lambda x:OX+x*S;Y=lambda y:OY-y*S

def tx(p,x,y,t,z=10,col=INK):p.insert_text((x,y),t,fontsize=z,color=col)
def tb(p,r,t,z=10,col=INK):
 v=p.insert_textbox(fitz.Rect(r),t,fontsize=z,color=col,lineheight=1.22)
 if v<0:raise ValueError(('overflow',t[:50],v))
def rect(p,r,col=GRAY,fill=None,w=.6,dash=None):p.draw_rect(fitz.Rect(r),color=col,fill=fill,width=w,dashes=dash)
def ln(p,a,b,col=GRAY,w=.7,dash=None):p.draw_line(a,b,color=col,width=w,dashes=dash)
def header(id,title,subtitle):
 p=doc.new_page(width=W,height=H);rect(p,(0,0,W,88),INK,INK,0);tx(p,32,26,'CABAÑA / INSTALACIONES / REVISIÓN 31 / 28 NOV 2026',11,WHITE);tx(p,32,62,title,23,WHITE)
 tx(p,32,108,subtitle,10);ln(p,(32,800),(1158,800));tx(p,32,819,'COORDINACIÓN PRELIMINAR - NO EJECUTIVO / COTAS RELATIVAS EN METROS / P = PROPUESTO, Q = POR CONFIRMAR',9)
 tx(p,1090,819,id,10);return p

def plan(p,upper=False):
 # Exact vector background from the detailed architectural sheet.
 # Both sheets use the same world coordinates; scale1:40 ->1:60.
 arch=fitz.open(P/'Arquitectura_REV31.pdf');ratio=2/3
 dy=OY-(965.551 if upper else 915.551)*ratio
 clip=fitz.Rect(65,150,720,1120)
 target=fitz.Rect(clip.x0*ratio,clip.y0*ratio+dy,clip.x1*ratio,clip.y1*ratio+dy)
 p.show_pdf_page(target,arch,1 if upper else 0,clip=clip)
 tx(p,80,784,'Base vectorial detallada1:60 en A3 al100%. No medir en pantalla.',8)

def plot_routes(p,systems,level=None):
 for r in D['routes']:
  if r['system'] not in systems or (level is not None and r.get('level',0)!=level):continue
  pts=[(X(q[0]),Y(q[1])) for q in r['points']]
  for a,b in zip(pts,pts[1:]):
   if a!=b:ln(p,a,b,C[r['system']],1.15,'[3 2]' if r['system']=='VS' else None)
 for q in D['points']:
  if q['id'] in ['TQI','TQD']:continue
  if q['system'] not in systems or (level is not None and q.get('level',0)!=level):continue
  x,y=X(q['xyz'][0]),Y(q['xyz'][1]);p.draw_circle((x,y),2.8,color=C[q['system']],fill=WHITE,width=1)
  dx=5 if q['xyz'][0]<4 else -25;dy=-5 if q['id'][-1:] not in ['2','4'] else 12
  if q['id'] in {'V1':(10,18),'F3':(-28,-8),'AP0':(8,8),'CA1':(0,-14),'F4':(8,-6),'PT1':(6,18)}:dx,dy={'V1':(10,18),'F3':(-28,-8),'AP0':(8,8),'CA1':(0,-14),'F4':(8,-6),'PT1':(6,18)}[q['id']]
  tx(p,x+dx,y+dy,q['id'],8,C[q['system']])

def panel(p,title,text,y=150):
 tx(p,635,y,title,14);tb(p,(635,y+17,1150,y+150),text,11)
def rows(p,data,y=350,width=515,col1=160,z=10):
 for i,(a,b) in enumerate(data):
  h=48 if len(b)<125 else 64
  rect(p,(630,y,1156,y+h),(.9,.93,.92),(.95,.97,.96) if i%2==0 else WHITE,.4)
  tb(p,(640,y+8,630+col1,y+h-3),a,z);tb(p,(640+col1,y+8,1146,y+h-3),b,z);y+=h
 return y
# MEP1 electrical floor0
p=header('IE-01','Electricidad / planta baja','Canalizaciones y puntos propuestos. Conductores, protecciones, carga y tension: Q.');plan(p);plot_routes(p,['E'],0)
panel(p,'CIRCUITOS Y PUNTOS','Naranja: reserva de canalización, no calibre del conductor. L = luminaria; T = toma; S = interruptor; EQ = equipo; TE1 = tablero; PT1 = tierra por diseñar. Las líneas comparten trazos de servicio; no representan el conexionado conductor a conductor.')
rows(p,[('C1','Iluminación. Dormitorio: S2 y S2B three-way controlan L4; ver IE-03. Resto del control por confirmar.'),('C2','Tomas generales, TV y escritorio.'),('C3 / C4','Encimera de cocina / frío bajo encimera, separados como reservas.'),('C5 / C6','Cocina a gas: alimentación auxiliar Q. Lavadora y posible secado: carga real por calcular.'),('C7 a C10','Calentador eléctrico / baño / cortinas / BP1 posterior. C1-C10 bajo respaldo general de INV1/BAT1. Ver IE-04.')],y=335)
tb(p,(635,635,1150,770),'TE1: x4.90, y0.35, z1.40. Comprobar espacio de operación, acceso y montaje definitivo.\nPT1: ubicación de estudio exterior; electrodo, resistencia y unión equipotencial de estructura metálica por diseñar.\nNo perforar ni usar perfiles metálicos como canalización sin solución profesional. Tomas de zonas húmedas/exteriores: protección contra choque y grado ambiental por especificar.',11)
# MEP2 upper
p=header('IE-02','Electricidad / planta alta y control','Piso alto +2.80 m. No hay nuevas instalaciones sanitarias arriba.');plan(p,True);plot_routes(p,['E'],1)
panel(p,'ESTUDIO, INVITADOS Y BALCÓN','Se conserva la distribución arquitectónica. Las derivaciones suben por reserva x3.90, y4.70 hacia nivel z5.00; deben coordinarse con viga, piso y barandal antes de fijar la canalización.')
rows(p,[(q['id'],q['description']+f" / z={q['xyz'][2]:.2f}") for q in D['points'] if q['system']=='E' and q.get('level')==1],y=325)
tb(p,(635,650,1150,780),'S4 y S5: control de iluminación de escalera desde ambos niveles, solución de conmutación Q.\nRutas de alimentación y control se muestran para reservar pasos; el esquema funcional y sus conductores deben completarse con el proyecto eléctrico.',11)
# MEP3 water
p=header('IH-01','Agua potable / fría y caliente','Azul: agua fría. Rojo: agua caliente. DN propuestos; presión, caudal y materiales por comprobar.');plan(p);plot_routes(p,['AF','AC'])
panel(p,'ENTRADA, LLAVE Y DISTRIBUCIÓN','AP0 alimenta por separado TQ-I y TQ-D: dos reservas de500L P bajo piso, debajo de sofás posteriores. El colector con llaves alimenta BP1; AF0 sale de la bomba a V1. No hay retorno presurizado a la acometida. Equipos, capacidad útil y detalles de válvulas Q.')
rows(p,[('AP0 / V1','Entrada (6.70,5.90,-0.34); llave general (5.45,5.90,+0.40). Acometida y presión reales Q.'),('AF0 / TQ-I / TQ-D','AF0 desde BP1 posterior. Entradas y colector equilibrado de reservas; diámetros Q por demanda y pérdidas.'),('F1 / F3 / F4','Fregadero, lavabo y tina/ducha: fría y caliente. Llaves de servicio antes de cada aparato.'),('F2 / F5','WC y lavadora: fría. Otras conexiones dependen de la ficha del equipo.'),('BP1 / C10','BP1 posterior dentro del respaldo general. Succión, cebado, arranque y autonomía por calcular; ver IE-04.'),('CA1','Reserva de calentador (6.40,6.20,+0.80). Tipo, capacidad, potencia, válvulas y descarga de seguridad Q.')],y=320)
tb(p,(635,665,1150,780),'Rutas de estudio: fría z=-0.34; caliente z=-0.29 bajo piso. Esas cotas no sustituyen espesores ni separaciones reglamentarias. Proteger del calor, heladas si aplica, golpes y contaminación; comprobar accesibilidad y prueba de presión antes de cerrar.',11)
# MEP4 sanitary
p=header('IS-01','Drenaje sanitario y ventilación','Café: sanitario. Morado discontinuo: ventilación. Pendiente y profundidad de estudio, no nivelación de obra.');plan(p);plot_routes(p,['DS','VS'])
panel(p,'COLECTOR Y REGISTRO EXTERIOR','DS0 conduce cocina y aparatos al registro R1, desplazado fuera de la terraza y del gabinete posterior derecho. Se adopta 2% únicamente para coordinar geometría. La cota de salida R1=-0.834 m no fue medida: se debe levantar el terreno y el receptor antes de excavar.')
rows(p,[('DS0 / D2','Colector y WC: DN100 P/Q. Dimensionar por carga sanitaria y norma aplicable.'),('D1/D3/D4/D5','Fregadero, lavabo, tina y lavadora: DN50 P/Q. Sifones y longitudes de brazo por verificar.'),('VS0','Reserva de ventilación principal DN50 P/Q en (5.35,7.80), terminal z5.90 propuesta.'),('R1','Registro (5.40,10.40,-0.834). Acceso, tapa, profundidad y dimensiones Q.'),('Salida DS-SAL','Reserva al exterior: red municipal o tratamiento particular por definir. No se diseña fosa ni infiltración sin suelo/datos.')],y=320)
tb(p,(635,665,1150,780),'El modelo marca los recorridos; no es despiece de codos ni detalle de sifones. Conexiones, registros de limpieza, pendientes continuas y terminales de ventilación deben comprobarse. Mantener el sistema pluvial separado.',11)
# MEP5 pluvial
S=1000/60*72/25.4
p=header('IP-01','Drenaje pluvial / cubiertas y terreno','Verde: captación y conducción de lluvia, independiente del sanitario. Secciones y destino final Q.');plan(p);plot_routes(p,['PL'])
panel(p,'CAPTACIÓN EN LA CABAÑA TIPO A','Como los faldones llegan cerca del piso, se reservan canales superficiales al pie de ambos lados. Se propone un canal en la lucarna y una bajante exterior. No se mezcla lluvia con aguas sanitarias.')
rows(p,[('P1 / P2','Canales laterales en x=-0.60 y x=6.60, desde y=-2.05 hasta y=9.85. Pendiente del terreno y sección por diseñar.'),('P3','Reserva de canal/bajante de lucarna. Revisar encuentros con ventanas y estructura.'),('RP1 / RP2','Salidas de estudio en y10.50. Cota, capacidad y receptor Q.'),('Cubiertas','La terraza frontal y la posterior están cubiertas; la lucarna termina en la fachada posterior.'),('Cálculo pendiente','Intensidad de lluvia local, área efectiva, caudal, erosión, rebose y destino autorizado.')],y=320)
tb(p,(635,660,1150,780),'No conectar a suelo, barranco o red sin comprobar condiciones y autorización. Las cotas verdes son reservas de coordinación: no constituyen un diseño de infiltración ni de drenaje del terreno.',11)
# MEP6 functional circuit and site requirements
p=header('IC-01','Coordinación / cálculos y datos para ejecución','Recorridos modelados con coordenadas. Las dimensiones finales requieren comprobación de servicios y estructura.')
# one-line schematic, explicitly functional (not conductor schedule)
tx(p,48,150,'ESQUEMA FUNCIONAL ELÉCTRICO / SIN CALIBRES NI AMPERAJES',13)
rect(p,(48,175,250,225),INK);tb(p,(60,190,230,220),'Red / INV1 + BAT1 Q',11)
rect(p,(300,175,475,225),INK);tb(p,(310,190,465,220),'General + tablero TE1 Q',11)
ln(p,(250,200),(300,200),C['E'],1.5)
for i,c in enumerate(['C1 Luz','C2 Tomas','C3 Cocina','C4 Frío','C5 Cocción','C6 Lavado','C7 Calentador','C8 Baño','C9 Cortinas','C10 -> IE-04']):
 yy=260+i*43;ln(p,(388,225),(388,yy+12),C['E'],1);ln(p,(388,yy+12),(430,yy+12),C['E'],1);rect(p,(430,yy,575,yy+28),C['E']);tx(p,440,yy+18,c,10)
tb(p,(45,690,575,780),'Todos los interruptores, diferenciales, protecciones contra sobretensión, alimentadores y conductores quedan Q. No energizar una instalación a partir de este esquema funcional.',11)
rows(p,[('Electricidad','Confirmar distribuidor, tensión/fases, cargas reales, demanda, cortocircuito, selectividad, caída de tensión y tierra.'),('Agua','Confirmar origen, presión estática/dinámica, caudal, almacenamiento, calentador y equipos.'),('Sanitario','Levantar nivel de salida, red disponible o solución de tratamiento, cota de registro y suelo.'),('Coordinación','Comprobar pasos bajo piso, estructura, accesorios, aislamientos y acceso a mantenimiento. No se ha certificado ausencia de choques.')],y=150)
tx(p,635,440,'REFERENCIAS CONSULTADAS / ALCANCE',13)
refs=[('CNEE - NTSD: acometida y servicio de distribución','https://cnee.gob.gt/wp-content/uploads/2025/11/03_NTSD.pdf'),('ICC - IPC: drenaje sanitario, referencia técnica general','https://codes.iccsafe.org/content/IPC2021P1/chapter-7-sanitary-drainage'),('ICC - IPC: ventilación, referencia técnica general','https://codes.iccsafe.org/content/IPC2025V2.0/chapter-9-vents')]
y=465
for label,url in refs:
 tx(p,635,y,label,10,C['AF']);p.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(630,y-12,1150,y+3),'uri':url});y+=28
tb(p,(635,560,1150,640),'Las referencias ICC no se presentan como normativa adoptada en San José Chacayá. La autoridad local y el profesional responsable deben definir requisitos aplicables. Las NTSD regulan el servicio de distribución, no sustituyen el proyecto interior.',11)
tb(p,(635,665,1150,785),'Archivo redes_coordinacion.json: posiciones x,y,z y recorridos del mismo modelo 3D. Radio de canalización eléctrica y marcas de equipo son representaciones gráficas; no equivalen a sección de cable, acometida ni producto seleccionado.',11)
# Five model views from the exact same network data.
for n,title,fn,legend in [('IM-01','Modelo 3D / electricidad','vistas/MEP01_Electricidad.png','Naranja: canalizaciones y puntos. Espesor ampliado para lectura; no representa cada conductor.'),('IM-02','Modelo 3D / agua fría y caliente','vistas/MEP02_Agua.png','Azul: fría. Rojo: caliente. Grosor gráfico ampliado; no es diámetro de obra.'),('IM-03','Modelo 3D / sanitario y ventilación','vistas/MEP03_Sanitario.png','Café: desagües. Morado: ventilación. Grosor ampliado y cotas de salida hipotéticas.'),('IM-04','Modelo 3D / drenaje pluvial','vistas/MEP04_Pluvial.png','Verde: canales y bajante. Grosor ampliado para lectura; receptor y dimensionamiento Q.'),('IM-05','Modelo 3D / redes coordinadas','vistas/MEP05_Coordinadas.png','Arquitectura en líneas grises. Espesores gráficos ampliados. No certifica ausencia de interferencias.')]:
 p=header(n,title,legend);im=Image.open(P/fn).convert('RGB');bio=io.BytesIO();im.save(bio,'JPEG',quality=93,subsampling=0)
 p.insert_image(fitz.Rect(32,125,1158,780),stream=bio.getvalue(),keep_proportion=True)
assert len(doc)==11

out=P/'Planos_instalaciones_rev31.pdf';doc.save(out,garbage=4,deflate=True);print(out,len(doc))
