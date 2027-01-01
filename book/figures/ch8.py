from figlib import Fig, C, MUTED, concept_map, FONT

# 8-1 evidence ladder ---------------------------------------------------------------------------
f = Fig(860, 420)
rows = [
    ("الخط الأول", "دليل قوي", "العلاج المعرفي السلوكي المركّز على الصدمة\nوإزالة الحساسية بحركات العين", "green"),
    ("واعد", "دليل متوسط", "التعريض السردي وإعادة كتابة الصورة الذهنية\n(الصدمات المتكررة والصور المقتحمة)", "blue"),
    ("ناشئ ومختلف عليه", "دليل محدود", "الحرية النفسية والتكاملي بحركة العين\nوالهيفنينج (أدوات داعمة بحدود أدلتها)", "amber"),
    ("داعم", "لا يكفي وحده", "مهارات التثبيت: التأريض والتنفس\nوالمكان الآمن وعناق الفراشة", "slate"),
    ("لا يُوصى به", "لا يفيد وقد يضر", "التفريغ النفسي بجلسة واحدة\nبعد الحدث مباشرة", "rose"),
]
y = 14
for i, (tag, sub, body, col) in enumerate(rows):
    inset = i * 18
    f.rect(850 - 190 - inset, y, 190, 66, col, solid=True, r=10)
    f.text(850 - 95 - inset, y + 24, tag, size=14.5, weight=700, color="#fff")
    f.text(850 - 95 - inset, y + 46, sub, size=12, color="#fff")
    f.rect(10, y, 850 - 190 - inset - 18, 66, col, r=10)
    f.text((10 + 850 - 190 - inset - 8) / 2, y + 33, body, size=13.5)
    y += 78
f.text(430, 408, "كلما نزلنا في السلّم قلّت قوة الدليل، فلا نقدّم ما لم يثبت قبل ما ثبت", size=12.5, color=MUTED)
f.save("fig-8-1-evidence-ladder.svg")

# 8-2 implementation pathway -----------------------------------------------------------------------
f = Fig(860, 620)
f.pill(330, 8, 200, 38, "صدمات الحرب", color="slate", size=15)
f.line(430, 48, 430, 66, color=MUTED, sw=1.8, arrow=True)
f.card(80, 68, 700, 74, "أولًا: التقييم النفسي", "مقابلة وقياس للأعراض وسؤال عن خطر الإيذاء\nوتحديد الأمان والاستقرار قبل اختيار التدخل", color="blue", tsize=15, bsize=12.5)
f.line(430, 144, 430, 164, color=MUTED, sw=1.8, arrow=True)
f.text(430, 176, "ثانيًا: التدخلات الأساسية، يُختار منها ما يناسب الحالة", size=14.5, weight=700, color=C["teal"][0])
base = [
    ("الدعم النفسي الأولي", "لمن تعرض حديثًا للحدث:\nأمان وإصغاء وربط بالخدمات", "green"),
    ("المعرفي السلوكي", "المركّز على الصدمة:\nتثقيف ولوم الذات\nوتعريض متدرج", "blue"),
    ("التعريض السردي", "للصدمات المتكررة:\nرواية حياة مرتبة زمنيًا", "teal"),
    ("العلاج الجماعي", "لتوسيع الوصول:\nتنظيم الانفعال والمؤازرة", "slate"),
]
w, gap = 192, 14
x = 25 + 3 * (w + gap)
for t, b, c in base:
    f.card(x, 190, w, 116, t, b, color=c, tsize=13.5, bsize=12)
    x -= w + gap
f.line(430, 308, 430, 326, color=MUTED, sw=1.8, arrow=True)
f.rect(80, 328, 700, 40, "amber")
f.text(430, 348, "شروط الانتقال: أمان نسبي، ولا خطر داهم، وقدرة على التحمل، وجلسة تالية مضمونة", size=12.5, weight=700, color=C["amber"][0])
f.line(430, 370, 430, 388, color=MUTED, sw=1.8, arrow=True)
f.text(430, 400, "ثالثًا: التدخلات المتقدمة، عند المناسبة وبحسب كفاءة المعالج", size=14.5, weight=700, color=C["violet"][0])
f.card(460, 412, 380, 96, "EMDR", "الأقوى دليلًا بين هذه التدخلات\nيحتاج تدريبًا معتمدًا وإشرافًا", color="green", tsize=15, bsize=12.5)
f.card(20, 412, 380, 96, "IEMT", "أسلوب ناشئ بأدلة في طور التراكم\nأداة مساعدة لدى بعض الممارسين", color="amber", tsize=15, bsize=12.5)
f.line(430, 510, 430, 528, color=MUTED, sw=1.8, arrow=True)
f.pill(180, 530, 500, 34, "رابعًا: نعيد القياس، ثم نستمر أو نعدّل أو نُحيل", color="rose", size=13.5)
f.line(430, 566, 430, 580, color=MUTED, sw=1.8, arrow=True)
f.pill(130, 582, 600, 34, "خفض شدة الأعراض واستعادة التكيف النفسي والاجتماعي", color="green", size=14)
f.save("fig-8-2-pathway.svg")

# 8-2 IEMT steps -------------------------------------------------------------------------------------
f = Fig(860, 430)
steps = [
    ("التهيئة", "حالة داعمة هادئة\nبناء الألفة والتواصل", "teal"),
    ("الاختبار القبلي", "الشعور المراد تغييره\nشدته من واحد إلى عشرة\nمدى ألفته وأول مرة\nوضوح الذكرى الآن", "blue"),
    ("التمرين", "الرأس ثابت\nالعينان تتبعان اليد\nأربع مرات لكل اتجاه\nمع التمسك بالذكرى", "amber"),
    ("الاختبار البعدي", "الشعور تجاه الذكرى الآن\nمحاولة استدعاء الشعور\nمواقف مستقبلية مشابهة", "violet"),
]
w, gap = 195, 14
x = 860 - 19 - w
for i, (t, b, c) in enumerate(steps):
    f.card(x, 14, w, 170, t, b, color=c, tsize=15, bsize=12.5)
    if i < 3:
        f.line(x - 2, 99, x - gap + 3, 99, color=MUTED, sw=1.5, arrow=True)
    x -= w + gap
f.rect(19, 202, 822, 214, "amber")
f.text(430, 224, "اتجاهات حركة العينين في التمرين", size=14, weight=700, color=C["amber"][0])
cx, cy = 430, 310
for dx, dy in ((170, 0), (160, 52), (160, -52)):
    f.line(cx, cy, cx + dx, cy + dy, color=MUTED, sw=2.5, arrow=True)
    f.line(cx, cy, cx - dx, cy - dy, color=MUTED, sw=2.5, arrow=True)
for ex in (cx - 62, cx + 62):
    f.add(f'<ellipse cx="{ex}" cy="{cy}" rx="34" ry="15" fill="#ffffff" stroke="{C["slate"][0]}" stroke-width="2"/>')
    f.add(f'<circle cx="{ex}" cy="{cy}" r="8" fill="{C["slate"][0]}"/>')
f.text(735, 300, "ثلاثة اتجاهات:\nالأفقي والقطريان", size=13)
f.text(125, 300, "أربع مرات\nلكل اتجاه", size=13)
f.text(430, 400, "يبقى الرأس ثابتًا، وتتبع العينان حركة يد المعالج، مع التمسك بالذكرى أو الإحساس أطول وقت ممكن", size=12.5, color=MUTED)
f.save("fig-8-3-iemt.svg")

# 8-2 EFT round ---------------------------------------------------------------------------------
f = Fig(860, 380)
steps = [
    ("اختر", "مشكلة أو ذكرى\nمحددة بكلمات العميل", "blue"),
    ("قدّر", "درجة الانزعاج الآن\nمن صفر إلى عشرة", "teal"),
    ("أعدّ", "جملة الإعداد: أذكر المشكلة\nثم أقبل نفسي", "violet"),
    ("انقر", "نقاط الوجه والجسد\nبالترتيب\nمع عبارة تذكيرية", "amber"),
    ("أعد التقدير", "نزل؟ أكرّر. بقي؟ أبحث\nعن جانب آخر أو أغيّر الأداة", "rose"),
]
w, gap = 150, 17
x = 860 - 18 - w
for i, (t, b, c) in enumerate(steps):
    f.card(x, 18, w, 150, t, b, color=c, tsize=16, bsize=12.5)
    if i < 4:
        f.line(x - 2, 93, x - gap + 3, 93, color=MUTED, sw=1.5, arrow=True)
    x -= w + gap
f.text(430, 196, "نقاط النقر الشائعة بالترتيب", size=14.5, weight=700, color=C["blue"][0])
pts = ["قمة الرأس", "الحاجب", "جانب العين", "تحت العين", "تحت الأنف", "الذقن", "عظمة الترقوة", "تحت الذراع", "حافة الكف"]
pw, pg = 84, 8
x = 860 - 18 - pw
for p in pts:
    f.pill(x, 212, pw, 34, p, color="blue", size=11.5, solid=False)
    x -= pw + pg
f.rect(18, 268, 824, 90, "rose")
f.text(430, 288, "ضوابط الأمان", size=14, weight=700, color=C["rose"][0])
f.text(430, 322, "العميل ينقر بنفسه ولا يلمسه المعالج  ·  نستأذن قبل كل خطوة\nنتجنب الصدر والثدي  ·  إن زاد الانزعاج أو غاب عن الواقع نتوقف ونرجع للتثبيت", size=12.5)
f.save("fig-8-4-eft-steps.svg")


# 8-5 EFT tapping points on face and body --------------------------------------------------------
f = Fig(860, 560)
S, SF = C["slate"][0], C["slate"][1]
R, RF = C["rose"][0], C["rose"][1]
f.text(430, 28, "أين ننقر؟ نقاط النقر في EFT على الوجه والجسد", size=17, weight=700, color=C["blue"][0])
# body (left panel)
f.rect(18, 50, 400, 440, "slate")
f.text(218, 74, "الجسد", size=14, weight=700, color=S)
f.add(f'<circle cx="218" cy="140" r="42" fill="{SF}" stroke="{S}" stroke-width="2"/>')
f.add(f'<rect x="203" y="178" width="30" height="26" fill="{SF}" stroke="{S}" stroke-width="2"/>')
f.add(f'<path d="M120 232 Q140 204 203 204 L233 204 Q296 204 316 232 L330 420 L106 420 Z" fill="{SF}" stroke="{S}" stroke-width="2"/>')
f.add(f'<path d="M120 232 L84 380 L106 388 L140 270 M316 232 L352 380 L330 388 L296 270" fill="none" stroke="{S}" stroke-width="2"/>')
# collarbone points
for px in (190, 246):
    f.add(f'<circle cx="{px}" cy="214" r="7" fill="{R}"/>')
f.line(190, 214, 120, 150, color=R, sw=1.2)
f.line(246, 214, 316, 150, color=R, sw=1.2)
f.text(100, 142, "عظمة\nالترقوة", size=12.5, color=R)
f.text(336, 142, "عظمة\nالترقوة", size=12.5, color=R)
# hand side (karate chop)
f.add(f'<circle cx="95" cy="386" r="9" fill="{R}"/>')
f.line(95, 386, 70, 408, color=R, sw=1.2)
f.text(70, 424, "حافة الكف", size=12.5, color=R)
f.add(f'<circle cx="341" cy="386" r="9" fill="{R}"/>')
f.line(341, 386, 366, 408, color=R, sw=1.2)
f.text(366, 424, "حافة الكف", size=12.5, color=R)
# under-arm points (side of the ribcage)
for px, lx, anc in ((115, 50, 0), (321, 386, 0)):
    f.add(f'<circle cx="{px}" cy="298" r="7" fill="{R}"/>')
    f.line(px, 298, lx, 298, color=R, sw=1.2)
f.text(48, 316, "تحت\nالذراع", size=12.5, color=R)
f.text(388, 316, "تحت\nالذراع", size=12.5, color=R)
f.text(218, 458, "نتجنب الصدر والثدي والبطن. وتحت الذراع على جانب الأضلاع:\nيجوز وضع اليد عليه أو تخطّيه إن لم يرتح العميل", size=12, color=MUTED)
# face (right panel)
f.rect(442, 50, 400, 440, "blue")
f.text(642, 74, "الوجه", size=14, weight=700, color=C["blue"][0])
f.add(f'<ellipse cx="642" cy="280" rx="108" ry="150" fill="{C["blue"][1]}" stroke="{C["blue"][0]}" stroke-width="2"/>')
for ex in (600, 684):
    f.add(f'<ellipse cx="{ex}" cy="262" rx="22" ry="10" fill="#ffffff" stroke="{S}" stroke-width="1.8"/>')
    f.add(f'<circle cx="{ex}" cy="262" r="5" fill="{S}"/>')
f.add(f'<path d="M642 270 L632 318 L652 318" fill="none" stroke="{S}" stroke-width="1.8"/>')
f.add(f'<path d="M612 356 Q642 374 672 356" fill="none" stroke="{S}" stroke-width="2"/>')
pts = [
    (642, 134, "قمة الرأس", "L", 530),
    (580, 232, "بداية الحاجب", "L", 530),
    (570, 262, "جانب العين", "L", 530),
    (600, 288, "تحت العين", "L", 530),
    (642, 332, "تحت الأنف", "R", 760),
    (642, 388, "الذقن", "R", 760),
]
for i, (px, py, lab, side, lx) in enumerate(pts):
    f.add(f'<circle cx="{px}" cy="{py}" r="7" fill="{R}"/>')
    f.line(px, py, lx, py, color=R, sw=1.2)
    f.text(lx - 6 if side == "L" else lx + 6, py + 4, lab, size=12.5, color=R, anchor="start" if side == "L" else "end")
f.text(642, 472, "النقر بأطراف الأصابع نقرًا خفيفًا، والعميل ينقر بنفسه", size=12, color=MUTED)
f.rect(18, 504, 824, 46, "amber")
f.text(430, 527, "هذه النقاط من تقليد التقنية، وهي مأخوذة من نقاط الوخز الصيني، ولا يثبت دليل وجود «مراكز طاقة» تحتها. لذلك نقدّمها طريقةً للتركيز لا حقيقة تشريحية.", size=12, color=C["amber"][0])
# numbered badges and standard abbreviations (order = Fig 8-4 order) -------------------------------
def badge(x, y, n):
    f.add(f'<circle cx="{x}" cy="{y}" r="10.5" fill="{R}"/>')
    f.add(f'<text x="{x}" y="{y + 4.5}" font-family="{FONT}" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">{n}</text>')
for x, y, n in ((642, 134, 1), (580, 232, 2), (570, 262, 3), (600, 288, 4), (642, 332, 5), (642, 388, 6),
                (190, 214, 7), (246, 214, 7), (115, 298, 8), (321, 298, 8), (95, 386, 9), (341, 386, 9)):
    badge(x, y, n)
f.save("fig-8-5-eft-points.svg")

# 8-3 readiness questions ----------------------------------------------------------------------------
f = Fig(860, 440)
qs = [
    ("هل المكان والاحتياجات الأساسية آمنة نسبيًا؟", "إن لم تكن: نؤمّن الأمان والاحتياجات أولًا", "slate"),
    ("هل يوجد خطر على الحياة؟ (أفكار انتحارية، عنف)", "إن وُجد: خطة السلامة والإحالة (الفصل السادس)", "rose"),
    ("هل يعجز عن التحمل؟ (ذهان، انفصال شديد، تسمم)", "إن عجز: تثبيت وإحالة بحسب بروتوكول المؤسسة", "amber"),
    ("هل نضمن جلسة تالية وتواصلًا بعدها؟", "إن لم نضمن: تثبيت ودعم فقط، دون فتح ذكرى كبرى", "violet"),
]
y = 12
for i, (q, a, c) in enumerate(qs):
    f.card(430, y, 420, 70, ("السؤال " + ["الأول", "الثاني", "الثالث", "الرابع"][i]), q, color="blue", tsize=12.5, bsize=12.5)
    f.line(428, y + 35, 392, y + 35, color=C[c][0], sw=2, arrow=True)
    f.rect(10, y + 8, 380, 54, c)
    f.text(200, y + 35, a, size=12.5)
    if i < 3:
        f.line(640, y + 72, 640, y + 94, color=MUTED, sw=1.8, arrow=True)
    y += 94
f.rect(430, y, 420, 40, "green", solid=True, r=10)
f.text(640, y + 20, "إن انتفت الموانع كلها: نبدأ بما يناسب كفاءتنا", size=13.5, weight=700, color="#fff")
f.save("fig-8-6-readiness.svg")

# 8-4 chapter concept map ----------------------------------------------------------------------------
concept_map("fig-8-7-map.svg", "التدخل في الصدمة", "نختار بالدليل ونعمل بحدود الكفاءة",
    [("أساسيات الصدمة", "إعادة معايشة · تجنب · استثارة\nأغلب الناس يتحسنون بالدعم", "slate"),
     ("سلّم الأدلة", "الخط الأول · واعد · ناشئ\nداعم · لا يُوصى به", "green"),
     ("مهارات التثبيت", "تأريض · تنفس · مكان آمن\nنبدأ بها وننهي بها", "teal")],
    [("العلاجات الموثقة", "معرفي سلوكي مركّز على الصدمة\nحركات العين · تعريض سردي", "blue"),
     ("تقنية الحرية النفسية", "خمس خطوات · ضوابط الأمان\nأدلة تؤيد وأخرى تنتقد", "amber"),
     ("الجاهزية والكفاءة", "أربعة أسئلة قبل فتح الذكرى\nلا نمارس ما لم نتدرب عليه", "rose")],
    footer="الفصل كله محاضرة واحدة: الخامسة عشرة")
print("ch8 figures done")
