import fitz,math
from pathlib import Path
R=Path('/workspace/scratch/5044c8950e9d');P=R/'output/revision31'
src=fitz.open(R/'upload/Cabana_tipo_A_revision_16_lectura_planta_alta(2).pdf');D=fitz.open();D.insert_pdf(src,from_page=0,to_page=6)
T=(.098,.247,.251);G=(.46,.51,.50);B=(.12,.40,.63);O=(.72,.34,.12);GREEN=(.05,.48,.42);BEIGE=(.933,.902,.843);WHITE=(1,1,1);S=1000/40*72/25.4
def tx(p,x,y,s,z=11,c=T,rot=0):p.insert_text((x,y),s,fontsize=z,color=c,rotate=rot)
def tb(p,r,s,z=12,c=T):
 v=p.insert_textbox(fitz.Rect(r),s,fontsize=z,color=c,lineheight=1.22)
 if v<0:raise ValueError(('Desborde',s[:65],v))
def ln(p,a,b,c=T,w=1,d=None):p.draw_line(a,b,color=c,width=w,dashes=d)
def rr(p,r,c=T,f=None,w=1,d=None):p.draw_rect(fitz.Rect(r),color=c,fill=f,width=w,dashes=d)
def erase(p,r,f=WHITE):
 p.add_redact_annot(fitz.Rect(r),fill=f);p.apply_redactions(images=0,graphics=0);rr(p,r,f,f,0)
def dim(p,a,b,s,vertical=False,z=10,c=G):
 ln(p,a,b,c,.65)
 for x,y in [a,b]:
  if vertical:ln(p,(x-4,y),(x+4,y),c,.65)
  else:ln(p,(x,y-4),(x,y+4),c,.65)
 if vertical:tx(p,a[0]-8,(a[1]+b[1])/2+18,s,z,c,90)
 else:tx(p,(a[0]+b[0])/2-len(s)*z*.25,a[1]-8,s,z,c)
def arrow(p,a,b,c=GREEN,w=1.5):
 ln(p,a,b,c,w);dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy)
 for sg in [-1,1]:ln(p,b,(b[0]-8*dx/n+sg*4*dy/n,b[1]-8*dy/n-sg*4*dx/n),c,w)
def arc(p,c,r,a,b,col=G,w=.65,d=None):
 pts=[(c[0]+r*math.cos(t),c[1]+r*math.sin(t)) for t in [a+(b-a)*i/24 for i in range(25)]]
 for p1,p2 in zip(pts,pts[1:]):ln(p,p1,p2,col,w,d)
def rows(p,data,y=230,x=740,w=890,h=76):
 for i,(a,b) in enumerate(data):
  rr(p,(x,y,x+w,y+h),(.88,.92,.90),(.95,.97,.96) if i%2==0 else WHITE,.4)
  tb(p,(x+12,y+11,x+231,y+h-6),a,12);tb(p,(x+247,y+11,x+w-13,y+h-6),b,11.5);y+=h
 return y
def right(p,title,body,data,foot='',h=76):
 erase(p,(730,150,1640,1120));tx(p,740,176,title,15,GREEN);tb(p,(740,193,1630,254),body,12)
 y=rows(p,data,y=270,h=h)
 if foot:tb(p,(740,y+22,1630,1110),foot,12,c=O)
def header(p,i,subtitle=None):
 erase(p,(35,17,1645,49),T);tx(p,45,34,'SAN JOSÉ CHACAYÁ / CABAÑA ALPINA TIPO A / REVISIÓN 31',12,WHITE)
 if subtitle:
  erase(p,(42,107,1640,142));tx(p,45,126,subtitle,12)
 erase(p,(1430,1144,1650,1174));tx(p,1440,1162,f'A-{i:02d} / REV31 / A2',9,G)
def mapxy(ox=150,oy=915.551,sc=S):return lambda x:ox+x*sc,lambda y:oy-y*sc
def boxxy(p,X,Y,a,b,c,d,col=T,fill=None,w=.8,dash=None):rr(p,(X(a),Y(d),X(b),Y(c)),col,fill,w,dash)
def closet(p,X,Y,a,b,c,d,label='CLÓSET'):
 boxxy(p,X,Y,a,b,c,d,T,(.85,.78,.64));ln(p,(X(a-.035),Y(c+.02)),(X(a-.035),Y(d-.02)),T,1.6)
 ln(p,(X(a+.03),Y((c+d)/2)),(X(a+.03),Y(d-.06)),T,.8);ln(p,(X(a+.10),Y(c+.06)),(X(a+.10),Y((c+d)/2)),T,.8)
 tx(p,X((a+b)/2)-14,Y((c+d)/2),label,9)
def bed(p,X,Y,a,b,c,d,side='top',label='CAMA'):
 boxxy(p,X,Y,a,b,c,d,T,(.98,.97,.94));boxxy(p,X,Y,a+.04,b-.04,c+.04,d-.04,G,None,.6)
 if side=='right':
  for yy in [c+.07,c+.49]:boxxy(p,X,Y,b-.47,b-.08,yy,yy+.30,G,WHITE,.6)
  boxxy(p,X,Y,a+.07,b-.55,c+.04,d-.04,G,(.75,.84,.79),.6)
 else:
  for aa in [a+.10,a+.74]:boxxy(p,X,Y,aa,aa+.52,c+.09,c+.36,G,WHITE,.6)
 tx(p,X(a+.15),Y((c+d)/2),label,9)
def sofabays(p,X,Y):
 for xx in [.4,4.55]:
  boxxy(p,X,Y,xx,xx+1.05,8.05,9.75,T,(.80,.86,.83))
  boxxy(p,X,Y,xx+.25,xx+.95,8.12,9.68,G,(.64,.75,.71),.6)
  for yy in [8.62,9.15]:ln(p,(X(xx+.25),Y(yy)),(X(xx+.95),Y(yy)),G,.5)
  tx(p,X(xx+.40),Y(8.30),'SOFÁ / TQ',8,rot=90)

# A01: preserve original dimensions, sanitary symbols, door arcs, hatching,
# furniture details and circulation; edit only affected geometry and notes.
p=D[0];header(p,1,'Planta 1:40 en A2 al 100 %. Base 6.80 x 8.00 m; cotas parciales del núcleo y ampliación diferenciadas.');X,Y=mapxy()
for a,b in [(-.4,0),(6,6.4)]:boxxy(p,X,Y,a,b,0,8,B,(.88,.94,.97),.8)
tx(p,X(-.27),Y(2.2),'FRANJA BAJA +0.40 P',8,B,90);tx(p,X(6.28),Y(2.2),'FRANJA BAJA +0.40 P',8,B,90)
# Rebuild only the porch, with CL1 in its current exterior position.
erase(p,(X(-.4)-2,Y(0)+2,X(6.4)+2,Y(-2)+4),BEIGE)
boxxy(p,X,Y,-.4,6.4,-2,0,T,BEIGE);boxxy(p,X,Y,.1,1.1,-1.9,-.1,O,(.85,.75,.59));tx(p,X(.6),Y(-1.68),'CL1 1.80 x 1.00',9,rot=90)
dim(p,(X(.1),Y(-1.9)+18),(X(1.1),Y(-1.9)+18),'1.00 P',z=9)
tx(p,X(2.4),Y(-1.55),'TERRAZA FRONTAL 6.80 x 2.00 P',10)
# Exterior swing keeps RB1 and the sofa out of D1's swept area.
ln(p,(X(4.85),Y(0)),(X(4.85),Y(-.9)),T,1.1);arc(p,(X(4.85),Y(0)),.9*S,math.pi/2,math.pi,O,.75,'[3 2]')
tx(p,X(3.6),Y(-1.15),'D1 / abre a terraza P',8,O)
erase(p,(X(3.75),Y(1.5),X(5.5),Y(.02)))
boxxy(p,X,Y,3.55,4.4,.85,2.7,T,(.88,.88,.81));boxxy(p,X,Y,4.25,4.4,.85,2.7,T,None,.5)
for yy in [1.45,2.05]:ln(p,(X(3.55),Y(yy)),(X(4.25),Y(yy)),G,.5)
boxxy(p,X,Y,4.75,5.45,.65,1.25,T,(.77,.82,.82));tx(p,X(4.88),Y(.92),'RB1',9)
erase(p,(X(.73),Y(4.84),X(1.45),Y(2.36)))
for i,lab in enumerate(['C1 FRÍO','C2 FREG.','C3 PREP.','C4 COCC.']):
 a=2.4+i*.6;boxxy(p,X,Y,.6,1.2,a,a+.6,B,(.83,.91,.89));tx(p,X(.66),Y(a+.32),lab,7.8)
 if i==1:boxxy(p,X,Y,.73,1.07,a+.13,a+.47,B,None,.6)
 if i==3:
  for xx in [.78,1.02]:
   for yy in [a+.18,a+.42]:p.draw_circle((X(xx),Y(yy)),.055*S,color=T,width=.4)
erase(p,(X(2.31),Y(4.52),X(3.76),Y(2.27)))
boxxy(p,X,Y,2.415,3.665,2.75,3.55,T,BEIGE)
for yy in [2.43,3.87]:
 boxxy(p,X,Y,2.79,3.29,yy-.25,yy+.25,T,WHITE);ln(p,(X(2.82),Y(yy-.20)),(X(3.26),Y(yy-.20)),T,.8)
tx(p,X(2.6),Y(3.16),'MESA 1.25 x 0.80',8)
erase(p,(X(1.42),Y(2.39),X(1.73),Y(1.13)))
erase(p,(X(1.40),Y(1.63)-5,X(3.55),Y(1.63)+10))
boxxy(p,X,Y,.45,1.0,.85,2.35,T,BEIGE)
for yy in [1.51,1.91]:ln(p,(X(.45),Y(yy)),(X(1),Y(yy)),T,.7)
tx(p,X(.55),Y(1.1),'PS',8);tx(p,X(.55),Y(1.7),'LIB.',8);tx(p,X(.52),Y(2.12),'GAV.',8)
ln(p,(X(1.2),Y(1.125)),(X(1.2),Y(2.075)),T,5);tx(p,X(1.30),Y(1.42),'TV suspendida',8,rot=90)
dim(p,(X(1.2),Y(3.28)),(X(2.4),Y(3.28)),'1.20 P')
dim(p,(X(3.35),Y(4.12)),(X(3.35),Y(4.9)),'0.78 G',True,z=9)
# Back porch is now occupied by independent, maintainable sofa/tank bays.
erase(p,(X(-.1),Y(9.9),X(6.1),Y(8)+1))
boxxy(p,X,Y,1.5,4.5,8,9.8,T,BEIGE);sofabays(p,X,Y)
tx(p,X(1.9),Y(8.8),'TERRAZA CENTRAL',9);tx(p,X(2.0),Y(8.5),'3.00 x 1.80 P',9)
dim(p,(X(1.5),Y(9.8)-14),(X(4.5),Y(9.8)-14),'3.00 P')
dim(p,(X(-.4),Y(-2)+37),(X(6.4),Y(-2)+37),'6.80 TOTAL P')
right(p,'DISTRIBUCIÓN AJUSTADA A LA NUEVA SECCIÓN','Se conserva el dibujo detallado del PDF adjunto y se coordinan únicamente los elementos modificados. P: propuesta; R: lectura del original; G: geometría del modelo; Q: por confirmar.',[
 ('Base y franjas bajas','6.80 x 8.00 m brutos. Núcleo de referencia6.00 m y franjas de0.40 por lado. Altura en borde original x0/x6:0.80 G; no son pasillos de pie.'),
 ('Cocina y paso','Cuatro módulos de0.60; total2.40 x0.60. Se desplaza0.20 hacia el faldón: x0.60-1.20. Paso hasta mesa x2.40:1.20 P, con muebles cerrados.'),
 ('Comedor y circulación','Mesa1.25 x0.80 y sillas adelantadas0.30. Respaldo de silla posterior a tabique:0.78 G. La ocupación y extracción reales requieren plantillas de apertura.'),
 ('Sala y multimedia','TV independiente, suspendida de soporte metálico estructural por calcular. Mueble1.50 x0.75 x0.65, con nicho abierto, libros y dos gavetas; no soporta la TV.'),
 ('Dormitorio y baño','Se mantienen cama1.40 x2.00, clóset privado y baño común dentro de lucarna. Las cotas parciales del núcleo se conservan como referencia; no equivalen al ancho bruto ampliado.'),
 ('Escalera, lavado y RB1','Tramo lateral0.90 nominal; lavandería1.00 x0.70 bajo escalera. RB1 ocupa la huella anterior de CL1 en terraza frontal izquierda, con base independiente. Huella1.80x1.00 dividida en gas0.60 y respaldo1.20, no aprobada para instalar. CL1 se mueve al extremo derecho de la terraza frontal, bajo el faldón.'),
 ('Terrazas y agua','Frontal6.80 x2.00; posterior central3.00 x1.80. Depósitos bajos propuestos bajo sofás desmontables; cubierta sobre ambas terrazas. Sin tanque elevado ni solar.')],
 'Se conserva la simbología y las aperturas interiores de prueba. Las franjas bajas no se utilizan para justificar anchos libres reglamentarios. Ver A-03, A-04 e instalaciones.',h=82)

# A02: new furniture positions, drawn with the detail and dimension chains of
# the original sheet, rather than the simplified replacement diagram.
p=D[1];header(p,2,'Planta 1:40 en A2. Clóset alineado a escalera bajo lucarna; escritorio centrado con balcón y cama transversal.');erase(p,(65,155,720,1135));X,Y=mapxy(150,965.551)
boxxy(p,X,Y,-.4,6.4,0,8,G,None,.7,'[4 3]');boxxy(p,X,Y,-.4,6.4,-2,0,G,(.98,.96,.92),.6,'[4 3]')
boxxy(p,X,Y,1.5,4.55,3.9,8,T,(.97,.96,.91));boxxy(p,X,Y,4.55,5.55,5.45,8,T,(.97,.96,.91));boxxy(p,X,Y,1.5,2.05,3.9,8,B,(.88,.94,.98),.5)
boxxy(p,X,Y,1.8,4.2,8,9.5,T,BEIGE)
for xx in [1.8,4.2]:
 ln(p,(X(xx),Y(8)),(X(xx),Y(9.5)),T,2)
 for yy in [8.1,8.4,8.7,9,9.3]:ln(p,(X(xx-.035),Y(yy)),(X(xx+.035),Y(yy)),T,.6)
ln(p,(X(1.8),Y(9.5)),(X(4.2),Y(9.5)),T,2)
for aa in [(3.7,4.7,5.5,6.2),(3.7,4.7,6.2,7.88),(2.65,4.7,6.98,7.88)]:boxxy(p,X,Y,*aa,(.70,.88,.78),(.88,.96,.91),.2)
bed(p,X,Y,1.75,3.65,6,6.9,'right','0.90 x1.90 P');closet(p,X,Y,4.85,5.45,6.65,7.85,'CL')
boxxy(p,X,Y,2.30,3.90,4.05,4.75,T,(.84,.74,.60));boxxy(p,X,Y,2.78,3.42,4.23,4.29,T,None,.6)
boxxy(p,X,Y,2.75,3.45,4.83,5.53,T,(.76,.84,.78));ln(p,(X(2.75),Y(5.49)),(X(3.45),Y(5.49)),T,2)
tx(p,X(2.48),Y(4.52),'ESCRITORIO',8);tx(p,X(2.64),Y(4.27),'1.60 x0.70',8)
boxxy(p,X,Y,4.55,5.45,1.55,5.45,T,None,.9)
for i in range(16):ln(p,(X(4.55),Y(1.55+i*.26)),(X(5.45),Y(1.55+i*.26)),G,.65)
arrow(p,(X(5),Y(1.8)),(X(5),Y(5.20)),T,.9)
ln(p,(X(5.45),Y(1.55)),(X(5.45),Y(7.85)),O,.75,'[4 3]')
tx(p,X(5.72),Y(5.9),'FONDO CLÓSET = BORDE GRADAS x5.45',8,O,90)
for a,b in [(1,2.8),(3.1,4.9),(5.1,6.5)]:ln(p,(X(5.55),Y(a)),(X(5.55),Y(b)),B,3)
ln(p,(X(1.5),Y(8)),(X(2.65),Y(8)),T,2);ln(p,(X(3.55),Y(8)),(X(5.55),Y(8)),T,2)
ln(p,(X(3.6),Y(7.94)),(X(4.5),Y(7.94)),B,2);arrow(p,(X(3.65),Y(7.8)),(X(4.4),Y(7.8)),B,.7)
for a,b in zip([(5,5.9),(4.25,5.9),(4.25,7.42),(3.1,7.42)],[(4.25,5.9),(4.25,7.42),(3.1,7.42),(3.1,8.75)]):arrow(p,(X(a[0]),Y(a[1])),(X(b[0]),Y(b[1])))
for a,b,c,d in [(.6,1.2,2.4,3.9),(2.415,3.665,2.75,3.55),(3.55,4.4,.85,2.7),(.45,1,.85,2.35),(4.75,5.45,.65,1.25)]:boxxy(p,X,Y,a,b,c,d,G,None,.55,'[3 2]')
boxxy(p,X,Y,.1,1.1,-1.9,-.1,O,(.85,.75,.59));sofabays(p,X,Y)
for x,y,label in [(2,2.5,'DOBLE ALTURA'),(1.5,2.1,'PLANTA BAJA EN PROYECCIÓN'),(2.2,8.8,'BALCÓN 2.40 x1.50'),(2.55,7.2,'PASO POSTERIOR'),(2.70,8.05,'D5 / CORREDIZA P'),(.12,-1.7,'RB1 / RESPALDO ABAJO')]:tx(p,X(x),Y(y),label,8.5)
dim(p,(X(3.65),Y(6.45)),(X(4.8125),Y(6.45)),'1.16 G')
dim(p,(X(1.75),Y(5.84)),(X(3.65),Y(5.84)),'1.90 P')
dim(p,(X(4.85),Y(7.99)),(X(5.45),Y(7.99)),'0.60 P',z=9)
dim(p,(X(5.95),Y(6.65)),(X(5.95),Y(7.85)),'1.20 P',True,z=9)
dim(p,(X(1.8),Y(9.5)-18),(X(4.2),Y(9.5)-18),'2.40 P')
dim(p,(X(6.7),Y(0)),(X(6.7),Y(8)),'8.00 P',True)
dim(p,(X(-.4),Y(-2)+22),(X(6.4),Y(-2)+22),'6.80 TOTAL P')
right(p,'ALINEACIÓN DEL CLÓSET, GRADAS Y LUCARNA','Fondo de clóset y borde nominal derecho de escalera comparten x=5.45. No se coloca el clóset en el faldón izquierdo. La lucarna derecha aporta altura.',[
 ('Clóset alto alineado','Se desplaza0.20 hacia derecha: x4.85-5.45; y6.65-7.85. Reserva0.60 fondo x1.20 largo x2.00 alto. Puertas corredizas hacia el centro.'),
 ('Encuentro con lucarna','Pared exterior de lucarna en x5.55. Quedan0.10 nominales entre fondo del clóset y ese plano, antes de montantes, espesores y tolerancias. Carpintería final Q.'),
 ('Cama individual','Reserva total1.90 x0.90, transversal. Cabecera derecha; pies x1.75 bajo faldón. No seleccionar colchón por nombre comercial sin comprobar marco y envolvente.'),
 ('Paso al balcón','Cama a frente modelado del clóset:1.1625 G. Cama a plano interior de D5:1.015 G. D5 nominal0.90, ancho entre marcos aprox0.85 G; riel y umbral Q.'),
 ('Escritorio y silla','Se desplazan0.25 hacia derecha, eje x3.10 como la puerta del balcón. Escritorio1.60 x0.70 y silla0.70 x0.70; no se usa la franja silla-cama como ruta principal.'),
 ('Alturas y piso','Piso alto+2.80; superficie nominal15.055 m² descontando hueco. A los pies de cama:1.50 G sobre piso, antes de estructura; no es circulación de pie.'),
 ('Paredes y ventanas','VL3 y5.10-6.50 queda antes del clóset y6.65-7.85. Se conserva baranda, hueco de escalera y piso bajo. Los tanques se proyectan abajo, nunca en balcón.')],
 'Verificar ancho acabado de paso, puertas abiertas y acceso al puesto de trabajo con personas y silla reales. Las flechas muestran itinerarios propuestos, no certifican accesibilidad.',h=82)

# A03: fully dimensioned section rather than a bare roof outline.
p=D[2];header(p,3,'Sección 1:40 en A2. Apoyos exteriores, entrepiso, lucarna y alturas bajo faldón coordinados con el modelo REV31.');erase(p,(55,150,725,1120));X,Z=mapxy(165,980)
pts=[(-.4,0),(3,6.8),(3.6,5.6),(5.55,5.2),(5.55,1.7),(6.4,0)]
for a,b in zip(pts,pts[1:]):ln(p,(X(a[0]),Z(a[1])),(X(b[0]),Z(b[1])),T,3)
ln(p,(X(-.4),Z(0)),(X(6.4),Z(0)),T,2)
boxxy(p,X,Z,1.5,5.55,2.58,2.8,B,(.84,.88,.88));boxxy(p,X,Z,4.85,5.45,2.8,4.8,T,(.85,.78,.64))
boxxy(p,X,Z,1.75,3.65,2.8,3.38,T,(.85,.83,.76));boxxy(p,X,Z,1.80,3.60,3.02,3.25,G,(.75,.84,.79));boxxy(p,X,Z,3.15,3.50,3.25,3.38,G,WHITE);tx(p,X(2.10),Z(3.13),'CAMA',9)
boxxy(p,X,Z,4.85,5.55,0,.24,T,WHITE);boxxy(p,X,Z,4.85,5.55,.24,.60,T,WHITE)
ln(p,(X(5.50),Z(.6)),(X(5.5),Z(2.05)),B,.9);ln(p,(X(5.5),Z(2.05)),(X(5.2),Z(2.05)),B,.9)
for x in [0,6]:ln(p,(X(x),Z(0)),(X(x),Z(.8)),B,.8,'[3 2]')
ln(p,(X(.65),Z(0)),(X(.65),Z(2.1)),B,.6,'[3 2]');tx(p,X(.05),Z(1.9),'LÍMITE H2.10',8,B)
for z,lab,x in [(6.8,'+6.80 / CUMBRERA',2.35),(5.6,'+5.60 P',3.6),(5.2,'+5.20 P',5.55),(2.8,'+2.80 / ENTREPISO',.75),(2.58,'+2.58 / INTRADÓS G',.75),(0,'±0.00 / PISO',2.25)]:
 tx(p,X(x),Z(z)-8,lab,9)
dim(p,(X(-.4),Z(0)+32),(X(6.4),Z(0)+32),'6.80 P')
dim(p,(X(0),Z(0)+60),(X(6),Z(0)+60),'6.00 NÚCLEO P')
dim(p,(X(-.9),Z(0)),(X(-.9),Z(6.8)),'6.80 P',True)
dim(p,(X(6.8),Z(2.8)),(X(6.8),Z(5.22)),'2.42 G / LLEGADA',True,z=9)
dim(p,(X(1.75),Z(2.8)),(X(1.75),Z(4.3)),'1.50 G',True,z=9)
tx(p,145,1092,'SECCIÓN DESDE EL ACCESO / MEDIDAS GEOMÉTRICAS ANTES DE ACABADOS',10)
right(p,'AUMENTO DE ANCHO Y ALTURAS ÚTILES','La ampliación modifica la sección completa: faldón, arranques, piso bajo y encuentros. No se limita a dibujar más lámina por fuera.',[
 ('Sección principal','Entre apoyos6.80; semiancho3.40 y subida6.80. Pendiente63.435 grados; longitud geométrica de faldón7.603 antes de espesores.'),
 ('Franjas añadidas','Ancho0.40 cada lado. Altura en límites del núcleo original:0.80. El uso puede ser bajo; no se suma como paso normal ni se declara altura habitable.'),
 ('Cocina bajo faldón','Tras desplazarla, borde posterior x0.60: techo geométrico2.00. Frente x1.20:3.20. Encimera, extracción y separaciones térmicas se confirman con aparatos.'),
 ('Planta alta y cama','Piso+2.80. Pies de cama x1.75: altura1.50 G; cabecera bajo lucarna. Zona baja solo para pies. No se aumenta cama hacia el faldón.'),
 ('Clóset alto alineado','x4.85-5.45, H2.00. Techo de lucarna en x5.45 aprox+5.22; holgura geométrica sobre clóset aprox0.42 antes de estructura y acabados.'),
 ('Ducha bajo entrepiso','Piso alto+2.80, canto gráfico0.22 e intradós+2.58. Fondo de tina+0.24: altura geométrica2.34, antes de instalaciones y revestimientos.'),
 ('Estructura y apoyos','Lucarna hace asimétrico el marco A. Correas, perfiles, uniones, arriostramiento, sismo, viento y cimentaciones requieren cálculo con datos del sitio.')],
 'Las cotas de la sección son del modelo. No se adopta la altura exterior de la lucarna como altura libre del baño. La estructura representada no es un dimensionamiento para fabricar.',h=82)

# A04: original stair details, door of washer, equipment envelope, full partial
# dimensions and explanatory table are preserved.
p=D[3];header(p,4)
for r in p.search_for('2.41 m'):
 erase(p,r+(-1,-1,1,1));tx(p,r.x0,r.y1-2,'2.42 m',11)

# A05: preserve the original dimensioned kitchen drawing, shift its coordinates
# in the notes, and add a dimensioned multimedia plan.
p=D[4];header(p,5,'Cocina1:20 y multimedia1:20 en A2. Aparatos y herrajes por seleccionar; mueble bajo independiente de soporte de TV.')
for a,b in [('x=0.80 a x=1.40','x=0.60 a x=1.20'),('x=0.80','x=0.60'),('1.81 m','2.00 m')]:
 for r in p.search_for(a):erase(p,r+(-1,-1,1,1));tx(p,r.x0,r.y1-2,b,10)
erase(p,(55,810,720,1120));K=1000/20*72/25.4;X=lambda x:100+x*K;Y=lambda y:1090-y*K
tx(p,80,840,'MULTIMEDIA / PLANTA1:20 / FRENTE HACIA SALA',12,GREEN)
boxxy(p,X,Y,0,1.5,0,.75,T,BEIGE)
for xx in [.66,1.06]:ln(p,(X(xx),Y(0)),(X(xx),Y(.75)),T,.8)
tx(p,X(.08),Y(.25),'PS / ABIERTO',9);tx(p,X(.72),Y(.25),'LIBROS',8);tx(p,X(1.1),Y(.25),'GAV.',8)
dim(p,(X(0),Y(.75)-18),(X(1.5),Y(.75)-18),'1.50 P')
dim(p,(X(1.7),Y(0)),(X(1.7),Y(.75)),'0.75 P',True)
tx(p,410,940,'ALTURA MUEBLE0.65 P',11);tx(p,410,968,'TV SUSPENDIDA / SOPORTE Q',11)
tb(p,(410,986,711,1090),'Dos gavetas para controles. Nicho de consola abierto; holguras y ventilación según equipo. No apoyar pantalla ni soporte en el mueble.',11)
right(p,'COCINA, COMEDOR Y SALA RECOORDINADOS','Se mantienen los cuatro módulos del PDF adjunto. El aumento de sección permite desplazar la cocina sin utilizar la franja baja como área para estar de pie.',[
 ('Cocina','2.40 largo x0.60 fondo. x0.60-1.20, y2.40-4.80. Módulos C1 frío, C2 fregadero, C3 preparación y C4 cocción;0.60 nominal cada uno.'),
 ('Puntos de servicio','Fregadero y descarga pasan a x0.90. Tomas de encimera y equipos se desplazan con la cocina. Pendientes, sifones y conexiones siguen sujetos a dimensionamiento.'),
 ('Paso hasta mesa','Frente de cocina x1.20 a mesa x2.40:1.20 nominal con muebles cerrados. Apertura de gavetas y electrodomésticos reduce ese paso.'),
 ('Comedor','Mesa1.25 x0.80, centro aprox(3.04,3.15). Adelantada0.30 junto con ambas sillas. Paso de silla posterior cerrada a tabique aprox0.78.'),
 ('TV y soporte','Pantalla de reserva0.95 x0.54, centro+1.15. Brazo articulado compacto tipo VESA, como referencia del usuario; base vertical con refuerzo local anclado a la estructura del faldón, sin cargar la lámina. Vista lateral específica en A-TV.'),
 ('Mueble multimedia','1.50 largo x0.75 fondo x0.65 alto. x0.20-0.95,y0.85-2.35. Consola, libros y dos gavetas. Frente y trasera del nicho abiertos.'),
 ('Ventilación y guardado','Ver manual de consola y espacio real de cables. CL1 exterior se detalla en A-08:1.80 x1.00 al piso, adaptado a faldón. No es el antiguo mueble central de terraza.')],
 'Cocina termina en y4.80, tabique privado en y4.90: se conserva margen nominal0.10. No se valida separación térmica por geometría; depende del aparato y su fabricante.',h=82)

# A06: preserve the original detailed bedroom and bathroom, their door arcs,
# use zones, fixture symbols, hatching and partial dimensions.
p=D[5];header(p,6,'Detalles1:25 del núcleo original en A2. Se conservan símbolos, aperturas y cotas parciales; ampliación y alturas en A-01/A-03.')
tb(p,(740,1028,1625,1115),'REV31: estas cotas del núcleo se conservan como referencia planar, no como ancho total ampliado. La franja izquierda está condicionada por el faldón: desde el límite de altura2.10 en x0.65 hasta cama x0.98 quedan0.33 G. No se presenta como paso normal de pie.',11,c=O)

# A07: detailed cover/site plan, alignment axes and dimensions.
p=D[6];header(p,7,'Planta1:40 en A2. Cubiertas completas y proyección de ambos niveles; lucarna solo hasta fachada posterior.');erase(p,(65,150,720,1120));X,Y=mapxy(160,905.551)
boxxy(p,X,Y,-.4,6.4,-2.05,9.85,B,(.96,.97,.96),1.2,'[5 3]');boxxy(p,X,Y,-.4,6.4,0,8,T,None,1.4)
boxxy(p,X,Y,3.6,5.55,.65,8,O,(.95,.90,.80),1);ln(p,(X(3),Y(-2.05)),(X(3),Y(9.85)),T,1)
for i,yy in enumerate([0,2,4,6,8]):
 ln(p,(X(-.6),Y(yy)),(X(6.6),Y(yy)),G,.6,'[4 3]');tx(p,X(-.9),Y(yy)+3,str(i+1),10,G)
for a,b in [(1,2.8),(3.1,4.9),(5.1,6.5)]:ln(p,(X(5.55),Y(a)),(X(5.55),Y(b)),B,3)
boxxy(p,X,Y,.85,1.65,2.55,4.65,B,(.83,.92,.97));tx(p,X(1.05),Y(3.3),'VC1',10)
boxxy(p,X,Y,.1,1.1,-1.9,-.1,B,(.78,.86,.90));ln(p,(X(.1),Y(-1.3)),(X(1.1),Y(-1.3)),O,1.2);boxxy(p,X,Y,1.8,4.2,8,9.5,T,None,.7)
sofabays(p,X,Y);boxxy(p,X,Y,4.85,5.45,6.65,7.85,O,None,1,'[3 2]')
ln(p,(X(5.45),Y(1.55)),(X(5.45),Y(7.85)),O,1,'[4 3]');tx(p,X(5.80),Y(2),'ALINEACIÓN GRADAS / CLÓSET ALTO',8,O,90)
tx(p,X(3.7),Y(5),'LUCARNA',10,O,90);tx(p,X(.48),Y(-1.7),'RB1',9);boxxy(p,X,Y,5.05,6.05,-1.9,-.1,O,(.88,.79,.64));tx(p,X(5.7),Y(-1.6),'CL1',9,O,90)
dim(p,(X(-.4),Y(-2.05)+28),(X(6.4),Y(-2.05)+28),'6.80 P')
dim(p,(X(6.85),Y(-2)),(X(6.85),Y(0)),'2.00 P',True)
dim(p,(X(6.85),Y(0)),(X(6.85),Y(8)),'8.00 P',True)
dim(p,(X(6.85),Y(8)),(X(6.85),Y(9.8)),'1.80 P',True)
right(p,'REGISTRO DE EJES, CUBIERTAS Y ESPACIOS','Las referencias de ambas plantas proceden del mismo modelo actualizado. El plano diferencia cubierta, vivienda, huecos y muebles, sin suponer que toda la huella cubierta sea útil de pie.',[
 ('Vivienda y superficie','Base6.80 x8.00=54.40 m² brutos. Núcleo48.00 más franjas bajas6.40. Mantener distinción entre área bruta y área de altura suficiente.'),
 ('Cubierta frontal','Cubre terraza de6.80 x2.00. Borde geométrico y=-2.05. RB1 ocupa huella izquierda anterior y CL1 pasa al extremo frontal derecho; acceso D1 se propone hacia la terraza.'),
 ('Cubierta posterior','Perfil A continúa hasta y9.85 y cubre terraza central de1.80 de fondo y balcón de1.50. Lucarna termina en y8.00, sin invadir terraza.'),
 ('Lucarna y clóset','Lucarna x3.60-5.55,y0.65-8.00. Fondo de clóset alto x5.45 alineado con escalera; ventanas VL1-VL3 antes del sector del clóset.'),
 ('Huecos y luz','VC1 sobre cocina conservada. VL3 y5.10-6.50 evita el clóset y6.65-7.85. Anclajes, vidrio, impermeabilización y espesores por seleccionar.'),
 ('Depósitos y drenajes','Sofás y cámaras fuera de terraza central. No apoyar estructura del techo en depósitos. Pluvial separado del sanitario; niveles y descarga real por verificar.'),
 ('Cambios interiores','Cocina0.20 hacia faldón; comedor0.30 hacia frente; escritorio0.25 hacia eje de balcón; clóset alto0.20 hacia borde de escalera. Ver cotas parciales.')],
 'Los ejes de marcos se muestran para coordinación geométrica. No representan cálculo de cimentaciones, perfiles ni separación final de juntas.',h=82)

# A08: dimensioned full-size wardrobe profile and plan.
p=D.new_page(width=1683.78,height=1190.551);rr(p,(0,0,1683.78,100),T,T,0);tx(p,45,73,'Guardado seguro CL1 | extremo frontal derecho',25,WHITE);header(p,8,'Escala1:10 en A2 al100 %. Largo1.80 y fondo1.00 al piso; perfil inclinado bajo el faldón principal de la terraza frontal.')
K=1000/10*72/25.4;X=lambda x:90+x*K;Z=lambda z:1080-z*K
poly=[(X(.1),Z(0)),(X(1.1),Z(0)),(X(1.1),Z(2.6)),(X(.1),Z(.6))]
p.draw_polyline(poly,color=O,fill=(.88,.79,.64),closePath=True,width=1.2)
ln(p,(X(0),Z(.5)),(X(1.2),Z(2.9)),T,4);ln(p,(X(1.13),Z(.04)),(X(1.13),Z(2.13)),T,2);ln(p,(X(1.13),Z(2.18)),(X(1.13),Z(2.56)),O,1.2)
for z in [.4,.8,1.2,1.6,2.0]:
 a=max(.1,(z-.4)/2)
 if a<1.1:ln(p,(X(a),Z(z)),(X(1.08),Z(z)),G,.5)
dim(p,(X(.1),Z(0)+35),(X(1.1),Z(0)+35),'1.00 P / FONDO AL PISO')
dim(p,(X(1.35),Z(0)),(X(1.35),Z(2.6)),'2.60 P / FRENTE',True)
dim(p,(X(-.02),Z(0)),(X(-.02),Z(.6)),'0.60 P',True)
tx(p,95,160,'PERFIL TRANSVERSAL / SECCIÓN DE ESTUDIO',12,GREEN)
xx=650;yy=280;ww=K;hh=1.8*K;rr(p,(xx,yy,xx+ww,yy+hh),O,(.88,.79,.64));ln(p,(xx+ww+10,yy+8),(xx+ww+10,yy+hh-8),T,1.5)
ln(p,(xx+ww+18,yy+hh*.04),(xx+ww+18,yy+hh*.49),O,.8);ln(p,(xx+ww+23,yy+hh*.51),(xx+ww+23,yy+hh*.96),O,.8)
dim(p,(xx,yy-28),(xx+ww,yy-28),'1.00 P');dim(p,(xx-25,yy),(xx-25,yy+hh),'1.80 P',True)
tx(p,650,210,'PLANTA / HOJAS HACIA CENTRO DE TERRAZA',11,GREEN)
tb(p,(1050,210,1615,1010),'CL1 EXTERIOR / GUARDADO SEGURO\n\nNueva ubicación frontal derecha: x=5.05 a6.05, y=-1.90 a-0.10. Bajo faldón principal, frente al compartimento izquierdo de servicios.\n\nLargo1.80 m y fondo1.00 m medido en el piso. La profundidad útil disminuye al subir bajo el faldón principal.\n\nAlturas geométricas de carcasa:0.60 atrás y2.60 delante, con separación vertical propuesta0.10 al faldón principal. Descontar acabados y estructura real.\n\nFrente inferior: hojas corredizas de reserva2.10 m y altillo separado. Espesores, riel, apertura, cerradura y ventilación por carpintería.\n\nLos20 cm restantes respecto de terraza de2.00 m son margen total en extremos, no un pasillo.\n\nNo apoyar cubierta ni estructura en este mueble. Sellos, drenaje, protección de madera y holgura frente a deformaciones por verificar.\n\nLa huella izquierda anterior se destina al respaldo. Este CL1 exterior es distinto del clóset de planta alta que se alinea con gradas y lucarna en A-02.',14)
ln(p,(45,1136),(1640,1136),G,.6);tx(p,45,1160,'ANTEPROPUESTA / COTAS P PROPUESTAS, R DEL ORIGINAL, G GEOMÉTRICAS, Q POR CONFIRMAR',10)
exec(compile((P/'planta_baja_detallada.py').read_text(),'planta_baja_detallada','exec'),globals())
D.set_metadata({'title':'Cabaña tipo A - Arquitectura detallada recuperada del PDF adjunto - REV31'})
D.save(P/'Arquitectura_REV31.pdf',garbage=4,deflate=True)
print('ARQUITECTURA_DETALLADA_REV31',len(D),[len(p.get_drawings()) for p in D])
