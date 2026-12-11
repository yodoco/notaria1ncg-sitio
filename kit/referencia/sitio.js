// Comportamiento de referencia: menú móvil, validación del formulario y ganchos de Analytics.
(() => {
  // Cerrar el menú móvil al elegir una sección
  document.querySelectorAll('.menu-movil a').forEach(a => a.addEventListener('click', () => a.closest('details').open = false));

  // Analytics: todo enlace con data-evento envía un evento a GA4 (si está cargado)
  document.addEventListener('click', ev => {
    const el = ev.target.closest('[data-evento]');
    if (!el || typeof window.gtag !== 'function') return;
    window.gtag('event', el.dataset.evento, {ubicacion: el.dataset.ubicacion || '', servicio: el.dataset.servicio || ''});
  });

  // Formulario: validación accesible. En Replit, el envío real va al servicio de formularios.
  const f = document.getElementById('form-contacto');
  if (!f) return;
  const reglas = {
    nombre: i => i.value.trim().length > 1,
    telefono: i => i.value.replace(/\D/g, '').length === 10,
    consentimiento: i => i.checked,
  };
  f.addEventListener('submit', async ev => {
    ev.preventDefault();
    let primero = null;
    for (const [nombre, valida] of Object.entries(reglas)) {
      const i = f.elements[nombre], ok = valida(i), err = document.getElementById('e-' + nombre);
      i.setAttribute('aria-invalid', String(!ok));
      if (err) { err.hidden = ok; i.setAttribute('aria-describedby', err.id); }
      if (!ok && !primero) primero = i;
    }
    if (primero) { primero.focus(); return; }
    if (f.elements.empresa.value) return; // trampa contra spam
    // Referencia: no envía nada. En el sitio real: fetch(PUBLIC_FORM_ENDPOINT, {method:'POST', body:new FormData(f)})
    f.querySelector('.ok').hidden = false;
    if (typeof window.gtag === 'function') window.gtag('event', 'form_submit', {tramite: f.elements.tramite.value});
    f.reset();
  });
})();
