from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,json
P=Path('/workspace/scratch/5044c8950e9d/output/revision31');E=P.parent/'entrega';V=P/'video';V.mkdir(exist_ok=True)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';F=ImageFont.truetype(font,28);S=ImageFont.truetype(font,17)
def overlay(im,title):
    out=Image.new('RGB',(1280,960),'white');im=im.convert('RGB');im.thumbnail((1260,850));out.paste(im,((1280-im.width)//2,70+(850-im.height)//2))
    d=ImageDraw.Draw(out);d.rectangle((0,0,1280,65),fill='#174441');d.text((27,18),title,font=F,fill='white');d.text((26,933),'REV31 | Modelo Blender | Anteproyecto; equipos y estructura por validar',font=S,fill='#20484c');return out
for i,f in enumerate(sorted((P/'video_frames').glob('*.jpg'))):overlay(Image.open(f),'Cabaña tipo A | Exterior completo').save(V/f'orbit_{i:04d}.jpg',quality=94)
def run(args):subprocess.run(args,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
run(['ffmpeg','-y','-framerate','12','-i',str(V/'orbit_%04d.jpg'),'-vf','fps=24','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p',str(V/'00.mp4')])
seq=[('01_Primera_planta','Planta baja | Escalera lateral y lavandería'),('02_Dos_plantas_sin_techo','Ambas plantas | Misma envolvente'),('05_Posterior','Posterior | Terraza y depósitos ocultos'),('19_Acceso_estudio','Planta alta | Acceso al estudio y balcón'),('21_TV_y_multimedia','Sala | TV suspendida y multimedia'),('26_TV_lateral','TV | Brazo articulado compacto'),('27_TV_perfil','TV | Perfil y mueble independiente'),('22_Respaldo_vivienda','Respaldo general | Objetivo24h por validar'),('25_Ubicacion_respaldo','Frente | Servicios a izquierda, guardado a derecha'),('28_Gas_ubicacion','Gas0.60 y respaldo1.20 | Estudio espacial'),('23_Privacidad_exterior','Privacidad | Cortinas antracita cerradas'),('MEP01_Electricidad','Electricidad | Recorridos propuestos'),('MEP02_Agua','Agua fría y caliente | Depósitos bajo piso'),('MEP03_Sanitario','Sanitario | Pendientes y niveles por verificar'),('MEP04_Pluvial','Pluvial | Sistema independiente')]
for i,(name,title) in enumerate(seq,1):
    fn=V/f'{i:02d}.jpg';overlay(Image.open(P/'vistas'/(name+'.png')),title).save(fn,quality=95)
    run(['ffmpeg','-y','-loop','1','-framerate','24','-i',str(fn),'-t','3','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p',str(V/f'{i:02d}.mp4')])
parts=[V/f'{i:02d}.mp4' for i in range(len(seq)+1)];(V/'concat.txt').write_text(''.join("file '"+str(f)+"'\n" for f in parts))
out=E/'Cabana_recorrido_y_vistas_REV31.mp4';run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(V/'concat.txt'),'-c','copy','-movflags','+faststart',str(out)])
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(out)]));(P/'Comprobacion_video_REV31.json').write_text(json.dumps(probe,indent=2))
print('VIDEO_REV31',probe['format']['duration'],out.stat().st_size,flush=True)
