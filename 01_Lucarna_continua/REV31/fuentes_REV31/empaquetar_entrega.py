from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,hashlib,io,shutil,fitz,subprocess
from PIL import Image
R=Path('/workspace/scratch/5044c8950e9d');P=R/'output/revision31';E=R/'output/entrega'
M=P/'Cabana_modelo_REV31.blend';PDF=E/'Cabana_planos_actualizados_REV31.pdf';VIDEO=E/'Cabana_recorrido_y_vistas_REV31.mp4'
checks=json.loads((P/'Comprobacion_REV31.json').read_text());assert all(c['ok'] for c in checks['checks'])
assert len(fitz.open(PDF))==75
assert M.stat().st_size>1_000_000
assert len(list((P/'video_frames').glob('*.jpg')))==96
v=json.loads((P/'Comprobacion_video_REV31.json').read_text());assert float(v['format']['duration'])>=41
shutil.copyfile(M,E/'Cabana_modelo_REV31.blend')
blobs={'Cabana_modelo_REV31.blend':M.read_bytes(),'Cabana_planos_actualizados_REV31.pdf':PDF.read_bytes(),'Cabana_recorrido_y_vistas_REV31.mp4':VIDEO.read_bytes(),'LEEME_REV31.txt':(P/'LEEME_REV31.txt').read_bytes(),'instalaciones/redes_coordinacion_REV31.json':(P/'redes_coordinacion.json').read_bytes(),'comprobaciones/Comprobacion_REV31.json':(P/'Comprobacion_REV31.json').read_bytes(),'comprobaciones/Predimensionamiento_respaldo_REV31.json':(P/'Predimensionamiento_respaldo_REV31.json').read_bytes()}
for n in ['Arquitectura_REV31.pdf','Planos_instalaciones_rev31.pdf','Control_principal_three_way.pdf','Laminas_complementarias_REV31.pdf','Respaldo_vivienda_y_gas_REV31.pdf','TV_soporte_y_mueble_REV31.pdf']:
    blobs['laminas/'+n]=(P/n).read_bytes()
viewlist=json.loads((P/'vistas.json').read_text());assert len(viewlist)==37
for q in viewlist:
    im=Image.open(P/'vistas'/q['file']).convert('RGB');assert im.size==(1600,1200)
    b=io.BytesIO();im.save(b,'JPEG',quality=96,subsampling=0);blobs['vistas/'+Path(q['file']).stem+'.jpg']=b.getvalue()
for f in P.glob('*.py'):blobs['fuentes_REV31/'+f.name]=f.read_bytes()
manifest={'revision':31,'date_local':'2026-11-28','status':'Anteproyecto actualizado y coordinado; no ejecutivo','model':'Cabana_modelo_REV31.blend','pdf_pages':75,'view_count':len(viewlist),'video_seconds':float(v['format']['duration']),'files':{n:{'size_bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n,b in blobs.items()}}
blobs['MANIFIESTO_REV31.json']=json.dumps(manifest,ensure_ascii=False,indent=2).encode()
out=E/'Cabana_Blender_planos_y_vistas_REV31.zip'
with ZipFile(out,'w',ZIP_DEFLATED) as z:
    for n,b in blobs.items():z.writestr(n,b)
with ZipFile(out) as z:
    assert z.testzip() is None
    assert hashlib.sha256(z.read(manifest['model'])).hexdigest()==hashlib.sha256(M.read_bytes()).hexdigest()
    assert len([x for x in z.namelist() if x.startswith('vistas/')])==37
(P/'MANIFIESTO_REV31.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
# Update the exact previous delivery paths so their existing links no longer
# point at the obsolete revision. Preserve revision archives elsewhere.
shutil.copyfile(out,R/'output/blender/Cabana_revision18_Blender_y_vistas.zip')
shutil.copyfile(M,R/'output/blender/Cabana_revision18.blend')
shutil.copyfile(VIDEO,R/'output/video/Cabana_recorrido_3D_Blender.mp4')
print('ENTREGA_REV31_VERIFICADA',len(viewlist),'vistas',len(blobs),'archivos',out.stat().st_size,'bytes')
