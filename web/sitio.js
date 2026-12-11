// Visor sencillo de planos: modelo 3D, PDFs, fotos y video, todo definido en web/proyecto.json.
// Si el proyecto tiene "versiones" (una por carpeta), arriba aparece un selector y cada
// versión muestra solo lo de su propia carpeta.
const $ = (s) => document.querySelector(s);
const visor = $('#visor');
let fotos = [], fotoActual = 0;
const marcas = [
  { titulo: 'Guardado seguro', color: '#5e472e',
    continua: [[5.55, -1.65, 1.65], 'Gabinete exterior en el lado derecho de la terraza frontal.'],
    plantaBaja: [[5.4, -1.65, 1.65], 'Gabinete exterior en el lado derecho de la terraza frontal.'] },
  { titulo: 'Gas', color: '#8a3b13',
    continua: [[.6, -1.75, 1.45], 'GAS1 · Espacio previsto para el cilindro en el módulo exterior izquierdo.'],
    plantaBaja: [[.6, -1.55, 1.45], 'El modelo R23 representa un módulo común de gas y respaldo. La ubicación del cilindro dentro de ese módulo está pendiente.'] },
  { titulo: 'Respaldo eléctrico', color: '#66408b',
    continua: [[.85, -.6, 1.45], 'RB1 · Espacio previsto para el respaldo eléctrico en el módulo exterior izquierdo.'],
    plantaBaja: [[.6, -1.55, 1.45], 'El modelo R23 representa un módulo común de gas y respaldo. La ubicación de los equipos eléctricos dentro de ese módulo está pendiente.'] },
  { titulo: 'Reserva de agua', color: '#155f87',
    continua: [[3, 8.9, .03], 'Dos depósitos bajo los sofás posteriores, uno a cada lado.'],
    plantaBaja: [[3, 8.875, .03], 'Dos espacios previstos para depósitos en el tramo posterior, uno a cada lado.'] },
];

function limpiarMarca() {
  visor.querySelectorAll('.reserva-punto').forEach(punto => punto.remove());
  $('#marcadores').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', 'false'));
  $('#detalle-reserva').textContent = 'Selecciona un rótulo para localizarlo en el modelo.';
}

function mostrarMarcas(version) {
  limpiarMarca();
  $('#marcadores').replaceChildren();
  $('#reservas').hidden = !version.modelos.length;
  const clave = version.id === 'lucarna-planta-baja' ? 'plantaBaja' : 'continua';
  for (const [i, marca] of marcas.entries()) {
    const boton = document.createElement('button');
    boton.type = 'button';
    boton.textContent = marca.titulo;
    boton.style.setProperty('--marca', marca.color);
    boton.setAttribute('aria-pressed', 'false');
    boton.onclick = () => {
      const estabaActiva = boton.getAttribute('aria-pressed') === 'true';
      limpiarMarca();
      if (estabaActiva) {
        visor.cameraTarget = 'auto auto auto';
        visor.cameraOrbit = '-35deg 60deg auto';
        return;
      }
      const [[x, y, z], detalle] = marca[clave];
      const posiciones = i === 3 ? [.93, 5.07] : [x];
      for (const [j, puntoX] of posiciones.entries()) {
        const etiqueta = document.createElement('span');
        etiqueta.className = 'reserva-punto';
        etiqueta.slot = 'hotspot-reserva-' + j;
        etiqueta.dataset.position = `${puntoX}m ${z}m ${-y}m`;
        etiqueta.style.setProperty('--marca', marca.color);
        etiqueta.textContent = i === 3 ? `Depósito ${j + 1}` : marca.titulo;
        visor.append(etiqueta);
      }
      visor.cameraTarget = `${x}m ${z}m ${-y}m`;
      visor.cameraOrbit = i === 3 ? '150deg 48deg 17m' : '-30deg 62deg 17m';
      boton.setAttribute('aria-pressed', 'true');
      $('#detalle-reserva').textContent = detalle;
    };
    $('#marcadores').append(boton);
  }
}

function pestana(id) {
  document.querySelectorAll('[role=tab]').forEach((t) => {
    const activa = t.id === 'tab-' + id;
    t.setAttribute('aria-selected', String(activa));
    $('#' + t.getAttribute('aria-controls')).hidden = !activa;
  });
  if (id !== 'video') $('#video').pause();
}

function elegirModelo(m) {
  limpiarMarca();
  document.querySelectorAll('.etapa').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.id === m.id)));
  $('#cargando').hidden = false;
  $('#porcentaje').textContent = '0%';
  visor.src = m.archivo;
  visor.poster = m.portada;
  visor.cameraTarget = 'auto auto auto';
  visor.cameraOrbit = '-35deg 60deg auto';
  $('#descargar').href = m.archivo;
}

function abrirFoto(i) {
  const n = fotos.length;
  fotoActual = (i + n) % n;
  const f = fotos[fotoActual];
  $('#f-img').src = f.archivo;
  $('#f-img').alt = f.titulo;
  $('#f-txt').textContent = `${f.titulo} · ${fotoActual + 1} de ${n}`;
  if (!$('#foto-grande').open) $('#foto-grande').showModal();
}

function tarjeta(p) {
  if (p.grupo) {
    const h = document.createElement('h2');
    h.className = 'grupo';
    h.textContent = p.grupo;
    return h;
  }
  const a = document.createElement('article');
  a.className = 'tarjeta';
  a.innerHTML = '<span class="icono" aria-hidden="true">📄</span><div><h3></h3><p></p></div><div class="acciones"><a class="principal" target="_blank" rel="noopener">Abrir</a><a download>Descargar</a></div>';
  a.querySelector('h3').textContent = p.titulo;
  a.querySelector('p').textContent = p.detalle || '';
  a.querySelectorAll('a').forEach((l) => (l.href = p.archivo));
  if (p.pendiente) {
    a.classList.add('pendiente');
    a.querySelector('.icono').textContent = '⏳';
    a.querySelector('.principal').textContent = 'Ver nota';
    a.querySelector('[download]').remove();
  }
  return a;
}

function vacio(texto, nota) {
  const d = document.createElement('div');
  d.className = 'vacio-caja';
  d.innerHTML = '<span aria-hidden="true">⏳</span><p></p>';
  d.querySelector('p').textContent = texto;
  if (nota) {
    const a = document.createElement('a');
    a.href = nota;
    a.target = '_blank';
    a.rel = 'noopener';
    a.textContent = 'Ver la nota de esta carpeta';
    d.append(a);
  }
  return d;
}

function mostrarVersion(v) {
  $('#selector-version').value = v.id;
  $('#subtitulo').textContent = v.subtitulo;
  $('#revision').textContent = v.revision || '';
  $('#revision').hidden = !v.revision;

  // Modelo 3D
  $('#etapas').replaceChildren();
  $('#sin-modelo').replaceChildren();
  const hayModelos = v.modelos.length > 0;
  mostrarMarcas(v);
  document.querySelector('.visor').hidden = !hayModelos;
  $('.ayuda').hidden = !hayModelos;
  for (const m of v.modelos) {
    const b = document.createElement('button');
    b.className = 'etapa';
    b.dataset.id = m.id;
    b.innerHTML = '<img alt="" loading="lazy"><span></span>';
    b.querySelector('img').src = m.portada;
    b.querySelector('span').textContent = m.titulo;
    b.onclick = () => elegirModelo(m);
    $('#etapas').append(b);
  }
  if (hayModelos) elegirModelo(v.modelos[0]);
  else $('#sin-modelo').append(vacio(v.pendiente || 'Esta versión todavía no tiene modelo 3D.', v.nota_pendiente));

  // Planos
  $('#lista-planos').replaceChildren(...v.planos.map(tarjeta));

  // Fotos (si no hay, se usan las portadas de los modelos)
  fotos = v.fotos.length ? v.fotos : v.modelos.map((m) => ({ titulo: m.titulo, archivo: m.portada }));
  $('#galeria').replaceChildren();
  if (!fotos.length) $('#galeria').append(vacio(v.pendiente || 'Esta versión todavía no tiene fotos.', v.nota_pendiente));
  fotos.forEach((f, i) => {
    const b = document.createElement('button');
    b.innerHTML = '<img loading="lazy"><span></span>';
    b.querySelector('img').src = f.archivo;
    b.querySelector('img').alt = f.titulo;
    b.querySelector('span').textContent = f.titulo;
    b.onclick = () => abrirFoto(i);
    $('#galeria').append(b);
  });

  // Video
  $('#tab-video').hidden = !v.video;
  if (v.video) $('#video').src = v.video;
  else {
    $('#video').removeAttribute('src');
    if ($('#tab-video').getAttribute('aria-selected') === 'true') pestana('modelo');
  }
}

async function iniciar() {
  const datos = await (await fetch('web/proyecto.json?v=3', { cache: 'no-store' })).json();
  document.title = datos.titulo + ' · Visor';
  $('#titulo').textContent = datos.titulo;
  $('#nota').textContent = datos.nota;
  $('#repo').href = datos.repositorio;
  const versiones = datos.versiones || [datos];
  if (versiones.length > 1) {
    $('#versiones').hidden = false;
    const selector = $('#selector-version');
    for (const v of versiones) selector.add(new Option(v.titulo, v.id));
    selector.addEventListener('change', () => {
      history.replaceState(null, '', '#' + selector.value);
      mostrarVersion(versiones.find((v) => v.id === selector.value));
    });
  }
  const versionDelEnlace = () => versiones.find((v) => '#' + v.id === location.hash) || versiones[0];
  window.addEventListener('hashchange', () => mostrarVersion(versionDelEnlace()));
  mostrarVersion(versionDelEnlace());
}

document.querySelectorAll('[role=tab]').forEach((t) => (t.onclick = () => pestana(t.id.slice(4))));
document.querySelectorAll('[data-vista]').forEach((b) => (b.onclick = () => { visor.cameraOrbit = b.dataset.vista; visor.jumpCameraToGoal?.(); }));
$('#b-girar').onclick = (e) => {
  visor.autoRotate = !visor.autoRotate;
  e.currentTarget.setAttribute('aria-pressed', String(visor.autoRotate));
};
$('#b-completa').onclick = () => {
  const caja = document.querySelector('.visor');
  document.fullscreenElement ? document.exitFullscreen() : caja.requestFullscreen?.();
};
visor.addEventListener('progress', (e) => {
  const p = Math.round((e.detail.totalProgress || 0) * 100);
  $('#porcentaje').textContent = p + '%';
  if (p >= 100) $('#cargando').hidden = true;
});
visor.addEventListener('load', () => ($('#cargando').hidden = true));
visor.addEventListener('error', () => ($('#cargando').textContent = 'No se pudo cargar el modelo. Recarga la página.'));
$('#f-cerrar').onclick = () => $('#foto-grande').close();
$('#f-ant').onclick = () => abrirFoto(fotoActual - 1);
$('#f-sig').onclick = () => abrirFoto(fotoActual + 1);
$('#foto-grande').addEventListener('keydown', (e) => {
  if (e.key === 'ArrowLeft') abrirFoto(fotoActual - 1);
  if (e.key === 'ArrowRight') abrirFoto(fotoActual + 1);
});
iniciar().catch(() => ($('#titulo').textContent = 'No se pudo cargar el proyecto'));
