# -*- coding: utf-8 -*-
"""30-second animated test scene: "The Box in the River".

Characters move (Grandma beats the washing, Grandpa wades in and hooks the box),
their mouths move when they speak, they blink, the river flows, the sun turns,
clouds and birds drift. Narrator, Grandma and Grandpa each have their own voice,
with coloured subtitles and a soft river sound underneath.

Run with the video Python (needs resvg_py):  FFMPEG=... python movie_scene.py
Writes ../video/The_Watermelon_Boy_scene_test.mp4
"""
import array
import math
import os
import random
import shutil
import subprocess
import sys
import wave
from multiprocessing import Pool

import resvg_py

from art import GRANDMA, GRANDPA, box, forest_bg
from artlib import DARK, f, person, sun

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WORK = os.path.join(ROOT, "video", "_scene")
OUT = os.path.join(ROOT, "video", "The_Watermelon_Boy_scene_test.mp4")
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
FONTS = "/System/Library/Fonts/Supplemental"
VW, VH = 400, 225          # world size (16:9)
PW, PH, FPS = 1920, 1080, 30
RATE = 22050

VOICES = {"N": ("Daniel", 160), "G": ("Grandma (English (UK))", 165), "P": ("Grandpa (English (UK))", 158)}
SUB_COLOR = {"N": "#ffffff", "G": "#ffc2d4", "P": "#bfe6ff"}
SAY_AS = {"Hari": "Hah-ree", "Gauri": "Gow-ree"}

# (speaker, line, pause before it in seconds)
LINES = [
    ("N", "One morning, Grandpa Hari and Grandma Gauri went down to the river.", 0.6),
    ("G", "Hari! Look! Something is floating in the river!", 0.5),
    ("P", "A box! Painted with flowers, and tied with a golden string.", 0.4),
    ("P", "Oof! It's heavy. Something is inside.", None),   # pause filled by the wading action
    ("G", "Let's take it home and open it, where it's safe.", 0.4),
    ("N", "Inside that box was the biggest surprise of their lives.", 0.5),
]
WALK_IN, HOOK, PULL = 1.7, 1.1, 1.9


# ---------------------------------------------------------------- audio
def run(cmd):
    r = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        sys.exit(r.stderr[-1500:])


def speak(i, who, text):
    voice, rate = VOICES[who]
    for a, b in SAY_AS.items():
        text = text.replace(a, b)
    path = os.path.join(WORK, f"line{i}.wav")
    run(["say", "-v", voice, "-r", str(rate), "--file-format=WAVE", f"--data-format=LEI16@{RATE}", "-o", path, text])
    with wave.open(path) as w:
        return array.array("h", w.readframes(w.getnframes()))


def schedule():
    """Returns timeline: list of (who, text, start, end, samples) and action times."""
    t, out, acts = 0.0, [], {}
    for i, (who, text, gap) in enumerate(LINES):
        if gap is None:
            acts["walk"] = t
            acts["hook"] = t + WALK_IN
            acts["pull"] = t + WALK_IN + HOOK
            acts["ashore"] = t + WALK_IN + HOOK + PULL
            gap = WALK_IN + HOOK + PULL + 0.3
        t += gap
        smp = speak(i, who, text)
        dur = len(smp) / RATE
        out.append((who, text, t, t + dur, smp))
        t += dur
    acts["end"] = t + 1.3
    acts["g1"] = out[1][2]
    acts["g1_end"] = out[1][3]
    acts["p1"] = out[2][2]
    acts["g2"] = out[4][2]
    acts["n2"] = out[5][2]
    return out, acts


def mix(lines, acts):
    n = int(acts["end"] * RATE)
    buf = [0.0] * n
    rnd = random.Random(7)
    # river: soft brown noise with a slow swell
    v = 0.0
    for i in range(n):
        v = 0.985 * v + rnd.uniform(-1, 1) * 40
        buf[i] = v * (0.8 + 0.2 * math.sin(i / RATE * 0.9))
    # splash when Grandpa steps in, and again when the box comes ashore
    for t0, amp in ((acts["walk"] + 0.4, 2600), (acts["walk"] + 1.3, 1800), (acts["ashore"] - 0.3, 2200)):
        s0 = int(t0 * RATE)
        for i in range(int(0.5 * RATE)):
            if s0 + i < n:
                buf[s0 + i] += rnd.uniform(-1, 1) * amp * math.exp(-i / (0.09 * RATE))
    for who, text, start, end, smp in lines:
        s0 = int(start * RATE)
        for i, x in enumerate(smp):
            if s0 + i < n:
                buf[s0 + i] += x
    pcm = array.array("h", (max(-32767, min(32767, int(x))) for x in buf))
    with wave.open(os.path.join(WORK, "audio.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm.tobytes())


def srt(lines):
    def ts(t):
        ms = int(round(t * 1000))
        return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
    with open(os.path.join(WORK, "subs.srt"), "w", encoding="utf-8") as fh:
        for n, (who, text, start, end, _) in enumerate(lines, 1):
            fh.write(f'{n}\n{ts(start)} --> {ts(end + 0.3)}\n<font color="{SUB_COLOR[who]}">{text}</font>\n\n')


# ---------------------------------------------------------------- animation helpers
def lerp(a, b, u):
    return a + (b - a) * u


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def phase(t, t0, dur):
    return ease((t - t0) / dur)


def talking(lines, who, t):
    return any(w == who and s <= t <= e for w, _, s, e, _ in lines)


def mouth(lines, who, t, blink_offset):
    if talking(lines, who, t):
        return "open" if int(t * 9) % 2 == 0 else "happy"
    if (t + blink_offset) % 3.6 < 0.13:
        return "sleep"
    return "happy"


# ---------------------------------------------------------------- one frame
def frame(args):
    i, lines, acts = args
    t = i / FPS
    p = []
    # sky, sun, clouds
    p.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd3f2"/>'
             '<stop offset="1" stop-color="#fdf1dc"/></linearGradient>'
             '<radialGradient id="glow"><stop offset="0" stop-color="#fff6b0" stop-opacity=".9"/>'
             '<stop offset="1" stop-color="#fff6b0" stop-opacity="0"/></radialGradient></defs>')
    p.append(f'<rect width="{VW}" height="{VH}" fill="url(#sky)"/>')
    p.append(f'<g transform="rotate({f(t*12)} 345 38)">{sun(345, 38, 16)}</g>')
    for cx, cy, sp in ((60, 34, 4), (230, 22, 3), (420, 46, 5)):
        x = (cx + t * sp) % 480 - 40
        p.append(f'<g fill="#ffffff" opacity=".9"><ellipse cx="{f(x)}" cy="{cy}" rx="22" ry="8"/>'
                 f'<ellipse cx="{f(x+12)}" cy="{cy-5}" rx="13" ry="8"/><ellipse cx="{f(x-10)}" cy="{cy-3}" rx="10" ry="6"/></g>')
    # birds
    for bx0, by, sp in ((-20, 56, 22), (-60, 64, 20)):
        x = bx0 + t * sp
        flap = 3 * math.sin(t * 12 + bx0)
        p.append(f'<path d="M{f(x)},{by} q4,{f(-flap-2)} 8,0 q4,{f(-flap-2)} 8,0" stroke="#3a3a3a" stroke-width="1.6" fill="none"/>')
    # forest and bank
    p.append(f'<path d="M0,120 Q100,96 200,116 T400,108 L400,170 L0,170 Z" fill="#a9d68a"/>')
    p.append(forest_bg(3, 150, "#3f7d4f"))
    p.append(f'<path d="M0,150 Q120,140 240,152 T400,146 L400,182 L0,182 Z" fill="#8fc96a"/>')
    # back water
    p.append(f'<rect y="176" width="{VW}" height="{VH-176}" fill="#5aa9d6"/>')
    off = (t * 14) % 64
    for r in range(4):
        for x in range(-64, 464, 64):
            xx = x + off * (1 if r % 2 else -1) + (r % 2) * 30
            p.append(f'<path d="M{f(xx)},{182+r*11} q8,-4 16,0 t16,0" stroke="#ffffff88" stroke-width="1.6" fill="none"/>')

    # ---- the box
    t_hook = acts["hook"] + 1.0
    hook_x, hook_y = 214, 202
    shore_x, shore_y = 286, 185
    if t < t_hook:
        u = max(0.0, (t - 1.0) / (t_hook - 1.0))
        bx = lerp(-40, hook_x, u)
        by = hook_y + 1.6 * math.sin(t * 2.4)
        tilt = 4 * math.sin(t * 1.7)
    else:
        u = phase(t, acts["pull"], PULL)
        bx, by = lerp(hook_x, shore_x, u), lerp(hook_y, shore_y, u) + (1 - u) * 1.6 * math.sin(t * 2.4)
        tilt = (1 - u) * 4 * math.sin(t * 1.7)
    if t > acts["n2"]:
        pulse = 0.5 + 0.5 * math.sin((t - acts["n2"]) * 3)
        p.append(f'<circle cx="{f(bx)}" cy="{f(by-14)}" r="{f(34+6*pulse)}" fill="url(#glow)" opacity="{f(0.6+0.4*pulse)}"/>')
    p.append(f'<g transform="rotate({f(tilt)} {f(bx)} {f(by)})">{box(bx, by, 40, 22)}</g>')

    # ---- Grandpa: washes a pot, wades in, hooks the box, pulls it ashore
    gx0, gy0, gx1, gy1 = 322, 180, 262, 206
    if t < acts["walk"]:
        gx, gy = gx0, gy0
    elif t < acts["hook"]:
        u = phase(t, acts["walk"], WALK_IN)
        gx, gy = lerp(gx0, gx1, u), lerp(gy0, gy1, u) - abs(math.sin(t * 8)) * 2
    elif t < acts["pull"]:
        gx, gy = gx1, gy1
    else:
        u = phase(t, acts["pull"], PULL)
        gx, gy = lerp(gx1, gx0 - 6, u), lerp(gy1, gy0, u) - (abs(math.sin(t * 7)) * 2 if u < 1 else 0)
    k = 0.92
    gm = mouth(lines, "P", t, 1.1)
    stick_svg, pot_svg = "", ""
    if t < acts["p1"]:
        sc = 3 * math.sin(t * 9)          # scrubbing the pot
        hands = ((gx - 8 * k + sc, gy - 42 * k), (gx - 2 * k + sc, gy - 40 * k))
        pot_svg = (f'<ellipse cx="{f(gx-6*k+sc)}" cy="{f(gy-36*k)}" rx="{f(9*k)}" ry="{f(6*k)}" fill="#9aa0a8"/>'
                   f'<ellipse cx="{f(gx-6*k+sc)}" cy="{f(gy-40*k)}" rx="{f(9*k)}" ry="{f(2.5*k)}" fill="#6a7078"/>')
    elif t < acts["walk"]:
        hands = None
        pot_svg = (f'<ellipse cx="{gx0+14}" cy="{gy0-4}" rx="8" ry="5" fill="#9aa0a8"/>'
                   f'<ellipse cx="{gx0+14}" cy="{gy0-8}" rx="8" ry="2.2" fill="#6a7078"/>')
    else:
        pot_svg = (f'<ellipse cx="{gx0+14}" cy="{gy0-4}" rx="8" ry="5" fill="#9aa0a8"/>'
                   f'<ellipse cx="{gx0+14}" cy="{gy0-8}" rx="8" ry="2.2" fill="#6a7078"/>')
        if acts["hook"] <= t < acts["pull"]:
            u = phase(t, acts["hook"], 0.8)
            hx, hy = gx - lerp(14, 30, u) * k, gy - lerp(46, 56, u) * k
        elif t < acts["ashore"]:
            hx, hy = gx - 30 * k, gy - 52 * k
        else:
            hx, hy = gx - 16 * k, gy - 40 * k
        hands = ((gx + 14 * k, gy - 34 * k), (hx, hy))
        if t < acts["ashore"]:
            # stick from the hand down to the box string
            tx, ty = (bx + 6, by - 24) if t >= t_hook else (lerp(hx - 10, hook_x + 6, phase(t, acts["hook"], 1.0)),
                                                             lerp(hy + 30, hook_y - 24, phase(t, acts["hook"], 1.0)))
            stick_svg = f'<path d="M{f(hx+4)},{f(hy-6)} L{f(tx)},{f(ty)}" stroke="#5a3a22" stroke-width="2.6" stroke-linecap="round"/>'
        else:
            stick_svg = f'<path d="M{f(hx)},{f(hy-30)} L{f(hx+2)},{f(gy)}" stroke="#5a3a22" stroke-width="2.6" stroke-linecap="round"/>'
    p.append(pot_svg)
    p.append(person(gx, gy, k, arms="down", d=-1, mood=gm, hands=hands, **GRANDPA))
    p.append(stick_svg)

    # front water (hides Grandpa's legs when he wades, and the bottom of the box)
    wv = "".join(f' L{x},{f(192+1.5*math.sin(x/14+t*3))}' for x in range(0, VW + 10, 10))
    p.append(f'<path d="M0,{VH}{wv} L{VW},{VH} Z" fill="#4f9fd0" opacity=".82"/>')
    for x in range(-40, 440, 50):
        xx = x + (t * 18) % 50
        p.append(f'<path d="M{f(xx)},{208+(x//50)%2*8} q8,-4 16,0" stroke="#ffffffaa" stroke-width="1.6" fill="none"/>')

    # ---- Grandma: beats the washing on a stone, then points at the box
    mx, my, km = 66, 182, 0.95
    p.append(f'<ellipse cx="98" cy="188" rx="22" ry="7" fill="#a9a29a"/><ellipse cx="98" cy="185" rx="18" ry="4" fill="#bdb6ae"/>')
    gmo = mouth(lines, "G", t, 0.0)
    if t < acts["g1"]:
        u = abs(math.sin(t * 4.2))
        rh = (mx + lerp(30, 26, u) * km, my - lerp(10, 58, u) * km)
        hands = ((mx + 16 * km, my - 30 * km), rh)
        cloth = (f'<path d="M{f(rh[0])},{f(rh[1])} q8,{f(6+6*(1-u))} {f(12)},{f(14-10*u)} l-6,4 q-6,-8 -8,-14 Z" fill="#e6d8c0"/>')
        mood = gmo
    elif t < acts["g1_end"] + 1.2:
        hands = ((mx + 10 * km, my - 34 * km), (mx + 36 * km, my - 64 * km))
        cloth = '<rect x="86" y="178" width="22" height="6" rx="2" fill="#e6d8c0"/>'
        mood = gmo if talking(lines, "G", t) else "open"
    else:
        hands = None
        cloth = '<rect x="86" y="178" width="22" height="6" rx="2" fill="#e6d8c0"/>'
        mood = gmo
    arms = "fwd" if t >= acts["g2"] else "hold"
    p.append(person(mx, my, km, arms=arms, d=1, mood=mood, hands=hands, **GRANDMA))
    p.append(cloth)

    # camera: slow push in, then a closer push towards the box at the end
    z1 = 1 + 0.05 * t / acts["end"]
    if t > acts["n2"]:
        u = phase(t, acts["n2"], acts["end"] - acts["n2"])
        z = lerp(z1, 1.32, u)
        cx, cy = lerp(200, shore_x, u), lerp(112, shore_y - 20, u)
    else:
        z, cx, cy = z1, 200, 112
    hw, hh = VW / 2 / z, VH / 2 / z
    cx, cy = min(max(cx, hw), VW - hw), min(max(cy, hh), VH - hh)
    body = "".join(p)
    cam = f'translate({f(VW/2)} {f(VH/2)}) scale({z:.4f}) translate({f(-cx)} {f(-cy)})'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VW} {VH}">'
           f'<g transform="{cam}">{body}</g></svg>')
    png = resvg_py.svg_to_bytes(svg_string=svg, width=PW, height=PH, skip_system_fonts=True)
    with open(os.path.join(WORK, f"f{i:04d}.png"), "wb") as fh:
        fh.write(bytes(png))
    return i


def main():
    if os.path.isdir(WORK):
        shutil.rmtree(WORK)
    os.makedirs(WORK)
    lines, acts = schedule()
    mix(lines, acts)
    srt(lines)
    n = int(acts["end"] * FPS)
    slim = [(w, tx, s, e, None) for w, tx, s, e, _ in lines]
    print(f"duration {acts['end']:.1f}s, {n} frames", flush=True)
    with Pool(8) as pool:
        for done in pool.imap_unordered(frame, [(i, slim, acts) for i in range(n)], chunksize=8):
            if done % 150 == 0:
                print("frame", done, flush=True)
    style = ("FontName=Arial,FontSize=15,OutlineColour=&H00202020,BackColour=&H90000000,"
             "BorderStyle=4,Outline=1,Shadow=0,MarginV=18")
    vf = (f"fade=t=in:st=0:d=0.8,fade=t=out:st={acts['end']-1.0:.2f}:d=1.0,"
          f"subtitles=subs.srt:fontsdir={FONTS}:force_style='{style}'")
    os.chdir(WORK)
    run([FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", "f%04d.png", "-i", "audio.wav",
         "-vf", vf, "-af", f"afade=t=in:d=0.6,afade=t=out:st={acts['end']-1.0:.2f}:d=1.0",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", "-shortest", "-movflags", "+faststart", OUT])
    print("wrote", OUT)


if __name__ == "__main__":
    main()
