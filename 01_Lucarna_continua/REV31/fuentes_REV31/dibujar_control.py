from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor,white
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import fitz
P=Path('/workspace/scratch/5044c8950e9d/output/revision31');c=canvas.Canvas(str(P/'Control_principal_three_way.pdf'),pagesize=(1190.55,841.89));T=HexColor('#20484c');OR=HexColor('#b65b1c');GR=HexColor('#24784b');st=ParagraphStyle('n',fontSize=13,leading=19,textColor=T)
def tx(x,y,t,s=14):c.setFillColor(T);c.setFont('Helvetica',s);c.drawString(x,y,t)
def para(x,y,t,w):
 p=Paragraph(t,st);_,h=p.wrap(w,700);p.drawOn(c,x,y-h)
def ln(pts,color=OR,w=2):
 c.setStrokeColor(color);c.setLineWidth(w);p=c.beginPath();p.moveTo(*pts[0])
 for v in pts[1:]:p.lineTo(*v)
 c.drawPath(p)
def dot(x,y):c.setFillColor(T);c.circle(x,y,4,fill=1,stroke=0)
c.setFillColor(T);c.rect(0,744,1190.55,98,fill=1,stroke=0);c.setFillColor(white);c.setFont('Helvetica',13);c.drawString(35,814,'CABAÑA / REVISIÓN31 / 28 NOV2026 / IE-03');c.setFont('Helvetica-Bold',25);c.drawString(35,775,'Dormitorio principal / control desde entrada y cabecera')
para(40,721,'Dos apagadores mecánicos three-way (conmutadores) controlan L4. Al cambiar cualquiera de los dos, cambia el estado de la luz. No son dos interruptores simples conectados eléctricamente en paralelo.',1100)
# Functional SPDT topology, not terminal layout or conductor schedule.
for x,lab in [(220,'S2 / ENTRADA'),(570,'S2B / CABECERA')]:
 c.setFillColor(HexColor('#edf3f3'));c.setStrokeColor(T);c.roundRect(x,323,170,220,8,fill=1,stroke=1);tx(x+12,514,lab,13)
for x,y in [(250,430),(360,475),(360,385),(600,475),(600,385),(710,430)]:dot(x,y)
ln([(85,430),(250,430)]);tx(90,445,'Fase L / C1',13)
ln([(250,430),(360,475)]);ln([(600,475),(710,430)])
ln([(360,475),(600,475)]);ln([(360,385),(600,385)])
tx(425,485,'Viajero A',13);tx(425,365,'Viajero B',13);tx(232,408,'Común',11);tx(676,408,'Común',11)
ln([(710,430),(875,430)]);tx(765,447,'Retorno L4',13)
c.setStrokeColor(T);c.circle(910,430,34,stroke=1,fill=0);ln([(888,408),(932,452)],T,1);ln([(888,452),(932,408)],T,1);tx(961,430,'L4 / luz principal',15)
ln([(85,275),(910,275),(910,396)],HexColor('#285b86'));tx(90,288,'Neutro N directo a la luminaria',13)
ln([(85,215),(1035,215)],GR);tx(90,229,'Protección PE continua a cajas y masas que corresponda',12)
for x in [290,660]:ln([(x,215),(x,333)],GR,1.5)
ln([(1035,215),(1035,310)],GR,1.5);tx(960,320,'Masa luminaria',11)
para(40,180,'S2: x3.81,y5.00,z1.10m, junto a la jamba interior y fuera del hueco D2. S2B: x2.25,y5.62,z0.82m, integrado en la cabecera; alcance y montaje por confirmar con la cama real.',1095)
para(40,123,'Esquema funcional para mecanismo convencional: no es disposición física de bornes. Los colores son gráficos. Tensión, corriente, calibre, tubería, cajas, conectores certificados y compatibilidad LED quedan por seleccionar; el electricista debe completar y verificar la instalación.',1095)
tx(40,45,'Referencia: Leviton, Wiring Diagrams, 3-Way and 3-Way Illuminated, p24. Consulta28 nov2026.',10)
c.linkURL('https://leviton.com/content/dam/leviton/commercial-industrial/product_documents/brochure/Commercial%20Industrial%20Switch%20Brochure%20Q-1223A%20AUG23v1.pdf',(40,39,1100,58))
c.showPage();c.save();d=fitz.open(P/'Control_principal_three_way.pdf');d[0].get_pixmap().save(P/'Control_principal_three_way.png')
