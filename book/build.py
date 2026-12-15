#!/usr/bin/env python3
"""Build the clinical psychology course book: Markdown chapters -> one HTML -> PDF.

Usage:  python3 book/build.py            (from the repository root)
Output: book/build/book.html and the PDF named in OUT_PDF.
"""
import re
import subprocess
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parent
ROOT = BOOK.parent
BUILD = BOOK / "build"
OUT_PDF = ROOT / "علم_النفس_الإكلينيكي_مهارات_الممارسة_الميدانية_د_عبد_الرحمن_وافي.pdf"

AUTHOR = "د. عبد الرحمن جمعة وافي"
ROLE = ["محاضر متعاون بقسم علم النفس – جامعة الأقصى", "دكتوراه علم النفس الإكلينيكي"]
TITLE = "علم النفس الإكلينيكي"
SUBTITLE = "مهارات الممارسة الميدانية في سياقات الأزمات والطوارئ"
YEAR = "2026"

FRONT = ["00-preface.md", "00b-colors.md"]
CHAPTERS = [
    "01-introduction.md",
    "02-psychologist-team.md",
    "03-interview.md",
    "04-case-management.md",
    "05-diagnosis-assessment.md",
    "06-suicide-risk.md",
    "07-supervision.md",
    "08-trauma-techniques.md",
]
BACK = ["89-appendix.md", "90-glossary.md", "91-references.md"]

# (lecture number, title, chapter number, source note)
LECTURES = [
    (1, "مدخل إلى علم النفس الإكلينيكي", 1, ""),
    (2, "تاريخ علم النفس الإكلينيكي وتطوره", 1, "مسجلة مرئيًا، وكُتب نصها من المادة التاريخية في المحاضرات"),
    (3, "من هو الأخصائي النفسي الإكلينيكي؟ أدواره المهنية", 2, ""),
    (4, "أخلاقيات الأخصائي النفسي وسماته وإعداده", 2, ""),
    (5, "الفريق العلاجي متعدد التخصصات والتطبيق الميداني", 2, ""),
    (6, "المقابلة الإكلينيكية (1): مفهومها وأنواعها ومراحلها", 3, ""),
    (7, "المقابلة الإكلينيكية (2): مهارات كل مرحلة", 3, ""),
    (8, "المقابلة الإكلينيكية (3): ما وراء الكلمات وتقييم المقابلة", 3, ""),
    (9, "إدارة الحالة (1): المفهوم والمبادئ والتقييم الشامل", 4, "قدّمتها أ. شيماء حمدان"),
    (10, "إدارة الحالة (2): من خطة الرعاية إلى الإغلاق والتوثيق", 4, "قدّمتها أ. شيماء حمدان"),
    (11, "التشخيص النفسي والصياغة الإكلينيكية", 5, ""),
    (12, "الاختبارات والمقاييس النفسية", 5, ""),
    (13, "تقييم خطر الانتحار", 6, ""),
    (14, "الإشراف الإكلينيكي ورعاية الأخصائي", 7, ""),
    (15, "التدخل في الصدمة والضغوط: التقنيات الحديثة وحدودها", 8, ""),
]
CH_NAMES = {}


def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(map(str, cmd))}\n{r.stderr}")
    return r.stdout


def md_to_html(path: Path) -> str:
    return sh(["pandoc", str(path), "-f", "markdown+fenced_divs+pipe_tables+header_attributes",
               "-t", "html5", "--wrap=none"])


def data_uri(path: Path) -> str:
    import base64
    mime = "image/png" if path.suffix == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def inline_figures(html: str) -> str:
    """Replace <img src="figures/x.svg"> by the SVG itself (web fonts do not reach <img> SVGs)
    and prefix captions with the figure number taken from the id (fig:1-2 -> الشكل 1-2)."""

    def svg_for(src):
        svg = (BOOK / src).read_text(encoding="utf-8")
        return re.sub(r'width="\d+" height="\d+"', "", svg, count=1)

    def fig(m):
        block = m.group(0)
        fid = re.search(r'id="fig:([\d-]+)"', block)
        src = re.search(r'src="([^"]+\.(?:svg|jpg|png))"', block)
        cap = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", block, re.S)
        num = fid.group(1) if fid else ""
        caption = cap.group(1) if cap else ""
        label = f'<span class="fignum">الشكل {num}:</span> ' if num else ""
        if not src.group(1).endswith(".svg"):
            body = f'<img src="{data_uri(BOOK / src.group(1))}" style="display:block;margin:0 auto;max-width:100%;max-height:17.5cm">'
        else:
            body = svg_for(src.group(1))
        return f'<figure id="fig-{num}">{body}<figcaption>{label}{caption}</figcaption></figure>'

    html = re.sub(r"<figure[^>]*>.*?</figure>", fig, html, flags=re.S)
    return html


AR_LETTER = re.compile(r"[ء-يـً-ْٰ]")


def load_index_terms():
    """index-terms.txt: '# section' lines, then 'shown term | variant | variant'."""
    terms, section = [], ""
    for line in (BOOK / "index-terms.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            section = line.lstrip("# ").strip()
            continue
        parts = [x.strip() for x in line.split("|")]
        terms.append((section, parts[0], [v for v in parts[1:] if v]))
    return terms


def mark_index(html, terms):
    """Pass 1 only: put an out-of-flow marker at the start of each word holding an index term."""
    pieces = re.split(r"(<[^>]+>)", html)
    in_svg = 0
    serial = [0]
    owner = {}
    for i, piece in enumerate(pieces):
        if piece.startswith("<"):
            if piece.startswith("<svg"):
                in_svg += 1
            elif piece.startswith("</svg"):
                in_svg -= 1
            continue
        if in_svg or not piece.strip():
            continue
        starts = {}
        for t, (_, _, variants) in enumerate(terms):
            for v in variants:
                for m in re.finditer(re.escape(v), piece):
                    k = m.start()
                    while k > 0 and AR_LETTER.match(piece[k - 1]):
                        k -= 1
                    starts.setdefault(k, set()).add(t)
        for k in sorted(starts, reverse=True):
            marks = ""
            for t in sorted(starts[k]):
                serial[0] += 1
                owner[f"x{serial[0]}"] = t
                marks += f'<span class="ixm">QQx{serial[0]}QQ</span>'
            piece = piece[:k] + marks + piece[k:]
        pieces[i] = piece
    return "".join(pieces), owner


def page_ranges(pages):
    pages = sorted(set(pages))
    out, i = [], 0
    while i < len(pages):
        j = i
        while j + 1 < len(pages) and pages[j + 1] == pages[j] + 1:
            j += 1
        out.append(str(pages[i]) if i == j else f"{pages[i]}–{pages[j]}")
        i = j + 1
    return "، ".join(f"<bdi>{r}</bdi>" for r in out)


def sort_key(term):
    t = re.sub(r"[ً-ْٰ]", "", term)
    t = t.translate(str.maketrans("أإآ", "ااا"))
    return t[2:] if t.startswith("ال") else t


def index_html(terms, term_pages=None):
    out = ['<h1 class="backmatter" id="subject-index">فهرس الموضوعات والأعلام</h1>',
           "<p>تحيل الأرقام إلى صفحات الكتاب، وتُرتَّب المداخل ألفبائيًا دون اعتبار «ال» التعريف. "
           "والمداخل اللاتينية في آخر فهرس الموضوعات.</p>"]
    for section in dict.fromkeys(s for s, _, _ in terms):
        rows = [(shown, t) for t, (s, shown, _) in enumerate(terms) if s == section]
        rows.sort(key=lambda r: (not AR_LETTER.match(r[0][0]), sort_key(r[0])))
        out.append(f'<h2 class="ix-sec">فهرس {section}</h2><div class="subject-index">')
        for shown, t in rows:
            pg = "000، 000" if term_pages is None else page_ranges(term_pages.get(t, []))
            if term_pages is not None and not pg:
                continue
            out.append(f'<p>{shown}: <span class="pg">{pg}</span></p>')
        out.append("</div>")
    return '<section class="chap" style="page: back">' + "\n".join(out) + "</section>"


def collect_toc(html: str):
    items = []
    for m in re.finditer(r'<h([12])([^>]*)>(.*?)</h\1>', html, re.S):
        level, attrs, text = m.groups()
        hid = re.search(r'id="([^"]+)"', attrs)
        cls = re.search(r'class="([^"]+)"', attrs)
        if not hid or not cls:
            continue
        hid, cls = hid.group(1), cls.group(1)
        text = re.sub(r"<[^>]+>", "", text).strip()
        if "chapter" in cls:
            items.append(("ch", hid, text))
        elif "lecture" in cls:
            items.append(("lec", hid, text))
        elif "backmatter" in cls:
            items.append(("back", hid, text))
    return items


def cover_html():
    art = (BOOK / "figures" / "cover-art.svg").read_text(encoding="utf-8")
    role = "<br>".join(ROLE)
    return f"""
<section class="cover"><div class="band"></div><div class="inner">
  <div class="kicker">مدخل جامعي لطلبة علم النفس والإرشاد النفسي</div>
  <h1 class="title">{TITLE}</h1>
  <div class="subtitle">{SUBTITLE}</div>
  <div class="rule"></div>
  <div class="art">{art}</div>
  <div class="author"><div class="name">{AUTHOR}</div><div class="role">{role}</div>
  <div class="edition">الطبعة الأولى — {YEAR}</div></div>
</div></section>
<section class="titlepage">
  <h1>{TITLE}</h1>
  <div class="sub">{SUBTITLE}</div>
  <div class="by">تأليف<br>{AUTHOR}</div>
  <div class="role">{"<br>".join(ROLE)}</div>
  <div class="meta">يضم خمس عشرة محاضرة في ثمانية فصول: المقابلة، والتقييم والتشخيص، وإدارة الحالة، وتقييم خطر الانتحار، والإشراف، والتدخل في الصدمة<br>الطبعة الأولى {YEAR}</div>
</section>
<section class="rights">
  <div class="about"><h2>عن المؤلف</h2>
  <p>{AUTHOR}، أخصائي نفسي إكلينيكي، و{ROLE[0]}. حصل على الدكتوراه في علم النفس الإكلينيكي من جامعة البطانة في السودان، والماجستير في الصحة النفسية من الجامعة الإسلامية بغزة، والبكالوريوس في الإرشاد النفسي من جامعة الأقصى، ودبلوم الإشراف المهني الإكلينيكي من برنامج غزة للصحة النفسية بالتعاون مع معهد فرويد في ألمانيا.</p>
  <p>يعمل منذ تخرجه في البكالوريوس عام 2006 (نحو عشرين عامًا) في الصحة النفسية والدعم النفسي الاجتماعي في سياقات النزاع والطوارئ في قطاع غزة: أخصائيًا نفسيًا في الهيئة الطبية الدولية (IMC)، وأخصائيًا في الصحة النفسية والدعم النفسي الاجتماعي لدى منظمة الإنسانية والإدماج (HI)، ومشرفًا للصحة النفسية مع اليونيسف، ومرشد صحة نفسية في وكالة الغوث، ومعالجًا ومدربًا في برامج للأطفال المتأثرين بالحرب. وأسس مركز «فريدم» للإرشاد والتدريب (Freedom Counseling &amp; Training Center) وأداره بين عامي 2016 و2024، ودرّب فيه أكثر من 300 من العاملين في الصحة النفسية، وأشرف على طلبة التدريب الميداني في علم النفس بجامعة الأقصى بين عامي 2018 و2023.</p>
  <p>وله أدلة تدريبية في العلاج باللعب، والعلاج الفردي الإبداعي، والعلاج الجماعي، وتفريغ الضغوط للعاملين في الخطوط الأمامية، والمهارات القيادية للأطفال.</p></div>
  <div class="legal">
  <p><strong>{TITLE}</strong>: {SUBTITLE}<br>تأليف: {AUTHOR}<br>الطبعة الأولى، {YEAR}</p>
  <p>الناشر: ........................................<br>رقم الإيداع: ........................................<br>الترقيم الدولي (ISBN): ........................................</p>
  <p>جميع الحقوق محفوظة للمؤلف © {YEAR}.</p>
  <p>قدّمت المحاضرتين التاسعة والعاشرة أ. شيماء حمدان، ويستند كثير من مادة الفصل السادس إلى محاضرة د. وليد سرحان؛ وتُنسب أقوالهما إليهما في المتن. ويعرض الكتاب بالعربية مادة من حقيبة منظمة الصحة العالمية المجتمعية (mhGAP Community Toolkit, 2019) المرخّصة بـ CC BY-NC-SA 3.0 IGO، والنص الإنجليزي هو المرجع، ولا يعني ذلك تأييد المنظمة لهذا الكتاب.</p>
  <p>الكتاب مادة تعليمية لطلبة المساق، ولا يغني عن التدريب الميداني والإشراف، ولا عن الحكم الإكلينيكي في كل حالة بعينها. والحالات التدريبية فيه افتراضية.</p>
  </div>
</section>"""


def toc_html(items, pages=None):
    pages = pages or {}

    def entry(cls, hid, text):
        pg = pages.get(hid, "")
        return (f'<li class="{cls}"><a href="#{hid}"><span class="t">{text}</span>'
                f'<span class="dots"></span><span class="pg">{pg}</span></a></li>')

    out = ['<h1 class="fronthead" id="toc">فهرس المحتويات</h1><nav class="toc"><ul>']
    out.append(entry("toc-back", "preface", "مقدمة الكتاب"))
    out.append(entry("toc-back", "colors", "دليل الألوان في الكتاب"))
    out.append(entry("toc-back", "lecture-index", "فهرس المحاضرات"))
    for kind, hid, text in items:
        out.append(entry({"ch": "toc-ch", "lec": "toc-lec", "back": "toc-back"}[kind], hid, text))
    out.append("</ul></nav>")
    return "\n".join(out)


def add_markers(html, ids):
    """Pass 1 only: put an invisible ASCII marker inside each heading so its page can be found."""
    for hid in ids:
        html = re.sub(rf'(<h[12][^>]*id="{re.escape(hid)}"[^>]*>)', rf'\1<span class="mk">QQ{hid}QQ</span>', html, count=1)
    return html


def marker_pages(pdf_path):
    """Every page on which each QQ...QQ marker appears."""
    pages = {}
    n = int(re.search(r"Pages:\s+(\d+)", sh(["pdfinfo", str(pdf_path)])).group(1))
    for pg in range(1, n + 1):
        txt = sh(["pdftotext", "-f", str(pg), "-l", str(pg), str(pdf_path), "-"])
        for hid in re.findall(r"QQ([A-Za-z0-9_-]+?)QQ", txt):
            pages.setdefault(hid, []).append(pg)
    return pages


def lecture_index_html(items):
    lec_ids = [hid for kind, hid, _ in items if kind == "lec"]
    ch_titles = {}
    n = 0
    for kind, hid, text in items:
        if kind == "ch":
            n += 1
            ch_titles[n] = text.split(":", 1)[-1].strip()
    rows = []
    for (num, title, ch, note) in LECTURES:
        hid = f"l{num}"
        link = f'<a href="#{hid}">{title}</a>' if hid in lec_ids else title
        note_html = f'<br><small>({note})</small>' if note else ""
        rows.append(f"<tr><td>{num}</td><td>{link}{note_html}</td>"
                    f'<td class="ch">الفصل {ch}</td><td>{ch_titles.get(ch, "")}</td></tr>')
    per_ch = {}
    for _, _, ch, _ in LECTURES:
        per_ch[ch] = per_ch.get(ch, 0) + 1
    counts = "، ".join(f"الفصل {c}: {k} {'محاضرة' if k == 1 else ('محاضرتان' if k == 2 else 'محاضرات')}"
                      for c, k in sorted(per_ch.items()))
    return f"""<h1 class="fronthead" id="lecture-index">فهرس المحاضرات</h1>
<p>يضم الكتاب <strong>{len(LECTURES)} محاضرة</strong> موزعة على <strong>{len(per_ch)} فصول</strong>. ويبين الجدول موضع كل محاضرة في الكتاب.</p>
<table class="lecture-index"><thead><tr><th>رقم</th><th>المحاضرة</th><th>الفصل</th><th>عنوان الفصل</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<div class="note"><strong>عدد محاضرات كل فصل:</strong> {counts}.</div>"""


def page_rules(n_chapters, chapter_titles):
    rules = []
    for n in range(1, n_chapters + 1):
        t = chapter_titles.get(n, "").replace('"', "")
        rules.append(f'@page ch{n} {{ @top-center {{ content: "{t}"; }} }}')
    rules.append('@page back { @top-center { content: "ملاحق الكتاب"; } }')
    return "\n".join(rules)


def main():
    BUILD.mkdir(exist_ok=True)
    for script in sorted((BOOK / "figures").glob("ch*.py")) + [BOOK / "figures" / "cover.py"]:
        if script.exists():
            sh([sys.executable, script.name], cwd=BOOK / "figures")
    sections, titles = [], {}
    n = 0
    for name in CHAPTERS:
        p = BOOK / "chapters" / name
        if p.exists():
            n += 1
            h = inline_figures(md_to_html(p))
            m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
            titles[n] = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""
            sections.append(f'<section class="chap" style="page: ch{n}">{h}</section>')
    n_indexed = len(sections) + 1  # chapters and the appendix carry index entries
    for name in BACK:
        p = BOOK / "chapters" / name
        if p.exists():
            sections.append(f'<section class="chap" style="page: back">{inline_figures(md_to_html(p))}</section>')
    terms = load_index_terms()
    marked, owner = mark_index("\n".join(sections[:n_indexed]), terms)
    rest = "\n".join(sections[n_indexed:])
    body_html = "\n".join(sections) + index_html(terms)
    items = collect_toc(body_html)
    front = "".join(md_to_html(BOOK / "chapters" / f) for f in FRONT if (BOOK / "chapters" / f).exists())
    out = BUILD / "book.html"

    def write(pages, markers=False, term_pages=None):
        body = (marked + "\n" + rest if markers else "\n".join(sections)) + index_html(terms, term_pages)
        html = f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>{TITLE} — {AUTHOR}</title>
<link rel="stylesheet" href="../assets/style.css">
<style>{page_rules(n, titles)}</style>
</head><body>
{cover_html()}
<section class="front">{front}
{lecture_index_html(items)}
{toc_html(items, pages)}</section>
{body}
</body></html>"""
        if markers:
            html = add_markers(html, [h for h, _ in ids_titles])
        out.write_text(html, encoding="utf-8")

    # pass 1: placeholder page numbers (same width) -> find real pages -> pass 2
    ids_titles = [("preface", "مقدمة الكتاب"), ("colors", "دليل الألوان"), ("lecture-index", "فهرس المحاضرات")] + [(h, t) for _, h, t in items]
    write({h: "000" for h, _ in ids_titles}, markers=True)
    sh(["node", str(BOOK / "render.js"), str(out), str(OUT_PDF)])
    (BUILD / "pass1.pdf").write_bytes(OUT_PDF.read_bytes())
    found = marker_pages(OUT_PDF)
    pages = {h: found[h][0] for h, _ in ids_titles if h in found}
    missing = [h for h, _ in ids_titles if h not in pages]
    if missing:
        print("warning: no page found for", missing)
    # a marker the PDF text lost sits between its numbered neighbours; trust them when they agree
    order = sorted(owner, key=lambda m: int(m[1:]))
    first = {m: found[m][0] for m in order if m in found}
    lost = 0
    for i, m in enumerate(order):
        if m in first:
            continue
        prev = next((first[x] for x in reversed(order[:i]) if x in first), None)
        nxt = next((first[x] for x in order[i + 1:] if x in first), None)
        if prev is not None and prev == nxt:
            first[m] = prev
        else:
            lost += 1
    if lost:
        print(f"warning: {lost} of {len(owner)} index markers could not be placed")
    term_pages = {}
    for m, t in owner.items():
        if m in first:
            term_pages.setdefault(t, []).append(first[m])
    write(pages, term_pages=term_pages)
    sh(["node", str(BOOK / "render.js"), str(out), str(OUT_PDF)])
    print("pdf:", OUT_PDF)


if __name__ == "__main__":
    main()
