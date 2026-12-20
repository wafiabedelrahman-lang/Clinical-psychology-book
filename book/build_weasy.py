#!/usr/bin/env python3
"""Build the book PDF with WeasyPrint instead of headless Chromium.

Usage (from the repository root):
    python3 book/build_weasy.py            # build the PDF named in build.OUT_PDF
    python3 book/build_weasy.py --png      # first re-render figures/png from the SVGs (needs LibreOffice)

Why: WeasyPrint shapes Arabic body text well, but draws Arabic text inside inline SVG in
reverse order. So every SVG figure (and the cover art) is used as a PNG rendered by LibreOffice,
kept in figures/png. Extra print rules for WeasyPrint are in assets/weasy.css.
Needs: pandoc, pdfinfo/pdftotext, `pip install weasyprint`.
"""
import base64, json, re, shutil, subprocess, sys, time, importlib.util
from pathlib import Path

BOOK = Path(__file__).resolve().parent
PNG = BOOK / "figures" / "png"
spec = importlib.util.spec_from_file_location("bookbuild", BOOK / "build.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def render_pngs():
    tmp = PNG / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    for f in sorted((BOOK / "figures").glob("*.svg")):
        s = f.read_text(encoding="utf-8")
        if f.name == "cover-art.svg":  # give the cover art the cover's solid colour
            s = re.sub(r"(<svg[^>]*>)", r'\1<rect x="0" y="0" width="640" height="330" fill="#1a4f66"/>', s, count=1)
        (tmp / f.name).write_text(s, encoding="utf-8")
        vb = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"', s)
        w, h = (float(vb.group(1)), float(vb.group(2))) if vb else (1000, 600)
        W = 2400
        flt = "png:draw_png_Export:" + json.dumps({"PixelWidth": {"type": "long", "value": str(W)},
                                                   "PixelHeight": {"type": "long", "value": str(int(W * h / w))}})
        subprocess.run(["soffice", "--headless", "--convert-to", flt, "--outdir", str(PNG), str(tmp / f.name)],
                       capture_output=True, timeout=180)
    shutil.rmtree(tmp)


def uri(p):
    mime = "image/png" if p.suffix == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def inline_figures(html):
    def fig(mm):
        block = mm.group(0)
        fid = re.search(r'id="fig:([\d-]+)"', block)
        src = re.search(r'src="([^"]+\.(?:svg|jpg|png))"', block).group(1)
        cap = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", block, re.S)
        num = fid.group(1) if fid else ""
        label = f'<span class="fignum">الشكل {num}:</span> ' if num else ""
        if src.endswith(".svg"):
            p, cls = PNG / Path(src).with_suffix(".png").name, "diagram"
        else:
            p, cls = BOOK / src, "photo"
        return (f'<figure id="fig-{num}"><img class="{cls}" src="{uri(p)}">'
                f'<figcaption>{label}{cap.group(1) if cap else ""}</figcaption></figure>')
    return re.sub(r"<figure[^>]*>.*?</figure>", fig, html, flags=re.S)


_cover = m.cover_html


def cover_html():
    return re.sub(r'<div class="art">.*?</svg>\s*</div>',
                  f'<div class="art"><img src="{uri(PNG / "cover-art.png")}"></div>', _cover(), count=1, flags=re.S)


_sh = m.sh


def sh(cmd, **kw):
    if cmd[0] == "node":  # render.js -> WeasyPrint
        from weasyprint import HTML, CSS
        t = time.time()
        HTML(filename=str(cmd[2])).write_pdf(str(cmd[3]), stylesheets=[CSS(filename=str(BOOK / "assets" / "weasy.css"))])
        print("rendered in", round(time.time() - t), "s", flush=True)
        return ""
    return _sh(cmd, **kw)


if __name__ == "__main__":
    if "--png" in sys.argv:
        render_pngs()
    m.sh, m.inline_figures, m.cover_html = sh, inline_figures, cover_html
    m.main()
