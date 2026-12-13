#!/usr/bin/env python3
# Fabrique langues/{en,es,pt,ar,zh,ja}.js : les textes de l'appli dans la langue des parents, et leurs sons Azure.
#  - TRADUCTIONS : clé = texte français exact. On part des traductions de l'appli de chinois (../langues/*.js, lues
#    sans jamais les modifier), puis le contenu des leçons (outils/contenu_langues.tsv, lecons.json pour en et zh),
#    puis les textes propres à l'appli d'anglais (outils/interface_langues.py), qui gagnent.
#  - SONS_LANGUE : les sons des phrases dites en français (consignes, jeux avec les parents, traductions des mots),
#    dans la langue des parents, avec la voix Azure de cette langue (clé dans AZURE_SPEECH_KEY).
# Usage (depuis anglais/) : python3 outils/langues.py   puis   python3 outils/construire.py
import json, os, re, subprocess, sys
from xml.sax.saxutils import escape

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHINOIS = os.path.join(os.path.dirname(ICI), 'langues')
sys.path.insert(0, os.path.join(ICI, 'outils'))
from interface_langues import TEXTES

LANGUES = ['en', 'es', 'pt', 'ar', 'zh', 'ja']
VOIX = {'en': ('en-GB', 'en-GB-SoniaNeural', '-8%'), 'es': ('es-ES', 'es-ES-ElviraNeural', '0%'),
        'pt': ('pt-PT', 'pt-PT-RaquelNeural', '0%'), 'ar': ('ar-SA', 'ar-SA-ZariyahNeural', '0%'),
        'zh': ('zh-CN', 'zh-CN-XiaoxiaoNeural', '0%'), 'ja': ('ja-JP', 'ja-JP-NanamiNeural', '0%')}
REGION = 'francecentral'

def cle_son(texte, lang):
    x = 0x811c9dc5
    b = texte.encode('utf-16-le')
    for i in range(0, len(b), 2):
        x ^= b[i] | (b[i + 1] << 8)
        x = (x * 0x01000193) & 0xffffffff
    return f'{lang}_{x:08x}'

def ssml(texte, lang):
    loc, voix, vitesse = VOIX[lang]
    m = re.fullmatch(r'([A-Z]), (.+)', texte) if lang == 'en' else None
    corps = f'<say-as interpret-as="characters">{m.group(1)}</say-as><break time="450ms"/>{escape(m.group(2))}' if m else escape(texte)
    return (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{loc}">'
            f'<voice name="{voix}"><prosody rate="{vitesse}">{corps}</prosody></voice></speak>')

def charger_chinois(l):
    s = open(os.path.join(CHINOIS, l + '.js'), encoding='utf-8').read()
    return json.loads(re.search(r'TRADUCTIONS = (\{.*?\n\});', s, re.S).group(1))

def contenu(lecons):
    """Le contenu des leçons : français -> chaque langue."""
    lignes = open(os.path.join(ICI, 'outils', 'contenu_langues.tsv'), encoding='utf-8').read().splitlines()
    tete = lignes[0].split('\t')
    t = {l: {} for l in LANGUES}
    for ligne in lignes[1:]:
        c = ligne.split('\t')
        for i, l in enumerate(tete[1:], 1):
            t[l][c[0]] = c[i]
    for le in lecons:
        elems = le['mots'] + le.get('phrases', []) + le['poeme']['lignes']
        for m in elems:
            t['en'].setdefault(m['fr'], m['en'])
            if m.get('zh'): t['zh'].setdefault(m['fr'], m['zh'])
            for en, fr, *zh in m.get('morceaux', []):
                t['en'].setdefault(fr, en)
                if zh and zh[0]: t['zh'].setdefault(fr, zh[0])
    return t

def dits_en_francais(lecons, html):
    """Toutes les phrases que l'appli dit en français (mêmes règles que construire.py)."""
    d = list(json.loads(re.search(r'const CONSIGNES_EN = (\{.*?\n\});', html, re.S).group(1)))
    for g in json.loads(re.search(r'^const JEUX_PARENTS = (\[.*\]);$', html, re.M).group(1)):
        d += [g['titre']] + g['etapes']
    for le in lecons:
        for m in le['mots'] + le.get('phrases', []) + le['poeme']['lignes']:
            d.append(m['fr'])
            d += [fr for en, fr, *zh in m.get('morceaux', [])]
    return list(dict.fromkeys(d))

def traduire_avec_lappli(html, trad, textes):
    """Traduit avec le vrai code tr() de index.html (même résultat que sur le téléphone)."""
    code = re.search(r'(// Phrases avec des nombres.*?)\n// Ce qui est en anglais', html, re.S).group(1)
    js = ("const fs=require('fs');const E=JSON.parse(fs.readFileSync(0,'utf8'));const TRADUCTIONS=E.trad;const LP='xx';"
          + code + "\nconsole.log(JSON.stringify(E.textes.map(t=>[tr(t),MOTIFS.length])));")
    r = subprocess.run(['node', '-e', js], input=json.dumps({'trad': trad, 'textes': textes}).encode(), capture_output=True, check=True)
    return [x[0] for x in json.loads(r.stdout)]

def fabriquer(liste):
    cle = os.environ.get('AZURE_SPEECH_KEY')
    manquants = [(l, t) for l, t in liste if not os.path.exists(os.path.join(ICI, 'sons', cle_son(t, l) + '.mp3'))]
    if manquants and not cle:
        sys.exit(f'{len(manquants)} sons manquants et pas de clé AZURE_SPEECH_KEY.')
    for k, (l, t) in enumerate(manquants):
        sortie = os.path.join(ICI, 'sons', cle_son(t, l) + '.mp3')
        r = subprocess.run(['curl', '-s', '-f', '--retry', '4', '--retry-all-errors', '-X', 'POST',
                            f'https://{REGION}.tts.speech.microsoft.com/cognitiveservices/v1',
                            '-H', f'Ocp-Apim-Subscription-Key: {cle}', '-H', 'Content-Type: application/ssml+xml',
                            '-H', 'X-Microsoft-OutputFormat: audio-24khz-48kbitrate-mono-mp3',
                            '-H', 'User-Agent: petit-ours-anglais', '--data-binary', '@-', '-o', sortie],
                           input=ssml(t, l).encode('utf-8'))
        if r.returncode or os.path.getsize(sortie) < 500:
            if os.path.exists(sortie): os.remove(sortie)
            sys.exit(f'Échec Azure pour {l}: {t!r}')
        if (k + 1) % 50 == 0 or k + 1 == len(manquants): print(f'  {k + 1}/{len(manquants)} sons')

def main():
    lecons = json.load(open(os.path.join(ICI, 'outils', 'lecons.json'), encoding='utf-8'))
    html = open(os.path.join(ICI, 'index.html'), encoding='utf-8').read()
    cont = contenu(lecons)
    dits = dits_en_francais(lecons, html)
    colonnes = {l: i for i, l in enumerate(LANGUES, 1)}
    for l in LANGUES:
        trad = charger_chinois(l)
        trad.update(cont[l])
        for ligne in TEXTES:
            assert len(ligne) == 7, ligne[0]
            trad[ligne[0]] = ligne[colonnes[l]]
        dites = traduire_avec_lappli(html, trad, dits)
        oublis = [(f, d) for f, d in zip(dits, dites) if f == d and re.search(r'[a-zà-ÿ]{3}', f) and f not in trad]
        for f, _ in oublis: print(f'  [{l}] pas de traduction pour : {f}')
        sons = sorted({cle_son(d, l) for d in dites})
        if not os.environ.get("SANS_SONS"): fabriquer(sorted({(l, d) for d in dites}))
        with open(os.path.join(ICI, 'langues', l + '.js'), 'w', encoding='utf-8') as f:
            f.write(f'// Langue des parents : {l}. Fichier fabriqué par outils/langues.py (ne pas modifier à la main).\n'
                    '// Traductions faites par Claude : à faire relire par une personne de cette langue avant toute vente.\n')
            f.write('TRADUCTIONS = ' + json.dumps(trad, ensure_ascii=False, indent=0) + ';\n')
            f.write('SONS_LANGUE = ' + json.dumps(sons) + ';\n')
        print(f'{l} : {len(trad)} traductions, {len(sons)} sons')
        if oublis: sys.exit(f'{len(oublis)} phrases dites sans traduction en {l}.')

main()
