# Construit les données des leçons d'anglais (JSON) à partir des fiches xlsx.
import json, sys, openpyxl
wb = openpyxl.load_workbook(sys.argv[1])
rythme = [r for r in wb['Rythme'].iter_rows(min_row=2, values_only=True) if r[0] == 'en']
mots = [r for r in wb['Anglais_mots'].iter_rows(min_row=2, values_only=True) if r[0]]
phr = [r for r in wb['Anglais_phrases'].iter_rows(min_row=2, values_only=True) if r[0]]
TITRES_FR = {1: "L'alphabet", 2: "Les nombres", 3: "Les couleurs", 4: "La famille", 5: "Les animaux", 6: "Les fruits",
             7: "Le corps", 8: "La météo", 9: "Les émotions", 10: "Les jours de la semaine"}
EMO_PH = {
 'en-L02-p05-01': '🎂❓', 'en-L02-p05-02': '🎂5️⃣', 'en-L02-p06-01': '📚❓', 'en-L02-p06-02': '📚8️⃣',
 'en-L02-p07-01': '🖐️🖐️', 'en-L02-p07-02': '🔟🖐️', 'en-L03-p08-01': '🌤️❓', 'en-L03-p08-02': '🔵',
 'en-L03-p09-01': '🎨❓', 'en-L03-p09-02': '❤️🔴', 'en-L04-p10-01': '❤️👨‍👩‍👧‍👦', 'en-L04-p11-01': '👨‍👩‍👧',
 'en-L05-p12-01': '🐱💬', 'en-L05-p12-02': '🐰', 'en-L05-p12-03': '🐦☁️', 'en-L05-p13-01': '🐾❓',
 'en-L05-p13-02': '❤️🐾', 'en-L06-p14-01': '🍓❓', 'en-L06-p14-02': '🍒🍌', 'en-L06-p15-01': '🍓🎨',
 'en-L06-p15-02': '🔴', 'en-L06-p16-01': '🍯🍉', 'en-L06-p16-02': '🍋', 'en-L08-p21-01': '🌦️❓',
 'en-L08-p21-02': '☀️', 'en-L08-p21-03': '☁️', 'en-L08-p21-04': '🌧️', 'en-L08-p22-01': '💨',
 'en-L08-p22-02': '⛈️', 'en-L08-p22-03': '❄️', 'en-L08-p23-01': '🌫️', 'en-L08-p23-02': '☀️😊',
 'en-L09-p24-01': '🙂❓', 'en-L09-p24-02': '👍', 'en-L09-p25-01': '🥱🛏️', 'en-L09-p26-01': '😲🎉',
 'en-L09-p27-01': '🍽️❓', 'en-L10-p28-01': '📅❓', 'en-L10-p28-02': '5️⃣', 'en-L10-p29-01': '6️⃣7️⃣',
 'en-L10-p30-01': '1️⃣➡️2️⃣'}
# Petites corrections de la fiche (trous à remplir et anglais à rendre naturel pour la voix)
CORR = {'en-L05-p12-03': ('I see a bird flying in the sky.', 'Je vois un oiseau voler dans le ciel.'),
        'en-L05-p13-02': ('My favorite animal is a rabbit.', 'Mon animal préféré est le lapin.'),
        'en-L06-p15-02': ('They are red.', 'Elles sont rouges.'),
        'en-L09-p27-01': ('I am hungry, when will we eat?', "J'ai faim, quand mange-t-on ?")}
# Comptines : traditionnelles (domaine public) ou écrites pour l'appli (à remplacer par celles du livre si besoin).
# Chaque vers : anglais, français, dessin, petits morceaux [anglais, français].
COMPTINES = {
1: ("The ABC Song", "traditionnelle", [
  ("A B C D E F G,", "A B C D E F G,", "🔤", [["A B C D", "A B C D"], ["E F G", "E F G"]]),
  ("H I J K L M N O P,", "H I J K L M N O P,", "🔤", [["H I J K", "H I J K"], ["L M N O P", "L M N O P"]]),
  ("Q R S, T U V,", "Q R S, T U V,", "🔤", [["Q R S", "Q R S"], ["T U V", "T U V"]]),
  ("W X, Y and Z.", "W X, Y et Z.", "🔤", [["W X", "W X"], ["Y and Z", "Y et Z"]]),
  ("Now I know my ABCs,", "Maintenant je connais mon alphabet,", "😊", [["Now I know", "Maintenant je connais"], ["my ABCs", "mon alphabet"]]),
  ("Next time won't you sing with me?", "La prochaine fois, tu chantes avec moi ?", "🎶", [["Next time", "La prochaine fois"], ["sing with me", "chante avec moi"]])]),
2: ("Ten Little Fingers", "traditionnelle", [
  ("One little, two little, three little fingers,", "Un petit, deux petits, trois petits doigts,", "1️⃣2️⃣3️⃣", [["one little", "un petit"], ["two little", "deux petits"], ["three little fingers", "trois petits doigts"]]),
  ("Four little, five little, six little fingers,", "Quatre petits, cinq petits, six petits doigts,", "4️⃣5️⃣6️⃣", [["four little", "quatre petits"], ["five little", "cinq petits"], ["six little fingers", "six petits doigts"]]),
  ("Seven little, eight little, nine little fingers,", "Sept petits, huit petits, neuf petits doigts,", "7️⃣8️⃣9️⃣", [["seven little", "sept petits"], ["eight little", "huit petits"], ["nine little fingers", "neuf petits doigts"]]),
  ("Ten little fingers on my hands!", "Dix petits doigts sur mes mains !", "🔟✋", [["ten little fingers", "dix petits doigts"], ["on my hands", "sur mes mains"]])]),
3: ("Rainbow Colours", "comptine de l'appli", [
  ("Red and orange, yellow and green,", "Rouge et orange, jaune et vert,", "🔴🟠🟡🟢", [["red and orange", "rouge et orange"], ["yellow and green", "jaune et vert"]]),
  ("Blue and purple, the rainbow is seen!", "Bleu et violet, voici l'arc-en-ciel !", "🔵🟣🌈", [["blue and purple", "bleu et violet"], ["the rainbow", "l'arc-en-ciel"]]),
  ("Pink and brown, black and white,", "Rose et marron, noir et blanc,", "🩷🟤⚫⚪", [["pink and brown", "rose et marron"], ["black and white", "noir et blanc"]]),
  ("I love colours, shining bright!", "J'aime les couleurs qui brillent !", "🎨✨", [["I love colours", "j'aime les couleurs"], ["shining bright", "qui brillent fort"]])]),
4: ("This Is My Family", "comptine de l'appli", [
  ("This is my mother, this is my father,", "Voici ma mère, voici mon père,", "👩👨", [["this is my mother", "voici ma mère"], ["this is my father", "voici mon père"]]),
  ("This is my sister, this is my brother,", "Voici ma sœur, voici mon frère,", "👧👦", [["this is my sister", "voici ma sœur"], ["this is my brother", "voici mon frère"]]),
  ("Grandmother, grandfather, aunt and uncle,", "Grand-mère, grand-père, tante et oncle,", "👵👴🧔", [["grandmother, grandfather", "grand-mère, grand-père"], ["aunt and uncle", "tante et oncle"]]),
  ("I love my family!", "J'aime ma famille !", "❤️👨‍👩‍👧‍👦", [["I love", "j'aime"], ["my family", "ma famille"]])]),
5: ("Old MacDonald", "traditionnelle", [
  ("Old MacDonald had a farm,", "Le vieux MacDonald avait une ferme,", "👴🚜", [["Old MacDonald", "le vieux MacDonald"], ["had a farm", "avait une ferme"]]),
  ("E-I-E-I-O!", "I-A-I-A-O !", "🎶", [["E-I-E-I-O", "I-A-I-A-O"]]),
  ("And on his farm he had a cow,", "Et dans sa ferme il avait une vache,", "🐮", [["on his farm", "dans sa ferme"], ["he had a cow", "il avait une vache"]]),
  ("With a moo moo here and a moo moo there,", "Avec un meuh meuh ici et un meuh meuh là,", "🐮👈👉", [["a moo moo here", "un meuh meuh ici"], ["a moo moo there", "un meuh meuh là"]]),
  ("Here a moo, there a moo, everywhere a moo moo,", "Ici un meuh, là un meuh, partout des meuh meuh,", "🐮🐮🐮", [["here a moo", "ici un meuh"], ["there a moo", "là un meuh"], ["everywhere", "partout"]]),
  ("Old MacDonald had a farm, E-I-E-I-O!", "Le vieux MacDonald avait une ferme, I-A-I-A-O !", "👴🚜", [["had a farm", "avait une ferme"], ["E-I-E-I-O", "I-A-I-A-O"]])]),
6: ("I Eat Fruit", "comptine de l'appli", [
  ("I eat apples, I eat pears,", "Je mange des pommes, je mange des poires,", "🍎🍐", [["I eat apples", "je mange des pommes"], ["I eat pears", "je mange des poires"]]),
  ("Cherries, mangoes, yum yum yum!", "Des cerises, des mangues, miam miam miam !", "🍒🥭😋", [["cherries, mangoes", "des cerises, des mangues"], ["yum yum yum", "miam miam miam"]]),
  ("Bananas, oranges, grapes and more,", "Des bananes, des oranges, du raisin et plus encore,", "🍌🍊🍇", [["bananas, oranges", "des bananes, des oranges"], ["grapes and more", "du raisin et plus encore"]]),
  ("I eat fruit, I love fruit!", "Je mange des fruits, j'aime les fruits !", "🍉❤️", [["I eat fruit", "je mange des fruits"], ["I love fruit", "j'aime les fruits"]])]),
7: ("Head, Shoulders, Knees and Toes", "traditionnelle", [
  ("Head, shoulders, knees and toes, knees and toes,", "Tête, épaules, genoux et orteils, genoux et orteils,", "🧑🤷🧎🦶", [["head, shoulders", "tête, épaules"], ["knees and toes", "genoux et orteils"]]),
  ("Head, shoulders, knees and toes, knees and toes,", "Tête, épaules, genoux et orteils, genoux et orteils,", "🧑🤷🧎🦶", []),
  ("And eyes and ears and mouth and nose,", "Et les yeux, les oreilles, la bouche et le nez,", "👀👂👄👃", [["eyes and ears", "les yeux et les oreilles"], ["mouth and nose", "la bouche et le nez"]]),
  ("Head, shoulders, knees and toes, knees and toes!", "Tête, épaules, genoux et orteils, genoux et orteils !", "🧑🤷🧎🦶", [])]),
8: ("How's the Weather?", "comptine de l'appli", [
  ("How's the weather, how's the weather today?", "Quel temps fait-il, quel temps fait-il aujourd'hui ?", "🌦️❓", [["how's the weather", "quel temps fait-il"], ["today", "aujourd'hui"]]),
  ("It's sunny, it's sunny, let's go out and play!", "Il fait soleil, il fait soleil, allons jouer dehors !", "☀️😊", [["it's sunny", "il fait soleil"], ["let's go out and play", "allons jouer dehors"]]),
  ("It's cloudy, it's rainy, it's windy, it's snowy,", "Il y a des nuages, il pleut, il y a du vent, il neige,", "☁️🌧️💨❄️", [["it's cloudy", "il y a des nuages"], ["it's rainy", "il pleut"], ["it's windy", "il y a du vent"], ["it's snowy", "il neige"]]),
  ("Look up, look up, there's a rainbow!", "Regarde en haut, regarde, il y a un arc-en-ciel !", "👀🌈", [["look up", "regarde en haut"], ["there's a rainbow", "il y a un arc-en-ciel"]])]),
9: ("Feelings", "comptine de l'appli", [
  ("When I'm happy, I smile, I smile,", "Quand je suis content, je souris, je souris,", "😊", [["when I'm happy", "quand je suis content"], ["I smile", "je souris"]]),
  ("When I'm sad, I cry, I cry,", "Quand je suis triste, je pleure, je pleure,", "😢", [["when I'm sad", "quand je suis triste"], ["I cry", "je pleure"]]),
  ("When I'm angry, I stamp my feet,", "Quand je suis en colère, je tape des pieds,", "😠🦶", [["when I'm angry", "quand je suis en colère"], ["I stamp my feet", "je tape des pieds"]]),
  ("When I'm sleepy, I say good night!", "Quand j'ai sommeil, je dis bonne nuit !", "😴🌙", [["when I'm sleepy", "quand j'ai sommeil"], ["good night", "bonne nuit"]])]),
10: ("Days of the Week", "comptine de l'appli", [
  ("Monday, Tuesday, Wednesday,", "Lundi, mardi, mercredi,", "1️⃣2️⃣3️⃣", [["Monday", "lundi"], ["Tuesday", "mardi"], ["Wednesday", "mercredi"]]),
  ("Thursday, Friday too,", "Jeudi, vendredi aussi,", "4️⃣5️⃣", [["Thursday", "jeudi"], ["Friday too", "vendredi aussi"]]),
  ("Saturday and Sunday,", "Samedi et dimanche,", "6️⃣7️⃣", [["Saturday", "samedi"], ["and Sunday", "et dimanche"]]),
  ("Seven days for me and you!", "Sept jours pour moi et toi !", "7️⃣🧸", [["seven days", "sept jours"], ["for me and you", "pour moi et toi"]])]),
}
LECONS = []
for r in rythme:
    n, theme = r[1], r[2]
    ms = []
    for m in mots:
        if m[1] != n: continue
        d = {'en': m[6], 'fr': m[7], 'emoji': m[8], 'semaine': m[3]}
        if m[5]: d['lettre'] = m[5]
        ms.append(d)
    ps = []
    for p in phr:
        if p[1] != n: continue
        en, fr = CORR.get(p[0], (p[4], p[5]))
        ps.append({'en': en, 'fr': fr, 'emoji': EMO_PH.get(p[0], '💬'), 'semaine': p[3]})
    titre, origine, vers = COMPTINES[n]
    LECONS.append({'titre': f"{theme} · {TITRES_FR[n]}", 'semaines': r[5], 'mots': ms, 'phrases': ps,
                   'poeme': {'titre': f"🎶 {titre}", 'origine': origine,
                             'lignes': [{'en': a, 'fr': b, 'emoji': e, 'morceaux': mc} for a, b, e, mc in vers]}})
print(json.dumps(LECONS, ensure_ascii=False, indent=1))
