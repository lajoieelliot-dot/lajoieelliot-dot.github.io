const C = 'coyote-097a21aba7', G = 'coyote-jeu';   // C : l'enveloppe ; G : les gros morceaux, gardés d'une version à l'autre
const COQUE = ['./', 'godot.js', 'godot.audio.worklet.js', 'godot.audio.position.worklet.js', 'coyote.jpg', 'manifest.json', 'icone180.png', 'icone192.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(COQUE.map(u => new Request(u, {cache: 'reload'})))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('coyote-') && n !== C && n !== G).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || u.pathname.endsWith('.bin')) return;   // la page range elle-même les gros morceaux
  e.respondWith(caches.open(C).then(async c => (await c.match(e.request, {ignoreSearch: true})) || fetch(e.request)));
});
