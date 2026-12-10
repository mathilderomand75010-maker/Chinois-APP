#!/usr/bin/env python3
# Paroles des chansons du livre « LPT 三语宝贝学前班 » (pages 19 à 28), avec traduction, dessins et petits morceaux.
# Met à jour outils/lecons.json, puis lancer outils/construire.py.
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
T = "Tell me, tell me, what do you see?"
TT = ("Dis-moi, dis-moi, qu'est-ce que tu vois ?", "👀❓", [["tell me", "dis-moi"], ["what do you see", "qu'est-ce que tu vois"]])
RC = [("Rainbow colours everywhere,", "Les couleurs de l'arc-en-ciel partout,", "🌈", [["rainbow colours", "les couleurs de l'arc-en-ciel"], ["everywhere", "partout"]]),
      ("Red, orange, yellow, green,", "Rouge, orange, jaune, vert,", "🔴🟠🟡🟢", [["red, orange", "rouge, orange"], ["yellow, green", "jaune, vert"]]),
      ("Rainbow colours everywhere,", "Les couleurs de l'arc-en-ciel partout,", "🌈", []),
      ("Blue, purple, pink!", "Bleu, violet, rose !", "🔵🟣🩷", [["blue, purple, pink", "bleu, violet, rose"]])]
def vu(objet, fr_objet, couleur, fr_couleur, emo, art='a'):
    return [(T,) + TT, (f"I see {art} {objet}, and it's {couleur}!", f"Je vois {fr_objet}, et c'est {fr_couleur} !", emo,
             [[f"I see {art} {objet}", f"je vois {fr_objet}"], [f"and it's {couleur}", f"et c'est {fr_couleur}"]])]
FAM = ("This is my great family. Mother, father, me.", "Voici ma super famille. Maman, papa, moi.", "👩👨🧒",
       [["this is my great family", "voici ma super famille"], ["mother, father, me", "maman, papa, moi"]])
def jour(j, fr_j, fruit, fr_fruit, emo, verbe='I eat'):
    l = f"{j} {verbe} {fruit}." if verbe else f"{j} some {fruit}."
    f = f"Le {fr_j}, je mange {fr_fruit}." if verbe else f"Le {fr_j}, un peu de {fr_fruit}."
    return [(l, f, emo, [[j, f"le {fr_j}"], [f"I eat {fruit}" if verbe else f"some {fruit}", f"je mange {fr_fruit}" if verbe else f"un peu de {fr_fruit}"]]),
            (f"({l})", f"({f})", emo, [])]
SEMAINE = ("Mondays, Tuesdays, Wednesdays, Thursdays, Fridays, Saturdays, Sundays!", "Le lundi, le mardi, le mercredi, le jeudi, le vendredi, le samedi, le dimanche !", "📅",
           [["Mondays, Tuesdays", "le lundi, le mardi"], ["Wednesdays, Thursdays", "le mercredi, le jeudi"], ["Fridays, Saturdays, Sundays", "le vendredi, le samedi, le dimanche"]])
FRUIT = ("I eat fruit (I eat fruit), every single day!", "Je mange des fruits (je mange des fruits), tous les jours !", "🍎🍐🍒",
         [["I eat fruit", "je mange des fruits"], ["every single day", "tous les jours"]])
def emotion(adj, fr_adj, geste, fr_geste, emo, bruit, fr_bruit):
    return [(f"What do you do when you're {adj}?", f"Que fais-tu quand tu es {fr_adj} ?", emo + "❓", [["what do you do", "que fais-tu"], [f"when you're {adj}", f"quand tu es {fr_adj}"]]),
            (f"When I'm {adj}, I {geste}.", f"Quand je suis {fr_adj}, je {fr_geste}.", emo, [[f"when I'm {adj}", f"quand je suis {fr_adj}"], [f"I {geste}", f"je {fr_geste}"]]),
            (f"When I'm {adj} {adj} {adj}, I {geste_triple(geste)}.", f"Quand je suis {fr_adj}, {fr_adj}, {fr_adj}, je {fr_geste}.", emo, [])] + \
           ([(bruit, fr_bruit, emo, [[bruit.rstrip('!'), fr_bruit.rstrip(' !')]])] if bruit else [])
def geste_triple(g):
    # le livre ne répète que les gestes d'un seul mot (laugh laugh laugh, cry cry cry)
    return ' '.join([g] * 3) if ' ' not in g else g
CHANSONS = {
1: ("The ABC Song", [
  ("A B C D E F G,", "A B C D E F G,", "🔤", [["A B C D", "A B C D"], ["E F G", "E F G"]]),
  ("H I J K L M N O P,", "H I J K L M N O P,", "🔤", [["H I J K", "H I J K"], ["L M N O P", "L M N O P"]]),
  ("Q R S T U V,", "Q R S T U V,", "🔤", [["Q R S", "Q R S"], ["T U V", "T U V"]]),
  ("W X, Y and Z.", "W X, Y et Z.", "🔤", [["W X", "W X"], ["Y and Z", "Y et Z"]]),
  ("Now I know my ABCs,", "Maintenant je connais mon alphabet,", "😊", [["now I know", "maintenant je connais"], ["my ABCs", "mon alphabet"]]),
  ("Next time won't you sing with me!", "La prochaine fois, chante avec moi !", "🎶", [["next time", "la prochaine fois"], ["sing with me", "chante avec moi"]])]),
2: ("Ten Little Fingers Song", [
  ("One little, two little, three little fingers,", "Un petit, deux petits, trois petits doigts,", "1️⃣2️⃣3️⃣", [["one little", "un petit"], ["two little", "deux petits"], ["three little fingers", "trois petits doigts"]]),
  ("Four little, five little, six little fingers,", "Quatre petits, cinq petits, six petits doigts,", "4️⃣5️⃣6️⃣", [["four little", "quatre petits"], ["five little", "cinq petits"], ["six little fingers", "six petits doigts"]]),
  ("Seven little, eight little, nine little fingers,", "Sept petits, huit petits, neuf petits doigts,", "7️⃣8️⃣9️⃣", [["seven little", "sept petits"], ["eight little", "huit petits"], ["nine little fingers", "neuf petits doigts"]]),
  ("Ten fingers on my hands.", "Dix doigts sur mes mains.", "🔟🖐️", [["ten fingers", "dix doigts"], ["on my hands", "sur mes mains"]]),
  ("Ten little, nine little, eight little fingers,", "Dix petits, neuf petits, huit petits doigts,", "🔟9️⃣8️⃣", [["ten little", "dix petits"]]),
  ("Seven little, six little, five little fingers,", "Sept petits, six petits, cinq petits doigts,", "7️⃣6️⃣5️⃣", []),
  ("Four little, three little, two little fingers,", "Quatre petits, trois petits, deux petits doigts,", "4️⃣3️⃣2️⃣", []),
  ("One finger on my hand.", "Un doigt sur ma main.", "☝️", [["one finger", "un doigt"], ["on my hand", "sur ma main"]])]),
3: ("Rainbow Colours Song",
  vu('apple', 'une pomme', 'red', 'rouge', '🍎🔴', 'an') + vu('carrot', 'une carotte', 'orange', 'orange', '🥕🟠') +
  vu('lemon', 'un citron', 'yellow', 'jaune', '🍋🟡') + vu('frog', 'une grenouille', 'green', 'vert', '🐸🟢') + RC +
  vu('fish', 'un poisson', 'blue', 'bleu', '🐟🔵') + vu('flower', 'une fleur', 'purple', 'violet', '🌸🟣') +
  vu('flamingo', 'un flamant rose', 'pink', 'rose', '🦩🩷') + RC +
  [("Red, orange, yellow, green, blue, purple, pink!", "Rouge, orange, jaune, vert, bleu, violet, rose !", "🌈", [])]),
4: ("This Is My Great Family", [
  FAM, FAM[:3] + ([],),
  ("This is my sister. This is my brother.", "Voici ma sœur. Voici mon frère.", "👧👦", [["this is my sister", "voici ma sœur"], ["this is my brother", "voici mon frère"]]),
  ("Grandmother, grandfather, aunt, uncle, cousin.", "Grand-mère, grand-père, tante, oncle, cousin.", "👵👴👩🧔🧒", [["grandmother, grandfather", "grand-mère, grand-père"], ["aunt, uncle, cousin", "tante, oncle, cousin"]]),
  FAM[:3] + ([],)]),
5: ("Old MacDonald Song", [
  ("Old MacDonald had a farm. E-I-E-I-O.", "Le vieux MacDonald avait une ferme. I-A-I-A-O.", "👴🚜", [["Old MacDonald", "le vieux MacDonald"], ["had a farm", "avait une ferme"], ["E-I-E-I-O", "I-A-I-A-O"]]),
  ("And on that farm he had a pig. E-I-E-I-O.", "Et dans cette ferme il avait un cochon. I-A-I-A-O.", "🐷", [["on that farm", "dans cette ferme"], ["he had a pig", "il avait un cochon"]]),
  ("With an oink oink here, and an oink oink there.", "Avec un groin groin ici, et un groin groin là.", "🐷👈👉", [["an oink oink here", "un groin groin ici"], ["an oink oink there", "un groin groin là"]]),
  ("Here an oink, there an oink,", "Ici un groin, là un groin,", "🐷🐷", [["here an oink", "ici un groin"], ["there an oink", "là un groin"]]),
  ("Everywhere an oink oink.", "Partout des groin groin.", "🐷🐷🐷", [["everywhere", "partout"]]),
  ("Old MacDonald had a farm. E-I-E-I-O.", "Le vieux MacDonald avait une ferme. I-A-I-A-O.", "👴🚜", [])]),
6: ("I Eat Fruit Song",
  [FRUIT, SEMAINE] + jour('Mondays', 'lundi', 'apples', 'des pommes', '🍎') + jour('Tuesdays', 'mardi', 'pears', 'des poires', '🍐') +
  jour('Wednesdays', 'mercredi', 'cherries', 'des cerises', '🍒') +
  [("Thursdays I don't care!", "Le jeudi, ça m'est égal !", "🤷", [["Thursdays", "le jeudi"], ["I don't care", "ça m'est égal"]]),
   ("(Thursdays I don't care!)", "(Le jeudi, ça m'est égal !)", "🤷", []),
   ("Naa, naa, na-na-na-naaa!", "Na, na, na-na-na-naa !", "🎶", [])] +
  [FRUIT[:3] + ([],), SEMAINE[:3] + ([],)] + jour('Fridays', 'vendredi', 'mangoes', 'des mangues', '🥭') +
  jour('Saturdays', 'samedi', 'grapes', 'raisin', '🍇', verbe=None) + jour('Sundays', 'dimanche', 'berries', 'des baies', '🫐') +
  [("I think that fruits are great!", "Je trouve que les fruits, c'est super !", "😋", [["I think", "je trouve"], ["fruits are great", "les fruits, c'est super"]]),
   ("(I think that fruits are great!)", "(Je trouve que les fruits, c'est super !)", "😋", [])]),
7: ("Head, Shoulders, Knees and Toes Song", [
  ("Head, shoulders, knees and toes, knees and toes.", "Tête, épaules, genoux et orteils, genoux et orteils.", "🧑🤷🧎🦶", [["head, shoulders", "tête, épaules"], ["knees and toes", "genoux et orteils"]]),
  ("Head, shoulders, knees and toes, knees and toes.", "Tête, épaules, genoux et orteils, genoux et orteils.", "🧑🤷🧎🦶", []),
  ("And eyes and ears and mouth and nose.", "Et les yeux, les oreilles, la bouche et le nez.", "👀👂👄👃", [["eyes and ears", "les yeux et les oreilles"], ["mouth and nose", "la bouche et le nez"]]),
  ("Head, shoulders, knees and toes, knees and toes.", "Tête, épaules, genoux et orteils, genoux et orteils.", "🧑🤷🧎🦶", [])]),
8: ("How's the Weather?", [
  (f"How's the weather? It's {w}. It's {w} today.", f"Quel temps fait-il ? {f}. {f} aujourd'hui.", e,
   ([["how's the weather", "quel temps fait-il"]] if w == 'sunny' else []) + [[f"it's {w}", f.lower()], [f"it's {w} today", f.lower() + " aujourd'hui"]])
  for w, f, e in [('sunny', 'Il fait soleil', '☀️'), ('rainy', 'Il pleut', '🌧️'), ('snowy', 'Il neige', '❄️'), ('cloudy', 'Il y a des nuages', '☁️'), ('windy', 'Il y a du vent', '💨')]]),
9: ("Feelings and Emotions",
  emotion('happy', 'content', 'laugh', 'ris', '😄', 'Ha ha ha ha ha!', 'Ha ha ha ha ha !') +
  emotion('sad', 'triste', 'cry', 'pleure', '😢', 'Boo hoo hoo hoo hoo!', 'Bouh hou hou hou hou !') +
  emotion('angry', 'en colère', 'stomp my feet', 'tape des pieds', '😠', 'Stomp stomp stomp stomp stomp!', 'Boum boum boum boum boum !') +
  emotion('hungry', 'affamé', 'eat a snack', 'mange un goûter', '😋', 'Yum yum yum yum yum!', 'Miam miam miam miam miam !') +
  emotion('sleepy', 'fatigué', 'go to sleep', 'vais dormir', '😴', None, None)),
10: ("Days of the Week Song", [
  ("Days of the week.", "Les jours de la semaine.", "📅", [["days of the week", "les jours de la semaine"]]),
  ("Days of the week.", "Les jours de la semaine.", "📅", []),
  ("There's Sunday and there's Monday,", "Il y a dimanche et il y a lundi,", "7️⃣1️⃣", [["there's Sunday", "il y a dimanche"], ["and there's Monday", "et il y a lundi"]]),
  ("There's Tuesday and there's Wednesday,", "Il y a mardi et il y a mercredi,", "2️⃣3️⃣", [["there's Tuesday", "il y a mardi"], ["and there's Wednesday", "et il y a mercredi"]]),
  ("There's Thursday and there's Friday,", "Il y a jeudi et il y a vendredi,", "4️⃣5️⃣", [["there's Thursday", "il y a jeudi"], ["and there's Friday", "et il y a vendredi"]]),
  ("And then there's Saturday.", "Et puis il y a samedi.", "6️⃣", [["and then", "et puis"], ["there's Saturday", "il y a samedi"]]),
  ("Days of the week.", "Les jours de la semaine.", "📅", []),
  ("Days of the week.", "Les jours de la semaine.", "📅", [])]),
}
p = os.path.join(ICI, 'lecons.json')
lecons = json.load(open(p, encoding='utf-8'))
for n, (titre, vers) in CHANSONS.items():
    lecons[n - 1]['poeme'] = {'titre': f'🎶 {titre}', 'origine': 'livre p.' + str(18 + n),
                              'lignes': [{'en': a, 'fr': b, 'emoji': e, 'morceaux': mc} for a, b, e, mc in vers]}
json.dump(lecons, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('chansons du livre mises :', len(CHANSONS))
