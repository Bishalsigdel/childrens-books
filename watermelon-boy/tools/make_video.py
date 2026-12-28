# -*- coding: utf-8 -*-
"""Makes a narrated picture-book video of "The Watermelon Boy" (English).

Each scene shows the chapter picture full screen with a slow zoom, the macOS
"say" voice reads the chapter, and subtitles show the words as they are read.

Usage:
  python3 make_video.py                 # whole book
  python3 make_video.py --chapters 1-2  # preview: title card + chapters 1-2
Options: --voice Daniel  --rate 165  --out FILE

Needs: Google Chrome (to draw the pictures), macOS `say`, and ffmpeg with libass.
Set FFMPEG=/path/to/ffmpeg if the ffmpeg on PATH does not work.
"""
import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import wave

import build
import story

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WORK = os.path.join(ROOT, "video", "_work")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
FONTS = "/System/Library/Fonts/Supplemental"
W, H, FPS = 1920, 1080, 30
RATE = 22050
GAP = 0.35          # pause between sentences (s)
LEAD, TAIL = 0.8, 1.2

# Spellings that help the English voice say the Nepali names.
SAY_AS = {
    "Tarbuj": "Tar-booj", "Ghurghure": "Ghoor-ghoo-ray", "Gauri": "Gow-ree", "Shera": "Shay-rah",
    "Chatur": "Chah-toor", "Sunpani": "Soon-pah-nee", "Garud": "Gah-rood", "Kalu": "Kah-loo",
    "Grandfather Bar": "Grandfather Bur", "laddoos": "lah-doos", "laddoo": "lah-doo", "Hari": "Hah-ree",
}


def run(cmd):
    r = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode != 0:
        sys.exit(f"failed: {' '.join(cmd[:3])}...\n{r.stderr[-2000:]}")
    return r


def sentences(text):
    parts = re.split(r'(?:(?<=[.!?])|(?<=[.!?]"))\s+(?=["A-Z])', text.strip())
    return [p for p in parts if p]


def spoken(text):
    for a, b in SAY_AS.items():
        text = text.replace(a, b)
    return text


def say_wav(text, path, voice, rate):
    txt = path + ".txt"
    with open(txt, "w", encoding="utf-8") as fh:
        fh.write(spoken(text))
    run(["say", "-v", voice, "-r", str(rate), "--file-format=WAVE", f"--data-format=LEI16@{RATE}",
         "-o", path, "-f", txt])
    with wave.open(path) as w:
        return w.readframes(w.getnframes()), w.getnframes() / RATE


def chunks(text, limit=88):
    """Split a sentence into subtitle-sized pieces on word boundaries."""
    words, out, cur = text.split(), [], ""
    for wd in words:
        if cur and len(cur) + 1 + len(wd) > limit:
            out.append(cur)
            cur = wd
        else:
            cur = f"{cur} {wd}".strip()
    if cur:
        out.append(cur)
    return out


def ts(t):
    ms = int(round(t * 1000))
    return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"


def narrate(seg, lines, voice, rate):
    """Speak each line; write seg.wav and seg.srt. Returns total duration."""
    silence = lambda s: b"\x00\x00" * int(s * RATE)
    audio, t, subs = [silence(LEAD)], LEAD, []
    for i, line in enumerate(lines):
        for j, sent in enumerate(sentences(line)):
            frames, dur = say_wav(sent, os.path.join(WORK, f"{seg}_{i}_{j}.wav"), voice, rate)
            pieces = chunks(sent)
            total = sum(len(p) for p in pieces)
            start = t
            for p in pieces:
                d = dur * len(p) / total
                subs.append((start, start + d, p))
                start += d
            audio += [frames, silence(GAP)]
            t += dur + GAP
    audio.append(silence(TAIL))
    t += TAIL
    with wave.open(os.path.join(WORK, f"{seg}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(audio))
    with open(os.path.join(WORK, f"{seg}.srt"), "w", encoding="utf-8") as fh:
        for n, (a, b, p) in enumerate(subs, 1):
            fh.write(f"{n}\n{ts(a)} --> {ts(b)}\n{p}\n\n")
    return t


def shot(html_text, png):
    """Render an HTML page to a 4K PNG with headless Chrome."""
    png = os.path.join(WORK, png)
    page = png[:-4] + ".html"
    with open(page, "w", encoding="utf-8") as fh:
        fh.write(html_text)
    run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
         f"--screenshot={png}", f"--window-size={W*2},{H*2}", "--virtual-time-budget=3000", "file://" + page])


def picture_png(name, png):
    src = "file://" + os.path.join(ROOT, build.img_src(name)).replace(" ", "%20")
    shot(f'<html><body style="margin:0;background:#fffdf5;overflow:hidden">'
         f'<img src="{src}" style="width:{W*2}px;height:{H*2}px;object-fit:cover;transform:scale(1.04)">'
         f'</body></html>', png)


CARD_CSS = (f"body{{margin:0;width:{W*2}px;height:{H*2}px;display:flex;flex-direction:column;align-items:center;"
            "justify-content:center;background:radial-gradient(circle at 50% 40%,#fffdf5,#e6f0d2);"
            "font-family:'Avenir Next','Trebuchet MS',sans-serif;color:#33402c;text-align:center}"
            "h1{font-family:Georgia,serif;font-size:220px;margin:0;color:#2f7d3a}h1 span{color:#d9404c}"
            ".sub{font-size:84px;font-style:italic;color:#6b6a48;margin:40px 0 0}"
            ".by{font-size:96px;color:#2f7d3a;font-weight:600;margin-top:120px}"
            ".moral{font-size:80px;line-height:1.5;max-width:3000px;margin:60px 0;color:#c0303c}"
            ".fine{font-size:48px;color:#6a6a58;max-width:3200px;line-height:1.5;margin-top:40px}")


def title_png(png):
    shot(f'<html><head><style>{CARD_CSS}</style></head><body><h1>The <span>Watermelon</span> Boy</h1>'
         f'<p class="sub">{html.escape(story.SUBTITLE)}</p><p class="by">Written by {build.AUTHOR}</p></body></html>', png)


def end_png(png):
    rights = build.RIGHTS["en"]["notice"]
    shot(f'<html><head><style>{CARD_CSS}</style></head><body><h1>The End</h1>'
         f'<p class="moral">{html.escape(story.MORAL)}</p>'
         f'<p class="fine"><b>{html.escape(rights[0])}</b><br>{html.escape(rights[1])}</p></body></html>', png)


def clip(seg, png, dur, k, subtitles=True):
    """One scene: slow zoom/pan over the picture, narration, subtitles, fades."""
    n = int(dur * FPS) + 1
    zoom = f"1+0.08*on/{n}" if k % 2 == 0 else f"1.08-0.08*on/{n}"
    pans = ["iw/2-(iw/zoom/2)", "(iw-iw/zoom)*on/" + str(n), "(iw-iw/zoom)*(1-on/" + str(n) + ")"]
    x = pans[k % 3]
    vf = (f"zoompan=z='{zoom}':x='{x}':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},"
          f"fade=t=in:st=0:d=0.6,fade=t=out:st={dur-0.7:.2f}:d=0.7")
    if subtitles:
        style = ("FontName=Arial,FontSize=15,PrimaryColour=&H00FFFFFF,OutlineColour=&H00202020,"
                 "BackColour=&H90000000,BorderStyle=4,Outline=1,Shadow=0,MarginV=22")
        vf += f",subtitles={seg}.srt:fontsdir={FONTS}:force_style='{style}'"
    out = os.path.join(WORK, f"{seg}.mp4")
    run([FFMPEG, "-y", "-loglevel", "error", "-i", png, "-i", f"{seg}.wav", "-vf", vf,
         "-t", f"{dur:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", out])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapters", default=None, help="e.g. 1-2 for a preview")
    ap.add_argument("--voice", default="Daniel")
    ap.add_argument("--rate", type=int, default=165)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    build.IMG = "img"
    chapters = list(enumerate(story.CHAPTERS, 1))
    if a.chapters:
        lo, hi = (int(v) for v in a.chapters.split("-"))
        chapters = [c for c in chapters if lo <= c[0] <= hi]
    full = not a.chapters
    out = a.out or os.path.join(ROOT, "video", "The_Watermelon_Boy_EN" + ("" if full else "_preview") + ".mp4")

    if os.path.isdir(WORK):
        shutil.rmtree(WORK)
    os.makedirs(WORK)
    os.chdir(WORK)
    clips = []

    title_png("title.png")
    d = narrate("title", [f"The Watermelon Boy. Written by {build.AUTHOR}."], a.voice, a.rate)
    clips.append(clip("title", "title.png", d, 0, subtitles=False))

    last_img = "00_cover"
    for num, (heading, img, cap, paras) in chapters:
        last_img = img or last_img
        seg = f"ch{num:02d}"
        picture_png(last_img, seg + ".png")
        d = narrate(seg, [heading.split(". ", 1)[1] + "."] + paras, a.voice, a.rate)
        clips.append(clip(seg, seg + ".png", d, num))
        print(f"chapter {num}: {d:.0f}s", flush=True)

    if full:
        end_png("end.png")
        d = narrate("end", ["The End.", story.MORAL], a.voice, a.rate)
        clips.append(clip("end", "end.png", d, 1, subtitles=False))

    with open("list.txt", "w") as fh:
        fh.writelines(f"file '{c}'\n" for c in clips)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    run([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy",
         "-movflags", "+faststart", out])
    print("wrote", out)


if __name__ == "__main__":
    main()
