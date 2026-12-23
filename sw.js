// Service worker: guarda la app en el móvil para que funcione sin cobertura.
// Cuando cambies el contenido, sube el número de versión para que los móviles se actualicen.
const VERSION = 'conciliacion-v80';
const ARCHIVOS = ['./', './index.html', './manifest.webmanifest', './normas.js', './leyes.json', './lib/minisearch.min.js', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png', './lib/notyf/notyf.min.js', './lib/notyf/notyf.min.css'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(ARCHIVOS)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(claves => Promise.all(claves.filter(k => k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Red primero y sin usar la caché del navegador (GitHub guarda 10 min), para recibir actualizaciones al momento; si no hay conexión, se usa la copia guardada.
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    fetch(e.request, { cache: 'no-cache' })
      .then(resp => {
        // Solo se guardan respuestas correctas de este mismo sitio (no errores ni otros dominios)
        if (resp.ok && new URL(e.request.url).origin === self.location.origin) {
          const copia = resp.clone();
          caches.open(VERSION).then(c => c.put(e.request, copia));
        }
        return resp;
      })
      .catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match('./index.html')))
  );
});
