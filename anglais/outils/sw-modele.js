// Garde l'appli d'anglais et tous ses sons sur le téléphone pour qu'elle marche sans internet.
// Ne touche qu'aux caches « anglais-… » (jamais à ceux de l'appli de chinois).
const VERSION = '__VERSION__';
const FICHIERS = __FICHIERS__;
// Fichiers indispensables : toujours pris sur internet à chaque nouvelle version.
const ESSENTIELS = ['./', 'index.html', 'lettres.js', 'manifest.json', 'icone-192.png', 'icone-512.png'];
// GitHub refuse s'il reçoit trop de demandes d'un coup (« Rate limit exceeded ») :
// les sons et dessins déjà gardés sont recopiés, les nouveaux sont pris 3 par 3, et on s'arrête au premier refus.
// Les sons de la langue des parents sont dans un cache à part (« anglais-langue-xx ») : il n'est jamais effacé.
const LANGUE = k => k.startsWith('anglais-langue-');
async function anciensCaches() { return Promise.all((await caches.keys()).filter(k => k.startsWith('anglais-') && k !== VERSION).map(k => caches.open(k))); }
async function remplir(c, liste) {
  const vieux = await anciensCaches(); let refus = false, i = 0;
  const suivant = async () => {
    while (i < liste.length && !refus) {
      const f = liste[i++];
      if (await c.match(f)) continue;
      let r = null;
      for (const v of vieux) { r = await v.match(f); if (r) break; }
      if (!r) {
        try { r = await fetch(new Request(f, { cache: 'reload' })); } catch (e) { r = null; }
        if (!r || !r.ok) { refus = true; return; }
      }
      await c.put(f, r);
    }
  };
  await Promise.all([suivant(), suivant(), suivant()]);
}
// L'ancienne page sait-elle afficher « Nouvelle version » ? Sinon, on la remplace tout de suite (comme avant).
async function ancienneSaitAfficher() {
  for (const v of await anciensCaches()) { const r = await v.match('index.html'); if (r && (await r.text()).includes('id="maj-banniere"')) return true; }
  return false;
}
self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const c = await caches.open(VERSION);
    await c.addAll(ESSENTIELS.map(f => new Request(f, { cache: 'reload' })));
    await remplir(c, FICHIERS.filter(f => !ESSENTIELS.includes(f)));
    if (!(await ancienneSaitAfficher())) self.skipWaiting();
  })());
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(cles => Promise.all(cles.filter(k => k.startsWith('anglais-') && !LANGUE(k) && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Si nos fichiers ont été effacés (par exemple par l'appli de chinois), on les remet, doucement.
let dernierReparer = 0;
async function reparer() {
  if (Date.now() - dernierReparer < 10 * 60000) return;
  dernierReparer = Date.now();
  await remplir(await caches.open(VERSION), FICHIERS);
}
self.addEventListener('message', e => {
  if (e.data === 'reparer') e.waitUntil(reparer());
  if (e.data === 'activer') self.skipWaiting();
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  // La page elle-même : on prend la dernière version sur internet, sinon celle gardée sur le téléphone.
  if (e.request.mode === 'navigate') {
    // Si internet ne marche pas ou si GitHub refuse (« Rate limit exceeded »), on ouvre la version gardée.
    const gardee = () => caches.match('index.html', { cacheName: VERSION }).then(r => r || caches.match('./', { cacheName: VERSION }));
    e.respondWith(fetch(e.request, { cache: 'no-store' }).then(r => r.ok ? r : gardee().then(g => g || r)).catch(gardee));
    return;
  }
  // version.txt : toujours sur internet (pour savoir si une nouvelle version est en ligne)
  if (new URL(e.request.url).pathname.endsWith('/version.txt')) return;
  const plage = e.request.headers.get('range');
  e.respondWith(caches.open(VERSION).then(c => c.match(e.request, { ignoreSearch: true }))
    .then(r => r || caches.keys().then(ks => ks.filter(LANGUE)).then(async ks => { for (const k of ks) { const x = await (await caches.open(k)).match(e.request, { ignoreSearch: true }); if (x) return x; } return null; }))
    .then(async r => {
    if (!r) return fetch(e.request).then(rep => {
      // un son ou un dessin qui manquait : on le garde pour la prochaine fois
      if (rep.ok && rep.status === 200 && !plage) { const copie = rep.clone(); caches.open(VERSION).then(c => c.put(e.request.url.split('?')[0], copie)).catch(() => {}); }
      return rep;
    });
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
