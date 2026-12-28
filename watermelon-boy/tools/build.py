# -*- coding: utf-8 -*-
"""Builds the HTML books (English, Nepali, Finnish). Run art.py and art_fi.py first."""
import html
import os
import sys
from urllib.parse import quote

import story
import story_fi
import story_ne

# Per-language settings. Usage: python3 build.py [en|ne|fi]
LANGS = {
    "en": dict(story=story, out="index.html", lang="en",
               h1='The <span>Watermelon</span> Boy', alt="Tarbuj and his friends",
               fin="The End", moral="What the story teaches:",
               font='"Avenir Next", "Trebuchet MS", "Segoe UI", sans-serif',
               head_font='Georgia, "Times New Roman", serif', line=1.75, img="img"),
    "ne": dict(story=story_ne, out="index_ne.html", lang="ne",
               h1='<span>तरबुजे</span> केटो', alt="तरबुज र उसका साथीहरू",
               fin="समाप्त", moral="कथाको शिक्षा:",
               font='"Noto Sans Devanagari", "Kohinoor Devanagari", "Devanagari Sangam MN", "Mukta", sans-serif',
               head_font='"Noto Sans Devanagari", "Kohinoor Devanagari", "Devanagari Sangam MN", sans-serif', line=1.85, img="img"),
    # Finnish adaptation: own story and own pictures (img/fi).
    "fi": dict(story=story_fi, out="index_fi.html", lang="fi",
               h1='<span>Meloni</span>poika', alt="Melo ystävineen",
               fin="Loppu", moral="Sadun opetus:",
               font='"Avenir Next", "Trebuchet MS", "Segoe UI", sans-serif',
               head_font='Georgia, "Times New Roman", serif', line=1.75, img="img/fi"),
}


AUTHOR = "Bishal Sigdel"
YEAR = 2026

# Author line on the cover and the copyright notice at the end, per language.
RIGHTS = {
    "en": dict(by=f"Written by {AUTHOR}",
               notice=[f"© {YEAR} {AUTHOR}. All rights reserved.",
                       f"Text, story and illustrations of this book are the property of {AUTHOR}. "
                       f"All copyright, publishing, translation, adaptation and distribution rights belong to {AUTHOR}.",
                       "No part of this book may be copied, reproduced, published, sold, distributed or shared, "
                       "in print or digital form, without the written permission of the author."]),
    "ne": dict(by="लेखक: बिशाल सिग्देल (Bishal Sigdel)",
               notice=[f"© {YEAR} बिशाल सिग्देल (Bishal Sigdel)। सर्वाधिकार सुरक्षित।",
                       "यस पुस्तकको कथा, पाठ र चित्रहरू बिशाल सिग्देलको स्वामित्वमा छन्। प्रतिलिपि अधिकार, प्रकाशन, अनुवाद, "
                       "रूपान्तरण र वितरणका सबै अधिकार लेखकमा सुरक्षित छन्।",
                       "लेखकको लिखित अनुमतिबिना यस पुस्तकको कुनै पनि अंश छापा वा डिजिटल रूपमा प्रतिलिपि, पुनःउत्पादन, "
                       "प्रकाशन, बिक्री, वितरण वा साझा गर्न पाइने छैन।"]),
    "fi": dict(by=f"Kirjoittanut {AUTHOR}",
               notice=[f"© {YEAR} {AUTHOR}. Kaikki oikeudet pidätetään.",
                       f"Tämän kirjan tarina, teksti ja kuvitus ovat Bishal Sigdelin omaisuutta. Kaikki tekijänoikeudet sekä "
                       f"julkaisu-, käännös-, mukautus- ja levitysoikeudet kuuluvat tekijälle.",
                       "Mitään osaa tästä kirjasta ei saa kopioida, jäljentää, julkaista, myydä, levittää tai jakaa "
                       "painettuna tai digitaalisesti ilman tekijän kirjallista lupaa."]),
}

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

# Pictures supplied by the user, per picture folder, e.g. "01_home": "my_picture.jpeg".
# Scenes not listed here use the drawn SVG. "img" is shared by English and Nepali.
PICTURES = {
    "img": {},
    "img/fi": {},
}
IMG = "img"


def img_src(name):
    pics = PICTURES[IMG]
    if name in pics:
        path = os.path.join(ROOT, IMG, pics[name])
        assert os.path.exists(path), path
        return f"{IMG}/" + quote(pics[name])
    return f"{IMG}/{name}.svg"


CSS = """
@page { size: A4; margin: 18mm 18mm 20mm; }
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: BODYFONT;
  color: #33402c;
  background: #eef3e2;
}
.book { max-width: 174mm; margin: 0 auto; background: #fffdf5; padding: 14mm 12mm; }
.cover {
  min-height: 255mm; display: flex; flex-direction: column; align-items: center;
  justify-content: center; text-align: center; break-after: page;
}
.cover h1 { font-family: HEADFONT; font-size: 42pt; margin: 0 0 3mm; color: #2f7d3a; }
.cover h1 span { color: #d9404c; }
.cover .sub { font-size: 16pt; color: #6b6a48; margin: 0 0 10mm; font-style: italic; }
.cover img { width: 100%; border-radius: 6mm; box-shadow: 0 3mm 8mm #0002; }
.cover .note { margin-top: 10mm; font-size: 12.5pt; color: #6a6a58; }
.ornament { color: #d9404c; font-size: 16pt; letter-spacing: 8px; margin: 4mm 0; }
h2 {
  font-family: HEADFONT;
  font-size: 19pt; color: #2f7d3a; margin: 9mm 0 3mm; padding-bottom: 2mm;
  border-bottom: 2px solid #d8e8c0; break-after: avoid;
}
p { font-size: 13.5pt; line-height: LINEH; margin: 0 0 3.5mm; text-align: justify; }
figure { margin: 4mm auto 5mm; width: 95%; break-inside: avoid; text-align: center; }
figure img { width: 100%; display: block; border-radius: 4mm; box-shadow: 0 1.5mm 4mm #0002; }
figcaption { font-size: 11pt; color: #6a6a58; margin-top: 2mm; font-style: italic; }
.end { text-align: center; margin-top: 12mm; break-inside: avoid; }
.end .fin { font-family: HEADFONT; font-size: 24pt; color: #2f7d3a; font-weight: 700; }
.moral {
  margin: 8mm auto 0; padding: 5mm 7mm; max-width: 140mm; background: #fdeef0;
  border: 2px dashed #e58a94; border-radius: 5mm; font-size: 14pt; line-height: 1.7;
}
.moral b { color: #c0303c; }
.cover .author { font-size: 15pt; color: #2f7d3a; font-weight: 600; margin: 0 0 8mm; letter-spacing: .5px; }
.rights { margin: 12mm auto 0; padding-top: 5mm; border-top: 1px solid #d8e8c0; max-width: 150mm;
  font-size: 10pt; color: #6a6a58; line-height: 1.6; text-align: center; break-inside: avoid; }
.rights p { font-size: 10pt; line-height: 1.6; text-align: center; margin: 0 0 2mm; }
.rights p:first-child { font-weight: 700; color: #33402c; }
.credit { margin-top: 10mm; font-size: 10.5pt; color: #8a8a78; line-height: 1.6; }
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


def build(code):
    global IMG
    L = LANGS[code]
    R = RIGHTS[code]
    IMG = L["img"]
    S = L["story"]
    css = CSS.replace("BODYFONT", L["font"]).replace("HEADFONT", L["head_font"]).replace("LINEH", str(L["line"]))
    out = [f'<!DOCTYPE html><html lang="{L["lang"]}"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width, initial-scale=1">'
           f'<meta name="author" content="{AUTHOR}">'
           f'<title>{esc(S.TITLE)}</title><style>{css}</style></head><body><main class="book">']
    out.append(f'<section class="cover"><h1>{L["h1"]}</h1><p class="sub">{esc(S.SUBTITLE)}</p>'
               f'<p class="author">{esc(R["by"])}</p>'
               f'<img src="{img_src("00_cover")}" alt="{L["alt"]}"><div class="ornament">● ● ●</div>'
               f'<p class="note">{esc(S.TAGLINE)}</p></section>')
    for heading, img, cap, paras in S.CHAPTERS:
        out.append(f'<section class="chapter"><h2>{esc(heading)}</h2>')
        for i, para in enumerate(paras):
            out.append(f'<p>{esc(para)}</p>')
            if i == 0 and img:
                out.append(figure(img, cap))
        out.append('</section>')
    out.append(f'<section class="end"><div class="ornament">● ● ●</div><div class="fin">{L["fin"]}</div>'
               f'<div class="moral"><b>{L["moral"]}</b> {esc(S.MORAL)}</div>'
               f'<p class="credit">{esc(S.CREDIT)}</p>'
               f'<div class="rights">{"".join(f"<p>{esc(t)}</p>" for t in R["notice"])}</div></section>')
    out.append('</main></body></html>')
    with open(os.path.join(ROOT, L["out"]), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print("wrote", L["out"], "with", len(S.CHAPTERS), "chapters")


if __name__ == "__main__":
    for code in (sys.argv[1:] or LANGS):
        build(code)
