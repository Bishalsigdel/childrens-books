# -*- coding: utf-8 -*-
"""Builds ../index.html from story.py. Run art.py first for the images."""
import html
import os
from urllib.parse import quote

from story import CHAPTERS, CREDIT, MORAL, SUBTITLE, TITLE

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

# Pictures supplied by the user (in ../img). Scenes not listed here use the drawn SVG.
PICTURES = {
    "00_cover": "Gemini_Generated_Image_8fa2bd596abd4556.jpeg",
    "01_family": "Gemini_Generated_Image_0820e4cb577f5362 (3).jpeg",
    "02_window": "Gemini_Generated_Image_0820e4cb577f5362 (2).jpeg",
    "03_new_sparrow": "Gemini_Generated_Image_0820e4cb577f5362 (1).jpeg",
    "04_queen_sick": "Gemini_Generated_Image_0820e4cb577f5362.jpeg",
    "05_ball_mirror": "Gemini_Generated_Image_9a0facfe23cf3608 (5).jpeg",
    "06_false_story": "Gemini_Generated_Image_9a0facfe23cf3608 (4).jpeg",
    "07_forest": "Gemini_Generated_Image_9a0facfe23cf3608 (3).jpeg",
    "08_cold_night": "Gemini_Generated_Image_9a0facfe23cf3608 (2).jpeg",
    "09_elephant": "Gemini_Generated_Image_9a0facfe23cf3608 (1).jpeg",
    "10_snake": "Gemini_Generated_Image_9a0facfe23cf3608.jpeg",
    "11_merchant": "Gemini_Generated_Image_1b86f8ca14569286 (3).jpeg",
    "12_song": "Gemini_Generated_Image_1b86f8ca14569286 (2).jpeg",
    "13_river": "Gemini_Generated_Image_1b86f8ca14569286 (1).jpeg",
    "14_fishermen": "Gemini_Generated_Image_1b86f8ca14569286.jpeg",
}


def img_src(name):
    if name in PICTURES:
        path = os.path.join(ROOT, "img", PICTURES[name])
        assert os.path.exists(path), path
        return "img/" + quote(PICTURES[name])
    return f"img/{name}.svg"

CSS = """
@page { size: A4; margin: 18mm 18mm 20mm; }
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "Noto Sans Devanagari", "Kohinoor Devanagari", "Devanagari Sangam MN", "Mukta", sans-serif;
  color: #3a2f28;
  background: #f3ead9;
}
.book { max-width: 174mm; margin: 0 auto; background: #fffaf1; padding: 14mm 12mm; }
.cover {
  min-height: 255mm; display: flex; flex-direction: column; align-items: center;
  justify-content: center; text-align: center; break-after: page;
}
.cover h1 { font-size: 40pt; margin: 0 0 4mm; color: #8e2b3a; line-height: 1.3; }
.cover .sub { font-size: 17pt; color: #6b5a48; margin: 0 0 10mm; }
.cover img { width: 100%; border-radius: 6mm; box-shadow: 0 3mm 8mm #0002; }
.cover .note { margin-top: 10mm; font-size: 12pt; color: #7a6a58; }
.ornament { color: #c9a24a; font-size: 18pt; letter-spacing: 6px; margin: 4mm 0; }
h2 {
  font-size: 19pt; color: #8e2b3a; margin: 9mm 0 3mm; padding-bottom: 2mm;
  border-bottom: 2px solid #ecd9b6; break-after: avoid;
}
p { font-size: 13.5pt; line-height: 1.85; margin: 0 0 3.5mm; text-align: justify; }
figure { margin: 4mm auto 5mm; width: 95%; break-inside: avoid; text-align: center; }
figure img { width: 100%; display: block; border-radius: 4mm; box-shadow: 0 1.5mm 4mm #0002; }
figcaption { font-size: 11pt; color: #7a6a58; margin-top: 2mm; font-style: italic; }
.end { text-align: center; margin-top: 12mm; break-inside: avoid; }
.end .fin { font-size: 22pt; color: #8e2b3a; font-weight: 700; }
.moral {
  margin: 8mm auto 0; padding: 5mm 7mm; max-width: 140mm; background: #fdf0d5;
  border: 2px dashed #d9b46a; border-radius: 5mm; font-size: 14pt; line-height: 1.8;
}
.moral b { color: #8e2b3a; }
.credit { margin-top: 10mm; font-size: 10.5pt; color: #8a7a68; line-height: 1.7; }
@media print {
  body { background: none; }
  .book { padding: 0; max-width: none; }
  figure img, .cover img { box-shadow: none; }
}
"""


def esc(s):
    return html.escape(s, quote=False)


def figure(img, cap):
    return (f'<figure><img src="{img_src(img)}" alt="{html.escape(cap)}">'
            f'<figcaption>{esc(cap)}</figcaption></figure>')


def build():
    out = [f'<!DOCTYPE html><html lang="ne"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width, initial-scale=1">'
           f'<title>{esc(TITLE)}</title><style>{CSS}</style></head><body><main class="book">']
    out.append(f'<section class="cover"><h1>{esc(TITLE)}</h1><p class="sub">{esc(SUBTITLE)}</p>'
               f'<img src="{img_src("00_cover")}" alt="शिशिर र वसन्त"><div class="ornament">❖ ❖ ❖</div>'
               f'<p class="note">जाडो र वसन्तजस्तै दुई दाजुभाइको माया, साहस र मिलनको कथा</p></section>')
    for heading, img, cap, paras in CHAPTERS:
        out.append(f'<section class="chapter"><h2>{esc(heading)}</h2>')
        for i, para in enumerate(paras):
            out.append(f'<p>{esc(para)}</p>')
            if i == 0 and img:
                out.append(figure(img, cap))
        out.append('</section>')
    out.append(f'<section class="end"><div class="ornament">❖ ❖ ❖</div><div class="fin">समाप्त</div>'
               f'<div class="moral"><b>कथाको शिक्षा:</b> {esc(MORAL)}</div>'
               f'<p class="credit">{esc(CREDIT)}</p></section>')
    out.append('</main></body></html>')
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print("wrote index.html with", len(CHAPTERS), "chapters")


if __name__ == "__main__":
    build()
