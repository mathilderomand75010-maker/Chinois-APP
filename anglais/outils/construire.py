#!/usr/bin/env python3
# Construit l'appli d'anglais à partir de outils/lecons.json :
#  1. met les leçons dans index.html
#  2. fabrique les sons manquants avec Microsoft Azure (clé dans la variable AZURE_SPEECH_KEY, jamais dans l'appli)
#  3. récupère les dessins 3D Fluent Emoji (licence MIT) manquants
#  4. écrit sw.js (liste des fichiers gardés sur le téléphone pour marcher sans internet)
# Usage : python3 outils/construire.py   (depuis le dossier anglais/)
import hashlib, json, os, re, shutil, subprocess, sys, tempfile, unicodedata
from concurrent.futures import ThreadPoolExecutor
from xml.sax.saxutils import escape

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # dossier anglais/
REGION = 'francecentral'
VOIX = {'en': ('en-GB', 'en-GB-SoniaNeural', '-8%'), 'fr': ('fr-FR', 'fr-FR-VivienneMultilingualNeural', '0%'),
        'zh': ('zh-CN', 'zh-CN-XiaoxiaoNeural', '0%')}
CIBLE_LUFS = -11  # le limiteur de l'appli enlève environ 1 dB
MOT_RE = re.compile(r"[A-Za-z][A-Za-z']*(?:-[A-Za-z']+)*")

def cle_son(texte, lang):
    x = 0x811c9dc5
    b = texte.encode('utf-16-le')
    for i in range(0, len(b), 2):
        x ^= b[i] | (b[i + 1] << 8)
        x = (x * 0x01000193) & 0xffffffff
    return f'{lang}_{x:08x}'

def dit(m):
    # alphabet : le nom de la lettre, son bruit, puis le mot (même texte que dans parler() de index.html)
    return f"{m['lettre']}, {m['lettre'].lower()}, {m['en']}" if m.get('lettre') else m['en']

# Le bruit de chaque lettre (méthode « phonics », alphabet phonétique)
BRUITS = dict(A='æ', B='bə', C='kə', D='də', E='ɛ', F='f', G='ɡə', H='hə', I='ɪ', J='dʒə', K='kə', L='l', M='m', N='n', O='ɒ', P='pə',
              Q='kwə', R='ɹə', S='s', T='tə', U='ʌ', V='v', W='wə', X='ks', Y='jə', Z='z')
LETTRE_RE = re.compile(r'([A-Z]), ([a-z]), (.+)')

def textes(lecons, html):
    t = set()
    consignes = json.loads(re.search(r'const CONSIGNES_EN = (\{.*?\n\});', html, re.S).group(1))
    for fr, en in consignes.items():
        t.add(('fr', fr)); t.add(('en', en))
    zh = json.loads(re.search(r'const CONSIGNES_ZH = (\{.*?\n\});', html, re.S).group(1))
    for fr, z in zh.items():
        assert fr in consignes, fr
        t.add(('zh', z))
    t.add(('en', 'Well done!'))
    # jeux avec les parents (lus à voix haute avec 🔊 Écouter)
    jp = json.loads(re.search(r'^const JEUX_PARENTS = (\[.*\]);$', html, re.M).group(1))
    for g in jp:
        for x in [g['titre']] + g['etapes']:
            t.add(('fr', x))
    for l in lecons:
        for m in l['mots'] + l.get('phrases', []):
            t.add(('en', dit(m))); t.add(('fr', m['fr']))
            if m.get('zh'): t.add(('zh', m['zh']))
        for v in l['poeme']['lignes']:
            t.add(('en', v['en'])); t.add(('fr', v['fr']))
            if v.get('zh'): t.add(('zh', v['zh']))
            for w in MOT_RE.findall(v['en']):
                t.add(('en', w))
            for en, fr, *zh in v.get('morceaux', []):
                t.add(('en', en)); t.add(('fr', fr))
                if zh and zh[0]: t.add(('zh', zh[0]))
    return t

def ssml(texte, lang, brut=None):
    loc, voix, vitesse = VOIX[lang]
    corps = brut or escape(texte)
    return (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{loc}">'
            f'<voice name="{voix}"><prosody rate="{vitesse}">{corps}</prosody></voice></speak>')

def azure(xml, sortie, cle):
    r = subprocess.run(['curl', '-s', '-f', '--retry', '4', '--retry-all-errors', '-X', 'POST',
                        f'https://{REGION}.tts.speech.microsoft.com/cognitiveservices/v1',
                        '-H', f'Ocp-Apim-Subscription-Key: {cle}',
                        '-H', 'Content-Type: application/ssml+xml',
                        '-H', 'X-Microsoft-OutputFormat: audio-24khz-48kbitrate-mono-mp3',
                        '-H', 'User-Agent: petit-ours-anglais',
                        '--data-binary', '@-', '-o', sortie], input=xml.encode('utf-8'))
    return not r.returncode and os.path.getsize(sortie) >= 500

def fabriquer_lettre(m, sortie, cle):
    """Nom de la lettre, son bruit deux fois, le mot : 3 voix à part, mises au même volume, avec de vrais silences entre elles."""
    L, _, mot = m.groups()
    bruit = f'<prosody rate="-30%"><phoneme alphabet="ipa" ph="{BRUITS[L]}">{L.lower()}</phoneme></prosody>'
    with tempfile.TemporaryDirectory() as d:
        for i, brut in enumerate([f'<prosody rate="-15%"><say-as interpret-as="characters">{L}</say-as></prosody>', bruit, escape(mot)]):
            if not azure(ssml('', 'en', brut), f'{d}/{i}.mp3', cle): return False
        coupe = 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse'
        prets = []
        for i in range(3):
            # même niveau de voix pour les 3 (les « s », « f », « v » sont faibles)
            e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{d}/{i}.mp3', '-af', coupe + ',volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
            moyen, crete = (float(re.search(k + r'_volume: (-?[\d.]+)', e).group(1)) for k in ('mean', 'max'))
            prets.append(f'[{i}]{coupe},volume={min(-16 - moyen, -2 - crete):.1f}dB,apad=pad_dur={[0.45, 0.35, 0.3][i]}[v{i}]')
        filtre = ';'.join(prets) + ';[v1]asplit[b1][b2];[v0][b1][b2][v2]concat=n=4:v=0:a=1,adelay=100'
        return subprocess.run(['ffmpeg', '-v', 'error', '-y'] + sum([['-i', f'{d}/{i}.mp3'] for i in range(3)], []) +
                              ['-filter_complex', filtre, '-ar', '24000', '-ac', '1', '-b:a', '48k', sortie]).returncode == 0

def fabriquer_sons(liste, garder_aussi=()):
    cle = os.environ.get('AZURE_SPEECH_KEY')
    os.makedirs(os.path.join(ICI, 'sons'), exist_ok=True)
    manquants = [(lang, t) for lang, t in sorted(liste) if not os.path.exists(os.path.join(ICI, 'sons', cle_son(t, lang) + '.mp3'))]
    if manquants and not cle:
        sys.exit(f'{len(manquants)} sons manquants et pas de clé AZURE_SPEECH_KEY.')
    for k, (lang, t) in enumerate(manquants):
        sortie = os.path.join(ICI, 'sons', cle_son(t, lang) + '.mp3')
        m = LETTRE_RE.fullmatch(t) if lang == 'en' else None
        if not (fabriquer_lettre(m, sortie, cle) if m else azure(ssml(t, lang), sortie, cle)):
            if os.path.exists(sortie): os.remove(sortie)
            sys.exit(f'Échec Azure pour {lang}: {t!r}')
        print(f'  son {k + 1}/{len(manquants)} {lang}: {t}')
    # on enlève les sons qui ne servent plus
    garder = {cle_son(t, lang) + '.mp3' for lang, t in liste} | {k + '.mp3' for k in garder_aussi}
    for f in os.listdir(os.path.join(ICI, 'sons')):
        if f not in garder: os.remove(os.path.join(ICI, 'sons', f))
    return sorted(f[:-4] for f in garder)

# ---------- volume : combien de dB ajouter à chaque voix pour arriver à environ -12 LUFS ----------
def gains(sons):
    def un(s):
        r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', os.path.join(ICI, 'sons', s + '.mp3'),
                            '-af', 'apad=pad_dur=1,ebur128', '-f', 'null', '-'], capture_output=True, text=True)
        i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1])
        return chr(65 + max(0, min(14, round(CIBLE_LUFS - i))))  # A = 0 dB, B = +1 dB…
    with ThreadPoolExecutor() as ex:
        return ''.join(ex.map(un, sons))

# ---------- dessins ----------
def graphemes(chaines):
    js = ("const s=new Intl.Segmenter();const r=new Set();for(const t of JSON.parse(process.argv[1]))for(const x of s.segment(t))r.add(x.segment);"
          "console.log(JSON.stringify([...r].map(g=>[g,[...g].map(c=>c.codePointAt(0)).filter(c=>c!==0xfe0f).map(c=>c.toString(16)).join('-')])))")
    return json.loads(subprocess.check_output(['node', '-e', js, json.dumps(chaines)]))

# noms des dossiers Fluent quand ils diffèrent du nom Unicode
NOMS = {'🔵': 'Blue circle', '🟣': 'Purple circle', '🟤': 'Brown circle', '👈': 'Backhand index pointing left',
        '👉': 'Backhand index pointing right', '🤷': 'Person shrugging', '☝️': 'Index pointing up', '🧎': 'Person kneeling',
        '💨': 'Dashing away', '⛈️': 'Cloud with lightning and rain', '🥵': 'Hot face', '🥶': 'Cold face',
        '🌦️': 'Sun behind rain cloud', '🖐️': 'Hand with fingers splayed', '🟠': 'Orange circle', '🔤': 'Input latin letters', '📆': 'Tear-off calendar', '🚂': 'Locomotive',
        '👨‍👩‍👧‍👦': 'Family man, woman, girl, boy', '👨‍👩‍👧': 'Family man, woman, girl'}

def noms_fluent(g):
    cps = [ord(c) for c in g if ord(c) != 0xfe0f]
    noms = [NOMS[g]] if g in NOMS else []
    if len(cps) == 2 and cps[1] == 0x20e3:
        noms.append(f'Keycap {chr(cps[0])}')
    if len(cps) == 1:
        try: n = unicodedata.name(chr(cps[0])).lower()
        except ValueError: return []
        base = n[0].upper() + n[1:]
        noms += [base, base.replace(' face', ''), base.replace('-', ' ')]
    return list(dict.fromkeys(noms))

def recuperer_dessins(chaines):
    os.makedirs(os.path.join(ICI, 'images'), exist_ok=True)
    chinois = os.path.join(os.path.dirname(ICI), 'images')
    ok = []
    for g, code in graphemes(chaines):
        if not any(ord(c) > 0x2000 for c in g): continue
        dest = os.path.join(ICI, 'images', code + '.webp')
        if os.path.exists(dest): ok.append(code); continue
        src = os.path.join(chinois, code + '.webp')
        if os.path.exists(src):  # même dessin que l'appli de chinois (copie, sans rien y changer)
            shutil.copy(src, dest); ok.append(code); continue
        for nom in noms_fluent(g):
            f1 = nom.lower().replace(',', '').replace(' ', '_').replace(':', '')
            f2 = f1.replace('-', '_')
            for chemin in (f'{nom}/3D/{f1}_3d.png', f'{nom}/3D/{f2}_3d.png', f'{nom}/Default/3D/{f1}_3d_default.png', f'{nom}/Default/3D/{f2}_3d_default.png'):
                url = 'https://raw.githubusercontent.com/microsoft/fluentui-emoji/main/assets/' + chemin.replace(' ', '%20').replace(',', '%2C')
                tmp = '/tmp/dessin.png'
                if subprocess.run(['curl', '-s', '-f', '-o', tmp, url]).returncode == 0:
                    from PIL import Image
                    Image.open(tmp).convert('RGBA').resize((128, 128), Image.LANCZOS).save(dest, 'WEBP', quality=82)
                    ok.append(code); print('  dessin', g, nom); break
            if os.path.exists(dest): break
        else:
            print('  pas de dessin pour', g, code)
    return sorted(set(ok))

def main():
    lecons = json.load(open(os.path.join(ICI, 'outils', 'lecons.json'), encoding='utf-8'))
    p = os.path.join(ICI, 'index.html')
    html = open(p, encoding='utf-8').read()
    # sons de la langue des parents (langues/xx.js, fabriqués par outils/langues.py) : gardés à part, hors de sw.js
    sons_langues, langues_sons = set(), {}
    for f in sorted(os.listdir(os.path.join(ICI, 'langues'))):
        m = re.search(r'^SONS_LANGUE = (\[.*\]);$', open(os.path.join(ICI, 'langues', f), encoding='utf-8').read(), re.M)
        if m: sons_langues |= set(json.loads(m.group(1)))
        if m: langues_sons[f] = json.loads(m.group(1))
    tous = fabriquer_sons(textes(lecons, html), garder_aussi=sons_langues)
    for f, liste in langues_sons.items():
        chemin = os.path.join(ICI, 'langues', f)
        js = re.sub(r'^GAINS_LANGUE = .*\n', '', open(chemin, encoding='utf-8').read(), flags=re.M)
        open(chemin, 'w', encoding='utf-8').write(js + 'GAINS_LANGUE = ' + json.dumps(gains(liste)) + ';\n')
    base = {cle_son(t, l) for l, t in textes(lecons, html)}
    sons = [x for x in tous if x in base]
    autocollants = json.loads(re.search(r'const AUTOCOLLANTS = (\[.*?\]);', html).group(1))
    chaines = [m.get('emoji', '') for l in lecons for m in l['mots'] + l.get('phrases', []) + l['poeme']['lignes']]
    chaines += autocollants + ['🧸😋🙈🍯🥉🥈🥇']
    images = recuperer_dessins(chaines)
    def remplace(motif, nouveau):
        assert re.search(motif, html, flags=re.M), motif
        return re.sub(motif, lambda m: nouveau, html, count=1, flags=re.M)
    html = remplace(r'^(/\*LECONS\*/|const LECONS = .*)$', 'const LECONS = ' + json.dumps(lecons, ensure_ascii=False) + ';')
    html = remplace(r'^(/\*SONS\*/|const SONS = .*)$', 'const SONS = new Set(' + json.dumps(sons) + ');')
    html = remplace(r'^(/\*GAINS\*/|const GAINS = .*)$', 'const GAINS = {}; [...SONS].forEach((k, i) => { GAINS[k] = ' + json.dumps(gains(sons)) + '.charCodeAt(i) - 65; });')
    html = remplace(r'^(/\*IMAGES\*/|const IMAGES = .*)$', 'const IMAGES = new Set(' + json.dumps(images) + ');')
    open(p, 'w', encoding='utf-8').write(html)
    # sw.js
    fichiers = ['./', 'index.html', 'lettres.js', 'manifest.json', 'icone-192.png', 'icone-512.png', 'pdf/jspdf.umd.min.js', 'pdf/html2canvas.min.js', 'polices/ecole.woff2'] + \
               ['langues/' + f for f in sorted(os.listdir(os.path.join(ICI, 'langues')))] + \
               [f'sons/{s}.mp3' for s in sons] + [f'images/{i}.webp' for i in images] + \
               sorted('images/mots/' + f for f in os.listdir(os.path.join(ICI, 'images', 'mots')))
    h = hashlib.sha1()
    for f in fichiers[1:]:
        h.update(open(os.path.join(ICI, f), 'rb').read())
    modele = open(os.path.join(ICI, 'outils', 'sw-modele.js'), encoding='utf-8').read()
    sw = modele.replace('__VERSION__', 'anglais-' + h.hexdigest()[:10]).replace('__FICHIERS__', json.dumps(fichiers))
    open(os.path.join(ICI, 'sw.js'), 'w', encoding='utf-8').write(sw)
    # version.txt : la même date que « Version du … » dans ⚙️ (sert au bandeau « Nouvelle version »)
    v = re.search(r'id="version-appli">Version du ([^<]+)<', html).group(1).strip()
    open(os.path.join(ICI, 'version.txt'), 'w', encoding='utf-8').write(v + '\n')
    print(f'OK : {len(lecons)} leçons, {len(sons)} sons, {len(images)} dessins.')

main()
