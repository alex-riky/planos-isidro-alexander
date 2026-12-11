from pathlib import Path
import fitz,json,io
from PIL import Image
R=Path('/workspace/scratch/5044c8950e9d');P=R/'output/revision31';D=fitz.open();W,H=1190.55,841.89;T=(.09,.25,.25);G=(.43,.49,.49);B=(.10,.40,.66);O=(.78,.33,.06)
def tx(p,x,y,s,z=12,c=T):p.insert_text((x,y),s,fontsize=z,color=c)
def tb(p,r,s,z=12,c=T):
 v=p.insert_textbox(fitz.Rect(r),s,fontsize=z,color=c,lineheight=1.20)
 if v<0:raise ValueError(('Desborde',s[:70],v))
def head(id,title,sub):
 p=D.new_page(width=W,height=H);p.draw_rect((0,0,W,90),color=T,fill=T);tx(p,32,27,'CABAÑA / REVISIÓN31 / 28 NOV2026',11,(1,1,1));tx(p,32,65,title,25,(1,1,1));tx(p,32,114,sub,11)
 p.draw_line((32,790),(1158,790),color=G,width=.6);tx(p,32,812,'Propuesta de ubicación y predimensionamiento / Aparatos, equipos, instalación y estructura por verificar.',10);tx(p,1070,812,id,10);return p
def img(p,n,r):
 im=Image.open(P/'vistas'/(n+'.png')).convert('RGB');b=io.BytesIO();im.save(b,'JPEG',quality=94,subsampling=0);p.insert_image(fitz.Rect(r),stream=b.getvalue(),keep_proportion=True)
def rows(p,data,x=650,y=160,w=500,h=75):
 for i,(a,b) in enumerate(data):
  p.draw_rect((x,y,x+w,y+h),color=(.86,.90,.89),fill=(.95,.97,.96) if i%2==0 else (1,1,1),width=.4)
  tb(p,(x+10,y+9,x+150,y+h-5),a,11);tb(p,(x+160,y+9,x+w-10,y+h-5),b,11);y+=h
def box(p,r,text):p.draw_rect(r,color=T,width=1);tb(p,(r[0]+10,r[1]+12,r[2]-10,r[3]-8),text,12)
def arrow(p,a,b,c=O):
 p.draw_line(a,b,color=c,width=1.5);dx,dy=b[0]-a[0],b[1]-a[1];n=(dx*dx+dy*dy)**.5
 for sg in [-1,1]:p.draw_line(b,(b[0]-8*dx/n+sg*4*dy/n,b[1]-8*dy/n-sg*4*dx/n),color=c,width=1.5)

p=head('IE-04','Respaldo general de la cabaña: objetivo24 horas','Estudio de ocupación: gas y electricidad juntos NO APROBADOS. Autonomía y equipos pendientes de validación.')
box(p,(45,165,275,255),'RED ELÉCTRICA\nMedición y protección\nServicio y potencia Q')
box(p,(360,165,695,270),'INV1 / PROPUESTA12kW\nInversor/cargador con transferencia\nAislamiento seguro de la red')
box(p,(820,165,1140,270),'TE1 / TABLERO DE VIVIENDA\nCircuitos C1-C10 respaldados\nPotencia y energía limitadas al sistema')
arrow(p,(275,210),(360,210));arrow(p,(695,210),(820,210))
box(p,(375,355,680,435),'BAT1 / BANCO PROPUESTO\n8 módulos de4.8=38.4kWh nominales\nProtección DC y BMS compatibles')
arrow(p,(500,355),(500,270),B);arrow(p,(560,270),(560,355),B)
rows(p,[('Con red','Suministro normal a la vivienda y recarga limitada a capacidad de acometida.'),('Sin red','INV1 alimenta todo TE1 desde batería, dentro de potencia continua y arranque disponibles.'),('Al volver la red','Retorno automático y recarga. Tiempo de recuperación depende de servicio, cargador y cargas activas.'),('Límite real','Respaldar todos los circuitos no significa poder encender todos los aparatos simultáneamente ni autonomía ilimitada.')],x=45,y=480,w=1095,h=55)
tb(p,(45,720,1140,778),'12kW es una potencia continua de estudio, no un equipo elegido. Verificar120/240V, frecuencia, fases, altitud, temperatura, arranque de motores, potencia del calentador, protecciones y transferencia antes de seleccionar equipos. No hay paneles solares.',11)

p=head('IE-05','RB1: banco visible y acceso de mantenimiento','Recinto técnico frontal izquierdo; el pequeño gabinete interior de la revisión anterior se elimina.')
img(p,'22_Respaldo_vivienda',(20,140,630,730))
rows(p,[('Ubicación','Eléctrico: x0.10-1.10; y=-1.30 a-0.10. Gas: y=-1.90 a-1.30. Base independiente, fuera de dormitorios, circulación interior y cámaras de agua.'),('Recinto propuesto','Envolvente total1.80x1.00; eléctrico1.20 y gas0.60 de largo, con accesos y ventilación independientes. Dimensiones de estudio: separaciones y envolvente deben aprobarse con equipos reales.'),('Banco modelado','Ocho módulos. Referencia geométrica US5000:442x420x161mm y4.8kWh cada uno. No es compra ni selección definitiva.'),('Carga sobre base','Solo los módulos de referencia suman317.6kg. Añadir inversor, rack y recinto; dimensionar base y suelo por separado.'),('Ambiente necesario','Módulos de referencia IP20: ambiente seco, sin condensación. No se pueden instalar expuestos a lluvia dentro de una caja improvisada.'),('Servicio y pluvial','División solo geométrica. Deben aprobar fabricantes e instalador de gas la proximidad, ventilaciones, barrera, protección de fachada y salida. CL1 pasa al extremo derecho de la terraza frontal bajo el faldón.')],x=650,y=145,w=500,h=91)
tb(p,(650,714,1140,778),'La vista retira puertas para mostrar batería e inversor. El recinto exterior debe resolver condiciones interiores de operación y ser compatible con el fabricante. Acceso de mantenimiento desde fuera de la vivienda.',10.5)

p=head('IE-06','Cálculo preliminar de autonomía de24 horas','Hipótesis para revisar; no son consumos medidos ni una garantía. Se parte de batería cargada al inicio del apagón.')
loads=[('Refrigeradora eficiente',.100,12),('Iluminación LED',.072,6),('Internet y router',.020,24),('Televisión',.100,5),('PlayStation',.220,3),('Computadoras',.130,5),('Bomba de agua',.750,.60),('Lavadora sin secado térmico',.500,1),('Microondas',1.20,.25),('Cortinas',.120,.10),('Otros y cargadores',.200,5)]
x0,y0=40,150;cw=[290,95,95,150];headers=['Carga de estudio','kW','h/día','kWh/día']
for i,h in enumerate(headers):tx(p,x0+sum(cw[:i])+8,y0+20,h,11)
y=y0+33;subtotal=0
for i,(name,kw,hrs) in enumerate(loads):
 e=kw*hrs;subtotal+=e;p.draw_rect((x0,y,x0+630,y+32),color=(.9,.93,.92),fill=(.96,.98,.97) if i%2==0 else (1,1,1),width=.3)
 for j,t in enumerate([name,f'{kw:.3f}',f'{hrs:g}',f'{e:.3f}']):tx(p,x0+sum(cw[:j])+8,y+21,t,10.5)
 y+=32
tx(p,48,y+22,'Agua caliente eléctrica: presupuesto adicional',10.5);tx(p,528,y+22,'8.000',10.5);y+=45
base=subtotal+8;design=base*1.25
tx(p,48,y+15,f'Subtotal de cargas: {base:.3f}kWh/día',12);tx(p,48,y+42,f'Con25% de margen: {design:.3f}; se adopta18.00kWh AC/día',12)
rows(p,[('Banco nominal','8 x4.8=38.4kWh.'),('Ventana SOC','Se presupone uso del80% de la capacidad.'),('Reserva por edad','Factor de capacidad80%, hipótesis de diseño; no promesa de vida útil.'),('Conversión','Eficiencia supuesta90%. Consumo propio supuesto60W x24h=1.44kWh.'),('Energía conservadora','38.4 x0.80 x0.80 x0.90 -1.44 =20.678kWh AC.'),('Objetivo diario','18.00kWh AC presupuestados; margen energético aproximado2.68kWh bajo estas hipótesis.')],x=710,y=160,w=440,h=79)
tb(p,(45,693,1145,777),'El presupuesto de agua caliente se verifica con uso real de ducha/tina y potencia de calentador. No incluye aire acondicionado ni secado resistivo: si se usan, deben sumarse. El respaldo general puede alimentarlos dentro de su capacidad, pero esta tabla no garantiza24h con esos consumos adicionales. Temperatura, carga inicial, envejecimiento y ajustes cambian el resultado.',11)
data={'revision':31,'hypotheses':loads,'other_hot_water_kwh_day':8,'subtotal_ac_kwh_day':base,'contingency_factor':1.25,'computed_design_ac_kwh_day':design,'adopted_design_ac_kwh_day':18,'nominal_battery_kwh':38.4,'soc_window':.8,'aging_factor':.8,'inverter_efficiency':.9,'inverter_idle_equivalent_kwh_day':1.44,'conservative_available_ac_kwh':20.6784,'margin_to_adopted_kwh':2.6784,'status':'Hipótesis a validar con inventario y medición; no garantía de24h'}
(P/'Predimensionamiento_respaldo_REV31.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))

p=head('IG-01','Reserva para cilindro de gas y ubicación de servicios','Cocina a gas únicamente. Huella1.80x1.00 con gas0.60 y eléctrico1.20. Esta ubicación conjunta requiere aprobación; CL1 al extremo derecho de la terraza frontal.')
img(p,'28_Gas_ubicacion',(20,140,620,640))
K=1000/100*72/25.4;X=lambda x:765+x*K;Y=lambda y:575-y*K
def planbox(a,b,c,d,col,fill=None):p.draw_rect(fitz.Rect(X(a),Y(d),X(b),Y(c)),color=col,fill=fill,width=.9)
planbox(-.4,6.4,-2.05,9.85,G,(.96,.97,.96));planbox(-.4,6.4,0,8,T,None)
planbox(.1,1.1,-1.3,-.1,B,(.80,.89,.96));planbox(.1,1.1,-1.9,-1.3,O,(.95,.84,.70));planbox(5.05,6.05,-1.9,-.1,T,(.90,.82,.70))
planbox(1.5,4.5,8,9.8,T,(.94,.91,.85));planbox(.4,1.45,8.05,9.75,G);planbox(4.55,5.6,8.05,9.75,G)
tx(p,X(.6),Y(5),'CABAÑA6.80 x8.00',10);tx(p,X(.1),Y(-2.3),'RB1',10,B);tx(p,X(.1),Y(-2.9),'GAS1',9,O);tx(p,X(5.05),Y(-2.3),'CL1',10)
tx(p,660,205,'UBICACIÓN1:100 EN A3 / SIN NIVELACIÓN DE TERRENO',11)
tb(p,(650,665,1145,777),'GAS1: compartimento0.60 de largo x1.00 fondo, dentro de la envolvente1.80x1.00. NO ES UBICACIÓN APROBADA: una división de espacio no acredita las separaciones exigidas respecto al equipo eléctrico. Cilindro vertical, acceso a válvula y gabinete ventilado; tamaño real Q. Se muestra sin tubería ni regulador elegidos. Instalador debe verificar distancias a huecos, equipos, calor, drenajes y normativa.',11)
tb(p,(45,676,615,777),'Propuesta espacial pedida por el usuario: no ejecutar la cercanía de gas y baterías sin aprobación de instalador, fabricantes y autoridad. Se muestran recintos independientes; la pared dibujada no acredita resistencia al fuego, estanqueidad, distancias ni ventilación reglamentaria. Si no se aprueba, habrá que separarlos de ubicación.',11)

for p in D:
 if 'IE-05' in p.get_text():p.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(650,700,1145,778),'uri':'https://en.pylontech.com.cn/products/c23/134.html'})
 if 'IG-01' in p.get_text():p.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(45,676,615,777),'uri':'https://tropigasgt.com/otros/'})
D.save(P/'Respaldo_vivienda_y_gas_REV31.pdf',garbage=4,deflate=True)
D=fitz.open()
p=head('A-TV01','TV con brazo articulado: vista lateral','El soporte se muestra visible y el mueble entra parcialmente bajo el faldón; son elementos independientes.')
img(p,'26_TV_lateral',(20,135,780,755))
rows(p,[('Brazo compacto','Brazo articulado compacto tipo VESA, similar a la foto. Base vertical con refuerzo local conectado a la estructura del faldón.'),('Independencia','Brazo sobre base vertical reforzada bajo el faldón; no carga el mueble ni la lámina de cubierta.'),('Mueble bajo','1.50 largo x0.75 fondo x0.65 alto; consola, libros y dos gavetas para controles.'),('Bajo el faldón','Se extiende hacia x0.20; frente x0.95. Altura geométrica de cubierta atrás1.20; separación a tablero0.55 antes de acabados.'),('Antes de fabricar','Seleccionar brazo por peso, tamaño VESA y alcance. Comprobar anclaje y refuerzo local con el soporte y la TV reales.')],x=800,y=160,w=350,h=106)
p=head('A-TV02','Perfil lateral de TV, soporte y mueble','Brazo articulado compacto de referencia; se elimina el bastidor grande. Anclajes y refuerzo local por verificar.')
img(p,'27_TV_perfil',(25,135,820,755))
rows(p,[('Pantalla de reserva','0.95 x0.54m; centro+1.15 sobre piso. Comprobar visión desde sofá y equipo final.'),('Separación al mueble','Borde inferior de pantalla+0.88; tablero+0.65:0.23m geométricos. El soporte conserva su independencia.'),('Nicho y cables','Consola con frente abierto. Espacio real de ventilación y conectores según modelo; cables sujetos y registrables.'),('Uso del espacio','La parte posterior aprovecha la zona baja. Las gavetas se abren hacia sala; no usar esa zona para paso de pie.')],x=840,y=180,w=310,h=120)
D.save(P/'TV_soporte_y_mueble_REV31.pdf',garbage=4,deflate=True)
print('RESPALDO4_TV2_PAGINAS',round(base,3),round(design,3))
