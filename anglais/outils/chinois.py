#!/usr/bin/env python3
# Traductions en chinois (pour les parents qui parlent chinois). Ajoute le champ "zh" dans outils/lecons.json.
import json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__))
ZH = {
 "apple": "苹果", "boy": "男孩", "cat": "猫", "dog": "狗", "egg": "鸡蛋", "flower": "花", "girl": "女孩", "hat": "帽子",
 "ice cream": "冰淇淋", "joy": "快乐", "kite": "风筝", "lion": "狮子", "mango": "芒果", "nose": "鼻子", "octopus": "章鱼",
 "pig": "猪", "queen": "女王", "rabbit": "兔子", "sun": "太阳", "turtle": "乌龟", "umbrella": "雨伞", "volcano": "火山",
 "watermelon": "西瓜", "X-ray": "X光", "yoga": "瑜伽", "zebra": "斑马",
 "Now I know my ABCs,": "现在我会字母歌了，", "now I know": "现在我会", "my ABCs": "我的字母",
 "Next time won't you sing with me!": "下次和我一起唱吧！", "next time": "下次", "sing with me": "和我一起唱",
 "W X, Y and Z.": "W X，Y 和 Z。", "Y and Z": "Y 和 Z",
 "one": "一", "two": "二", "three": "三", "four": "四", "five": "五", "six": "六", "seven": "七", "eight": "八", "nine": "九", "ten": "十",
 "How old are you?": "你几岁了？", "I am five years old.": "我五岁了。", "How many books are there?": "有几本书？",
 "There are eight books.": "有八本书。", "Count your fingers!": "数一数你的手指！", "I have ten fingers.": "我有十根手指。",
 "red": "红色", "orange": "橙色", "yellow": "黄色", "green": "绿色", "blue": "蓝色", "purple": "紫色", "pink": "粉色", "brown": "棕色", "white": "白色", "black": "黑色",
 "What colour is the sky?": "天空是什么颜色？", "It's blue.": "是蓝色的。", "What is your favorite colour?": "你最喜欢什么颜色？", "My favorite colour is red.": "我最喜欢红色。",
 "everywhere": "到处都是",
 "mother": "妈妈", "father": "爸爸", "brother": "哥哥，弟弟", "sister": "姐姐，妹妹", "grandfather": "爷爷，外公", "grandmother": "奶奶，外婆",
 "aunt": "阿姨，姑姑", "uncle": "叔叔，舅舅", "cousin": "表哥，堂姐", "family": "家人",
 "I love my family!": "我爱我的家人！", "My family is small.": "我的家很小。",
 "bird": "鸟", "cow": "奶牛", "horse": "马", "duck": "鸭子", "sheep": "羊", "chicken": "鸡",
 "The cat says \"meow\".": "小猫喵喵叫。", "A rabbit likes to hop!": "兔子喜欢跳！", "I see a bird flying in the sky.": "我看到一只鸟在天上飞。",
 "What is your favorite animal?": "你最喜欢什么动物？", "My favorite animal is a rabbit.": "我最喜欢兔子。",
 "Old MacDonald had a farm. E-I-E-I-O.": "老麦克唐纳有个农场。咿呀咿呀哟。", "Old MacDonald": "老麦克唐纳", "had a farm": "有个农场", "E-I-E-I-O": "咿呀咿呀哟",
 "And on that farm he had a pig. E-I-E-I-O.": "农场里面有一只猪。咿呀咿呀哟。", "on that farm": "农场里面", "he had a pig": "有一只猪",
 "With an oink oink here, and an oink oink there.": "这里哼哼，那里哼哼。", "an oink oink here": "这里哼哼", "an oink oink there": "那里哼哼",
 "Here an oink, there an oink,": "这里哼，那里哼，", "here an oink": "这里哼", "there an oink": "那里哼",
 "Everywhere an oink oink.": "到处都在哼哼。",
 "pear": "梨", "cherry": "樱桃", "grapes": "葡萄", "berries": "浆果", "strawberry": "草莓", "banana": "香蕉",
 "What fruit do you like?": "你喜欢什么水果？", "I like cherries and bananas.": "我喜欢樱桃和香蕉。", "What colour are strawberries?": "草莓是什么颜色？",
 "They are red.": "它们是红色的。", "Which fruit tastes sweet?": "哪种水果是甜的？", "Which fruit tastes sour?": "哪种水果是酸的？",
 "head": "头", "eyes": "眼睛", "ears": "耳朵", "mouth": "嘴巴", "shoulder": "肩膀", "hand": "手", "finger": "手指", "arm": "手臂", "leg": "腿", "knee": "膝盖", "toe": "脚趾",
 "Head, shoulders, knees and toes, knees and toes.": "头，肩膀，膝盖，脚趾，膝盖，脚趾。", "head, shoulders": "头，肩膀", "knees and toes": "膝盖和脚趾",
 "And eyes and ears and mouth and nose.": "还有眼睛，耳朵，嘴巴和鼻子。", "eyes and ears": "眼睛和耳朵", "mouth and nose": "嘴巴和鼻子",
 "sunny": "晴天", "cloudy": "多云", "rainy": "下雨", "windy": "刮风", "stormy": "暴风雨", "snowy": "下雪", "foggy": "有雾", "hot": "热", "cold": "冷", "rainbow": "彩虹",
 "What is the weather like?": "天气怎么样？", "It's sunny.": "是晴天。", "It's cloudy.": "是多云。", "It's rainy.": "在下雨。", "It's windy.": "在刮风。",
 "It's stormy.": "有暴风雨。", "It's snowy.": "在下雪。", "It's foggy.": "有雾。", "How's the weather? It's sunny today.": "天气怎么样？今天是晴天。",
 "happy": "开心", "sad": "难过", "angry": "生气", "hungry": "饿", "sleepy": "困", "tired": "累", "surprised": "惊讶", "fine": "很好",
 "How are you?": "你好吗？", "I am fine, thank you.": "我很好，谢谢。", "I am tired, I want to go to sleep.": "我累了，我想睡觉。",
 "Surprised, thank you for the surprise party.": "好惊喜，谢谢你们的惊喜派对。", "I am hungry, when will we eat?": "我饿了，我们什么时候吃饭？",
 "Monday": "星期一", "Tuesday": "星期二", "Wednesday": "星期三", "Thursday": "星期四", "Friday": "星期五", "Saturday": "星期六", "Sunday": "星期天",
 "day": "天", "week": "星期",
 "What day is it today?": "今天星期几？", "It's Friday.": "今天星期五。", "The weekend is Saturday and Sunday.": "周末是星期六和星期天。",
 "The day after Monday is Tuesday.": "星期一的后一天是星期二。",
 
}
from comptines import ZH as ZH_COMPTINES
ZH.update(ZH_COMPTINES)
def zh(en):
    if en in ZH: return ZH[en]
    m = re.fullmatch(r'\((.*)\)', en)
    if m and m.group(1) in ZH: return '（' + ZH[m.group(1)].rstrip('。！') + '）'
    if re.fullmatch(r'[A-Z ,.]+', en): return en  # les lettres de l'alphabet
    return None
p = os.path.join(ICI, 'lecons.json')
lecons = json.load(open(p, encoding='utf-8'))
manque = []
for l in lecons:
    for m in l['mots'] + l.get('phrases', []) + l['poeme']['lignes']:
        m['zh'] = zh(m['en']) or manque.append(m['en']) or ''
    for v in l['poeme']['lignes']:
        v['morceaux'] = [[a, f, zh(a) or manque.append(a) or ''] for a, f, *_ in v['morceaux']]
if manque: sys.exit('Pas de chinois pour : ' + ' | '.join(sorted(set(manque))))
json.dump(lecons, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('chinois ajouté')
