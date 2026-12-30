// Tracer les lettres : chaque lettre est faite de traits, dans l'ordre appris à l'école.
// Lignes d'un cahier français (Seyès agrandi) : une ligne foncée où les lettres se posent, des interlignes égaux.
// Majuscules : 3 interlignes. Minuscules script : corps 1 interligne, hampes 2, queues 1 sous la ligne.
// Traits de 8 de large : le BORD de la lettre touche la ligne (milieu du trait à 4 de la ligne).
const LIGNES = { grandes: { base: 90, pas: 26 }, petites: { base: 84, pas: 38 } };
const LETTRES = {
  A: ['M50 16 L22 86', 'M50 16 L78 86', 'M31.6 62 L68.4 62'],
  B: ['M28 16 L28 86', 'M28 16 L52 16 C63 16 70 22 70 33 C70 43 63 49 52 49 L28 49', 'M28 49 L54 49 C67 49 74 56 74 67.5 C74 79 67 86 54 86 L28 86'],
  C: ['M76 30 C71 21 62 16 52 16 C35 16 24 30 24 51 C24 72 35 86 52 86 C62 86 71 81 76 72'],
  D: ['M28 16 L28 86', 'M28 16 L44 16 C64 16 76 29 76 51 C76 73 64 86 44 86 L28 86'],
  E: ['M28 16 L28 86', 'M28 16 L72 16', 'M28 50 L64 50', 'M28 86 L72 86'],
  F: ['M28 16 L28 86', 'M28 16 L72 16', 'M28 50 L64 50'],
  G: ['M76 30 C71 21 62 16 52 16 C35 16 24 30 24 51 C24 72 35 86 52 86 C67 86 78 76 78 58 L78 55', 'M56 55 L78 55'],
  H: ['M25 16 L25 86', 'M75 16 L75 86', 'M25 50 L75 50'],
  I: ['M50 16 L50 86'],
  J: ['M62 16 L62 64 C62 78 55 86 44 86 C35 86 28 81 25 72'],
  K: ['M28 16 L28 86', 'M72 16 L28 56', 'M42 43.5 L74 86'],
  L: ['M30 16 L30 86 L72 86'],
  M: ['M22 86 L22 16', 'M22 16 L50 60 L78 16 L78 86'],
  N: ['M25 86 L25 16', 'M25 16 L75 86 L75 16'],
  O: ['M50 16 C33 16 22 30 22 51 C22 72 33 86 50 86 C67 86 78 72 78 51 C78 30 67 16 50 16'],
  P: ['M28 16 L28 86', 'M28 16 L52 16 C66 16 74 23 74 35 C74 47 66 54 52 54 L28 54'],
  Q: ['M50 16 C33 16 22 30 22 51 C22 72 33 86 50 86 C67 86 78 72 78 51 C78 30 67 16 50 16', 'M58 66 L78 86'],
  R: ['M28 16 L28 86', 'M28 16 L52 16 C66 16 74 23 74 35 C74 47 66 54 52 54 L28 54', 'M48 54 L76 86'],
  S: ['M73 28 C68 20 60 16 50 16 C36 16 27 22.5 27 33 C27 45 39 48 50 51 C62 54 74 57 74 69 C74 80 64 86 50 86 C39 86 30 82 25 73'],
  T: ['M22 16 L78 16', 'M50 16 L50 86'],
  U: ['M25 16 L25 60 C25 76 35 86 50 86 C65 86 75 76 75 60 L75 16'],
  V: ['M22 16 L50 86 L78 16'],
  W: ['M14 16 L32 86 L50 36 L68 86 L86 16'],
  X: ['M25 16 L75 86', 'M75 16 L25 86'],
  Y: ['M25 16 L50 50', 'M75 16 L50 50 L50 86'],
  Z: ['M25 16 L75 16 L25 86 L75 86'],
  a: ['M67 60 C64.5 54 58 50 50 50 C40.6 50 33 56.7 33 65 C33 73.3 40.6 80 50 80 C57 80 64 75 67 68', 'M67 50 L67 80'],
  b: ['M33 12 L33 80', 'M33 62 C36 54.5 42.5 50 50 50 C59.4 50 67 56.7 67 65 C67 73.3 59.4 80 50 80 C42.5 80 36 75.5 33 68'],
  c: ['M64 56 C61 52 56 50 50 50 C40.6 50 33 56.7 33 65 C33 73.3 40.6 80 50 80 C56 80 61 78 64 74'],
  d: ['M67 60 C64.5 54 58 50 50 50 C40.6 50 33 56.7 33 65 C33 73.3 40.6 80 50 80 C57 80 64 75 67 68', 'M67 12 L67 80'],
  e: ['M34 64 L66 64 C66 56 59 50 50 50 C40.6 50 33 56.7 33 65 C33 73.3 40.6 80 50 80 C56 80 61 78 64 74'],
  f: ['M64 16 C62 13.5 59 12 56 12 C50 12 46 16.5 46 24 L46 80', 'M34 50 L60 50'],
  g: ['M67 60 C64.5 54 58 50 50 50 C40.6 50 33 56.7 33 65 C33 73.3 40.6 80 50 80 C57 80 64 75 67 68', 'M67 50 L67 104 C67 113 60 118 50 118 C43 118 37 115.5 34 110'],
  h: ['M33 12 L33 80', 'M33 64 C35 55 42 50 50 50 C60 50 67 56 67 66 L67 80'],
  i: ['M50 50 L50 80', 'M50 29 L50 31'],
  j: ['M56 50 L56 104 C56 113 51 118 44 118 C39 118 35 116 33 112', 'M56 29 L56 31'],
  k: ['M33 12 L33 80', 'M64 50 L33 69', 'M44 62.5 L67 80'],
  l: ['M50 12 L50 80'],
  m: ['M20 50 L20 80', 'M20 62 C21.5 54.5 27 50 34 50 C43 50 50 56 50 65 L50 80', 'M50 62 C51.5 54.5 57 50 64 50 C73 50 80 56 80 65 L80 80'],
  n: ['M33 50 L33 80', 'M33 64 C35 55 42 50 50 50 C60 50 67 56 67 66 L67 80'],
  o: ['M50 50 C40.6 50 33 56.7 33 65 C33 73.3 40.6 80 50 80 C59.4 80 67 73.3 67 65 C67 56.7 59.4 50 50 50'],
  p: ['M33 50 L33 118', 'M33 62 C36 54.5 42.5 50 50 50 C59.4 50 67 56.7 67 65 C67 73.3 59.4 80 50 80 C42.5 80 36 75.5 33 68'],
  q: ['M67 60 C64.5 54 58 50 50 50 C40.6 50 33 56.7 33 65 C33 73.3 40.6 80 50 80 C57 80 64 75 67 68', 'M67 50 L67 118'],
  r: ['M38 50 L38 80', 'M38 64 C40 55 47 50 55 50 C58 50 60 50.5 62 51.5'],
  s: ['M63 55 C60 51.5 55.5 50 50 50 C42 50 36 52.5 36 58 C36 63.5 43 64.5 50 65 C57.5 65.5 64.5 67 64.5 72.5 C64.5 78 58 80 50 80 C44 80 38.5 78.5 35.5 74.5'],
  t: ['M47 24 L47 68 C47 76 51 80 57 80 C60 80 63 79 65 77.5', 'M34 50 L62 50'],
  u: ['M33 50 L33 65 C33 74 40 80 50 80 C58 80 65 75 67 67', 'M67 50 L67 80'],
  v: ['M33 50 L50 80 L67 50'],
  w: ['M20 50 L35 80 L50 54 L65 80 L80 50'],
  x: ['M35 50 L65 80', 'M65 50 L35 80'],
  y: ['M33 50 L51 80', 'M67 50 L31 118'],
  z: ['M35 50 L65 50 L35 80 L65 80']
};
// Écriture attachée de l'école française (niveau 3) : corps 1 interligne, d et t 2, boucles (b f h k l) 3, queues 2 sous la ligne.
const ATTACHEES = {
  a: ['M58 57 C56 54 53 52.5 50 52.5 C44 52.5 41 57 41 62 C41 67 44 71.5 50 71.5 C54 71.5 58 67 58 60 L58 52.5 L58 67 C58 70 59.5 71.5 61.5 71.5 C63.5 71.5 65 70.5 66 69'],
  b: ['M38 71.5 C50 71.5 57 40 57 15 C57 8 55.5 4.5 53 4.5 C50 4.5 48.5 8 48.5 14 L48.5 62 C48.5 68 50.5 71.5 54.5 71.5 C59.5 71.5 62 67 62 62 C62 57.5 60.5 54.5 58 52.5'],
  c: ['M59 56 C57 53.5 54 52.5 51 52.5 C45 52.5 41.5 57 41.5 62 C41.5 67 45 71.5 51 71.5 C55 71.5 58 70 60 67'],
  d: ['M58 57 C56 54 53 52.5 50 52.5 C44 52.5 41 57 41 62 C41 67 44 71.5 50 71.5 C54 71.5 58 67 58 60 L58 28.5 L58 67 C58 70 59.5 71.5 61.5 71.5 C63.5 71.5 65 70.5 66 69'],
  e: ['M37 71.5 C46 71.5 58 66 58 58 C58 54.5 55.5 52.5 52 52.5 C46.5 52.5 43.5 57 43.5 62 C43.5 67 47 71.5 53 71.5 C57.5 71.5 61 70 63 67'],
  f: ['M38 71.5 C50 71.5 57 40 57 15 C57 8 55.5 4.5 53 4.5 C50 4.5 48.5 8 48.5 14 L48.5 110 C48.5 116 50 119.5 53 119.5 C56 119.5 57 116 57 110 C57 96 53 78 48.5 64 C52 65 55 64 58 62'],
  g: ['M58 57 C56 54 53 52.5 50 52.5 C44 52.5 41 57 41 62 C41 67 44 71.5 50 71.5 C54 71.5 58 67 58 60 L58 52.5 L58 108 C58 115 55.5 119.5 52.5 119.5 C49.5 119.5 47.5 116 47.5 110 C47.5 96 55 80 66 71.5'],
  h: ['M38 71.5 C50 71.5 57 40 57 15 C57 8 55.5 4.5 53 4.5 C50 4.5 48.5 8 48.5 14 L48.5 71.5 L48.5 62 C48.5 56.5 51.5 52.5 56 52.5 C60 52.5 62 55 62 59 L62 67 C62 70 63.5 71.5 65.5 71.5 C67.5 71.5 69 70.5 70 69'],
  i: ['M48 52.5 L48 67 C48 70 49.5 71.5 51.5 71.5 C53.5 71.5 55 70.5 56 69', 'M48 40 L48 42'],
  j: ['M54 52.5 L54 108 C54 115 51.5 119.5 48.5 119.5 C45.5 119.5 43.5 116 43.5 110 C43.5 96 51 80 62 71.5', 'M54 40 L54 42'],
  k: ['M38 71.5 C50 71.5 57 40 57 15 C57 8 55.5 4.5 53 4.5 C50 4.5 48.5 8 48.5 14 L48.5 71.5 L48.5 63 C50 57 54 52.5 58 52.5 C61 52.5 62.5 54 62.5 56 C62.5 60 56 62.5 49.5 63 C54 63 56 71.5 62 71.5 C65 71.5 67 70.5 68.5 68.5'],
  l: ['M38 71.5 C50 71.5 57 40 57 15 C57 8 55.5 4.5 53 4.5 C50 4.5 48.5 8 48.5 14 L48.5 67 C48.5 70 50.0 71.5 52.0 71.5 C54.0 71.5 55.5 70.5 56.5 69'],
  m: ['M28 59 C28 55 30 52.5 33 52.5 C36 52.5 37.5 55 37.5 59 L37.5 71.5 L37.5 60 C37.5 55.5 40.5 52.5 44.5 52.5 C49 52.5 51 55.5 51 59 L51 71.5 L51 60 C51 55.5 54 52.5 58 52.5 C62.5 52.5 64.5 55.5 64.5 59 L64.5 67 C64.5 70 66.0 71.5 68.0 71.5 C70.0 71.5 71.5 70.5 72.5 69'],
  n: ['M35 59 C35 55 37 52.5 40 52.5 C43 52.5 44.5 55 44.5 59 L44.5 71.5 L44.5 60 C44.5 55.5 47.5 52.5 51.5 52.5 C56 52.5 58 55.5 58 59 L58 67 C58 70 59.5 71.5 61.5 71.5 C63.5 71.5 65 70.5 66 69'],
  o: ['M50 52.5 C44.5 52.5 41.5 57 41.5 62 C41.5 67 44.5 71.5 50 71.5 C55.5 71.5 58.5 67 58.5 62 C58.5 57 55.5 52.5 50 52.5'],
  p: ['M43 52.5 L43 119.5', 'M43 62 C43 55.5 46.5 52.5 51 52.5 C56 52.5 58 55.5 57.5 59 L56.5 66 C56 70 58 71.5 60 71.5 C62 71.5 63.5 70.5 64.5 69'],
  q: ['M58 57 C56 54 53 52.5 50 52.5 C44 52.5 41 57 41 62 C41 67 44 71.5 50 71.5 C54 71.5 58 67 58 60 L58 52.5 L58 119.5'],
  r: ['M37 71.5 C43 71.5 46.5 62 47 52.5 C47 54.5 48.5 55.5 51 55 L55 54 C58 53.5 60 54.5 59.5 58 L58.5 66 C58 70 60 71.5 62 71.5 C64 71.5 65.5 70.5 66.5 69'],
  s: ['M37 71.5 C44 71.5 49 62 50 52.5 C50 58 58.5 60 58.5 66 C58.5 69.5 55.5 71.5 52 71.5 C49.5 71.5 47.5 70.5 46 69'],
  t: ['M49 28.5 L49 67 C49 70 50.5 71.5 52.5 71.5 C54.5 71.5 56 70.5 57 69', 'M43 50 L55 50'],
  u: ['M41 52.5 L41 63 C41 68.5 44 71.5 48.5 71.5 C53.5 71.5 57 68.5 57 63 L57 52.5 L57 67 C57 70 58.5 71.5 60.5 71.5 C62.5 71.5 64 70.5 65 69'],
  v: ['M37 59 C37 55 39 52.5 41.5 52.5 C44.5 52.5 45.5 55 45.5 59 L45.5 63 C45.5 68.5 48 71.5 52 71.5 C57 71.5 59.5 67 59.5 62 C59.5 57.5 58 54.5 56 52.5'],
  w: ['M28 59 C28 55 30 52.5 32.5 52.5 C35.5 52.5 36.5 55 36.5 59 L36.5 63 C36.5 68.5 39 71.5 43.5 71.5 C48 71.5 51 68.5 51 63 L51 52.5 L51 63 C51 68.5 53.5 71.5 57.5 71.5 C62.5 71.5 65 67 65 62 C65 57.5 63.5 54.5 61.5 52.5'],
  x: ['M39 57 C40 54 42 52.5 44.5 52.5 C48.5 52.5 50 57 50 62 C50 67 48.5 71.5 44.5 71.5 C42 71.5 40 70 39 67.5', 'M61 57 C60 54 58 52.5 55.5 52.5 C51.5 52.5 50 57 50 62 C50 67 51.5 71.5 55.5 71.5 C58 71.5 60 70 61 67.5'],
  y: ['M41 52.5 L41 63 C41 68.5 44 71.5 48.5 71.5 C53.5 71.5 57 68.5 57 63 L57 52.5 L57 108 C57 115 54.5 119.5 51.5 119.5 C48.5 119.5 46.5 116 46.5 110 C46.5 96 54 80 65 71.5'],
  z: ['M42 56 C43.5 53.5 46 52.5 49 52.5 C53 52.5 55 54.5 55 57 C55 61 50 64 46 66 C51 65 55 69 55 78 L55 108 C55 115 52.5 119.5 49.5 119.5 C46.5 119.5 44.5 116 44.5 110 C44.5 96 52 80 63 71.5']
};
LIGNES.attachees = { base: 74, pas: 24 };
const lignesDe = c => /[A-Z]/.test(c) ? LIGNES.grandes : LIGNES.petites;
// Les lignes du cahier, en SVG : n interlignes au-dessus de la ligne foncée et 1 en dessous
const lignesSvg = (l, x1, x2, n, gras = 1, dessous = 1) => { let h = ''; for (let k = -dessous; k <= n; k++) { const y = l.base - k * l.pas; h += `<line x1="${x1}" x2="${x2}" y1="${k ? y : y + .5}" y2="${k ? y : y + .5}" stroke="${k ? '#A9C4E8' : '#5B4B9A'}" stroke-width="${(k ? .6 : 1) * gras}"/>`; } return h; };
// Un mot écrit avec ces mêmes lettres, posé sur les lignes (fiches à imprimer) ; mot vide : les lignes seules
function motSurLignes(mot) {
  let x = 0, h = '';
  [...mot].forEach(c => {
    const t = LETTRES[c]; if (!t) { x += 24; return; }
    const xs = t.join(' ').match(/[A-Z][\d. ]+/g).flatMap(s => s.slice(1).trim().split(/\s+/).filter((_, i) => i % 2 === 0).map(Number));
    const g = Math.min(...xs), d = Math.max(...xs), grand = /[A-Z]/.test(c), e = grand ? 68 / 70 : 1;
    h += `<path transform="translate(${x + 4 - g * e} ${grand ? 12 - 16 * e : 0}) scale(${e})" d="${t.join(' ')}"/>`;
    x += (d - g) * e + 18;
  });
  x = Math.max(x - 10, 60);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -31 ${x} 154" preserveAspectRatio="xMidYMid meet" width="100%" height="100%">${lignesSvg(LIGNES.petites, -3000, 3000, 3, 3)}<g fill="none" stroke="#bdbdbd" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">${h}</g></svg>`;
}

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

  // attache : écriture attachée (les majuscules restent des lettres bâtons)
  function creer(conteneur, lettre, attache) {
    attache = !!(attache && ATTACHEES[lettre]);
    const gros = attache ? 5 : 8;
    conteneur.innerHTML = '';
    const svg = el('svg', { viewBox: '0 0 100 125', preserveAspectRatio: 'xMidYMid meet' });
    // lignes d'écriture
    const g = el('g', {}), l = attache ? LIGNES.attachees : lignesDe(lettre);
    g.innerHTML = lignesSvg(l, 0, 100, l === LIGNES.petites ? 2 : 3, 1, attache ? 2 : 1) + '<line x1="6" x2="6" y1="0" y2="125" stroke="#E58A8A" stroke-width=".7"/>';
    svg.appendChild(g);
    const traits = ((attache ? ATTACHEES : LETTRES)[lettre] || []);
    const fond = el('g', { fill: 'none', stroke: '#CFC8BC', 'stroke-width': gros, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    const plein = el('g', { fill: 'none', stroke: '#2C2A29', 'stroke-width': gros, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    const aide = el('g', { fill: 'none', stroke: '#3F6FA8', 'stroke-width': gros, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: '.8' });
    const encre = el('g', { fill: 'none', stroke: '#C7821F', 'stroke-width': gros, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    svg.append(fond, plein, aide, encre);
    conteneur.appendChild(svg);
    const chemins = traits.map(d => { fond.appendChild(el('path', { d })); const p = el('path', { d }); plein.appendChild(p); return p; });
    const pts = chemins.map(p => echantillons(p, attache ? 60 : 24));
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
      const marge = (opts.aide ? 1.4 : 1) * (attache ? .75 : 1), indiceApres = opts.aide ? 1 : 2;
      encre.setAttribute('stroke-width', opts.aide ? gros + 3 : gros);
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
