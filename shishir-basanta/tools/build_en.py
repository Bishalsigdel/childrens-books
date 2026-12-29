# -*- coding: utf-8 -*-
"""Build the English edition of The Tale of Shishir and Basanta."""
import html
import os
from urllib.parse import quote

from build import PICTURES, SCENES
from story_en import AUTHOR, CHAPTERS, CREDIT, MORAL, SUBTITLE, TITLE

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUTPUT = os.path.join(ROOT, "index_en.html")

SCENE_CAPTIONS = {
    "Scene 01 - Royal family.jpg": "The king, the queen, and Princes Shishir and Basanta",
    "Scene 28 - Evening story with the queen.jpg": "The two princes listening to their mother’s evening story",
    "Scene 02 - Queen watches sparrow nest.jpg": "The queen watching the sparrow’s nest through her window",
    "Scene 13 - New sparrow pushes the chicks.jpg": "The new sparrow pushing the chicks out of the nest",
    "Scene 29 - King finds the queen weeping.jpg": "The king returning from the hunt and finding the queen in tears",
    "Scene 03 - Queen_s worry and the king_s promise.jpg": "The worried queen listening to the king’s promise",
    "Scene 30 - The kingdom mourns.jpg": "The kingdom mourning the queen’s death",
    "Scene 31 - Ministers urge the king to remarry.jpg": "The ministers urging the king to marry again",
    "Scene 15 - The new queen arrives.jpg": "The new queen arriving at the palace",
    "Scene 32 - Stepmother watches the princes play.jpg": "The new queen watching the princes play ball",
    "Scene 04 - Ball hits the mirror.jpg": "The ball flying straight into the new queen’s mirror",
    "Scene 16 - Shishir asks for the ball.jpg": "Shishir politely asking the new queen for the ball",
    "Scene 14 - Stepmother_s lie to the king.jpg": "The new queen telling the king her false story",
    "Scene 33 - The king_s sleepless night.jpg": "The troubled king lying awake all night",
    "Scene 34 - The guards spare the princes.jpg": "The king’s men sparing the princes and hunting two deer instead",
    "Scene 05 - Brothers left in the forest.jpg": "The king’s men leaving the princes in the forest",
    "brothers in forest.jpg": "Shishir pointing to a distant fire on the freezing night",
    "Scene 17 - Shishir chases the fire.jpg": "Shishir crossing the snow in search of fire",
    "Scene 06 - Elephant chooses Shishir.jpg": "The decorated elephant choosing Shishir",
    "Scene 35 - Shishir is crowned.jpg": "The royal priests crowning Shishir king",
    "Scene 19 - Shishir and the queen talk at night.jpg": "King Shishir talking with the queen late at night",
    "Scene 07 - Shishir fights the serpent.jpg": "Shishir raising his sword against the serpent",
    "Scene 08 - The king who lived.jpg": "The living king stepping from the chamber as his people rejoice",
    "Scene 18 - Basanta waits alone.jpg": "Basanta waiting alone for his brother in the forest",
    "Scene 36 - Basanta calls for his brother.jpg": "Basanta calling, “Shishir!” into the empty forest",
    "Scene 20 - Basanta leaves the forest.jpg": "Basanta leaving the forest to search for his brother",
    "Scene 21 - Basanta joins the merchant.jpg": "Basanta arriving at the merchant’s shop",
    "Scene 22 - The merchant turns cold.jpg": "The merchant mistreating Basanta after gaining wealth and a son",
    "Scene 09 - Basanta sings in the forest.jpg": "Basanta singing as the forest animals and the hunting king listen",
    "Scene 37 - Basanta rides to the palace.jpg": "Basanta riding to the palace with the hunting king",
    "Scene 23 - Basanta_s wedding.jpg": "Basanta marrying the princess",
    "Scene 24 - Basanta sends the servants back.jpg": "Basanta sending the servants home before visiting the merchant",
    "Scene 25 - Merchant_s workers sew the sack.jpg": "The merchant’s workers sewing the leather sack",
    "Scene 10 - Merchant_s betrayal.jpg": "The greedy merchant throwing Basanta into the river",
    "Scene 11 - Fishermen rescue Basanta.jpg": "The fishermen opening the sack and finding Basanta",
    "Scene 26 - Basanta tells the story to the king.jpg": "King Shishir struggling to hold back his tears as Basanta tells the story",
    "Scene 12 - Brothers reunite.jpg": "The brothers reunited after many years",
    "Scene 27 - The happy ending.jpg": "A joyful day for the brothers and their families",
}

CSS = """
@page { size: A4; margin: 18mm 18mm 20mm; }
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Georgia, "Times New Roman", serif;
  color: #3a2f28;
  background: #f3ead9;
}
.book { max-width: 174mm; margin: 0 auto; background: #fffaf1; padding: 14mm 12mm; }
.cover {
  min-height: 255mm; display: flex; flex-direction: column; align-items: center;
  justify-content: center; text-align: center; break-after: page;
}
.cover h1 { font-size: 34pt; margin: 0 0 3mm; color: #8e2b3a; line-height: 1.15; }
.cover .sub { font-size: 17pt; color: #6b5a48; margin: 0 0 3mm; }
.cover .author { font-size: 13pt; color: #7a6a58; margin: 0 0 8mm; }
.cover img { width: 100%; border-radius: 6mm; box-shadow: 0 3mm 8mm #0002; }
.cover .note { margin-top: 7mm; font-size: 11.5pt; color: #7a6a58; }
.ornament { color: #c9a24a; font-size: 18pt; letter-spacing: 6px; margin: 4mm 0; }
h2 {
  font-size: 19pt; color: #8e2b3a; margin: 9mm 0 3mm; padding-bottom: 2mm;
  border-bottom: 2px solid #ecd9b6; break-after: avoid;
}
p { font-size: 12.7pt; line-height: 1.68; margin: 0 0 3.5mm; text-align: justify; }
figure { margin: 4mm auto 5mm; width: 95%; break-inside: avoid; text-align: center; }
figure img { width: 100%; display: block; border-radius: 4mm; box-shadow: 0 1.5mm 4mm #0002; }
figcaption { font-size: 10.5pt; color: #7a6a58; margin-top: 2mm; font-style: italic; }
.end { text-align: center; margin-top: 12mm; break-inside: avoid; }
.end .fin { font-size: 22pt; color: #8e2b3a; font-weight: 700; }
.moral {
  margin: 8mm auto 0; padding: 5mm 7mm; max-width: 140mm; background: #fdf0d5;
  border: 2px dashed #d9b46a; border-radius: 5mm; font-size: 13pt; line-height: 1.7;
}
.moral b { color: #8e2b3a; }
.credit { margin-top: 10mm; font-size: 10pt; color: #8a7a68; line-height: 1.6; }
.copyright { margin-top: 4mm; font-size: 9.5pt; color: #8a7a68; }
@media print {
  body { background: none; }
  .book { padding: 0; max-width: none; }
  figure img, .cover img { box-shadow: none; }
}
"""


def esc(value):
    return html.escape(value, quote=False)


def img_src(name):
    if name in PICTURES:
        path = os.path.join(ROOT, "img", PICTURES[name])
        assert os.path.exists(path), path
        return "img/" + quote(PICTURES[name])
    path = os.path.join(ROOT, "img", name + ".svg")
    assert os.path.exists(path), path
    return f"img/{name}.svg"


def figure(img, caption):
    return (f'<figure><img src="{img_src(img)}" alt="{html.escape(caption)}">'
            f'<figcaption>{esc(caption)}</figcaption></figure>')


def scene_figure(filename):
    path = os.path.join(ROOT, "img", "scenes", filename)
    assert os.path.exists(path), path
    caption = SCENE_CAPTIONS[filename]
    return (f'<figure><img src="img/scenes/{quote(filename)}" alt="{html.escape(caption)}">'
            f'<figcaption>{esc(caption)}</figcaption></figure>')


def build():
    out = [f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width, initial-scale=1">'
           f'<title>{esc(TITLE)}</title><style>{CSS}</style></head><body><main class="book">']
    out.append(
        f'<section class="cover"><h1>{esc(TITLE)}</h1><p class="sub">{esc(SUBTITLE)}</p>'
        f'<p class="author">Retold by {esc(AUTHOR)}</p>'
        f'<img src="{img_src("00_cover")}" alt="Shishir and Basanta">'
        f'<div class="ornament">❖ ❖ ❖</div>'
        f'<p class="note">A story of two brothers whose love and courage endure every trial</p></section>'
    )
    for number, (heading, image, caption, paragraphs) in enumerate(CHAPTERS, 1):
        out.append(f'<section class="chapter"><h2>{esc(heading)}</h2>')
        for index, paragraph in enumerate(paragraphs):
            out.append(f'<p>{esc(paragraph)}</p>')
            if number in SCENES:
                for after, filename, _nepali_caption in SCENES[number]:
                    if after == index:
                        out.append(scene_figure(filename))
            elif index == 0 and image:
                out.append(figure(image, caption))
        out.append('</section>')
    out.append(
        f'<section class="end"><div class="ornament">❖ ❖ ❖</div><div class="fin">The End</div>'
        f'<div class="moral"><b>Moral:</b> {esc(MORAL)}</div>'
        f'<p class="credit">{esc(CREDIT)}</p>'
        f'<p class="copyright">Text © 2026 {esc(AUTHOR)}. All rights reserved.</p></section>'
    )
    out.append('</main></body></html>')
    with open(OUTPUT, "w", encoding="utf-8") as file:
        file.write("\n".join(out))
    print("wrote index_en.html with", len(CHAPTERS), "chapters")


if __name__ == "__main__":
    build()
