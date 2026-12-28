"""Draws the Finnish pictures for "Melonipoika" (writes ../img/fi/*.svg).

Same scene keys as art.py, but set in Finland: red cottage, birches, lake and pier,
sauna, northern lights, a bear instead of a tiger and a troll instead of an ogre.
"""
import math
import os
import random

from artlib import DARK, H, W, f, flowers, lin, moon, person, pine, rad, stars, sun, svg
from art import (GLOW, baby, box, campfire, cliff, crow, eagle, eye, fox, rope, stick,
                 walking_tree, watermelon, woodpile)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img", "fi")

VAARI = dict(shirt="#5a6a7a", pants="#3a3a40", hair="#d8d3cb", beard="#ece8e0")
MUMMO = dict(shirt="#3f6fa0", dress=True, longhair=True, hair="#bdb6ac")
MELO = dict(shirt="#2f5fa8", pants="#3a3a48")
VIESTI = dict(shirt="#7a6a50", pants="#4a4030", beard="#6a4a30")
KYLA1 = dict(shirt="#8a3a3a", pants="#3a3a40")
KYLA2 = dict(shirt="#d9a03a", dress=True, longhair=True, hair="#e0c070")
TROLL_SKIN = "#9a9a78"


# ---------------------------------------------------------------- Finnish scenery
def birch(x, y, k=1.0, leaf="#8cc152", autumn=False):
    leaf = "#e8a33a" if autumn else leaf
    p = [f'<rect x="{f(x-4*k)}" y="{f(y-90*k)}" width="{f(8*k)}" height="{f(90*k)}" fill="#f4f1ea"/>']
    rnd = random.Random(int(x * 3 + y))
    for _ in range(7):
        yy = y - rnd.uniform(6, 86) * k
        p.append(f'<rect x="{f(x-4*k)}" y="{f(yy)}" width="{f(rnd.uniform(3,7)*k)}" height="{f(2*k)}" fill="#2a2a2a"/>')
    for dx, dy, r in ((0, -100, 20), (-14, -86, 15), (14, -86, 15), (-6, -116, 13), (8, -114, 13)):
        p.append(f'<ellipse cx="{f(x+dx*k)}" cy="{f(y+dy*k)}" rx="{f(r*k)}" ry="{f(r*1.15*k)}" fill="{leaf}" opacity=".95"/>')
    return "".join(p)


def spruce_bg(seed=1, y=200, color="#2f5d43", n=14):
    rnd = random.Random(seed)
    return "".join(pine(rnd.uniform(0, 400), y - rnd.uniform(0, 16), rnd.uniform(0.9, 1.5), color) for _ in range(n))


def cottage(x, y, k=1.0):
    """Red Finnish cottage with white corners; (x,y) bottom centre."""
    w, h = 64 * k, 38 * k
    return (f'<rect x="{f(x-w/2)}" y="{f(y-h)}" width="{f(w)}" height="{f(h)}" fill="#a8322d"/>'
            + "".join(f'<line x1="{f(x-w/2)}" y1="{f(y-h+i*6*k)}" x2="{f(x+w/2)}" y2="{f(y-h+i*6*k)}" stroke="#00000018"/>' for i in range(1, 7))
            + f'<rect x="{f(x-w/2)}" y="{f(y-h)}" width="{f(4*k)}" height="{f(h)}" fill="#f6f3ea"/>'
            f'<rect x="{f(x+w/2-4*k)}" y="{f(y-h)}" width="{f(4*k)}" height="{f(h)}" fill="#f6f3ea"/>'
            f'<path d="M{f(x-w/2-6*k)},{f(y-h)} L{f(x)},{f(y-h-26*k)} L{f(x+w/2+6*k)},{f(y-h)} Z" fill="#3a3a3a"/>'
            f'<rect x="{f(x+14*k)}" y="{f(y-h-30*k)}" width="{f(7*k)}" height="{f(14*k)}" fill="#7a4a3a"/>'
            f'<rect x="{f(x-6*k)}" y="{f(y-22*k)}" width="{f(12*k)}" height="{f(22*k)}" fill="#f6f3ea"/>'
            f'<rect x="{f(x-4*k)}" y="{f(y-20*k)}" width="{f(8*k)}" height="{f(20*k)}" fill="#5a3a2a"/>'
            + "".join(f'<rect x="{f(x+dx*k-6*k)}" y="{f(y-28*k)}" width="{f(12*k)}" height="{f(12*k)}" fill="#f6f3ea"/>'
                      f'<rect x="{f(x+dx*k-4.5*k)}" y="{f(y-26.5*k)}" width="{f(9*k)}" height="{f(9*k)}" fill="#f6d27a"/>'
                      for dx in (-20, 20)))


def sauna(x, y, k=1.0):
    w, h = 40 * k, 26 * k
    return (f'<rect x="{f(x-w/2)}" y="{f(y-h)}" width="{f(w)}" height="{f(h)}" fill="#8a5a36"/>'
            + "".join(f'<line x1="{f(x-w/2)}" y1="{f(y-h+i*5*k)}" x2="{f(x+w/2)}" y2="{f(y-h+i*5*k)}" stroke="#5a3a22" stroke-width="1"/>' for i in range(1, 6))
            + f'<path d="M{f(x-w/2-4*k)},{f(y-h)} L{f(x)},{f(y-h-16*k)} L{f(x+w/2+4*k)},{f(y-h)} Z" fill="#4a4a4a"/>'
            f'<rect x="{f(x-4*k)}" y="{f(y-16*k)}" width="{f(9*k)}" height="{f(16*k)}" fill="#4a2e1a"/>'
            f'<path d="M{f(x+10*k)},{f(y-h-12*k)} q{f(-4*k)},{f(-8*k)} 0,{f(-14*k)} q{f(4*k)},{f(-6*k)} 0,{f(-12*k)}" stroke="#ffffffaa" stroke-width="{f(3*k)}" fill="none"/>')


def lake(y=190, color="#4f8fc0", color2="#7cb3dc", x0=0, x1=400):
    waves = "".join(f'<path d="M{x},{y+12+r*14} q8,-4 16,0" stroke="#ffffff88" stroke-width="2" fill="none"/>'
                    for r in range(4) for x in range(x0 + 12 + (r % 2) * 30, x1, 64))
    return (f'<path d="M{x0},{y} L{x1},{y} L{x1},{H} L{x0},{H} Z" fill="{color}"/>'
            f'<path d="M{x0},{y+3} L{x1},{y+3}" stroke="{color2}" stroke-width="3"/>' + waves)


def pier(x, y, w=90):
    return (f'<rect x="{x}" y="{y-6}" width="{w}" height="8" fill="#b08a5a"/>'
            + "".join(f'<rect x="{x+i}" y="{y}" width="4" height="22" fill="#6b4a2e"/>' for i in range(4, w, 24)))


def rowboat(x, y, k=1.0, tilt=0):
    return (f'<g transform="rotate({tilt} {f(x)} {f(y)})"><path d="M{f(x-30*k)},{f(y-8*k)} L{f(x+30*k)},{f(y-8*k)} '
            f'Q{f(x+26*k)},{f(y+4*k)} {f(x+16*k)},{f(y+6*k)} L{f(x-16*k)},{f(y+6*k)} Q{f(x-26*k)},{f(y+4*k)} {f(x-30*k)},{f(y-8*k)} Z" fill="#8a5a36"/>'
            f'<path d="M{f(x-28*k)},{f(y-6*k)} L{f(x+28*k)},{f(y-6*k)}" stroke="#f6f3ea" stroke-width="{f(2*k)}"/></g>')


def aurora(y=30):
    return (f'<path d="M0,{y+40} C80,{y-10} 140,{y+60} 220,{y+10} S340,{y+40} 400,{y}" stroke="#5df0a0" stroke-width="22" fill="none" opacity=".35"/>'
            f'<path d="M0,{y+60} C90,{y+20} 160,{y+80} 240,{y+30} S350,{y+60} 400,{y+20}" stroke="#7af0d0" stroke-width="12" fill="none" opacity=".3"/>'
            f'<path d="M20,{y+20} C100,{y-20} 180,{y+40} 260,{y-6}" stroke="#b07af0" stroke-width="8" fill="none" opacity=".25"/>')


def kokko(x, y, k=1.0):
    """Big bonfire of stacked logs."""
    logs = "".join(f'<path d="M{f(x+dx*k)},{f(y)} L{f(x+dx*0.3*k)},{f(y-50*k)}" stroke="#5a3a22" stroke-width="{f(6*k)}" stroke-linecap="round"/>'
                   for dx in (-30, -16, 0, 16, 30))
    return (f'<circle cx="{f(x)}" cy="{f(y-40*k)}" r="{f(110*k)}" fill="url(#fireglow)"/>' + logs
            + f'<path d="M{f(x-30*k)},{f(y-6*k)} Q{f(x-36*k)},{f(y-50*k)} {f(x-8*k)},{f(y-96*k)} Q{f(x)},{f(y-70*k)} {f(x+8*k)},{f(y-100*k)} '
              f'Q{f(x+36*k)},{f(y-50*k)} {f(x+30*k)},{f(y-6*k)} Z" fill="#f28c28"/>'
            + f'<path d="M{f(x-16*k)},{f(y-6*k)} Q{f(x-18*k)},{f(y-36*k)} {f(x)},{f(y-66*k)} Q{f(x+18*k)},{f(y-36*k)} {f(x+16*k)},{f(y-6*k)} Z" fill="#ffd34d"/>')


def pie(x, y, k=1.0):
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(14*k)}" ry="{f(5*k)}" fill="#c98b4a"/>'
            f'<ellipse cx="{f(x)}" cy="{f(y-2*k)}" rx="{f(11*k)}" ry="{f(3.5*k)}" fill="#3a2a5a"/>'
            f'<path d="M{f(x-10*k)},{f(y-2*k)} L{f(x+10*k)},{f(y-2*k)} M{f(x)},{f(y-5*k)} L{f(x)},{f(y+1*k)}" stroke="#e0b070" stroke-width="{f(1.6*k)}"/>')


def mustard(x, y, k=1.0):
    return (f'<rect x="{f(x-6*k)}" y="{f(y-16*k)}" width="{f(12*k)}" height="{f(16*k)}" rx="{f(2*k)}" fill="#f2c230"/>'
            f'<rect x="{f(x-6*k)}" y="{f(y-20*k)}" width="{f(12*k)}" height="{f(5*k)}" fill="#d62828"/>')


def knit_hat(x, y, k=1.0, color="#3f8f3a"):
    """Pointed knit hat on a person standing at (x,y)."""
    hy = y - 76 * k
    return (f'<path d="M{f(x-13*k)},{f(hy-6*k)} Q{f(x-12*k)},{f(hy-24*k)} {f(x)},{f(hy-25*k)} Q{f(x+12*k)},{f(hy-24*k)} {f(x+13*k)},{f(hy-6*k)} Z" fill="{color}"/>'
            f'<rect x="{f(x-14*k)}" y="{f(hy-9*k)}" width="{f(28*k)}" height="{f(5*k)}" rx="{f(2*k)}" fill="#f6f3ea"/>'
            f'<circle cx="{f(x)}" cy="{f(hy-26*k)}" r="{f(4.5*k)}" fill="#e8434f"/>')


def melo(x, y, k=1.0, **kw):
    return person(x, y, k, **MELO, **kw) + knit_hat(x, y, k)


def net(x0, y0, x1, y1):
    p = [f'<path d="M{x0},{y0} L{x0},{y1+40} M{x1},{y0} L{x1},{y1+40}" stroke="#6b4a2e" stroke-width="4"/>']
    for i in range(9):
        xx = x0 + (x1 - x0) * i / 8
        p.append(f'<path d="M{f(xx)},{y0} Q{f(xx+4)},{(y0+y1)/2} {f(xx)},{y1}" stroke="#e6d8c0" stroke-width="1.2" fill="none"/>')
    for j in range(7):
        yy = y0 + (y1 - y0) * j / 6
        p.append(f'<path d="M{x0},{f(yy)} Q{(x0+x1)/2},{f(yy+6)} {x1},{f(yy)}" stroke="#e6d8c0" stroke-width="1.2" fill="none"/>')
    p.append("".join(f'<circle cx="{f(x0+(x1-x0)*i/6)}" cy="{y1}" r="2.5" fill="#d9a03a"/>' for i in range(7)))
    return "".join(p)


# ---------------------------------------------------------------- animals
def bear(x, y, k=1.0, d=1, paw=False, sit=False):
    c, c2 = "#7a4e2e", "#5e3a20"
    p = []
    if sit:
        p.append(f'<ellipse cx="{f(x)}" cy="{f(y-30*k)}" rx="{f(30*k)}" ry="{f(32*k)}" fill="{c}"/>')
        p.append(f'<ellipse cx="{f(x)}" cy="{f(y-24*k)}" rx="{f(18*k)}" ry="{f(20*k)}" fill="#a8764a"/>')
        for s in (-1, 1):
            p.append(f'<ellipse cx="{f(x+s*20*k)}" cy="{f(y-4*k)}" rx="{f(12*k)}" ry="{f(7*k)}" fill="{c2}"/>')
        hx, hy = x, y - 70 * k
        if paw:
            p.append(f'<path d="M{f(x+d*20*k)},{f(y-40*k)} Q{f(x+d*40*k)},{f(y-40*k)} {f(x+d*50*k)},{f(y-30*k)}" stroke="{c}" stroke-width="{f(13*k)}" stroke-linecap="round" fill="none"/>')
            p.append(f'<circle cx="{f(x+d*54*k)}" cy="{f(y-28*k)}" r="{f(8*k)}" fill="#c9a07a"/>')
            p.append(f'<path d="M{f(x+d*54*k)},{f(y-30*k)} l{f(d*10*k)},{f(-12*k)}" stroke="#d9b48a" stroke-width="{f(2.6*k)}"/>')
    else:
        for lx in (-24, -12, 14, 26):
            p.append(f'<rect x="{f(x+d*lx*k-6*k)}" y="{f(y-28*k)}" width="{f(13*k)}" height="{f(28*k)}" rx="{f(5*k)}" fill="{c2 if lx in (-12, 26) else c}"/>')
        p.append(f'<ellipse cx="{f(x)}" cy="{f(y-36*k)}" rx="{f(38*k)}" ry="{f(22*k)}" fill="{c}"/>')
        p.append(f'<ellipse cx="{f(x-d*6*k)}" cy="{f(y-50*k)}" rx="{f(18*k)}" ry="{f(9*k)}" fill="#8a5a36"/>')
        hx, hy = x + d * 38 * k, y - 46 * k
    for s in (-1, 1):
        p.append(f'<circle cx="{f(hx+s*12*k)}" cy="{f(hy-14*k)}" r="{f(6.5*k)}" fill="{c}"/><circle cx="{f(hx+s*12*k)}" cy="{f(hy-14*k)}" r="{f(3.2*k)}" fill="#c9a07a"/>')
    p.append(f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(17*k)}" fill="{c}"/>')
    p.append(f'<ellipse cx="{f(hx)}" cy="{f(hy+7*k)}" rx="{f(9*k)}" ry="{f(7*k)}" fill="#c9a07a"/>')
    p.append(f'<ellipse cx="{f(hx)}" cy="{f(hy+4*k)}" rx="{f(3.6*k)}" ry="{f(2.6*k)}" fill="{DARK}"/>')
    p.append(f'<path d="M{f(hx-4*k)},{f(hy+10*k)} Q{f(hx)},{f(hy+13*k)} {f(hx+4*k)},{f(hy+10*k)}" stroke="{DARK}" stroke-width="{f(1.4*k)}" fill="none"/>')
    p.append(eye(hx - 7 * k, hy - 4 * k, 2 * k) + eye(hx + 7 * k, hy - 4 * k, 2 * k))
    return "".join(p)


def troll(x, y, k=1.0, mood="angry", arms="down", red=False, club=True):
    skin = "#d9503c" if red else TROLL_SKIN
    p = []
    # tail
    p.append(f'<path d="M{f(x-10*k)},{f(y-30*k)} Q{f(x-40*k)},{f(y-20*k)} {f(x-44*k)},{f(y-46*k)}" stroke="#6b5a3a" stroke-width="{f(4*k)}" fill="none" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="{f(x-44*k)}" cy="{f(y-50*k)}" rx="{f(6*k)}" ry="{f(8*k)}" fill="#4a5a2a"/>')
    if club and arms == "down":
        p.append(f'<path d="M{f(x+20*k)},{f(y-34*k)} L{f(x+36*k)},{f(y-2*k)}" stroke="#6b4426" stroke-width="{f(10*k)}" stroke-linecap="round"/>')
    p.append(person(x, y, k, shirt="#6b5a3a", pants="#5a4a2e", skin=skin, hair="#4a5a2a", arms=arms, mood=mood, messy=True))
    hx, hy = x, y - 76 * k
    for s in (-1, 1):
        p.append(f'<path d="M{f(hx+s*12*k)},{f(hy-2*k)} L{f(hx+s*24*k)},{f(hy-10*k)} L{f(hx+s*13*k)},{f(hy+6*k)} Z" fill="{skin}"/>')
    p.append(f'<ellipse cx="{f(hx+2*k)}" cy="{f(hy+4*k)}" rx="{f(6*k)}" ry="{f(5*k)}" fill="{skin}" stroke="#00000022" stroke-width="{f(1*k)}"/>')
    for i in range(4):
        p.append(f'<circle cx="{f(hx-14*k+i*9*k)}" cy="{f(hy-14*k+(i%2)*3*k)}" r="{f(2*k)}" fill="#7aa04a"/>')
    return "".join(p)


# ---------------------------------------------------------------- scenes
def day(top="#bfe3f5", bottom="#fdf3e1"):
    return lin("sky", top, bottom) + GLOW


def night():
    return lin("sky", "#0f1a33", "#24365e") + GLOW


BG = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'


def ground(y=210, color="#7fb85a"):
    return f'<path d="M0,{y} Q100,{y-14} 200,{y-4} T400,{y-8} L400,{H} L0,{H} Z" fill="{color}"/>'


def cover():
    b = (BG + sun(60, 46, 18) + spruce_bg(1, 176, "#2f5d43", 10) + lake(176) + ground(214)
         + walking_tree(320, 226, 0.9, leaf="#2f6d43")
         + eagle(120, 66, 0.9)
         + bear(300, 250, 0.8, d=-1)
         + melo(196, 244, 1.3, arms="up")
         + crow(222, 116, 0.75)
         + fox(100, 250, 0.9)
         + watermelon(160, 240, 12)
         + flowers(14, 4, 232, 256, colors=("#ffffff", "#f5d33a", "#b77ce0")))
    return svg(b, day())


def s01_home():
    b = (BG + aurora(10) + spruce_bg(2, 196) + ground(214)
         + cottage(110, 216, 1.4) + birch(200, 216, 1.0)
         + woodpile(230, 226, 1.0)
         + person(280, 238, 1.15, arms="down", **VAARI) + stick(296, 234, 302, 164)
         + person(330, 238, 1.1, arms="hold", **MUMMO)
         + f'<circle cx="190" cy="140" r="4" fill="#f2e0b0"/><path d="M190,128 L190,136" stroke="#6b4a2e"/>'
         + flowers(10, 3, 228, 254, colors=("#ffffff", "#f5d33a")))
    return svg(b, day("#9fc7e8", "#f4e6c8"))


def s02_box():
    b = (BG + sun(340, 40, 16) + spruce_bg(3, 150, "#3f6d4f") + lake(150)
         + pier(10, 190, 120)
         + f'<rect x="20" y="168" width="70" height="4" fill="#6b4a2e"/>'
         + f'<rect x="26" y="172" width="26" height="16" fill="#d6483e"/><rect x="56" y="172" width="26" height="16" fill="#3f6fa0"/>'
         + person(60, 186, 0.95, arms="fwd", d=1, **MUMMO)
         + person(290, 236, 1.1, arms="reach", d=-1, **VAARI) + stick(256, 176, 216, 214)
         + box(200, 226, 54, 28)
         + birch(370, 170, 0.9))
    return svg(b, day())


def s03_baby():
    b = (f'<rect width="{W}" height="{H}" fill="#e8d2ac"/>'
         + "".join(f'<line x1="0" y1="{y}" x2="400" y2="{y}" stroke="#c9b08a" stroke-width="2"/>' for y in range(20, 200, 18))
         + f'<rect y="200" width="{W}" height="60" fill="#a8835a"/>'
         + f'<rect x="300" y="110" width="70" height="90" fill="#f6f3ea"/><rect x="310" y="150" width="50" height="40" rx="20" fill="#3a2a22"/>'
         + f'<rect x="20" y="40" width="70" height="60" rx="4" fill="#f6f3ea"/><rect x="26" y="46" width="58" height="48" fill="#bfe3f5"/>'
         + f'<rect x="120" y="230" width="160" height="20" rx="4" fill="#d6483e" opacity=".8"/>'
         + box(200, 212, 110, 34, open_=True)
         + watermelon(200, 176, 28, open_=True, glow=True)
         + baby(200, 172, 1.2)
         + person(100, 236, 1.2, arms="fwd", d=1, mood="open", **VAARI)
         + person(300, 236, 1.15, arms="up", **MUMMO))
    return svg(b, GLOW)


def s04_growing():
    b = (BG + spruce_bg(4, 196) + ground(214)
         + cottage(330, 214, 1.1) + sauna(250, 214, 0.9)
         + f'<g transform="rotate(-8 170 150)"><rect x="40" y="140" width="250" height="20" rx="10" fill="#9a6a3a"/>'
           f'<circle cx="290" cy="150" r="10" fill="#e0c08a" stroke="#6b4426" stroke-width="2"/></g>'
         + melo(170, 238, 1.3, arms="up")
         + person(320, 242, 0.85, arms="up", mood="open", **VAARI)
         + person(360, 242, 0.8, arms="hold", **MUMMO))
    return svg(b, day())


def s05_messenger():
    b = (BG + spruce_bg(5, 196, "#2f5d43") + ground(214, "#b8a24a")
         + birch(30, 214, 1.0, autumn=True) + birch(380, 214, 0.9, autumn=True)
         + cottage(110, 214, 1.4)
         + person(190, 238, 1.05, arms="hold", mood="sad", **MUMMO)
         + person(228, 238, 1.1, arms="down", mood="sad", **VAARI)
         + melo(272, 238, 1.2, arms="down")
         + person(340, 238, 1.1, arms="point", d=-1, mood="sad", **VIESTI))
    return svg(b, day("#e8a070", "#f8dcb0"))


def s06_departure():
    b = (BG + sun(330, 60, 18, "#ffcf66") + spruce_bg(6, 196, "#2f5d43", 10) + ground(206, "#86c460")
         + f'<path d="M170,260 Q220,220 300,204 Q340,198 400,200 L400,210 Q330,210 300,216 Q240,232 230,260 Z" fill="#c9a87a"/>'
         + cottage(80, 216, 1.2)
         + person(130, 238, 0.95, arms="up", **VAARI)
         + person(160, 238, 0.9, arms="up", **MUMMO)
         + melo(270, 228, 1.2, arms="up", d=-1)
         + rope(262, 190, 1.0) + stick(298, 224, 304, 152)
         + f'<rect x="276" y="176" width="16" height="22" rx="4" fill="#6b4a2e"/>')
    return svg(b, day("#ffd9a8", "#fff3dc"))


def s07_crow():
    b = (BG + spruce_bg(7, 170) + lake(170) + f'<path d="M0,214 Q200,196 400,214 L400,260 L0,260 Z" fill="#c9b48a"/>'
         + net(190, 90, 330, 160)
         + crow(260, 124, 1.3, d=-1, fly=True)
         + rowboat(340, 212, 0.9, -6)
         + melo(140, 240, 1.25, arms="reach", d=1))
    return svg(b, day())


def s08_fox():
    b = (BG + sun(60, 40, 16) + spruce_bg(8, 150)
         + f'<rect y="140" width="400" height="120" fill="#a8885a"/>'
         + flowers(40, 8, 146, 256, colors=("#c86ab0", "#b05aa0", "#e08ac8"))
         + f'<path d="M150,160 L250,160 L240,250 L160,250 Z" fill="#5a3a22"/><path d="M160,250 L240,250 L236,240 L164,240 Z" fill="#3a2414"/>'
         + "".join(f'<path d="M{150+i*14},160 l10,-6" stroke="#2f5d43" stroke-width="3"/>' for i in range(8))
         + f'<path d="M206,160 Q204,200 208,232" stroke="#b08a4a" stroke-width="3" fill="none"/>'
         + fox(196, 250, 1.0, d=1)
         + melo(300, 168, 1.15, arms="reach", d=-1)
         + crow(330, 56, 0.8, d=-1, fly=True))
    return svg(b, day())


def s09_tiger():
    b = (BG + moon(340, 40, 14, "#14203e") + stars(18, 9, 90) + aurora(20)
         + spruce_bg(9, 200, "#16302a") + f'<rect y="200" width="400" height="60" fill="#3a5a36"/>'
         + bear(150, 244, 1.3, d=1, paw=True, sit=True)
         + melo(290, 242, 1.15, arms="reach", d=-1)
         + fox(360, 250, 0.6, d=-1) + crow(318, 136, 0.6, d=-1))
    return svg(b, lin("sky", "#14203e", "#33507a") + GLOW)


def s10_eagle():
    b = (BG + spruce_bg(10, 240, "#2f5d43", 8)
         + cliff(20, 220, 40, "#8a8a8a", "#707070")
         + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#9ab04a" opacity=".7"/>' for x, y in ((60, 120), (90, 180), (150, 210), (180, 140)))
         + f'<rect x="150" y="80" width="80" height="10" rx="4" fill="#707070"/>'
         + f'<path d="M180,78 Q195,90 214,78 Z" fill="#6b8a3a"/><circle cx="190" cy="76" r="5" fill="#e6d8c0"/><circle cx="204" cy="76" r="5" fill="#e6d8c0"/>'
         + f'<path d="M200,40 L200,230" stroke="#b08a4a" stroke-width="3"/>'
         + melo(214, 192, 0.95, arms="up")
         + eagle(310, 70, 1.4, d=-1)
         + bear(270, 256, 0.6, d=-1)
         + fox(350, 252, 0.65, d=-1))
    return svg(b, day("#a8c8e0", "#e8eef2"))


def s11_tree():
    b = (BG + sun(340, 40, 20, "#ffbf3a")
         + f'<path d="M0,190 Q120,172 240,190 T400,186 L400,260 L0,260 Z" fill="#a8905a"/>'
         + "".join(pine(x, 196, 0.8, "#8a7a4a") for x in (30, 380, 360))
         + f'<path d="M0,214 Q80,226 150,236" stroke="#5aa9d6" stroke-width="7" fill="none" stroke-linecap="round"/>'
         + walking_tree(210, 248, 1.25, leaf="#3f7a4a")
         + melo(90, 246, 1.05, arms="up")
         + bear(320, 254, 0.65, d=-1) + fox(40, 254, 0.6, d=1)
         + eagle(330, 80, 0.8, d=-1) + crow(70, 116, 0.7, fly=True))
    return svg(b, day("#f2d8a0", "#fbeed0"))


def s12_plan():
    b = (BG + aurora(10) + stars(26, 12, 120)
         + walking_tree(340, 220, 0.9, leaf="#2f6d43")
         + f'<rect y="200" width="400" height="60" fill="#2a4230"/>'
         + campfire(200, 236, 1.1)
         + melo(128, 240, 1.05, arms="point", d=1)
         + fox(262, 246, 0.85, d=-1)
         + bear(310, 252, 0.6, d=-1)
         + crow(168, 182, 0.7, d=1)
         + eagle(236, 118, 0.7, d=-1, fly=False))
    return svg(b, night())


def s13_shadow():
    shadow = ("<g fill='#11131f' opacity='.85'>"
              "<ellipse cx='250' cy='150' rx='72' ry='30'/>"
              "<circle cx='310' cy='130' r='26'/><circle cx='296' cy='106' r='9'/><circle cx='324' cy='106' r='9'/>"
              "<path d='M240,140 Q170,60 110,72 Q160,100 205,140 Z'/><path d='M240,140 Q300,50 380,60 Q330,96 290,140 Z'/>"
              "<rect x='228' y='62' width='24' height='80' rx='10'/><circle cx='240' cy='50' r='18'/>"
              "<path d='M224,42 Q236,4 262,0 Q252,20 256,42 Z'/>"
              "<path d='M200,100 L170,70 M280,100 L320,74' stroke='#11131f' stroke-width='10'/></g>")
    b = (BG + aurora(0) + stars(18, 13, 50)
         + cliff(110, 400, 10, "#d6d0c4", "#c2baa8") + shadow
         + f'<rect y="214" width="400" height="46" fill="#2a3a2a"/>'
         + kokko(250, 244, 0.7)
         + troll(64, 248, 0.85, mood="cry", arms="up", club=False))
    return svg(b, night())


def s14_feast():
    pies = "".join(pie(x, 238, 1.0) for x in (190, 222, 254, 286))
    b = (BG + moon(340, 36, 14, "#0f1a33") + stars(20, 14, 100)
         + cliff(0, 130, 60, "#5a5a60", "#4a4a50")
         + f'<path d="M30,260 L30,150 Q62,120 94,150 L94,260 Z" fill="#16161e"/>'
         + f'<rect y="216" width="400" height="44" fill="#2a4230"/>'
         + troll(116, 250, 1.55, mood="open", arms="up", red=True, club=False)
         + pie(160, 112, 1.0)
         + pies + mustard(316, 236) + mustard(334, 240)
         + fox(370, 252, 0.75, d=-1)
         + "".join(f'<path d="M{80+i*18},{96-i%2*6} q-6,-10 0,-20" stroke="#ddd" stroke-width="3" fill="none" opacity=".7"/>' for i in range(4)))
    return svg(b, night())


def s15_river():
    rocks = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7a7a7a"/>' for x, y, r in ((40, 120, 16), (80, 104, 14), (300, 110, 18), (350, 124, 14), (150, 90, 10), (250, 96, 12)))
    b = (BG + sun(360, 34, 14)
         + spruce_bg(15, 92, "#2f5d43", 10)
         + f'<path d="M0,90 L400,90 L400,140 L0,140 Z" fill="#2f5f8a"/>' + rocks
         + f'<path d="M120,120 Q200,150 280,120 L330,260 L70,260 Z" fill="#4f8fc0"/>'
         + "".join(f'<path d="M{110+i*30},{160+i%2*30} q10,-6 20,0" stroke="#fff" stroke-width="3" fill="none"/>' for i in range(7))
         + f'<path d="M0,190 L70,200 L60,260 L0,260 Z" fill="#7fb85a"/><path d="M400,190 L330,200 L340,260 L400,260 Z" fill="#7fb85a"/>'
         + f'<g transform="rotate(-30 200 200)">{troll(200, 240, 0.85, mood="open", arms="up", club=False)}</g>'
         + rowboat(260, 230, 0.7, 10)
         + eagle(80, 50, 0.8) + f'<path d="M60,70 L110,40" stroke="#6b4426" stroke-width="6" stroke-linecap="round"/>'
         + person(30, 240, 0.85, arms="up", **KYLA1) + person(370, 240, 0.85, arms="up", d=-1, **KYLA2))
    return svg(b, day())


def s16_home():
    b = (BG + sun(60, 40, 16) + spruce_bg(16, 170, "#2f5d43", 10) + lake(170) + ground(210)
         + pier(300, 196, 80)
         + walking_tree(356, 214, 0.8, leaf="#2f6d43")
         + cottage(110, 206, 1.2) + sauna(210, 202, 0.8)
         + troll(262, 224, 1.25, mood="happy", arms="down", club=False)
         + person(160, 246, 0.95, arms="up", **VAARI)
         + person(196, 246, 0.9, arms="up", **MUMMO)
         + melo(84, 248, 1.1, arms="up")
         + crow(84, 132, 0.6) + eagle(200, 70, 0.7)
         + fox(30, 254, 0.6, d=1) + bear(330, 254, 0.6, d=-1)
         + "".join(f'<circle cx="{236+i*6}" cy="{246-(i%2)*4}" r="3.4" fill="#f2a530"/>' for i in range(5))
         + f'<path d="M230,250 L268,250 L264,258 L234,258 Z" fill="#8a5a36"/>')
    return svg(b, day("#f6c890", "#fdebd0"))


SCENES = {
    "00_cover": cover, "01_home": s01_home, "02_box": s02_box, "03_baby": s03_baby,
    "04_growing": s04_growing, "05_messenger": s05_messenger, "06_departure": s06_departure,
    "07_crow": s07_crow, "08_fox": s08_fox, "09_tiger": s09_tiger, "10_eagle": s10_eagle,
    "11_tree": s11_tree, "12_plan": s12_plan, "13_shadow": s13_shadow, "14_feast": s14_feast,
    "15_river": s15_river, "16_home": s16_home,
}


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in SCENES.items():
        with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as fh:
            fh.write(fn())
    print("wrote", len(SCENES), "Finnish images")
