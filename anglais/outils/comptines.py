#!/usr/bin/env python3
# Comptines traditionnelles anglaises, libres de droits (domaine public), avec leurs traductions faites pour l'appli.
# Met à jour outils/lecons.json et outils/contenu_langues.tsv ; lancer ensuite chinois.py, langues.py et construire.py.
# Une ligne : anglais | dessin | français | chinois | espagnol | portugais | arabe | japonais ; « - » = petit morceau de la ligne au-dessus.
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
COMPTINES = {
2: ("One, Two, Three, Four, Five", "traditionnelle, vers 1765", """
One, two, three, four, five,|🖐️|Un, deux, trois, quatre, cinq,|一，二，三，四，五，|Uno, dos, tres, cuatro, cinco,|Um, dois, três, quatro, cinco,|واحد، اثنان، ثلاثة، أربعة، خمسة،|いち、に、さん、し、ご、
-one, two, three||un, deux, trois|一，二，三|uno, dos, tres|um, dois, três|واحد، اثنان، ثلاثة|いち、に、さん
-four, five||quatre, cinq|四，五|cuatro, cinco|quatro, cinco|أربعة، خمسة|し、ご
Once I caught a fish alive.|🐟|Un jour, j'ai attrapé un poisson vivant.|有一次我抓到一条活鱼。|Una vez pesqué un pez vivo.|Uma vez apanhei um peixe vivo.|ذات مرة أمسكت سمكة حيّة.|いきた さかなを つかまえたよ。
-I caught a fish||j'ai attrapé un poisson|我抓到一条鱼|pesqué un pez|apanhei um peixe|أمسكت سمكة|さかなを つかまえた
Six, seven, eight, nine, ten,|🔟|Six, sept, huit, neuf, dix,|六，七，八，九，十，|Seis, siete, ocho, nueve, diez,|Seis, sete, oito, nove, dez,|ستة، سبعة، ثمانية، تسعة، عشرة،|ろく、しち、はち、きゅう、じゅう、
-six, seven, eight||six, sept, huit|六，七，八|seis, siete, ocho|seis, sete, oito|ستة، سبعة، ثمانية|ろく、しち、はち
-nine, ten||neuf, dix|九，十|nueve, diez|nove, dez|تسعة، عشرة|きゅう、じゅう
Then I let it go again.|🐟💨|Puis je l'ai laissé repartir.|然后我又把它放走了。|Luego lo dejé marchar.|Depois deixei-o ir embora.|ثم تركتها تذهب.|それから にがして あげたよ。
-I let it go||je l'ai laissé partir|我把它放走了|lo dejé marchar|deixei-o ir|تركتها تذهب|にがして あげた
Why did you let it go?|❓🐟|Pourquoi l'as-tu laissé partir ?|你为什么放走它？|¿Por qué lo dejaste marchar?|Porque é que o deixaste ir?|لماذا تركتها تذهب؟|どうして にがしたの？
-why did you||pourquoi as-tu|你为什么|por qué|porque é que|لماذا|どうして
Because it bit my finger so.|☝️|Parce qu'il m'a mordu le doigt.|因为它咬了我的手指。|Porque me mordió el dedo.|Porque me mordeu o dedo.|لأنها عضّت إصبعي.|ゆびを かまれたから。
-it bit my finger||il m'a mordu le doigt|它咬了我的手指|me mordió el dedo|mordeu-me o dedo|عضّت إصبعي|ゆびを かまれた
Which finger did it bite?|❓☝️|Quel doigt a-t-il mordu ?|它咬了哪根手指？|¿Qué dedo te mordió?|Que dedo é que ele mordeu?|أيّ إصبع عضّت؟|どの ゆびを かまれたの？
-which finger||quel doigt|哪根手指|qué dedo|que dedo|أيّ إصبع|どの ゆび
This little finger on the right.|👉|Ce petit doigt, à droite.|右边这根小手指。|Este dedito de la derecha.|Este dedinho da direita.|هذا الإصبع الصغير على اليمين.|みぎの この こゆび。
-this little finger||ce petit doigt|这根小手指|este dedito|este dedinho|هذا الإصبع الصغير|この こゆび"""),
3: ("Lavender's Blue", "traditionnelle, 17e siècle", """
Lavender's blue, dilly dilly, lavender's green.|🔵🟢|La lavande est bleue, dilly dilly, la lavande est verte.|薰衣草是蓝色的，迪利迪利，薰衣草是绿色的。|La lavanda es azul, dilly dilly, la lavanda es verde.|A lavanda é azul, dilly dilly, a lavanda é verde.|الخزامى زرقاء، ديلي ديلي، الخزامى خضراء.|ラベンダーは あお、ディリディリ、ラベンダーは みどり。
-lavender's blue||la lavande est bleue|薰衣草是蓝色的|la lavanda es azul|a lavanda é azul|الخزامى زرقاء|ラベンダーは あお
-lavender's green||la lavande est verte|薰衣草是绿色的|la lavanda es verde|a lavanda é verde|الخزامى خضراء|ラベンダーは みどり
When I am king, dilly dilly, you shall be queen.|👑👸|Quand je serai roi, dilly dilly, tu seras reine.|等我当国王，迪利迪利，你就当王后。|Cuando yo sea rey, dilly dilly, tú serás reina.|Quando eu for rei, dilly dilly, tu serás rainha.|عندما أصبح ملكًا، ديلي ديلي، ستكونين ملكة.|ぼくが おうさまに なったら、ディリディリ、きみは おうじょさま。
-when I am king||quand je serai roi|等我当国王|cuando yo sea rey|quando eu for rei|عندما أصبح ملكًا|ぼくが おうさまに なったら
-you shall be queen||tu seras reine|你就当王后|tú serás reina|tu serás rainha|ستكونين ملكة|きみは おうじょさま
Who told you so, dilly dilly, who told you so?|💬❓|Qui te l'a dit, dilly dilly, qui te l'a dit ?|谁告诉你的，迪利迪利，谁告诉你的？|¿Quién te lo dijo, dilly dilly, quién te lo dijo?|Quem te disse isso, dilly dilly, quem te disse isso?|من قال لك ذلك، ديلي ديلي، من قال لك ذلك؟|だれが いったの、ディリディリ、だれが いったの？
-who told you so||qui te l'a dit|谁告诉你的|quién te lo dijo|quem te disse isso|من قال لك ذلك|だれが いったの
It was my own heart, dilly dilly, that told me so.|❤️|C'est mon cœur, dilly dilly, qui me l'a dit.|是我自己的心，迪利迪利，告诉我的。|Fue mi corazón, dilly dilly, quien me lo dijo.|Foi o meu coração, dilly dilly, que mo disse.|قلبي، ديلي ديلي، هو الذي قال لي ذلك.|わたしの こころが、ディリディリ、そう いったの。
-my own heart||mon cœur à moi|我自己的心|mi propio corazón|o meu próprio coração|قلبي أنا|わたしの こころ"""),
4: ("Rock-a-bye, Baby", "traditionnelle, début du 19e siècle", """
Rock-a-bye, baby, thy cradle is green;|👶🟢|Dodo, bébé, ton berceau est vert ;|睡吧，宝宝，你的摇篮是绿色的；|Duérmete, bebé, tu cuna es verde;|Dorme, bebé, o teu berço é verde;|نَم يا صغيري، مهدك أخضر؛|ねんね、あかちゃん、ゆりかごは みどり。
-rock-a-bye, baby||dodo, bébé|睡吧，宝宝|duérmete, bebé|dorme, bebé|نَم يا صغيري|ねんね、あかちゃん
Father's a nobleman, mother's a queen;|👨👸|Papa est un noble, maman est une reine ;|爸爸是贵族，妈妈是王后；|Papá es un noble, mamá es una reina;|O pai é um nobre, a mãe é uma rainha;|أبي نبيل، وأمي ملكة؛|おとうさんは きぞく、おかあさんは おうじょさま。
-father's a nobleman||papa est un noble|爸爸是贵族|papá es un noble|o pai é um nobre|أبي نبيل|おとうさんは きぞく
-mother's a queen||maman est une reine|妈妈是王后|mamá es una reina|a mãe é uma rainha|أمي ملكة|おかあさんは おうじょさま
And Betty's a lady, and wears a gold ring;|👩💍|Et Betty est une dame, et porte un anneau d'or ;|贝蒂是位小姐，戴着金戒指；|Y Betty es una dama y lleva un anillo de oro;|E a Betty é uma senhora e usa um anel de ouro;|وبيتي سيدة، وتلبس خاتمًا من ذهب؛|ベティは レディで、きんの ゆびわを しているよ。
-wears a gold ring||porte un anneau d'or|戴着金戒指|lleva un anillo de oro|usa um anel de ouro|تلبس خاتمًا من ذهب|きんの ゆびわを している
And Johnny's a drummer, and drums for the king.|👦🥁|Et Johnny est tambour, et joue pour le roi.|约翰尼是鼓手，为国王打鼓。|Y Johnny es tamborilero y toca para el rey.|E o Johnny é tamborileiro e toca para o rei.|وجوني طبّال، ويقرع الطبل للملك.|ジョニーは たいこを おうさまのために たたくよ。
-drums for the king||joue du tambour pour le roi|为国王打鼓|toca el tambor para el rey|toca tambor para o rei|يقرع الطبل للملك|おうさまのために たいこを たたく"""),
6: ("Oranges and Lemons", "traditionnelle, vers 1744", """
Oranges and lemons, say the bells of St. Clement's.|🍊🍋|Oranges et citrons, disent les cloches de St. Clement's.|橙子和柠檬，圣克莱门特教堂的钟说。|Naranjas y limones, dicen las campanas de St. Clement's.|Laranjas e limões, dizem os sinos de St. Clement's.|برتقال وليمون، تقول أجراس سانت كليمنت.|オレンジと レモン、と セント・クレメントの かねが いうよ。
-oranges and lemons||oranges et citrons|橙子和柠檬|naranjas y limones|laranjas e limões|برتقال وليمون|オレンジと レモン
-say the bells||disent les cloches|钟声说|dicen las campanas|dizem os sinos|تقول الأجراس|かねが いうよ
You owe me five farthings, say the bells of St. Martin's.|🔔|Tu me dois cinq sous, disent les cloches de St. Martin's.|你欠我五个小钱，圣马丁教堂的钟说。|Me debes cinco monedas, dicen las campanas de St. Martin's.|Deves-me cinco moedas, dizem os sinos de St. Martin's.|أنت مدين لي بخمسة قروش، تقول أجراس سانت مارتن.|５まい おかねを かえして、と セント・マーティンの かねが いうよ。
-you owe me||tu me dois|你欠我|me debes|deves-me|أنت مدين لي|かえしてね
-five farthings||cinq sous|五个小钱|cinco monedas|cinco moedas|خمسة قروش|５まいの おかね
When will you pay me? say the bells of Old Bailey.|🔔❓|Quand me paieras-tu ? disent les cloches d'Old Bailey.|你什么时候还我？老贝利的钟说。|¿Cuándo me pagarás?, dicen las campanas de Old Bailey.|Quando me vais pagar?, dizem os sinos de Old Bailey.|متى ستدفع لي؟ تقول أجراس أولد بيلي.|いつ はらってくれるの？と オールド・ベイリーの かねが いうよ。
-when will you pay me||quand me paieras-tu|你什么时候还我|cuándo me pagarás|quando me vais pagar|متى ستدفع لي|いつ はらってくれるの
When I grow rich, say the bells of Shoreditch.|🔔😊|Quand je serai riche, disent les cloches de Shoreditch.|等我有钱了，肖尔迪奇的钟说。|Cuando sea rico, dicen las campanas de Shoreditch.|Quando eu for rico, dizem os sinos de Shoreditch.|عندما أصبح غنيًا، تقول أجراس شورديتش.|おかねもちに なったらね、と ショーディッチの かねが いうよ。
-when I grow rich||quand je serai riche|等我有钱了|cuando sea rico|quando eu for rico|عندما أصبح غنيًا|おかねもちに なったら"""),
8: ("Rain, Rain, Go Away", "traditionnelle, 17e siècle", """
Rain, rain, go away,|🌧️👋|Pluie, pluie, va-t'en,|雨，雨，快走开，|Lluvia, lluvia, vete ya,|Chuva, chuva, vai embora,|يا مطر، يا مطر، ابتعد،|あめ、あめ、あっちへ いけ、
-rain, rain||pluie, pluie|雨，雨|lluvia, lluvia|chuva, chuva|يا مطر، يا مطر|あめ、あめ
-go away||va-t'en|走开|vete|vai embora|ابتعد|あっちへ いけ
Come again another day.|🌧️📅|Reviens un autre jour.|改天再来吧。|Vuelve otro día.|Volta noutro dia.|عُد في يوم آخر.|べつの ひに またおいで。
-come again||reviens|再来吧|vuelve|volta|عُد|またおいで
-another day||un autre jour|改天|otro día|outro dia|يوم آخر|べつの ひ
Little Johnny wants to play.|👦⚽|Le petit Johnny veut jouer.|小约翰尼想玩。|El pequeño Johnny quiere jugar.|O pequeno Johnny quer brincar.|جوني الصغير يريد أن يلعب.|ちいさな ジョニーは あそびたいの。
-little Johnny||le petit Johnny|小约翰尼|el pequeño Johnny|o pequeno Johnny|جوني الصغير|ちいさな ジョニー
-wants to play||veut jouer|想玩|quiere jugar|quer brincar|يريد أن يلعب|あそびたい"""),
9: ("Three Little Kittens", "traditionnelle, publiée en 1843", """
Three little kittens, they lost their mittens, and they began to cry.|🐱🧤😢|Trois petits chatons ont perdu leurs moufles, et ils se sont mis à pleurer.|三只小猫丢了手套，哭了起来。|Tres gatitos perdieron sus manoplas y se pusieron a llorar.|Três gatinhos perderam as luvas e começaram a chorar.|ثلاث قطط صغيرة أضاعت قفازاتها، وبدأت تبكي.|３びきの こねこが てぶくろを なくして、なきだしたよ。
-three little kittens||trois petits chatons|三只小猫|tres gatitos|três gatinhos|ثلاث قطط صغيرة|３びきの こねこ
-they began to cry||ils se sont mis à pleurer|它们哭了起来|se pusieron a llorar|começaram a chorar|بدأت تبكي|なきだした
Oh, mother dear, we sadly fear our mittens we have lost.|🐱😢|Oh, chère maman, nous avons bien peur d'avoir perdu nos moufles.|哦，亲爱的妈妈，我们好伤心，手套丢了。|Ay, querida mamá, mucho tememos haber perdido las manoplas.|Oh, querida mãe, temos muito medo de ter perdido as luvas.|يا أمّنا العزيزة، نخشى أننا أضعنا قفازاتنا.|ああ、おかあさん、てぶくろを なくしちゃったの。
-mother dear||chère maman|亲爱的妈妈|querida mamá|querida mãe|أمّنا العزيزة|だいすきな おかあさん
Three little kittens, they found their mittens, and they began to smile.|🐱🧤😊|Trois petits chatons ont retrouvé leurs moufles, et ils se sont mis à sourire.|三只小猫找到了手套，笑了起来。|Tres gatitos encontraron sus manoplas y se pusieron a sonreír.|Três gatinhos encontraram as luvas e começaram a sorrir.|ثلاث قطط صغيرة وجدت قفازاتها، وبدأت تبتسم.|３びきの こねこが てぶくろを みつけて、にっこりしたよ。
-they found their mittens||ils ont retrouvé leurs moufles|它们找到了手套|encontraron sus manoplas|encontraram as luvas|وجدت قفازاتها|てぶくろを みつけた
-they began to smile||ils se sont mis à sourire|它们笑了起来|se pusieron a sonreír|começaram a sorrir|بدأت تبتسم|にっこりした
Oh, mother dear, see here, see here, our mittens we have found.|🐱😄|Oh, chère maman, regarde, regarde, nous avons retrouvé nos moufles.|哦，亲爱的妈妈，快看，快看，我们找到手套了。|Ay, querida mamá, mira, mira, hemos encontrado las manoplas.|Oh, querida mãe, olha, olha, encontrámos as luvas.|يا أمّنا العزيزة، انظري، انظري، لقد وجدنا قفازاتنا.|ああ、おかあさん、みて、みて、てぶくろが みつかったよ。
-see here||regarde ici|看这里|mira aquí|olha aqui|انظري هنا|ここを みて"""),
10: ("Monday's Child", "traditionnelle, publiée en 1838", """
Monday's child is fair of face,|1️⃣😊|L'enfant du lundi a un beau visage,|星期一的孩子脸蛋美，|El niño del lunes tiene linda cara,|A criança de segunda tem um lindo rosto,|طفل الاثنين جميل الوجه،|げつようびの こは かおが きれい、
-Monday's child||l'enfant du lundi|星期一的孩子|el niño del lunes|a criança de segunda|طفل الاثنين|げつようびの こ
Tuesday's child is full of grace,|2️⃣💃|L'enfant du mardi est plein de grâce,|星期二的孩子真优雅，|El niño del martes está lleno de gracia,|A criança de terça é cheia de graça,|طفل الثلاثاء مليء بالرشاقة،|かようびの こは とても じょうひん、
-Tuesday's child||l'enfant du mardi|星期二的孩子|el niño del martes|a criança de terça|طفل الثلاثاء|かようびの こ
Wednesday's child is full of woe,|3️⃣😢|L'enfant du mercredi est plein de chagrin,|星期三的孩子多烦恼，|El niño del miércoles está lleno de penas,|A criança de quarta é cheia de mágoa,|طفل الأربعاء كثير الحزن،|すいようびの こは かなしみ いっぱい、
-Wednesday's child||l'enfant du mercredi|星期三的孩子|el niño del miércoles|a criança de quarta|طفل الأربعاء|すいようびの こ
Thursday's child has far to go,|4️⃣🚶|L'enfant du jeudi a un long chemin à faire,|星期四的孩子路很长，|El niño del jueves tiene mucho camino por andar,|A criança de quinta tem muito para andar,|طفل الخميس أمامه طريق طويل،|もくようびの こは とおくまで いく、
-Thursday's child||l'enfant du jeudi|星期四的孩子|el niño del jueves|a criança de quinta|طفل الخميس|もくようびの こ
-far to go||un long chemin à faire|路很长|mucho camino por andar|muito para andar|طريق طويل|とおくまで いく
Friday's child is loving and giving,|5️⃣❤️|L'enfant du vendredi est aimant et généreux,|星期五的孩子有爱又大方，|El niño del viernes es cariñoso y generoso,|A criança de sexta é carinhosa e generosa,|طفل الجمعة محبّ وكريم،|きんようびの こは やさしくて おおらか、
-Friday's child||l'enfant du vendredi|星期五的孩子|el niño del viernes|a criança de sexta|طفل الجمعة|きんようびの こ
Saturday's child works hard for a living,|6️⃣💪|L'enfant du samedi travaille dur pour vivre,|星期六的孩子勤劳过日子，|El niño del sábado trabaja duro para vivir,|A criança de sábado trabalha muito para viver,|طفل السبت يعمل بجدّ ليعيش،|どようびの こは いっしょうけんめい はたらく、
-Saturday's child||l'enfant du samedi|星期六的孩子|el niño del sábado|a criança de sábado|طفل السبت|どようびの こ
And the child that is born on the Sabbath day|7️⃣👶|Et l'enfant qui naît le dimanche|而星期天出生的孩子|Y el niño que nace en domingo|E a criança que nasce ao domingo|والطفل الذي يولد يوم الأحد|そして にちようびに うまれた こは
-on the Sabbath day||le jour du dimanche|在星期天|en domingo|ao domingo|يوم الأحد|にちようびに
Is bonny and blithe, and good and gay.|😄|Est joli et joyeux, gentil et gai.|漂亮又快乐，善良又开朗。|Es lindo y alegre, bueno y feliz.|É bonita e alegre, boa e feliz.|جميل ومرح، طيّب وسعيد.|かわいくて あかるくて、やさしくて ほがらか。
-good and gay||gentil et gai|善良又开朗|bueno y feliz|boa e feliz|طيّب وسعيد|やさしくて ほがらか"""),
}
ZH, TSV = {}, {}   # chinois (clé : anglais) ; espagnol, portugais, arabe, japonais (clé : français)
def lire(texte):
    lignes = []
    for x in texte.strip().split('\n'):
        en, emo, fr, zh, *autres = x.split('|')
        assert len(autres) == 4, x
        petit = en.startswith('-'); en = en.lstrip('-')
        ZH[en] = zh; assert TSV.get(fr, autres) == autres, fr; TSV[fr] = autres
        if petit: lignes[-1]['morceaux'].append([en, fr])
        else: lignes.append({'en': en, 'fr': fr, 'emoji': emo, 'morceaux': []})
    return lignes
POEMES = {n: {'titre': f'🎶 {t}', 'origine': o, 'lignes': lire(x)} for n, (t, o, x) in COMPTINES.items()}

if __name__ == '__main__':
    p = os.path.join(ICI, 'lecons.json')
    lecons = json.load(open(p, encoding='utf-8'))
    for n, poeme in POEMES.items(): lecons[n - 1]['poeme'] = poeme
    json.dump(lecons, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # contenu_langues.tsv : on enlève ce qui ne sert plus, on ajoute les comptines
    utiles = {m['fr'] for l in lecons for m in l['mots'] + l.get('phrases', []) + l['poeme']['lignes']}
    utiles |= {mc[1] for l in lecons for v in l['poeme']['lignes'] for mc in v['morceaux']}
    p = os.path.join(ICI, 'contenu_langues.tsv')
    tete, *reste = open(p, encoding='utf-8').read().splitlines()
    garde = [x for x in reste if x.split('\t')[0] in utiles and x.split('\t')[0] not in TSV]
    garde += ['\t'.join([fr] + a) for fr, a in TSV.items()]
    open(p, 'w', encoding='utf-8').write('\n'.join([tete] + garde) + '\n')
    print('comptines :', len(POEMES), '- lignes de traduction enlevées :', len(reste) + len(TSV) - len(garde))
