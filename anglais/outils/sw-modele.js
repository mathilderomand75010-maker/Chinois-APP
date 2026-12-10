// Garde l'appli d'anglais et tous ses sons sur le téléphone pour qu'elle marche sans internet.
// Ne touche qu'aux caches « anglais-… » (jamais à ceux de l'appli de chinois).
const VERSION = '__VERSION__';
const FICHIERS = __FICHIERS__;
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FICHIERS.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(cles => Promise.all(cles.filter(k => k.startsWith('anglais-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Si nos fichiers ont été effacés (par exemple par l'appli de chinois), on les remet.
async function reparer() {
  const c = await caches.open(VERSION);
  for (const f of FICHIERS) {
    if (await c.match(f)) continue;
    try { const r = await fetch(new Request(f, { cache: 'reload' })); if (r.ok) await c.put(f, r); } catch (e) {}
  }
}
self.addEventListener('message', e => { if (e.data === 'reparer') e.waitUntil(reparer()); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  // La page elle-même : on prend la dernière version sur internet, sinon celle gardée sur le téléphone.
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request, { cache: 'no-store' }).catch(() => caches.match('index.html', { cacheName: VERSION }).then(r => r || caches.match('./', { cacheName: VERSION }))));
    return;
  }
  const plage = e.request.headers.get('range');
  e.respondWith(caches.open(VERSION).then(c => c.match(e.request, { ignoreSearch: true })).then(async r => {
    if (!r) return fetch(e.request);
    if (!plage) return r;
    // Safari (iPhone) demande les sons par morceaux : on renvoie le morceau demandé.
    const buf = await r.arrayBuffer();
    const m = /bytes=(\d*)-(\d*)/.exec(plage) || [];
    const debut = Number(m[1] || 0), fin = m[2] ? Number(m[2]) : buf.byteLength - 1;
    return new Response(buf.slice(debut, fin + 1), { status: 206, headers: {
      'Content-Type': r.headers.get('Content-Type') || 'audio/mpeg',
      'Content-Range': `bytes ${debut}-${fin}/${buf.byteLength}`,
      'Content-Length': String(fin - debut + 1), 'Accept-Ranges': 'bytes' } });
  }));
});
