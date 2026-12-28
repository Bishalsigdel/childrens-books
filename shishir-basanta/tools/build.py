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



# Third set of user pictures (Dec 2026): one or more pictures per chapter.
# chapter number -> [(paragraph index the picture follows, file in img/scenes, caption)].
# Chapters listed here use only these pictures; the others keep their CHAPTERS picture.
# img/scenes holds 1600px JPEG copies of the user's PNGs in img/ (made by tools/scenes.sh).
SCENES = {
    1: [(0, "Scene 01 - Royal family.jpg", "राजा, रानी र दुई राजकुमार शिशिर र वसन्त"),
        (2, "Scene 28 - Evening story with the queen.jpg", "साँझ आमासँग कथा सुन्दै दुई राजकुमार")],
    2: [(0, "Scene 02 - Queen watches sparrow nest.jpg", "झ्यालबाट भँगेराको गुँड हेर्दै रानी")],
    3: [(1, "Scene 13 - New sparrow pushes the chicks.jpg", "नयाँ भँगेरीले बचेरालाई गुँडबाट धकेल्दै")],
    4: [(0, "Scene 29 - King finds the queen weeping.jpg", "सिकारबाट फर्केका राजाले रानीलाई रोइरहेको देख्दै"),
        (4, "Scene 03 - Queen_s worry and the king_s promise.jpg", "चिन्ताले थलिएकी रानी र वचन दिँदै राजा")],
    5: [(0, "Scene 30 - The kingdom mourns.jpg", "रानीको मृत्युमा शोकमा डुबेको राज्य"),
        (1, "Scene 31 - Ministers urge the king to remarry.jpg", "राजालाई फेरि बिहे गर्न बिन्ती गर्दै भारदारहरू"),
        (2, "Scene 15 - The new queen arrives.jpg", "दरबारमा नयाँ रानीको आगमन")],
    6: [(0, "Scene 32 - Stepmother watches the princes play.jpg", "बल खेलिरहेका राजकुमारहरूलाई झ्यालबाट हेर्दै नयाँ रानी"),
        (0, "Scene 04 - Ball hits the mirror.jpg", "बल सीधै नयाँ रानीको ऐनामा")],
    7: [(0, "Scene 16 - Shishir asks for the ball.jpg", "नयाँ रानीसँग नम्र भएर बल माग्दै शिशिर"),
        (2, "Scene 14 - Stepmother_s lie to the king.jpg", "राजालाई झूटो कथा सुनाउँदै नयाँ रानी"),
        (5, "Scene 33 - The king_s sleepless night.jpg", "धर्मसंकटमा परेर रातभरि निदाउन नसकेका राजा")],
    8: [(1, "Scene 34 - The guards spare the princes.jpg", "राजकुमारको सट्टा मृगको सिकार गर्दै भारदारहरू"),
        (2, "Scene 05 - Brothers left in the forest.jpg", "भारदारहरूले राजकुमारहरूलाई जंगलमा छोड्दै")],
    9: [(1, "brothers in forest.jpg", "जाडो रातमा टाढा बलेको आगो देखाउँदै शिशिर"),
        (2, "Scene 17 - Shishir chases the fire.jpg", "हिउँ नाघ्दै आगोतिर हिँडेको शिशिर")],
    10: [(0, "Scene 06 - Elephant chooses Shishir.jpg", "सजिएको हात्तीले शिशिरलाई रोज्दै"),
         (1, "Scene 35 - Shishir is crowned.jpg", "पुरोहितहरूले शिशिरलाई अभिषेक गरेर राजा बनाउँदै")],
    11: [(1, "Scene 19 - Shishir and the queen talk at night.jpg", "रातमा रानीसँग कुरा गर्दै राजा शिशिर"),
         (2, "Scene 07 - Shishir fights the serpent.jpg", "तरबार उठाएर सर्पसँग लड्दै शिशिर")],
    12: [(1, "Scene 08 - The king who lived.jpg", "ढोका खोलेर निस्केका जीवित राजा र खुसी प्रजा")],
    13: [(1, "Scene 18 - Basanta waits alone.jpg", "जंगलमा एक्लै दाइलाई पर्खँदै वसन्त"),
         (2, "Scene 36 - Basanta calls for his brother.jpg", "\"दाइ!\" भन्दै दाइलाई बोलाउँदै वसन्त"),
         (2, "Scene 20 - Basanta leaves the forest.jpg", "दाइलाई खोज्दै जंगलबाट निस्केको वसन्त")],
    14: [(0, "Scene 21 - Basanta joins the merchant.jpg", "साहुको पसलमा पुगेको वसन्त"),
         (2, "Scene 22 - The merchant turns cold.jpg", "धन र सन्तान पाएपछि वसन्तलाई हेला गर्ने साहु")],
    15: [(0, "Scene 09 - Basanta sings in the forest.jpg", "वनमा गीत गाउँदै वसन्त, सुन्दै सिकारी राजा"),
         (3, "Scene 37 - Basanta rides to the palace.jpg", "सिकारी राजासँग घोडा चढेर दरबार जाँदै वसन्त"),
         (3, "Scene 23 - Basanta_s wedding.jpg", "राजकुमारीसँग वसन्तको बिहे")],
    16: [(1, "Scene 24 - Basanta sends the servants back.jpg", "नोकरचाकर फर्काएर दुलहीसँग साहुकहाँ जाँदै वसन्त"),
         (3, "Scene 25 - Merchant_s workers sew the sack.jpg", "छालाको बोरा सिलाउँदै साहुका कामदार"),
         (3, "Scene 10 - Merchant_s betrayal.jpg", "वसन्तलाई बोरामा हालेर नदीमा फाल्दै लोभी साहु")],
    18: [(0, "Scene 11 - Fishermen rescue Basanta.jpg", "बोरा खोल्दा भित्र वसन्त भेट्टाउँदै माझीहरू")],
    19: [],
    20: [(1, "Scene 26 - Basanta tells the story to the king.jpg", "कथा सुन्दै आँसु थाम्न नसकेका राजा शिशिर")],
    21: [(0, "Scene 12 - Brothers reunite.jpg", "धेरै वर्षपछि दाजुभाइको मिलन"),
         (3, "Scene 27 - The happy ending.jpg", "दाजुभाइ र परिवारको खुसीको दिन")],
}


def scene_figure(fname, cap):
    path = os.path.join(ROOT, "img", "scenes", fname)
    assert os.path.exists(path), path
    return (f'<figure><img src="img/scenes/{quote(fname)}" alt="{html.escape(cap)}">'
            f'<figcaption>{esc(cap)}</figcaption></figure>')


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
    for num, (heading, img, cap, paras) in enumerate(CHAPTERS, 1):
        out.append(f'<section class="chapter"><h2>{esc(heading)}</h2>')
        for i, para in enumerate(paras):
            out.append(f'<p>{esc(para)}</p>')
            if num in SCENES:
                for after, fname, scap in SCENES[num]:
                    if after == i:
                        out.append(scene_figure(fname, scap))
            elif i == 0 and img:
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
