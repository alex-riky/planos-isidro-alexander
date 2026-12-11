from pathlib import Path
import fitz,json,io,shutil
from PIL import Image
R=Path('/workspace/scratch/5044c8950e9d');P=R/'output/revision31';OUT=R/'output/entrega';OUT.mkdir(exist_ok=True)
D=fitz.open();toc=[];T=(.09,.25,.25);G=(.43,.49,.49)
def section(title):toc.append([1,title,len(D)+1])
def insert(path,start=0,end=None):
    q=fitz.open(path);D.insert_pdf(q,from_page=start,to_page=len(q)-1 if end is None else end)
comp=P/'Laminas_complementarias_REV31.pdf'
section('Presentación y decisiones');insert(comp,0,1)
section('Arquitectura: plantas, secciones y detalles');insert(P/'Arquitectura_REV31.pdf')
section('Privacidad y cortinas');insert(comp,2,2)
section('Geometría y criterios estructurales');insert(comp,3,4)
section('Electricidad, agua y drenajes');insert(P/'Planos_instalaciones_rev31.pdf',0,5)
section('Apagadores three-way del dormitorio');insert(P/'Control_principal_three_way.pdf')
section('Respaldo de vivienda24h, gas y nueva ubicación');insert(P/'Respaldo_vivienda_y_gas_REV31.pdf')
section('TV: vista lateral y soporte');insert(P/'TV_soporte_y_mueble_REV31.pdf')
section('Instalaciones en 3D');insert(P/'Planos_instalaciones_rev31.pdf',6,10)
labels={
'01_Primera_planta':'Primera planta sin techo',
'02_Dos_plantas_sin_techo':'Ambas plantas sin techo',
'03_Completo':'Exterior frontal completo',
'04_Planta_alta':'Planta alta y planta baja en conjunto',
'05_Posterior':'Exterior posterior izquierdo',
'06_Frente_izquierdo':'Exterior frontal izquierdo',
'07_Posterior_derecho':'Exterior posterior derecho',
'08_Lateral_lucarna':'Costado de la lucarna',
'09_Lateral_cocina':'Costado de cocina y ventana inclinada',
'10_Interior_cocina':'Interior de cocina',
'11_Interior_sala':'Sala, TV y mueble multimedia',
'12_Interior_principal':'Dormitorio principal en planta baja',
'13_Interior_estudio':'Estudio y cama individual en planta alta',
'14_Interior_bano':'Baño compartido',
'15_Aerea_planta_baja':'Vista aérea de planta baja',
'16_Aerea_planta_alta':'Vista aérea de ambas plantas',
'17_Aerea_completa':'Vista aérea de cubierta completa',
'18_Guardado_frontal_derecho':'Guardado exterior en extremo derecho de la terraza frontal, bajo el faldón',
'19_Acceso_estudio':'Acceso al estudio y al balcón',
'20_Sofas_terraza':'Sofás y depósitos bajo piso',
'21_TV_y_multimedia':'TV suspendida y mueble independiente',
'22_Respaldo_vivienda':'RB1 abierto: banco de baterías para vivienda',
'23_Privacidad_exterior':'Exterior con cortinas cerradas',
'24_Privacidad_interior':'Interior con cortinas cerradas',
'25_Ubicacion_respaldo':'RB1 en antigua huella del guardado exterior',
'26_TV_lateral':'TV con brazo articulado compacto y mueble',
'27_TV_perfil':'Perfil de brazo articulado y mueble bajo faldón',
'28_Gas_ubicacion':'Propuesta frontal compartimentada: gas y respaldo, no aprobada',
'AGUA01_Oculto':'Depósitos ocultos bajo los sofás',
'AGUA02_Mantenimiento':'Acceso de mantenimiento a depósitos',
'AGUA03_Posterior':'Fachada posterior y terraza despejada'}
section('Vistas separadas del modelo Blender')
for item in json.loads((P/'vistas.json').read_text()):
    sn=item['scene']
    if sn.startswith(('MEP','ES01')):continue
    p=D.new_page(width=1190.55,height=841.89);p.draw_rect((0,0,1190.55,92),color=T,fill=T)
    p.insert_text((32,27),'CABAÑA / MODELO BLENDER / REVISIÓN 31 / 28 NOV 2026',fontsize=11,color=(1,1,1))
    p.insert_text((32,66),labels[sn],fontsize=25,color=(1,1,1))
    im=Image.open(P/'vistas'/item['file']).convert('RGB');b=io.BytesIO();im.save(b,'JPEG',quality=94,subsampling=0)
    p.insert_image(fitz.Rect(25,112,1165,758),stream=b.getvalue(),keep_proportion=True)
    note='Modelo común REV31. Geometría propuesta; materiales, estructura y equipos por definir para ejecución.'
    if sn.startswith(('01_','02_','04_','15_','16_')):note='Corte de lectura: se retira cubierta para mostrar plantas; las paredes provienen de la misma envolvente.'
    if sn.startswith('19_'):note='Guía verde de circulación. Cama transversal; acceso al balcón por lateral derecho y franja posterior.'
    if sn.startswith('22_'):note='Puertas retiradas para lectura. Banco38.4kWh propuesto;24h sujeto al consumo y equipos reales. Sin garantía de autonomía.'
    if sn.startswith('23_'):note='El paño sólido de vidrio se omite en esta vista para leer cortinas; se conservan posición y montantes.'
    if sn.startswith('AGUA02'):note='Se retiran terreno y asientos para leer las cámaras. Extracción real del equipo por comprobar con fabricante.'
    p.insert_text((32,785),note,fontsize=10,color=T)
section('Depósitos, sofás y mantenimiento');insert(R/'output/reserva_agua/Reserva_agua_oculta.pdf')
section('Anexo comercial histórico: precios sin actualizar')
q=fitz.open(R/'output/revision27/Referencia_comercial_historica.pdf')
for i,src in enumerate(q):
    p=D.new_page(width=src.rect.width,height=src.rect.height)
    p.show_pdf_page(fitz.Rect(0,54,p.rect.width,p.rect.height-24),q,i)
    p.draw_rect((0,0,p.rect.width,43),color=T,fill=T)
    p.insert_text((28,27),'ANEXO COMERCIAL HISTÓRICO / PRECIOS SIN ACTUALIZAR / NO ES PLANO VIGENTE',fontsize=12,color=(1,1,1))
for i,p in enumerate(D):
    p.insert_text((p.rect.width-170,p.rect.height-8),f'REV31 / {i+1:02d} de {len(D):02d}',fontsize=8,color=G)
D.set_toc(toc)
D.set_metadata({'title':'Cabaña tipo A - Planos y vistas actualizados - REV31','author':'Proyecto de cabaña / Isidro Alexander Chuj Quijivix','subject':'Anteproyecto coordinado: cubierta6.80m, TV soportada bajo faldón, respaldo general y cocina a gas. No ejecutivo.','keywords':'REV31, Blender, arquitectura, electricidad, agua, drenajes, respaldo de vivienda'})
F=OUT/'Cabana_planos_actualizados_REV31.pdf';D.save(F,garbage=4,deflate=True);D.close()
shutil.copyfile(F,R/'output/pdf/Cabana_tipo_A_plano_instalaciones.pdf')
print('PDF_REV31',len(fitz.open(F)),F.stat().st_size)
