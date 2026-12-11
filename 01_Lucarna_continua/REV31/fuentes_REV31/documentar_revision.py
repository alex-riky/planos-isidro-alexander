from pathlib import Path
import fitz,json,math,io
from PIL import Image

R=Path('/workspace/scratch/5044c8950e9d');P=R/'output/revision31';D=fitz.open()
W,H=1190.55,841.89;T=(.09,.25,.25);G=(.43,.49,.49);B=(.10,.40,.66);O=(.86,.35,.05)
def tx(p,x,y,s,z=12,c=T):p.insert_text((x,y),s,fontsize=z,color=c)
def tb(p,r,s,z=12,c=T):
    v=p.insert_textbox(fitz.Rect(r),s,fontsize=z,color=c,lineheight=1.2)
    if v<0:raise ValueError(('Desborde',s[:80],v))
def head(id,title,sub=''):
    p=D.new_page(width=W,height=H);p.draw_rect((0,0,W,90),fill=T,color=T);tx(p,32,27,'CABAÑA TIPO A / REVISIÓN 31 / 28 NOV 2026',11,(1,1,1));tx(p,32,65,title,25,(1,1,1))
    if sub:tx(p,32,114,sub,11)
    p.draw_line((32,790),(1158,790),color=G,width=.6);tx(p,32,812,'Anteproyecto actualizado / Validación de equipos, estructura e instalaciones antes de construir.',10);tx(p,1070,812,id,10)
    return p
def img(p,fn,rect):
    im=Image.open(P/'vistas'/fn).convert('RGB');b=io.BytesIO();im.save(b,'JPEG',quality=92,subsampling=0);p.insert_image(fitz.Rect(rect),stream=b.getvalue(),keep_proportion=True)
def table(p,rows,x=650,y=165,w=500,h=59):
    for i,(a,b) in enumerate(rows):
        p.draw_rect((x,y,x+w,y+h),color=(.85,.89,.88),fill=(.95,.97,.96) if i%2==0 else (1,1,1),width=.4)
        tb(p,(x+10,y+9,x+152,y+h-4),a,11);tb(p,(x+160,y+9,x+w-10,y+h-4),b,11);y+=h
    return y
def box(p,r,label,c=T):
    p.draw_rect(r,color=c,fill=(.96,.98,.98),width=1.1);tb(p,(r[0]+12,r[1]+13,r[2]-12,r[3]-8),label,12)
def arrow(p,a,b,col=O):
    p.draw_line(a,b,color=col,width=1.6);dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy);ux,uy=dx/n,dy/n
    for s in [-1,1]:p.draw_line(b,(b[0]-9*ux+s*4*uy,b[1]-9*uy-s*4*ux),color=col,width=1.6)

p=head('PORTADA','Planos y modelo coordinados','San José Chacayá, Guatemala / Geometría del modelo Blender REV31')
img(p,'03_Completo.png',(25,140,670,700))
table(p,[('Base de la vivienda','6.80 x 8.00 m; franja central de 6.00 m.'),('Superficie bruta baja','54.40 m²; incluye 6.40 m² de franjas laterales bajas.'),('Cubierta','Cumbrera +6.80 m. Extensión de 0.40 m por lado; lucarna hasta fachada posterior.'),('Electricidad','Red con propuesta de respaldo general24h: banco38.4kWh e inversor12kW, por validar.'),('Agua','Dos reservas bajas de 500 L nominales propuestas; sofás desmontables encima.'),('Entrega','Plantas, cortes, electricidad, agua, drenajes y vistas del mismo modelo.')],x=685,w=470,y=160,h=73)
tb(p,(45,710,1150,776),'Esta edición sustituye las revisiones anteriores para estudiar la distribución. No se incorpora depósito elevado ni energía solar. La geometría está coordinada como anteproyecto; no constituye cálculo estructural, selección final de equipos ni planos firmados para ejecución.',12)

p=head('CONTROL','Decisiones incorporadas y alcance de esta entrega')
table(p,[('Cubierta y piso','Arranques del techo en x=-0.40 y x=6.40. Franjas de piso nuevas de 0.40 m a ambos lados.'),('Interior','Cocina0.20 hacia faldón y comedor0.30 hacia frente; escalera lateral, lavado debajo y TV con brazo articulado compacto, con mueble independiente.'),('Planta alta','Cama transversal; escritorio0.25 hacia eje de balcón. Clóset0.20 a derecha, fondo alineado con escalera bajo lucarna.'),('Terrazas','Frontal y posterior con cubierta; lucarna termina antes de la terraza trasera. CL1 exterior1.80x1.00m en extremo derecho de la terraza frontal, bajo el faldón.'),('Reserva de agua','Depósitos bajo piso con acceso desde sofás desmontables; cámaras y asientos independientes del recipiente.'),('Respaldo de vivienda','Huella1.80x1.00 de guardado dividida en gas0.60 y respaldo1.20: solo estudio, no aprobada. CL1 pasa al extremo frontal derecho. Agua caliente eléctrica presupuestada.'),('Privacidad','Vidrio gris de control solar propuesto y textiles antracita; parte triangular con sistema a medida por proveedor.'),('Control principal','Dos apagadores three-way: entrada y cabecera controlan L4. Esquema funcional incluido.')],x=45,y=151,w=1100,h=60)
tb(p,(45,659,1140,762),'Para ejecución: comprobar levantamiento del terreno, suelo, estructura y cimentaciones; seleccionar bomba, depósitos y respaldo; dimensionar conductores, protecciones, presión y pendientes reales. Las cotas P son propuestas y las Q requieren confirmación. El modelo no certifica ausencia global de interferencias ni cumplimiento reglamentario.',12)

p=head('A-09','Privacidad: parte rectangular y parte triangular','Textiles antracita para combinar con la cubierta; visualización de paños, no diseño de mecanismos.')
img(p,'23_Privacidad_exterior.png',(20,135,590,485));img(p,'24_Privacidad_interior.png',(600,135,1170,485))
table(p,[('Paños inferiores','Cortinas o estores por módulo. En D1, paño independiente unido a la hoja; no bloquear salida ni manija.'),('Parte superior','Dos módulos triangulares tensados a medida. Motores, guías y límite de tamaño se verifican con proveedor.'),('Vidrio y noche','El vidrio de control solar no garantiza privacidad cuando el interior está iluminado. Para privacidad se cierran los textiles.'),('Alimentación','Motores en C9, incluidos en respaldo general propuesto. Definir accionamiento de emergencia o apertura manual compatible.')],x=45,y=491,w=1100,h=57)
tb(p,(45,734,1145,777),'Referencia de principio: Guthrie Douglas, sistemas triangulares con tensión. No se ha seleccionado marca, presupuesto, disponibilidad local ni una solución de oscurecimiento total.',10)
p.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(45,734,1145,777),'uri':'https://www.guthriedouglas.com/products-2/shapes/triangular-blinds/'})

p=head('ES-01','Estructura: geometría propuesta y ruta de cargas','La ampliación cambia los apoyos y la envolvente; no es solamente un voladizo de lámina.')
img(p,'ES01_Estructura_propuesta.png',(20,135,655,690))
table(p,[('Ancho entre arranques','6.80 m propuestos; 0.40 m adicionales a cada lado del núcleo original.'),('Cumbrera','+6.80 m sobre piso bajo. Piso alto a +2.80 m.'),('Faldón principal','Pendiente geométrica 63.435°. Semiancho 3.40 m y subida 6.80 m.'),('Franjas bajas','Altura geométrica de 0.80 m en los límites originales x=0 y x=6. No son paso de pie.'),('Lucarna','Interrumpe el lado derecho del A. El marco real es asimétrico y necesita análisis propio.'),('Apoyos','Cimentaciones y uniones por calcular; no apoyar cubierta, sofá ni gabinete sobre depósitos.')],x=685,w=470,y=150,h=83)
tb(p,(45,710,1145,773),'Los miembros de metal del modelo son representaciones gráficas, no perfiles especificados. La estabilidad, uniones, diafragmas, sismo, viento, flecha y cimentaciones deben calcularse con los datos del sitio y materiales elegidos.',12)

p=head('ES-02','Comprobaciones geométricas y datos de ejecución')
table(p,[('Base cerrada','6.80 x 8.00 = 54.40 m² brutos. Zona central: 48.00 m²; franjas bajas nuevas: 6.40 m².'),('Faldón recto','Longitud geométrica desde apoyo a cumbrera: sqrt(3.40² + 6.80²) = 7.603 m, antes de espesor y detalles.'),('Altura de referencia','A 2.10 m de altura, el A simétrico deja 4.70 m de ancho geométrico. La lucarna modifica el costado derecho.'),('Planta alta','Entrepiso nominal 15.055 m², con hueco de escalera descontado. Acabados y espesores pueden reducir área libre.'),('Cama individual','Envolvente 1.90 x 0.90 m transversal. Paso a frente de clóset: aprox. 1.1625 m; ver A-02.'),('Balcón / D5','Paso posterior a plano interior de puerta: aprox. 1.015 m. Hueco nominal 0.90 m; marco deja aprox. 0.85 m en modelo.'),('Escalera','Subida 2.80 m; 16 contrahuellas de 0.175 m y 15 huellas de 0.26 m. Ancho nominal 0.90 m; revisión normativa pendiente.'),('Agua y drenajes','Presiones, caudales, potencia de BP1, cebado, pendientes y descarga real no se deducen de las vistas. Requieren dimensionamiento.')],x=45,y=145,w=1100,h=67)
tb(p,(45,705,1140,770),'La coordinación geométrica no sustituye el proyecto ejecutivo. Este documento termina la actualización del anteproyecto con las decisiones disponibles; no autoriza fabricar perfiles, excavar cámaras ni energizar la instalación sin resolver los cálculos y las fichas indicadas.',12)

D.save(P/'Laminas_complementarias_REV31.pdf',garbage=4,deflate=True)
print('COMPLEMENTOS',len(D))
