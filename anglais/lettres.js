// Tracer les lettres : chaque lettre est faite de traits, dans l'ordre appris à l'école.
// Repère : boîte de 100 x 120 ; haut des majuscules y=15, haut des minuscules y=50, ligne y=90, queue y=115.
const LETTRES = {
  A: ['M50 15 L22 90', 'M50 15 L78 90', 'M34 62 L66 62'],
  B: ['M28 15 L28 90', 'M28 15 L54 15 C78 15 78 51 54 51 L28 51', 'M28 51 L57 51 C83 51 83 90 57 90 L28 90'],
  C: ['M76 30 C66 10 30 10 24 40 C19 64 30 90 52 90 C64 90 72 84 77 74'],
  D: ['M28 15 L28 90', 'M28 15 L44 15 C86 15 86 90 44 90 L28 90'],
  E: ['M28 15 L28 90', 'M28 15 L72 15', 'M28 52 L64 52', 'M28 90 L72 90'],
  F: ['M28 15 L28 90', 'M28 15 L72 15', 'M28 52 L64 52'],
  G: ['M76 30 C66 10 30 10 24 40 C19 64 30 90 52 90 C66 90 78 82 78 64 L78 56', 'M56 56 L78 56'],
  H: ['M25 15 L25 90', 'M75 15 L75 90', 'M25 52 L75 52'],
  I: ['M50 15 L50 90'],
  J: ['M62 15 L62 70 C62 94 30 94 26 74'],
  K: ['M28 15 L28 90', 'M72 15 L28 58', 'M42 45 L74 90'],
  L: ['M30 15 L30 90 L72 90'],
  M: ['M22 90 L22 15', 'M22 15 L50 62 L78 15 L78 90'],
  N: ['M25 90 L25 15', 'M25 15 L75 90 L75 15'],
  O: ['M50 15 C20 15 20 90 50 90 C80 90 80 15 50 15'],
  P: ['M28 15 L28 90', 'M28 15 L52 15 C80 15 80 56 52 56 L28 56'],
  Q: ['M50 15 C20 15 20 90 50 90 C80 90 80 15 50 15', 'M58 70 L80 94'],
  R: ['M28 15 L28 90', 'M28 15 L52 15 C80 15 80 56 52 56 L28 56', 'M48 56 L76 90'],
  S: ['M74 26 C66 10 30 10 28 32 C26 52 74 48 74 70 C74 94 32 94 24 78'],
  T: ['M22 15 L78 15', 'M50 15 L50 90'],
  U: ['M25 15 L25 64 C25 96 75 96 75 64 L75 15'],
  V: ['M22 15 L50 90 L78 15'],
  W: ['M14 15 L32 90 L50 36 L68 90 L86 15'],
  X: ['M25 15 L75 90', 'M75 15 L25 90'],
  Y: ['M25 15 L50 52', 'M75 15 L50 52 L50 90'],
  Z: ['M25 15 L75 15 L25 90 L75 90'],
  a: ['M70 58 C62 46 32 46 31 70 C30 94 62 94 70 80', 'M70 50 L70 90'],
  b: ['M30 15 L30 90', 'M30 62 C40 46 70 46 70 70 C70 94 40 94 30 80'],
  c: ['M70 57 C60 44 32 48 31 70 C30 92 60 96 70 83'],
  d: ['M70 58 C62 46 32 46 31 70 C30 94 62 94 70 80', 'M70 15 L70 90'],
  e: ['M32 70 L70 70 C70 46 34 44 31 66 C28 88 54 98 70 84'],
  f: ['M66 20 C60 12 44 14 44 30 L44 90', 'M30 50 L62 50'],
  g: ['M70 58 C62 46 32 46 31 70 C30 94 62 94 70 80', 'M70 50 L70 104 C70 120 40 120 34 106'],
  h: ['M30 15 L30 90', 'M30 64 C40 46 70 46 70 66 L70 90'],
  i: ['M50 50 L50 90', 'M50 31 L50 33'],
  j: ['M56 50 L56 104 C56 120 34 120 30 106', 'M56 31 L56 33'],
  k: ['M30 15 L30 90', 'M66 48 L30 72', 'M44 63 L70 90'],
  l: ['M50 15 L50 90'],
  m: ['M22 50 L22 90', 'M22 64 C26 46 50 46 50 64 L50 90', 'M50 64 C54 46 78 46 78 64 L78 90'],
  n: ['M30 50 L30 90', 'M30 64 C40 46 70 46 70 66 L70 90'],
  o: ['M50 50 C24 50 24 90 50 90 C76 90 76 50 50 50'],
  p: ['M30 50 L30 115', 'M30 62 C40 46 70 46 70 70 C70 94 40 94 30 80'],
  q: ['M70 58 C62 46 32 46 31 70 C30 94 62 94 70 80', 'M70 50 L70 115'],
  r: ['M34 50 L34 90', 'M34 66 C40 50 56 46 68 52'],
  s: ['M66 56 C60 44 34 46 35 60 C36 72 66 68 66 80 C66 95 38 95 32 84'],
  t: ['M48 22 L48 80 C48 92 60 92 66 86', 'M32 48 L64 48'],
  u: ['M30 50 L30 72 C30 95 70 95 70 72', 'M70 50 L70 90'],
  v: ['M28 50 L50 90 L72 50'],
  w: ['M18 50 L33 90 L50 58 L67 90 L82 50'],
  x: ['M30 50 L70 90', 'M70 50 L30 90'],
  y: ['M30 50 L52 90', 'M72 50 L40 115'],
  z: ['M30 50 L70 50 L30 90 L70 90']
};

const Trace = (() => {
  const NS = 'http://www.w3.org/2000/svg';
  const el = (n, a) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); return e; };
  const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  // points régulièrement espacés le long d'un trait
  function echantillons(path, n) {
    const L = path.getTotalLength(), pts = [];
    for (let i = 0; i <= n; i++) { const p = path.getPointAtLength(L * i / n); pts.push({ x: p.x, y: p.y }); }
    return pts;
  }
  const procheDe = (p, pts) => Math.min(...pts.map(q => dist(p, q)));

  function creer(conteneur, lettre) {
    conteneur.innerHTML = '';
    const svg = el('svg', { viewBox: '0 0 100 125', preserveAspectRatio: 'xMidYMid meet' });
    // lignes d'écriture
    const g = el('g', { stroke: '#E9C79A', 'stroke-width': '.6' });
    g.appendChild(el('line', { x1: 2, y1: 15, x2: 98, y2: 15, 'stroke-dasharray': '2 2' }));
    g.appendChild(el('line', { x1: 2, y1: 50, x2: 98, y2: 50, 'stroke-dasharray': '2 2' }));
    g.appendChild(el('line', { x1: 2, y1: 90, x2: 98, y2: 90, stroke: '#C7821F', 'stroke-width': '.9' }));
    g.appendChild(el('line', { x1: 2, y1: 115, x2: 98, y2: 115, 'stroke-dasharray': '2 2' }));
    svg.appendChild(g);
    const traits = (LETTRES[lettre] || []);
    const fond = el('g', { fill: 'none', stroke: '#ECE3D3', 'stroke-width': 11, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    const plein = el('g', { fill: 'none', stroke: '#2C2A29', 'stroke-width': 9, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    const aide = el('g', { fill: 'none', stroke: '#3F6FA8', 'stroke-width': 9, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: '.8' });
    const encre = el('g', { fill: 'none', stroke: '#C7821F', 'stroke-width': 8, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    svg.append(fond, plein, aide, encre);
    conteneur.appendChild(svg);
    const chemins = traits.map(d => { fond.appendChild(el('path', { d })); const p = el('path', { d }); plein.appendChild(p); return p; });
    const pts = chemins.map(p => echantillons(p, 24));
    const longueurs = chemins.map(p => p.getTotalLength());
    const montrer = v => chemins.forEach(p => { p.style.transition = 'none'; p.style.strokeDasharray = 'none'; p.style.opacity = v ? 1 : 0; });
    montrer(true);
    let minuteurs = [], quizActif = null;
    const vider = () => { minuteurs.forEach(clearTimeout); minuteurs = []; };

    // 👀 Regarder : les traits se dessinent un par un
    function animer(fin) {
      vider(); annulerQuiz(); encre.innerHTML = '';
      chemins.forEach((p, i) => { p.style.transition = 'none'; p.style.opacity = 1; p.style.strokeDasharray = longueurs[i] + 1; p.style.strokeDashoffset = longueurs[i] + 1; });
      let t = 300;
      chemins.forEach((p, i) => {
        const duree = Math.max(350, longueurs[i] * 9) * (typeof etat !== 'undefined' && etat.lent ? 1.6 : 1);
        minuteurs.push(setTimeout(() => { p.getBoundingClientRect(); p.style.transition = `stroke-dashoffset ${duree}ms linear`; p.style.strokeDashoffset = 0; }, t));
        t += duree + 300;
      });
      minuteurs.push(setTimeout(() => { montrer(true); if (fin) fin(); }, t));
    }
    function arreterAnimation() { vider(); if (!quizActif) montrer(true); }

    // petite aide : le trait attendu clignote
    function indice(i) {
      const p = el('path', { d: traits[i] }); aide.appendChild(p);
      const L = longueurs[i]; p.style.strokeDasharray = L + 1; p.style.strokeDashoffset = L + 1;
      p.getBoundingClientRect(); p.style.transition = `stroke-dashoffset ${Math.max(400, L * 8)}ms linear`; p.style.strokeDashoffset = 0;
      setTimeout(() => p.remove(), Math.max(400, L * 8) + 500);
    }

    // ✍️ À toi : l'enfant trace chaque trait dans l'ordre et dans le bon sens
    // opts.libre : les traits dans n'importe quel ordre et n'importe quel sens (niveau 1) ; opts.aide : Mode aide (plus tolérant)
    function quiz(opts) {
      opts = opts || {};
      vider(); annulerQuiz(); montrer(false); encre.innerHTML = '';
      const q = { i: 0, fautes: 0, ratesIci: 0, dessin: null, points: [], restants: new Set(chemins.map((_, k) => k)) };
      const marge = opts.aide ? 1.4 : 1, indiceApres = opts.aide ? 1 : 2;
      encre.setAttribute('stroke-width', opts.aide ? 11 : 8);
      quizActif = q;
      const versSvg = e => { const m = svg.getScreenCTM().inverse(), pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY; const r = pt.matrixTransform(m); return { x: r.x, y: r.y }; };
      const bas = e => {
        if (quizActif !== q) return; e.preventDefault();
        try { svg.setPointerCapture(e.pointerId); } catch (x) {}
        q.points = [versSvg(e)];
        q.dessin = el('polyline', { points: '' }); encre.appendChild(q.dessin);
      };
      const bouge = e => {
        if (quizActif !== q || !q.dessin) return; e.preventDefault();
        q.points.push(versSvg(e));
        q.dessin.setAttribute('points', q.points.map(p => p.x.toFixed(1) + ',' + p.y.toFixed(1)).join(' '));
      };
      const haut = e => {
        if (quizActif !== q || !q.dessin) return;
        if (opts.libre) {
          // le trait est comparé à tous les traits qui restent, dans les deux sens
          let trouve = -1;
          q.restants.forEach(k => { if (trouve < 0 && (verifier(q.points, k, marge) || verifier([...q.points].reverse(), k, marge))) trouve = k; });
          q.dessin.remove(); q.dessin = null;
          if (trouve >= 0) {
            const p = chemins[trouve]; p.style.opacity = 1; p.style.strokeDasharray = 'none';
            q.restants.delete(trouve); q.ratesIci = 0;
            if (!q.restants.size) { annulerQuiz(); if (opts.onComplete) opts.onComplete({ totalMistakes: q.fautes }); }
          } else if (q.points.length > 1 || [...q.restants].some(k => longueurs[k] < 6)) {
            q.fautes++; q.ratesIci++;
            if (q.ratesIci >= indiceApres) { q.ratesIci = 0; indice([...q.restants][0]); }
          }
          return;
        }
        const ok = verifier(q.points, q.i, marge);
        q.dessin.remove(); q.dessin = null;
        if (ok) {
          const p = chemins[q.i]; p.style.opacity = 1; p.style.strokeDasharray = 'none';
          q.i++; q.ratesIci = 0;
          if (q.i >= chemins.length) { annulerQuiz(); if (opts && opts.onComplete) opts.onComplete({ totalMistakes: q.fautes }); }
        } else if (q.points.length > 1 || longueurs[q.i] < 6) {
          q.fautes++; q.ratesIci++;
          if (q.ratesIci >= indiceApres) indice(q.i);
        }
      };
      svg.addEventListener('pointerdown', bas); svg.addEventListener('pointermove', bouge);
      svg.addEventListener('pointerup', haut); svg.addEventListener('pointercancel', haut);
      q.retirer = () => { svg.removeEventListener('pointerdown', bas); svg.removeEventListener('pointermove', bouge); svg.removeEventListener('pointerup', haut); svg.removeEventListener('pointercancel', haut); };
    }
    // un trait est bon s'il part du bon endroit, finit au bon endroit et suit le modèle (avec de la marge pour les petits doigts)
    function verifier(tr, i, marge = 1) {
      const modele = pts[i], L = longueurs[i];
      if (L < 6) return procheDe(tr[0], modele) < 16 * marge; // le point du i et du j
      if (tr.length < 2) return false;
      const debut = modele[0], fin = modele[modele.length - 1];
      if (dist(tr[0], debut) > 22 * marge || dist(tr[tr.length - 1], fin) > 22 * marge) return false;
      const moyen1 = modele.reduce((s, p) => s + procheDe(p, tr), 0) / modele.length;
      const moyen2 = tr.reduce((s, p) => s + procheDe(p, modele), 0) / tr.length;
      return moyen1 < 13 * marge && moyen2 < 13 * marge;
    }
    function annulerQuiz() {
      if (quizActif) { if (quizActif.retirer) quizActif.retirer(); quizActif = null; encre.innerHTML = ''; montrer(true); }
    }
    return { animer, quiz, annulerQuiz, arreterAnimation };
  }
  return { creer };
})();
