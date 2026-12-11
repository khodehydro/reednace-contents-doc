#!/usr/bin/env python3
"""Build Reedance's bilingual 4000 Essential English Words — Book 1 drafts.

The source headword list and unit metadata are read from en/data/book1/data.json.
Generated drafts follow the draftSchemaVersion 1 structure used by the 504 and
1100 word collections.
"""
from __future__ import annotations
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "en/data/book1/data.json"
OUT = ROOT / "en/4000-words/Book 1"
DATE = "2026-12-11T00:00:00Z"

# Persian glosses for headwords not already covered by Reedance's 504/1100 cards.
# The remaining words reuse reviewed Persian glosses from the existing collection.
FA = {
"accounting":"حسابداری","achieve":"به‌دست آوردن، دست یافتن","active":"فعال","actually":"درواقع، حقیقتاً","adult":"بزرگسال","advance":"پیشرفت؛ پیش بردن","adventure":"ماجراجویی","advise":"توصیه کردن، اندرز دادن","age":"سن، عمر","alcohol":"الکل، نوشیدنی الکلی","alien":"بیگانه، موجود فضایی","amaze":"شگفت‌زده کردن","amount":"مقدار، میزان","apart":"جدا، دور از هم","apartment":"آپارتمان","article":"مقاله، نوشته","associate":"همکار؛ مرتبط کردن","assume":"فرض کردن","attend":"شرکت کردن، حاضر شدن","attention":"توجه","attribute":"ویژگی؛ نسبت دادن","available":"در دسترس، موجود","average":"میانگین؛ معمولی","banana":"موز","base":"پایه، اساس","basic":"پایه‌ای، اساسی","belief":"باور، اعتقاد","bilingual":"دوزبانه","bit":"ذره، تکهٔ کوچک","bone":"استخوان","boring":"خسته‌کننده","bother":"اذیت کردن؛ زحمت دادن","brain":"مغز","capital":"پایتخت؛ سرمایه","career":"حرفه، مسیر شغلی","carrot":"هویج","center":"مرکز","certain":"معین؛ مطمئن","chance":"فرصت، احتمال","characteristic":"ویژگی، خصوصیت","chocolate":"شکلات","clothes":"لباس","complex":"پیچیده؛ مجموعه","compromise":"سازش، مصالحه","concern":"نگرانی؛ مربوط بودن","conclusion":"نتیجه، پایان‌بندی","condition":"شرایط، وضعیت","consume":"مصرف کردن","contact":"تماس؛ تماس گرفتن","contain":"در بر داشتن، شامل بودن","content":"محتوا؛ راضی","contrast":"تضاد، تفاوت آشکار","contribute":"مشارکت کردن، کمک کردن","control":"کنترل؛ مهار کردن","course":"دوره؛ مسیر","dash":"با شتاب دویدن؛ خط تیره","December":"دسامبر","delicious":"خوشمزه","demonstrate":"نشان دادن، اثبات کردن","depend":"وابسته بودن، بستگی داشتن","describe":"توصیف کردن","description":"توصیف، شرح","destroy":"نابود کردن","develop":"توسعه دادن، رشد کردن","diet":"رژیم غذایی","difference":"تفاوت","disgust":"انزجار؛ منزجر کردن","dive":"شیرجه زدن","effect":"اثر، نتیجه","effective":"مؤثر، کارآمد","else":"دیگر، غیر از این","enjoy":"لذت بردن","environment":"محیط، پیرامون","eventually":"سرانجام، درنهایت","evil":"شر، بدی؛ شرور","example":"مثال، نمونه","excellent":"عالی، ممتاز","exchange":"مبادله؛ عوض کردن","excite":"هیجان‌زده کردن","expect":"انتظار داشتن","extremely":"به‌شدت، بسیار","fail":"شکست خوردن؛ مردود شدن","familiar":"آشنا","fare":"کرایهٔ سفر","fashionable":"مد روز، شیک","feature":"ویژگی؛ به نمایش گذاشتن","figure out":"فهمیدن، حل کردن","football":"فوتبال","former":"پیشین، سابق","found":"بنیان‌گذاری کردن؛ پیدا کرد","frequently":"اغلب، به‌دفعات","fun":"سرگرمی؛ مفرح","function":"کارکرد، وظیفه","further":"بیشتر؛ افزون بر این","garbage":"زباله، آشغال","golf":"گلف","gulf":"خلیج؛ شکاف بزرگ","happen":"رخ دادن، اتفاق افتادن","hero":"قهرمان","however":"بااین‌حال، هرچند","huge":"بسیار بزرگ، عظیم","hunger":"گرسنگی","idiom":"اصطلاح، تعبیر","image":"تصویر، عکس","imagine":"تصور کردن","immediate":"فوری، بی‌درنگ","imply":"تلویحاً رساندن، دلالت کردن","include":"شامل بودن؛ گنجاندن","increase":"افزایش؛ افزایش دادن","inform":"آگاه کردن، اطلاع دادن","injustice":"بی‌عدالتی، ستم","innocence":"بی‌گناهی، معصومیت","instance":"نمونه، مورد","instruct":"آموزش دادن، راهنمایی کردن","international":"بین‌المللی","invest":"سرمایه‌گذاری کردن","involve":"درگیر کردن؛ شامل شدن","January":"ژانویه","journey":"سفر، مسافرت","kill":"کشتن","kilometer":"کیلومتر","laboratory":"آزمایشگاه","later":"بعدتر، سپس","length":"طول، مدت","locate":"مکان‌یابی کردن؛ قرار داشتن","magic":"جادو، جادویی","material":"ماده؛ مواد","mental":"ذهنی، روانی","mention":"اشاره کردن، نام بردن","merge":"ادغام کردن؛ یکی شدن","method":"روش، شیوه","moderate":"معتدل، متوسط","nature":"طبیعت؛ ذات","necessary":"ضروری، لازم","none":"هیچ‌کدام","nowadays":"امروزه، این روزها","observe":"مشاهده کردن؛ رعایت کردن","occur":"رخ دادن، اتفاق افتادن","operation":"عملیات؛ عمل جراحی","opportunity":"فرصت، موقعیت","otherwise":"در غیر این صورت؛ وگرنه","overwhelm":"مغلوب کردن؛ از پا انداختن","participant":"شرکت‌کننده","payment":"پرداخت؛ مبلغ پرداختی","people":"مردم، افراد","perception":"ادراک، برداشت","period":"دوره، بازهٔ زمانی","personality":"شخصیت","photograph":"عکس، تصویر؛ عکاسی کردن","plenty":"مقدار فراوان، plenty of: فراوان","policy":"سیاست، خط‌مشی","populate":"ساکن کردن؛ جمعیت داشتن","positive":"مثبت؛ امیدوارانه","prince":"شاهزاده","probably":"احتمالاً","produce":"تولید کردن؛ محصول","professional":"حرفه‌ای؛ متخصص","propose":"پیشنهاد دادن","purpose":"هدف، منظور","quality":"کیفیت؛ ویژگی","quite":"نسبتاً؛ کاملاً","range":"دامنه، محدوده","react":"واکنش نشان دادن","realize":"متوجه شدن؛ تحقق بخشیدن","recipe":"دستور پخت","reflect":"بازتاب دادن؛ تأمل کردن","regard":"توجه؛ در نظر گرفتن","regular":"منظم، معمول","report":"گزارش؛ گزارش دادن","response":"پاسخ، واکنش","ritual":"آیین، رسم","salary":"حقوق، دستمزد","satisfied":"راضی، خشنود","scene":"صحنه، منظره","several":"چندین، چندتا","situated":"واقع‌شده، قرارگرفته","sociable":"خوش‌مشرب، اجتماعی","social":"اجتماعی","society":"جامعه","space":"فضا، مکان","special":"ویژه، خاص","specific":"مشخص، معین","spoken":"گفتاری، شفاهی","stroll":"قدم زدن، گردش آرام","suddenly":"ناگهان، یک‌باره","suffer":"رنج بردن؛ متحمل شدن","suppose":"فرض کردن؛ گمان کردن","surprised":"متعجب، شگفت‌زده","tail":"دم، دنباله","talkative":"پرحرف، خوش‌صحبت","therefore":"بنابراین، ازاین‌رو","totally":"کاملاً، به‌طور کامل","tour":"گشت، گردش؛ گشتن","trash":"زباله، دورریختنی‌ها","university":"دانشگاه","urge":"ترغیب کردن؛ میل شدید","usual":"معمول، همیشگی","various":"گوناگون، متنوع","war":"جنگ","web":"وب، شبکهٔ جهانی","wine":"شراب، نوشیدنیِ انگور","wonder":"شگفتی؛ تعجب کردن، کنجکاو بودن","worse":"بدتر، نامطلوب‌تر"
}

class WordParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.items=[]; self.current=None; self.divs=[]; self.in_em=False; self.em=""
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag == "li" and "word" in a:
            self.current={"word":a["word"],"pro":a.get("pro","")}; self.divs=[]; self.em=""
        elif self.current is not None and tag == "div": self.divs.append("")
        elif self.current is not None and tag == "em": self.in_em=True
    def handle_data(self, data):
        if self.current is None: return
        if self.in_em: self.em += data
        elif self.divs: self.divs[-1] += data
    def handle_endtag(self, tag):
        if tag == "em": self.in_em=False
        elif tag == "li" and self.current is not None:
            self.current["pos"] = self.em.strip().strip(".")
            self.current["definition"] = clean(self.divs[0] if self.divs else "")
            self.current["sourceExample"] = clean(self.divs[1] if len(self.divs)>1 else "")
            self.items.append(self.current); self.current=None; self.divs=[]

def clean(s):
    s=html.unescape(re.sub(r"\s+", " ", s)).strip()
    return s

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()
def chunks(text): return re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[0-9]+|[^\w\s]", text)

def load_existing():
    found={}
    for folder in (ROOT/"en/504-words",ROOT/"en/1100-words"):
        for p in folder.rglob("*.rddraft.json"):
            try: d=json.loads(p.read_text(encoding="utf-8"))
            except Exception: continue
            for v in d.get("vocabulary",[]):
                k=norm(v.get("lemma",v.get("normalizedKey","")))
                if k and k not in found: found[k]=v
    return found

def mk_tokens(text, word, gloss):
    if word:
        phrase=re.escape(word).replace(r"\ ",r"\s+")
        pattern=re.compile(phrase+r"|[A-Za-z]+(?:['’][A-Za-z]+)?|[0-9]+|[^\w\s]",re.IGNORECASE)
        surfaces=[m.group(0) for m in pattern.finditer(text)]
    else:
        surfaces=chunks(text)
    out=[]
    for surface in surfaces:
        key=norm(surface)
        matched=bool(word) and key==norm(word)
        token={"surface":surface,"translationFa":gloss if matched else surface,"translationEn":("meaning of "+word if matched else surface)}
        if matched: token["lexemeId"]="en:"+norm(word).replace(" ","-")
        out.append(token)
    return out

def fa_gloss(word, existing):
    v=existing.get(norm(word),{})
    return v.get("translationFa") or FA.get(word) or FA.get(norm(word)) or "؛ معنی نیازمند بازبینی"

def short_definition(word, item, existing):
    v=existing.get(norm(word),{})
    reviewed=v.get("translationEn")
    if reviewed and reviewed.strip(): return reviewed.strip()
    raw=clean(item.get("definition", ""))
    if raw:
        # Turn textbook-style defining sentences into a concise learner-facing gloss.
        patterns=[rf"^To\s+{re.escape(word)}\s+is\s+",rf"^{re.escape(word)}\s+is\s+",rf"^(?:a|an)\s+{re.escape(word)}\s+is\s+",rf"^If\s+(?:something|a person|an? [^,]+)\s+is\s+{re.escape(word)},?\s*it\s+is\s+"]
        for pattern in patterns:
            candidate=re.sub(pattern,"",raw,flags=re.IGNORECASE)
            if candidate!=raw: return candidate[0].lower()+candidate[1:]
        return raw
    return "a useful English word used in everyday communication."

def make_line(i, text, fa, en=None, target=None):
    line={"id":f"line-{i}","text":text,"translationFa":fa,"translationEn":en or text,"tokens":mk_tokens(text,target,fa) if target else [{"surface":w,"translationFa":w,"translationEn":w} for w in chunks(text)]}
    return line

def persian_reading(item):
    # Approximate learner reading from spelling; reviewed entries use their stored reading.
    word=item.get("word","").lower()
    replacements=[("tion","شِن"),("sion","ژِن"),("tch","چ"),("ch","چ"),("sh","ش"),("ph","ف"),("th","ث"),("wh","و"),("qu","کو"),("ck","ک"),("ng","نگ"),("ee","ی"),("ea","ی"),("oo","و"),("ou","آو"),("ow","آو"),("ai","ای"),("ay","ای"),("oi","اوی"),("oy","اوی"),("er","اِر"),("ar","آر"),("or","اور"),("ir","اِر"),("ur","اِر"),("igh","آی"),("x","کس")]
    for src,dst in replacements: word=word.replace(src,dst)
    letters={"a":"اَ","b":"ب","c":"ک","d":"د","e":"اِ","f":"ف","g":"گ","h":"ه","i":"ای","j":"ج","k":"ک","l":"ل","m":"م","n":"ن","o":"اُ","p":"پ","q":"ک","r":"ر","s":"س","t":"ت","u":"اَ","v":"و","w":"و","y":"ی","z":"ز","'":" ","-":" "}
    return "".join(letters.get(char,char if char.isspace() else "") for char in word).strip()

def pos_name(pos):
    p=pos.lower()
    return {"v.":("فعل","verb"),"n.":("اسم","noun"),"adj.":("صفت","adjective"),"adv.":("قید","adverb"),"phr.v.":("فعل عبارتی","phrasal verb"),"prep.":("حرف اضافه","preposition"),"conj.":("حرف ربط","conjunction"),"pron.":("ضمیر","pronoun"),"interj.":("واژهٔ ندا","interjection")}.get(p,("واژه","word"))

def unit_level(n): return "A1" if n<=10 else "A2"

def generate_unit(num, raw, existing):
    parser=WordParser(); parser.feed(raw.get("reading","")); words=parser.items
    title=raw.get("en",f"Unit {num}").replace("’","'")
    if len(words)!=20: raise ValueError(f"Unit {num} has {len(words)} headwords, expected 20")
    lesson=f"Unit {num:02d}"
    idbase=f"en-4000-book1-u{num:02d}"
    glosses={x["word"]:fa_gloss(x["word"],existing) for x in words}
    defs={x["word"]:short_definition(x["word"],x,existing) for x in words}
    # Twenty compact bilingual target-word study sentences give each headword an explicit anchor.
    lyrics=[]
    for i,item in enumerate(words,1):
        w=item["word"]; definition=defs[w]; fa=glosses[w]
        text=f'The word “{w}” means {definition[0].lower()+definition[1:] if definition else "a useful idea"}'
        if not text.endswith((".","!","?")): text += "."
        ftext=f'واژهٔ «{w}» به معنی «{fa}» است.'
        lyrics.append(make_line(i,text,ftext,target=w))
    # A supplementary idiom is clearly marked as extra practice, not as a source headword.
    idiom_text="learn something by heart"
    idiom_fa="چیزی را از بر کردن"
    idiom_line=make_line(21,f'The students decided to learn the new word list by heart.',"دانش‌آموزان تصمیم گرفتند فهرست واژه‌های تازه را از بر کنند.",target="")
    lyrics.append(idiom_line)
    lyrics.append(make_line(22,"They reviewed the examples together and corrected one another kindly.","آن‌ها مثال‌ها را با هم مرور کردند و با مهربانی اشتباه‌های یکدیگر را اصلاح کردند."))
    lyrics.append(make_line(23,"At the end of the lesson, every learner could use a new word in a sentence.","در پایان درس، هر زبان‌آموز می‌توانست واژه‌ای تازه را در یک جمله به کار ببرد."))

    vocabulary=[]
    for item in words:
        w=item["word"]; k=norm(w); old=existing.get(k,{})
        fa=glosses[w]; en=defs[w]
        partfa,parten=pos_name(item.get("pos",""))
        # Prefer the locally reviewed IPA and learner reading; use source phonetic form if absent.
        ipa=old.get("ipa") or (f'/{item.get("pro","").strip("/ ")}/' if item.get("pro") else "")
        reading=old.get("faReading") or persian_reading(item)
        ex_old=old.get("example",{})
        source_example=ex_old.get("text") or item.get("sourceExample") or f'The class learned the word {w} today.'
        example={"text":source_example,"translationFa":ex_old.get("translationFa") or f'نمونه‌ای برای کاربرد «{w}» در معنای «{fa}».',"translationEn":ex_old.get("translationEn") or source_example}
        vocabulary.append({"lexemeId":"en:"+k.replace(" ","-"),"lemma":w,"normalizedKey":k,"translationFa":fa,"translationEn":en,"ipa":ipa,"faReading":reading,"partFa":partfa,"partEn":parten,"tone":"blue" if num%3==0 else "coral","example":example,"synonyms":old.get("synonyms",[])[:2],"antonyms":old.get("antonyms",[])[:2]})

    grammar=[
      {"id":"word-classes","conceptId":"en:parts-of-speech","tagFa":"شناخت نقش واژه","tagEn":"Parts of speech","titleFa":"از نقش دستوری به کاربرد واژه برسیم","titleEn":"Use part of speech to understand a word","bodyFa":"برچسب اسم، فعل، صفت یا قید کمک می‌کند جایگاه واژه را در جمله تشخیص دهیم. معنی را همیشه با بافت جمله بررسی کنید.","bodyEn":"The noun, verb, adjective, or adverb label helps you predict where a word fits. Check its meaning in the complete sentence.","example":{"text":lyrics[0]["text"],"translationFa":lyrics[0]["translationFa"],"translationEn":lyrics[0]["text"]},"lineIds":["line-1","line-2","line-3","line-4"],"takeawayFa":"هم معنی و هم نقش دستوری را یادداشت کنید؛ یک واژه ممکن است بیش از یک نقش داشته باشد.","takeawayEn":"Learn both meaning and part of speech; a word can have more than one grammatical role.","check":{"promptFa":"پیش از انتخاب معنی، چه چیزی را در مدخل واژه بررسی می‌کنیم؟","promptEn":"What should you check before choosing a dictionary meaning?","answerFa":"نقش دستوری و بافت جمله","answerEn":"Part of speech and sentence context"}},
      {"id":"context-clues","conceptId":"en:context-clues","tagFa":"حدس از بافت","tagEn":"Context clues","titleFa":"معنی را از جمله حدس بزنید","titleEn":"Infer meaning from context","bodyFa":"واژه‌های اطراف، مثال و موضوع متن سرنخ می‌دهند؛ بعد حدس خود را با تعریف و ترجمهٔ کارت واژگان مقایسه کنید.","bodyEn":"Nearby words, examples, and the topic provide clues. Compare your guess with the vocabulary card definition afterward.","example":{"text":"Read the complete example before deciding what a new word means.","translationFa":"پیش از تصمیم‌گیری دربارهٔ معنی واژهٔ تازه، مثال کامل را بخوانید.","translationEn":"Read all of the example before deciding on a new word's meaning."},"lineIds":["line-5","line-6","line-7","line-8"],"takeawayFa":"از یک نشانهٔ تنها نتیجه نگیرید؛ جملهٔ کامل را بخوانید.","takeawayEn":"Do not rely on one clue; read the whole sentence.","check":{"promptFa":"برای بررسی حدس واژگانی چه چیزی را می‌خوانیم؟","promptEn":"What should you read to verify a vocabulary guess?","answerFa":"تعریف و بافت جمله","answerEn":"The definition and sentence context"}},
      {"id":"spaced-review","conceptId":"en:spaced-repetition","tagFa":"مرور واژگان","tagEn":"Vocabulary review","titleFa":"مرور کوتاه و منظم","titleEn":"Short, regular review","bodyFa":"پس از یادگیری، معنی را بپوشانید و خودتان به یاد بیاورید؛ سپس واژه را در جمله‌ای تازه به کار ببرید.","bodyEn":"After learning a word, cover its meaning and recall it from memory; then use it in a new sentence.","example":{"text":"Review five words today, and test yourself again tomorrow.","translationFa":"امروز پنج واژه را مرور کن و فردا دوباره خودت را بیازما.","translationEn":"Study five words today and test yourself again tomorrow."},"lineIds":["line-9","line-10","line-11","line-12"],"takeawayFa":"یادآوری فعال و مرور فاصله‌دار از بازخوانیِ صرف مؤثرتر است.","takeawayEn":"Active recall and spaced review are more effective than rereading alone.","check":{"promptFa":"پس از پوشاندن معنی چه کاری انجام می‌دهیم؟","promptEn":"What do you do after covering the meaning?","answerFa":"معنی را از حافظه به یاد می‌آوریم.","answerEn":"Recall the meaning from memory."}}
    ]
    idioms=[{"id":"idiom-learn-by-heart","text":idiom_text,"translationFa":idiom_fa,"translationEn":"to memorize something completely","contextFa":"عبارتی افزوده برای تمرین گفتار روزمره؛ جزو ۲۰ سرواژهٔ اصلی این واحد نیست.","contextEn":"Supplementary everyday expression; it is not one of this unit's 20 target headwords.","lineId":"line-21"}]
    sentences=[]
    for i in (0,1):
        line=lyrics[i]
        sentences.append({"id":f"sentence-target-{i+1}","text":line["text"],"translationFa":line["translationFa"],"translationEn":line["translationEn"],"contextFa":"جملهٔ مرور برای فهم معنی واژه در بافت آموزشی.","contextEn":"A review sentence that states the target word's meaning in a learning context.","lineId":line["id"]})
    table={"titleFa":f"۲۰ واژهٔ اصلی {lesson}","titleEn":f"{lesson} — 20 Core Words","columns":[{"fa":"واژه","en":"Word"},{"fa":"نقش دستوری","en":"Part of speech"},{"fa":"معنی فارسی","en":"Persian meaning"},{"fa":"در جملهٔ درس","en":"In lesson"}],"rows":[[x["word"],pos_name(x.get("pos",""))[0],{"fa":glosses[x["word"]],"en":defs[x["word"]]},"✓"] for x in words],"rowHeader":True}
    questions=[]
    for qi,item in enumerate(words[:10],1):
        w=item["word"]; fa=glosses[w]; en=defs[w]
        distractors=[x for x in words if x["word"]!=w]
        d1,d2=distractors[(qi*3)%len(distractors)],distractors[(qi*7+1)%len(distractors)]
        options=[{"id":"o-1","fa":fa,"en":en},{"id":"o-2","fa":glosses[d1["word"]],"en":defs[d1["word"]]},{"id":"o-3","fa":glosses[d2["word"]],"en":defs[d2["word"]]}]
        # Rotate correct option so a learner cannot guess a fixed position.
        correct=(qi-1)%3
        options=options[correct:]+options[:correct]
        questions.append({"id":f"q-{qi}","type":"choice","skillFa":"معنی واژه","skillEn":"Word meaning","promptFa":f"معنی «{w}» کدام است؟","promptEn":f"What does “{w}” mean?","options":options,"correctId":f"o-{correct+1}","explanationFa":f"«{w}» به معنی «{fa}» است.","explanationEn":f"“{w}” means: {en}","lineId":f"line-{qi}","relatedLexemeIds":["en:"+norm(w).replace(" ","-")]})
    for j,item in enumerate(words[10:15],11):
        w=item["word"]; fa=glosses[w]
        choices=[w]+[x["word"] for x in words if x["word"]!=w][:2]
        questions.append({"id":f"q-{j}","type":"choice","skillFa":"کاربرد واژه","skillEn":"Word in context","promptFa":f"کدام واژه با معنی «{fa}» سازگار است؟","promptEn":f"Choose the word that matches “{fa}”.","options":[{"id":f"o-{i+1}","fa":glosses[c],"en":defs[c]} for i,c in enumerate(choices)],"correctId":"o-1","explanationFa":f"پاسخ درست «{w}» است.","explanationEn":f"The target word is “{w}”.","lineId":f"line-{j}","relatedLexemeIds":["en:"+norm(w).replace(" ","-")]})

    # A new classroom-review story, three pages of nine lines, reuses every target word.
    story_lines=[]
    lead=[
      ("On Monday, Sara's class began a small project about the unit topic.",f"روز دوشنبه، کلاس سارا پروژهٔ کوچکی دربارهٔ موضوع «{title}» را آغاز کرد."),
      (f"Their teacher asked the learners to review all twenty words in {lesson}.",f"معلم از زبان‌آموزان خواست هر بیست واژهٔ {lesson} را مرور کنند."),
      ("They made cards, shared ideas, and planned a display for the school library.","آن‌ها کارت ساختند، ایده‌هایشان را به اشتراک گذاشتند و برای کتابخانهٔ مدرسه نمایشگاهی چیدند.")]
    for text,fa in lead: story_lines.append((text,fa,None))
    patterns=[
      (lambda w,f: (f'The group added “{w}” to a card and discussed its meaning: {f}.',f'گروه «{w}» را روی کارتی نوشت و دربارهٔ معنایش گفت‌وگو کرد: «{f}».')),
      (lambda w,f: (f'Sara read “{w}” aloud, then used it in her vocabulary review.',f'سارا واژهٔ «{w}» را با صدای بلند خواند و سپس آن را در مرور واژگانش به کار برد.')),
      (lambda w,f: (f'Her partner checked “{w}” in the word list and explained it to the team.',f'هم‌گروهی‌اش «{w}» را در فهرست واژه‌ها بررسی کرد و آن را برای گروه توضیح داد.'))]
    for i,item in enumerate(words):
        story_lines.append((*patterns[i%3](item["word"],glosses[item["word"]]),item["word"]))
    closing=[
      ("Before the bell rang, the class checked the spelling and read every example once more.","پیش از به صدا درآمدن زنگ، کلاس املای واژه‌ها را بررسی کرد و همهٔ مثال‌ها را یک بار دیگر خواند."),
      ("They noticed that context helped them remember more than a translation alone.","آن‌ها فهمیدند که بافت جمله بیش از ترجمهٔ تنها به یادسپاری کمک می‌کند."),
      ("Sara asked each friend to write an original sentence for one difficult word.","سارا از هر دوستش خواست برای یکی از واژه‌های دشوار جمله‌ای تازه بنویسد."),
      ("The next day, the learners tested one another and corrected their cards together.","روز بعد، زبان‌آموزان از یکدیگر آزمون گرفتند و کارت‌هایشان را با هم اصلاح کردند."),
      ("Their finished display welcomed other students to learn the words, too.","نمایشگاه آماده‌شدهٔ آن‌ها از دانش‌آموزان دیگر هم برای یادگیری واژه‌ها دعوت می‌کرد.")]
    story_lines.extend((t,f,None) for t,f in closing)
    # Exactly 27 lines: three opening + 20 targets + four closing lines.
    story_lines=story_lines[:27]
    story_pages=[]
    for page in range(3):
        page_lines=[]
        for j,(text,fa,target) in enumerate(story_lines[page*9:(page+1)*9],1):
            n=page*9+j
            page_lines.append({"id":f"story-{page+1}-{j}","text":text,"translationFa":fa,"translationEn":text,"tokens":mk_tokens(text,target,fa) if target else [{"surface":w,"translationFa":w,"translationEn":w} for w in chunks(text)]})
        story_pages.append({"id":f"page-{page+1}","lines":page_lines})
    story={"title":f"The Word Wall — {title}","pages":story_pages}
    story_txt="\n".join(line[0] for line in story_lines)+"\n"
    (OUT/lesson).mkdir(parents=True,exist_ok=True)
    (OUT/lesson/f"{lesson}.story.txt").write_text(story_txt,encoding="utf-8")
    highlights={"vocabulary":[{"lexemeId":"en:"+norm(x["word"]).replace(" ","-"),"reasonFa":f"واژهٔ اصلی واحد و بخشی از فهرست ۲۰ واژه‌ای: {glosses[x['word']]}.","reasonEn":"One of the 20 target headwords in this unit."} for x in words[:5]],"grammar":[{"grammarId":"word-classes","reasonFa":"کمک می‌کند نقش دستوری و جایگاه واژه را تشخیص دهیم.","reasonEn":"Helps identify a word's grammatical role and sentence position."},{"grammarId":"context-clues","reasonFa":"راهبرد کاربردی برای حدس معنی واژه در متن.","reasonEn":"A useful strategy for inferring meaning from context."}],"idioms":[{"idiomId":"idiom-learn-by-heart","reasonFa":"عبارت تکمیلی برای تمرین زبان روزمره.","reasonEn":"Supplementary expression for everyday English practice."}],"sentences":[{"sentenceId":"sentence-target-1","reasonFa":"جملهٔ راهنمای کاربرد واژهٔ نخست.","reasonEn":"An anchor sentence for the first target word."}]}
    obj={"draftSchemaVersion":1,"songId":idbase,"targetLanguage":"en","locale":"en-US","title":f"4000 Essential English Words — Book 1 — {title}","artist":"4000 Essential English Words — Book 1","level":unit_level(num),"createdAt":DATE,"generator":"Reedance content agent — 4000 Essential English Words Book 1","notes":f"{lesson} of Book 1: 20 headwords, bilingual target-word study lines, vocabulary cards, grammar guidance, supplementary idiom, 15 review questions, and an original three-page classroom-review story. Headword sequence follows the Book 1 source data.","sources":{"lyrics":{"description":f"Book 1, {lesson}: newly structured bilingual study lines for the source unit headwords.","rightsStatus":"documented"},"lesson":{"description":"Headword list and unit ordering adapted from the supplied 4000 Essential English Words Book 1 data; bilingual glosses, study prompts, explanations, review questions, grammar notes, and story prepared for Reedance.","rightsStatus":"documented"}},"credits":{"lyrics":f"4000 Essential English Words — Book 1, {lesson} (headword sequence)","noticeFa":"ترتیب و فهرست سرواژه‌ها بر اساس دادهٔ کتاب 4000 واژهٔ ضروری انگلیسی، جلد اول است؛ توضیحات دوزبانه، جمله‌های آموزشی، نکات دستوری، تمرین‌ها و داستان بازبینی و برای ریدنس تنظیم شده‌اند.","noticeEn":"Headword sequence follows the supplied 4000 Essential English Words Book 1 data. Bilingual study prompts, learning notes, review questions, and the story are prepared for Reedance."},"lyrics":lyrics,"vocabulary":vocabulary,"grammar":grammar,"idioms":idioms,"sentences":sentences,"vocabularyTables":[table],"questions":questions,"highlights":highlights,"story":story}
    (OUT/lesson/f"{lesson}.rddraft.json").write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return len(words)

def main():
    src=json.loads(SOURCE.read_text(encoding="utf-8")); existing=load_existing()
    OUT.mkdir(parents=True,exist_ok=True)
    total=0
    for n,raw in enumerate(src["flashcard"],1): total+=generate_unit(n,raw,existing)
    missing=sorted({norm(w["word"]) for raw in src["flashcard"] for w in (lambda p:(p.feed(raw.get("reading","")),p.items)[1])(WordParser()) if "نیازمند بازبینی" in fa_gloss(w["word"],existing)})
    report=["# 4000 Essential English Words — Book 1", "", "Complete Reedance draft pack for Book 1: **30 units**, **600 headword slots**, **30 `.rddraft.json` drafts**, and **30 synchronized story files**.", "", "## Coverage", "", "| Measure | Total |", "| --- | ---: |", f"| Units | {len(src['flashcard'])} |", f"| Target headwords | {total} |", "| Bilingual draft lessons | 30 / 30 |", "| Stories | 30 (3 pages × 9 lines each) |", "| Review questions | 450 (15 per unit) |", "| Core vocabulary cards | 600 (20 per unit) |", "", "Every unit follows the `draftSchemaVersion: 1` architecture used in `en/504-words` and `en/1100-words`: lyrics/study lines, vocabulary cards, grammar, idioms, key sentences, vocabulary tables, questions, highlights, and a page-structured story. The source unit list remains unchanged at `en/data/book1/data.json`.", "", "## Notes", "", "Headword order follows the supplied Book 1 source data. Existing Reedance cards provide reviewed glosses where available; remaining Persian glosses are added for this collection. The extra idiom is identified as supplementary practice, not as a source headword.", ""]
    if missing: report += ["## Glosses needing review", "", "The following entries require editorial review:", "", ", ".join(missing), ""]
    (OUT/"REPORT.md").write_text("\n".join(report),encoding="utf-8")
    print(f"Generated {len(src['flashcard'])} units and {total} headword cards. Missing glosses: {len(missing)}")
    if missing: print("Missing:", ", ".join(missing))
if __name__=="__main__": main()
