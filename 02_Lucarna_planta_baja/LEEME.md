# Plan B R23 — lucarna solo en planta baja

Modelo editable reconstruido a partir de las láminas del PDF R23. El .blend incluye el exterior completo, ambas plantas sin cubierta y la planta baja. Las colecciones separan plantas, escalera, fachadas y cubierta. Las dimensiones y formas sin cota se interpretaron del plano y las vistas. Es un modelo de anteproyecto, no el archivo original ni las revisiones R24/R25.

Para regenerarlo con Blender 4.3: `blender -b -P generar_blender.py`.

## Archivos para la página

- `Planos_PDF/laminas/`: el PDF combinado separado por tema (arquitectura, estructura, instalaciones, vanos y acabados, vistas, materiales y compras). Son las mismas páginas, sin cambios.
- `Video/Cabana_plan_B_R23_vistas.mp4`: las 13 vistas de `Vistas/` en secuencia (3.5 s cada una). No es un recorrido 3D.
- `web/modelos/plan-b-*.webp`: portadas livianas de los tres modelos, sacadas de `Vistas_modelo_reconstruido/`.
