"""Shared drawing helpers (copied from shishir-basanta/tools/art.py)."""
import math
import os
import random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img")
W, H = 400, 260

SKIN = "#e2ab7f"
HAIR = "#2b1d14"
GOLD = "#e8b931"
DARK = "#2a1d17"

# Character palettes
SHISHIR = dict(shirt="#2f4f9a", pants="#22325e")
BASANTA = dict(shirt="#3f8f5a", pants="#2c5a3c")
KING = dict(shirt="#9b2d3c", pants="#5a1f28", beard="#d9d4cc")
QUEEN = dict(shirt="#d36aa8")
STEPQUEEN = dict(shirt="#5e2f78")
MINISTER = dict(shirt="#7a6440", pants="#4a3c26", turban="#f2e6c9", beard="#3a2a20")
MERCHANT = dict(shirt="#c98b2b", pants="#7a5420", turban="#b8322f", beard="#1f1712")
FISHER = dict(shirt="#5f7f8f", pants="#3e505a", beard="#bcb6ae")
BRIDE = dict(shirt="#d6455d")


def f(v):
    return f"{v:.1f}"


def svg(body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
            f'<defs>{defs}</defs>'
            f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
            f'<g clip-path="url(#frame)">{body}</g></svg>')


def lin(id_, top, bottom):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/>'
            f'</linearGradient>')


def rad(id_, inner, outer, op=1):
    return (f'<radialGradient id="{id_}"><stop offset="0" stop-color="{inner}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{outer}" stop-opacity="0"/></radialGradient>')


# ---------------------------------------------------------------- people
def person(x, y, k=1.0, shirt="#888", pants=None, skin=SKIN, hair=HAIR,
           crown=False, dress=False, longhair=False, beard=None, turban=None,
           arms="down", d=1, mood="happy", messy=False, apron=None, hands=None):
    """hands: optional ((lx, ly), (rx, ry)) hand positions, overriding the arms pose."""
    p = []
    pants = pants or shirt
    hx, hy, hr = x, y - 76 * k, 13 * k

    if longhair:
        p.append(f'<path d="M{f(x-15*k)},{f(hy)} Q{f(x-18*k)},{f(y-46*k)} {f(x-9*k)},{f(y-50*k)} '
                 f'L{f(x+9*k)},{f(y-50*k)} Q{f(x+18*k)},{f(y-46*k)} {f(x+15*k)},{f(hy)} Z" fill="{hair}"/>')

    # legs / feet
    if dress:
        p.append(f'<ellipse cx="{f(x-7*k)}" cy="{f(y-2*k)}" rx="{f(6*k)}" ry="{f(3*k)}" fill="{DARK}"/>')
        p.append(f'<ellipse cx="{f(x+7*k)}" cy="{f(y-2*k)}" rx="{f(6*k)}" ry="{f(3*k)}" fill="{DARK}"/>')
    else:
        for lx in (x - 9 * k, x + 2 * k):
            p.append(f'<rect x="{f(lx)}" y="{f(y-31*k)}" width="{f(7*k)}" height="{f(28*k)}" rx="{f(2*k)}" fill="{pants}"/>')
        p.append(f'<ellipse cx="{f(x-5.5*k+d*1.5*k)}" cy="{f(y-2.5*k)}" rx="{f(6*k)}" ry="{f(3*k)}" fill="{DARK}"/>')
        p.append(f'<ellipse cx="{f(x+5.5*k+d*1.5*k)}" cy="{f(y-2.5*k)}" rx="{f(6*k)}" ry="{f(3*k)}" fill="{DARK}"/>')

    # body
    if dress:
        p.append(f'<path d="M{f(x-12*k)},{f(y-62*k)} Q{f(x)},{f(y-66*k)} {f(x+12*k)},{f(y-62*k)} '
                 f'L{f(x+23*k)},{f(y-4*k)} Q{f(x)},{f(y+1*k)} {f(x-23*k)},{f(y-4*k)} Z" fill="{shirt}"/>')
        p.append(f'<path d="M{f(x-20*k)},{f(y-12*k)} Q{f(x)},{f(y-7*k)} {f(x+20*k)},{f(y-12*k)}" '
                 f'stroke="{GOLD}" stroke-width="{f(2.2*k)}" fill="none"/>')
        p.append(f'<path d="M{f(x+10*k)},{f(y-62*k)} L{f(x-14*k)},{f(y-30*k)}" stroke="{GOLD}" '
                 f'stroke-width="{f(2*k)}" opacity=".8"/>')
    else:
        p.append(f'<path d="M{f(x-13*k)},{f(y-62*k)} Q{f(x)},{f(y-66*k)} {f(x+13*k)},{f(y-62*k)} '
                 f'L{f(x+15*k)},{f(y-28*k)} Q{f(x)},{f(y-25*k)} {f(x-15*k)},{f(y-28*k)} Z" fill="{shirt}"/>')
        if crown:
            p.append(f'<rect x="{f(x-15*k)}" y="{f(y-36*k)}" width="{f(30*k)}" height="{f(3.5*k)}" fill="{GOLD}"/>')
        if apron:
            p.append(f'<path d="M{f(x-9*k)},{f(y-50*k)} L{f(x+9*k)},{f(y-50*k)} L{f(x+11*k)},{f(y-14*k)} '
                     f'L{f(x-11*k)},{f(y-14*k)} Z" fill="{apron}"/>')

    # arms
    L0 = (x - 12 * k, y - 58 * k)
    R0 = (x + 12 * k, y - 58 * k)
    poses = {
        "down": ((x - 18 * k, y - 33 * k), (x + 18 * k, y - 33 * k)),
        "up": ((x - 25 * k, y - 86 * k), (x + 25 * k, y - 86 * k)),
        "fwd": ((x + d * 16 * k, y - 44 * k), (x + d * 28 * k, y - 50 * k)),
        "reach": ((x + d * 26 * k, y - 60 * k), (x + d * 30 * k, y - 52 * k)),
        "sword": ((x - d * 18 * k, y - 34 * k), (x + d * 22 * k, y - 74 * k)),
        "wipe": ((x - 18 * k, y - 33 * k), (x + 3 * k, y - 74 * k)),
        "point": ((x - d * 16 * k, y - 34 * k), (x + d * 34 * k, y - 66 * k)),
        "hold": ((x - 6 * k, y - 44 * k), (x + 6 * k, y - 44 * k)),
    }
    lh, rh = hands if hands else poses[arms]
    for s, e in ((L0, lh), (R0, rh)):
        mx, my = (s[0] + e[0]) / 2 + (e[1] - s[1]) * 0.12, (s[1] + e[1]) / 2 - (e[0] - s[0]) * 0.12
        p.append(f'<path d="M{f(s[0])},{f(s[1])} Q{f(mx)},{f(my)} {f(e[0])},{f(e[1])}" stroke="{shirt}" '
                 f'stroke-width="{f(7*k)}" stroke-linecap="round" fill="none"/>')
        p.append(f'<circle cx="{f(e[0])}" cy="{f(e[1])}" r="{f(3.3*k)}" fill="{skin}"/>')

    # neck + head
    p.append(f'<rect x="{f(x-4*k)}" y="{f(y-66*k)}" width="{f(8*k)}" height="{f(6*k)}" fill="{skin}"/>')
    p.append(f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(hr)}" fill="{skin}"/>')
    p.append(f'<ellipse cx="{f(hx-13*k)}" cy="{f(hy+1*k)}" rx="{f(2.6*k)}" ry="{f(3.6*k)}" fill="{skin}"/>')
    p.append(f'<ellipse cx="{f(hx+13*k)}" cy="{f(hy+1*k)}" rx="{f(2.6*k)}" ry="{f(3.6*k)}" fill="{skin}"/>')

    if beard:
        p.append(f'<path d="M{f(hx-12*k)},{f(hy+1*k)} Q{f(hx-11*k)},{f(hy+22*k)} {f(hx)},{f(hy+24*k)} '
                 f'Q{f(hx+11*k)},{f(hy+22*k)} {f(hx+12*k)},{f(hy+1*k)} Q{f(hx)},{f(hy+11*k)} {f(hx-12*k)},{f(hy+1*k)} Z" fill="{beard}"/>')
        p.append(f'<path d="M{f(hx-6*k)},{f(hy+7*k)} Q{f(hx)},{f(hy+4*k)} {f(hx+6*k)},{f(hy+7*k)}" '
                 f'stroke="{beard}" stroke-width="{f(2.6*k)}" fill="none" stroke-linecap="round"/>')

    # hair
    if turban:
        p.append(f'<ellipse cx="{f(hx)}" cy="{f(hy-9*k)}" rx="{f(15*k)}" ry="{f(9*k)}" fill="{turban}"/>')
        p.append(f'<path d="M{f(hx-14*k)},{f(hy-7*k)} Q{f(hx)},{f(hy-17*k)} {f(hx+14*k)},{f(hy-7*k)}" '
                 f'stroke="#00000022" stroke-width="{f(2*k)}" fill="none"/>')
        p.append(f'<circle cx="{f(hx)}" cy="{f(hy-12*k)}" r="{f(2.4*k)}" fill="{GOLD}"/>')
    else:
        p.append(f'<path d="M{f(hx-13.8*k)},{f(hy+1*k)} Q{f(hx-15*k)},{f(hy-16*k)} {f(hx)},{f(hy-15*k)} '
                 f'Q{f(hx+15*k)},{f(hy-16*k)} {f(hx+13.8*k)},{f(hy+1*k)} Q{f(hx+9*k)},{f(hy-8*k)} {f(hx+d*2*k)},{f(hy-7*k)} '
                 f'Q{f(hx-8*k)},{f(hy-7*k)} {f(hx-13.8*k)},{f(hy+1*k)} Z" fill="{hair}"/>')
        if messy:
            for i in range(7):
                a = math.pi * (0.9 + i * 0.2)
                sx, sy = hx + math.cos(a) * 13 * k, hy + math.sin(a) * 13 * k
                ex, ey = hx + math.cos(a + .15) * 22 * k, hy + math.sin(a + .15) * 22 * k
                p.append(f'<path d="M{f(sx)},{f(sy)} Q{f((sx+ex)/2+4*k)},{f((sy+ey)/2)} {f(ex)},{f(ey)}" '
                         f'stroke="{hair}" stroke-width="{f(2.4*k)}" fill="none" stroke-linecap="round"/>')

    # face
    ex = hx + d * 1.2 * k
    ey = hy + 0.5 * k
    if mood == "sleep":
        for sx in (ex - 4.6 * k, ex + 4.6 * k):
            p.append(f'<path d="M{f(sx-2.2*k)},{f(ey)} Q{f(sx)},{f(ey+2*k)} {f(sx+2.2*k)},{f(ey)}" '
                     f'stroke="{DARK}" stroke-width="{f(1.2*k)}" fill="none"/>')
    else:
        for sx in (ex - 4.6 * k, ex + 4.6 * k):
            p.append(f'<ellipse cx="{f(sx)}" cy="{f(ey)}" rx="{f(1.9*k)}" ry="{f(2.3*k)}" fill="{DARK}"/>')
            p.append(f'<circle cx="{f(sx+0.6*k)}" cy="{f(ey-0.8*k)}" r="{f(0.6*k)}" fill="#fff"/>')
    if mood in ("sad", "cry"):
        for s in (-1, 1):
            p.append(f'<path d="M{f(ex+s*2.2*k)},{f(ey-4.5*k)} L{f(ex+s*7*k)},{f(ey-3*k)}" stroke="{DARK}" '
                     f'stroke-width="{f(1.2*k)}" stroke-linecap="round"/>')
    if mood == "angry":
        for s in (-1, 1):
            p.append(f'<path d="M{f(ex+s*2*k)},{f(ey-3.2*k)} L{f(ex+s*7*k)},{f(ey-5.5*k)}" stroke="{DARK}" '
                     f'stroke-width="{f(1.6*k)}" stroke-linecap="round"/>')
    p.append(f'<circle cx="{f(ex-8*k)}" cy="{f(ey+4*k)}" r="{f(2.4*k)}" fill="#f07c7c" opacity=".45"/>')
    p.append(f'<circle cx="{f(ex+8*k)}" cy="{f(ey+4*k)}" r="{f(2.4*k)}" fill="#f07c7c" opacity=".45"/>')
    my = hy + 7 * k
    if beard:
        my = hy + 8.5 * k
    if mood == "happy":
        p.append(f'<path d="M{f(ex-4*k)},{f(my-0.5*k)} Q{f(ex)},{f(my+3.5*k)} {f(ex+4*k)},{f(my-0.5*k)}" '
                 f'stroke="#8a3b2c" stroke-width="{f(1.4*k)}" fill="none" stroke-linecap="round"/>')
    elif mood in ("sad", "cry"):
        p.append(f'<path d="M{f(ex-3.5*k)},{f(my+1.5*k)} Q{f(ex)},{f(my-1.5*k)} {f(ex+3.5*k)},{f(my+1.5*k)}" '
                 f'stroke="#8a3b2c" stroke-width="{f(1.4*k)}" fill="none" stroke-linecap="round"/>')
    elif mood == "angry":
        p.append(f'<path d="M{f(ex-3.5*k)},{f(my+0.8*k)} L{f(ex+3.5*k)},{f(my+0.8*k)}" stroke="#8a3b2c" '
                 f'stroke-width="{f(1.6*k)}" stroke-linecap="round"/>')
    elif mood in ("open", "sing"):
        p.append(f'<ellipse cx="{f(ex)}" cy="{f(my+0.5*k)}" rx="{f(2.6*k)}" ry="{f(3*k)}" fill="#8a3b2c"/>')
    elif mood == "sleep":
        p.append(f'<path d="M{f(ex-2*k)},{f(my)} Q{f(ex)},{f(my+1.5*k)} {f(ex+2*k)},{f(my)}" '
                 f'stroke="#8a3b2c" stroke-width="{f(1.1*k)}" fill="none"/>')
    if mood == "cry":
        for s in (-1, 1):
            p.append(f'<path d="M{f(ex+s*4.6*k)},{f(ey+3*k)} q{f(-1.6*k)},{f(4*k)} 0,{f(5*k)} '
                     f'q{f(1.6*k)},{f(-1*k)} 0,{f(-5*k)} Z" fill="#6cc3f0"/>')

    if crown:
        cy = hy - 12 * k
        p.append(f'<path d="M{f(hx-9*k)},{f(cy+3*k)} L{f(hx-10*k)},{f(cy-8*k)} L{f(hx-4.5*k)},{f(cy-2*k)} '
                 f'L{f(hx)},{f(cy-10*k)} L{f(hx+4.5*k)},{f(cy-2*k)} L{f(hx+10*k)},{f(cy-8*k)} L{f(hx+9*k)},{f(cy+3*k)} Z" '
                 f'fill="{GOLD}" stroke="#b5861a" stroke-width="{f(0.8*k)}"/>')
        p.append(f'<circle cx="{f(hx)}" cy="{f(cy-1*k)}" r="{f(1.6*k)}" fill="#d8344a"/>')
    return "".join(p)


def lying(x, y, k=1.0, skin=SKIN, hair=HAIR, longhair=True, mood="sleep", blanket="#e7c3d8"):
    """Head on a pillow at (x,y), body under a blanket to the right."""
    p = [f'<ellipse cx="{f(x-4*k)}" cy="{f(y+6*k)}" rx="{f(26*k)}" ry="{f(10*k)}" fill="#fffaf2"/>']
    if longhair:
        p.append(f'<ellipse cx="{f(x-10*k)}" cy="{f(y+2*k)}" rx="{f(18*k)}" ry="{f(10*k)}" fill="{hair}"/>')
    p.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(12*k)}" fill="{skin}"/>')
    p.append(f'<path d="M{f(x-12*k)},{f(y+2*k)} Q{f(x-14*k)},{f(y-14*k)} {f(x+2*k)},{f(y-12*k)} '
             f'Q{f(x-6*k)},{f(y-6*k)} {f(x-12*k)},{f(y+2*k)} Z" fill="{hair}"/>')
    for sx in (x - 1 * k, x + 7 * k):
        if mood == "sleep":
            p.append(f'<path d="M{f(sx-2*k)},{f(y-1*k)} Q{f(sx)},{f(y+1*k)} {f(sx+2*k)},{f(y-1*k)}" stroke="{DARK}" '
                     f'stroke-width="{f(1.1*k)}" fill="none"/>')
        else:
            p.append(f'<circle cx="{f(sx)}" cy="{f(y-1*k)}" r="{f(1.7*k)}" fill="{DARK}"/>')
    p.append(f'<path d="M{f(x+1*k)},{f(y+6*k)} Q{f(x+3*k)},{f(y+4.5*k)} {f(x+5*k)},{f(y+6*k)}" stroke="#8a3b2c" '
             f'stroke-width="{f(1.2*k)}" fill="none"/>')
    p.append(f'<path d="M{f(x+10*k)},{f(y-4*k)} Q{f(x+60*k)},{f(y-14*k)} {f(x+110*k)},{f(y-6*k)} '
             f'L{f(x+112*k)},{f(y+16*k)} L{f(x+8*k)},{f(y+16*k)} Z" fill="{blanket}"/>')
    p.append(f'<path d="M{f(x+10*k)},{f(y-2*k)} Q{f(x+14*k)},{f(y+6*k)} {f(x+9*k)},{f(y+16*k)}" stroke="#ffffff88" '
             f'stroke-width="{f(3*k)}" fill="none"/>')
    return "".join(p)


# ---------------------------------------------------------------- scenery
def room(wall="#f4dcc6", floor="#c99f73", fy=200):
    return (f'<rect width="{W}" height="{H}" fill="{wall}"/>'
            f'<rect y="{fy}" width="{W}" height="{H-fy}" fill="{floor}"/>'
            f'<rect y="{fy-6}" width="{W}" height="6" fill="#ffffff66"/>'
            + "".join(f'<line x1="0" y1="{fy+12+i*16}" x2="{W}" y2="{fy+12+i*16}" stroke="#00000014"/>' for i in range(4)))


def window(x, y, w, h, sky="#bfe3f5", inner=""):
    return (f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="8" fill="#8a5a36"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{sky}"/>'
            f'<svg x="{x}" y="{y}" width="{w}" height="{h}" overflow="hidden"><g transform="translate({-x},{-y})">{inner}</g></svg>'
            f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="#8a5a36" stroke-width="4"/>'
            f'<line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="#8a5a36" stroke-width="4"/>')


def curtain(x, y, h, color="#c84b5c", d=1):
    return (f'<path d="M{x},{y} L{x+d*34},{y} Q{x+d*16},{y+h*0.5} {x+d*30},{y+h} L{x},{y+h} Z" fill="{color}"/>'
            f'<path d="M{x+d*10},{y} Q{x+d*4},{y+h*0.5} {x+d*12},{y+h}" stroke="#00000022" stroke-width="3" fill="none"/>')


def tree(x, y, k=1.0, leaf="#4f9a4a", trunk="#7a5236", blossom=None):
    p = [f'<path d="M{f(x-5*k)},{f(y)} L{f(x-3*k)},{f(y-50*k)} L{f(x+3*k)},{f(y-50*k)} L{f(x+5*k)},{f(y)} Z" fill="{trunk}"/>']
    for dx, dy, r in ((0, -70, 28), (-22, -55, 20), (22, -55, 20), (-12, -86, 18), (14, -84, 18)):
        p.append(f'<circle cx="{f(x+dx*k)}" cy="{f(y+dy*k)}" r="{f(r*k)}" fill="{leaf}"/>')
    p.append(f'<circle cx="{f(x-8*k)}" cy="{f(y-80*k)}" r="{f(9*k)}" fill="#ffffff22"/>')
    if blossom:
        rnd = random.Random(int(x * 7 + y))
        for _ in range(14):
            a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 30)
            p.append(f'<circle cx="{f(x+math.cos(a)*r*k)}" cy="{f(y-70*k+math.sin(a)*r*0.8*k)}" r="{f(3*k)}" fill="{blossom}"/>')
    return "".join(p)


def bare_tree(x, y, k=1.0, color="#6d5a4a", snow=True):
    p = [f'<path d="M{f(x-5*k)},{f(y)} L{f(x-2*k)},{f(y-70*k)} L{f(x+2*k)},{f(y-70*k)} L{f(x+5*k)},{f(y)} Z" fill="{color}"/>']
    for sx, sy, ex, ey in ((0, -40, -26, -70), (0, -50, 24, -82), (0, -62, -12, -92), (-14, -56, -30, -60), (12, -66, 30, -70)):
        p.append(f'<path d="M{f(x+sx*k)},{f(y+sy*k)} L{f(x+ex*k)},{f(y+ey*k)}" stroke="{color}" stroke-width="{f(3*k)}" stroke-linecap="round"/>')
        if snow:
            p.append(f'<circle cx="{f(x+ex*k)}" cy="{f(y+ey*k)}" r="{f(3*k)}" fill="#fff"/>')
    return "".join(p)


def pine(x, y, k=1.0, color="#2f5d43"):
    p = [f'<rect x="{f(x-3*k)}" y="{f(y-14*k)}" width="{f(6*k)}" height="{f(14*k)}" fill="#4a3426"/>']
    for i, (w, top) in enumerate(((26, 70), (21, 52), (15, 34))):
        base = y - 12 * k - i * 16 * k
        p.append(f'<path d="M{f(x-w*k)},{f(base)} L{f(x)},{f(base-top*0.6*k)} L{f(x+w*k)},{f(base)} Z" fill="{color}"/>')
    return "".join(p)


def hills(color="#7fbf5a", y=200, color2="#94cf6a"):
    return (f'<path d="M0,{y-10} Q100,{y-40} 200,{y-14} T400,{y-20} L400,{H} L0,{H} Z" fill="{color2}"/>'
            f'<path d="M0,{y} Q120,{y-22} 240,{y} T400,{y-4} L400,{H} L0,{H} Z" fill="{color}"/>')


def pagoda(x, y, k=1.0, wall="#e9d8b8", roof="#8a3a2a"):
    p = [f'<rect x="{f(x-30*k)}" y="{f(y-40*k)}" width="{f(60*k)}" height="{f(40*k)}" fill="{wall}"/>',
         f'<rect x="{f(x-8*k)}" y="{f(y-24*k)}" width="{f(16*k)}" height="{f(24*k)}" rx="{f(8*k)}" fill="#6b3a22"/>']
    for i, w in enumerate((44, 34, 24)):
        by = y - 40 * k - i * 20 * k
        p.append(f'<path d="M{f(x-w*k)},{f(by)} L{f(x-w*0.55*k)},{f(by-14*k)} L{f(x+w*0.55*k)},{f(by-14*k)} L{f(x+w*k)},{f(by)} Z" fill="{roof}"/>')
        if i < 2:
            p.append(f'<rect x="{f(x-w*0.5*k)}" y="{f(by-20*k)}" width="{f(w*k)}" height="{f(6*k)}" fill="{wall}"/>')
    top = y - 40 * k - 2 * 20 * k - 14 * k
    p.append(f'<path d="M{f(x-3*k)},{f(top)} L{f(x)},{f(top-14*k)} L{f(x+3*k)},{f(top)} Z" fill="{GOLD}"/>')
    return "".join(p)


def house(x, y, k=1.0, wall="#d9b48a", roof="#7a3b2a"):
    return (f'<rect x="{f(x-22*k)}" y="{f(y-36*k)}" width="{f(44*k)}" height="{f(36*k)}" fill="{wall}"/>'
            f'<path d="M{f(x-28*k)},{f(y-34*k)} L{f(x)},{f(y-56*k)} L{f(x+28*k)},{f(y-34*k)} Z" fill="{roof}"/>'
            f'<rect x="{f(x-6*k)}" y="{f(y-20*k)}" width="{f(12*k)}" height="{f(20*k)}" fill="#5a3420"/>'
            f'<rect x="{f(x-18*k)}" y="{f(y-28*k)}" width="{f(8*k)}" height="{f(8*k)}" fill="#f6d27a"/>'
            f'<rect x="{f(x+10*k)}" y="{f(y-28*k)}" width="{f(8*k)}" height="{f(8*k)}" fill="#f6d27a"/>')


def sun(x, y, r=22, color="#ffd34d"):
    rays = "".join(
        f'<line x1="{f(x+math.cos(a)*(r+5))}" y1="{f(y+math.sin(a)*(r+5))}" x2="{f(x+math.cos(a)*(r+13))}" '
        f'y2="{f(y+math.sin(a)*(r+13))}" stroke="{color}" stroke-width="3" stroke-linecap="round"/>'
        for a in [i * math.pi / 6 for i in range(12)])
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def moon(x, y, r=16, sky="#1c2547"):
    return (f'<circle cx="{x}" cy="{y}" r="{r+10}" fill="#fff7d6" opacity=".15"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff4c2"/>'
            f'<circle cx="{x+7}" cy="{y-5}" r="{r}" fill="{sky}"/>')


def stars(n=20, seed=1, ymax=120):
    rnd = random.Random(seed)
    return "".join(f'<circle cx="{f(rnd.uniform(5,395))}" cy="{f(rnd.uniform(5,ymax))}" r="{f(rnd.uniform(.8,1.8))}" fill="#fff" opacity="{f(rnd.uniform(.5,1))}"/>'
                   for _ in range(n))


def snowflakes(n=24, seed=3, x0=0, x1=400):
    rnd = random.Random(seed)
    return "".join(f'<circle cx="{f(rnd.uniform(x0,x1))}" cy="{f(rnd.uniform(5,230))}" r="{f(rnd.uniform(1.2,2.8))}" fill="#fff" opacity=".9"/>'
                   for _ in range(n))


def flowers(n, seed, y0, y1, x0=0, x1=400, colors=("#f26b8a", "#ffd24d", "#ffffff", "#b77ce0")):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, c = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.choice(colors)
        out.append("".join(f'<circle cx="{f(x+math.cos(a)*3)}" cy="{f(y+math.sin(a)*3)}" r="2.4" fill="{c}"/>'
                           for a in [i * 1.2566 for i in range(5)]))
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.6" fill="#f5a623"/>')
    return "".join(out)


def sparrow(x, y, k=1.0, d=1, body="#9b6b43", worm=False):
    p = [f'<path d="M{f(x-d*10*k)},{f(y)} L{f(x-d*20*k)},{f(y-6*k)} L{f(x-d*18*k)},{f(y+4*k)} Z" fill="#6b4a2e"/>',
         f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(12*k)}" ry="{f(8*k)}" fill="{body}"/>',
         f'<ellipse cx="{f(x-d*2*k)}" cy="{f(y-1*k)}" rx="{f(7*k)}" ry="{f(4.5*k)}" fill="#6b4a2e"/>',
         f'<ellipse cx="{f(x+d*1*k)}" cy="{f(y+3*k)}" rx="{f(8*k)}" ry="{f(4*k)}" fill="#e8d6bf"/>',
         f'<circle cx="{f(x+d*10*k)}" cy="{f(y-6*k)}" r="{f(6*k)}" fill="{body}"/>',
         f'<circle cx="{f(x+d*12*k)}" cy="{f(y-7*k)}" r="{f(1.3*k)}" fill="{DARK}"/>',
         f'<path d="M{f(x+d*15*k)},{f(y-7*k)} L{f(x+d*20*k)},{f(y-5*k)} L{f(x+d*15*k)},{f(y-4*k)} Z" fill="#e3a43a"/>']
    if worm:
        p.append(f'<path d="M{f(x+d*19*k)},{f(y-5*k)} q{f(d*3*k)},{f(4*k)} {f(d*1*k)},{f(8*k)}" stroke="#e57b8d" '
                 f'stroke-width="{f(2*k)}" fill="none" stroke-linecap="round"/>')
    return "".join(p)


def nest(x, y, k=1.0, chicks=3, mouths=True):
    p = []
    for i in range(chicks):
        cx = x + (i - (chicks - 1) / 2) * 11 * k
        p.append(f'<circle cx="{f(cx)}" cy="{f(y-8*k)}" r="{f(6*k)}" fill="#c9a06a"/>')
        p.append(f'<circle cx="{f(cx+1.5*k)}" cy="{f(y-9.5*k)}" r="{f(1*k)}" fill="{DARK}"/>')
        if mouths:
            p.append(f'<path d="M{f(cx-2*k)},{f(y-13*k)} L{f(cx)},{f(y-21*k)} L{f(cx+3*k)},{f(y-13*k)} Z" fill="#f2b33d"/>')
    p.append(f'<path d="M{f(x-24*k)},{f(y-6*k)} Q{f(x)},{f(y+14*k)} {f(x+24*k)},{f(y-6*k)} Z" fill="#8a6237"/>')
    for i in range(5):
        p.append(f'<path d="M{f(x-22*k+i*2*k)},{f(y-4*k+i*2*k)} Q{f(x)},{f(y+4*k+i*2*k)} {f(x+22*k-i*2*k)},{f(y-4*k+i*2*k)}" '
                 f'stroke="#5e4222" stroke-width="{f(1*k)}" fill="none"/>')
    return "".join(p)


def ball(x, y, r=10):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e2413b"/>'
            f'<path d="M{x-r},{y} Q{x},{y-r*0.6} {x+r},{y}" stroke="#fff" stroke-width="{r*0.3:.1f}" fill="none"/>'
            f'<circle cx="{x-r*0.35:.1f}" cy="{y-r*0.4:.1f}" r="{r*0.25:.1f}" fill="#ffffff88"/>')


def bed(x, y, w=150, h=34, cover="#e7c3d8"):
    return (f'<rect x="{x-8}" y="{y-60}" width="14" height="{h+60}" rx="5" fill="#8a5a36"/>'
            f'<rect x="{x+w-6}" y="{y-30}" width="14" height="{h+30}" rx="5" fill="#8a5a36"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#a8703f"/>'
            f'<rect x="{x}" y="{y-8}" width="{w}" height="14" rx="6" fill="#fff6ea"/>')


def throne(x, y, k=1.0):
    return (f'<path d="M{f(x-32*k)},{f(y)} L{f(x-32*k)},{f(y-110*k)} Q{f(x)},{f(y-140*k)} {f(x+32*k)},{f(y-110*k)} L{f(x+32*k)},{f(y)} Z" fill="{GOLD}" stroke="#b5861a" stroke-width="3"/>'
            f'<path d="M{f(x-22*k)},{f(y-6*k)} L{f(x-22*k)},{f(y-100*k)} Q{f(x)},{f(y-122*k)} {f(x+22*k)},{f(y-100*k)} L{f(x+22*k)},{f(y-6*k)} Z" fill="#b2263a"/>'
            f'<circle cx="{f(x)}" cy="{f(y-118*k)}" r="{f(5*k)}" fill="#d8344a" stroke="#b5861a" stroke-width="2"/>'
            f'<rect x="{f(x-40*k)}" y="{f(y-36*k)}" width="{f(80*k)}" height="{f(10*k)}" rx="4" fill="#b5861a"/>')


def pillar(x, y0=40, y1=200, color="#e9d8b8"):
    return (f'<rect x="{x-9}" y="{y0}" width="18" height="{y1-y0}" fill="{color}"/>'
            f'<rect x="{x-13}" y="{y0-6}" width="26" height="8" fill="#c9a86a"/>'
            f'<rect x="{x-13}" y="{y1-6}" width="26" height="8" fill="#c9a86a"/>')


def elephant(x, y, k=1.0, d=1):
    g = "#8f929e"
    gd = "#757884"
    p = []
    for lx in (-30, -14, 10, 26):
        p.append(f'<rect x="{f(x+d*lx*k-6*k)}" y="{f(y-34*k)}" width="{f(13*k)}" height="{f(34*k)}" rx="{f(4*k)}" fill="{gd if lx in (-14,26) else g}"/>')
    p.append(f'<ellipse cx="{f(x)}" cy="{f(y-48*k)}" rx="{f(44*k)}" ry="{f(28*k)}" fill="{g}"/>')
    p.append(f'<path d="M{f(x-d*44*k)},{f(y-50*k)} q{f(-d*8*k)},{f(10*k)} {f(-d*4*k)},{f(22*k)}" stroke="{g}" stroke-width="{f(3*k)}" fill="none"/>')
    # caparison
    p.append(f'<path d="M{f(x-26*k)},{f(y-72*k)} Q{f(x)},{f(y-80*k)} {f(x+26*k)},{f(y-72*k)} L{f(x+22*k)},{f(y-36*k)} '
             f'Q{f(x)},{f(y-30*k)} {f(x-22*k)},{f(y-36*k)} Z" fill="#c0263a" stroke="{GOLD}" stroke-width="{f(3*k)}"/>')
    for i in range(5):
        p.append(f'<circle cx="{f(x-16*k+i*8*k)}" cy="{f(y-36*k+abs(i-2)*-1*k)}" r="{f(2.2*k)}" fill="{GOLD}"/>')
    # head
    hx = x + d * 42 * k
    hy = y - 58 * k
    p.append(f'<path d="M{f(hx+d*8*k)},{f(hy+8*k)} Q{f(hx+d*26*k)},{f(hy+30*k)} {f(hx+d*18*k)},{f(hy+52*k)} '
             f'Q{f(hx+d*16*k)},{f(hy+58*k)} {f(hx+d*24*k)},{f(hy+56*k)}" stroke="{g}" stroke-width="{f(10*k)}" fill="none" stroke-linecap="round"/>')
    p.append(f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(21*k)}" fill="{g}"/>')
    p.append(f'<ellipse cx="{f(hx-d*14*k)}" cy="{f(hy+2*k)}" rx="{f(13*k)}" ry="{f(18*k)}" fill="{gd}"/>')
    p.append(f'<path d="M{f(hx+d*10*k)},{f(hy+14*k)} q{f(d*10*k)},{f(4*k)} {f(d*14*k)},{f(-2*k)}" stroke="#fffaf0" stroke-width="{f(4*k)}" fill="none" stroke-linecap="round"/>')
    p.append(f'<circle cx="{f(hx+d*8*k)}" cy="{f(hy-4*k)}" r="{f(2.4*k)}" fill="{DARK}"/>')
    p.append(f'<path d="M{f(hx-d*6*k)},{f(hy-20*k)} L{f(hx+d*10*k)},{f(hy-20*k)} L{f(hx+d*14*k)},{f(hy-6*k)} L{f(hx+d*2*k)},{f(hy-2*k)} Z" fill="{GOLD}"/>')
    # marigold garland
    for i in range(9):
        t = i / 8
        gx = hx - d * 16 * k + d * t * 26 * k
        gy = hy + 14 * k + math.sin(t * math.pi) * 12 * k
        p.append(f'<circle cx="{f(gx)}" cy="{f(gy)}" r="{f(3.2*k)}" fill="{"#f59b1a" if i % 2 else "#ffcc33"}"/>')
    return "".join(p)


def deer(x, y, k=1.0, d=1):
    c = "#b07a45"
    p = []
    for lx in (-14, -8, 10, 16):
        p.append(f'<path d="M{f(x+d*lx*k)},{f(y-28*k)} L{f(x+d*lx*k)},{f(y)}" stroke="{c}" stroke-width="{f(3.4*k)}" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="{f(x)}" cy="{f(y-32*k)}" rx="{f(22*k)}" ry="{f(11*k)}" fill="{c}"/>')
    for i in range(4):
        p.append(f'<circle cx="{f(x-d*6*k+d*i*6*k)}" cy="{f(y-35*k)}" r="{f(1.6*k)}" fill="#f3e4c8"/>')
    p.append(f'<path d="M{f(x+d*14*k)},{f(y-36*k)} L{f(x+d*22*k)},{f(y-54*k)}" stroke="{c}" stroke-width="{f(8*k)}" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="{f(x+d*26*k)}" cy="{f(y-56*k)}" rx="{f(8*k)}" ry="{f(5.5*k)}" fill="{c}"/>')
    p.append(f'<circle cx="{f(x+d*27*k)}" cy="{f(y-58*k)}" r="{f(1.2*k)}" fill="{DARK}"/>')
    p.append(f'<ellipse cx="{f(x+d*19*k)}" cy="{f(y-62*k)}" rx="{f(2*k)}" ry="{f(4*k)}" fill="{c}"/>')
    p.append(f'<path d="M{f(x+d*22*k)},{f(y-61*k)} l{f(d*-4*k)},{f(-10*k)} m{f(d*2*k)},{f(5*k)} l{f(d*-5*k)},{f(-2*k)} '
             f'M{f(x+d*26*k)},{f(y-61*k)} l{f(d*3*k)},{f(-10*k)} m{f(d*-1.5*k)},{f(5*k)} l{f(d*5*k)},{f(-2*k)}" '
             f'stroke="#6b4a2e" stroke-width="{f(1.6*k)}" fill="none" stroke-linecap="round"/>')
    p.append(f'<circle cx="{f(x-d*21*k)}" cy="{f(y-36*k)}" r="{f(3*k)}" fill="#fff"/>')
    return "".join(p)


def rabbit(x, y, k=1.0):
    return (f'<ellipse cx="{f(x)}" cy="{f(y-8*k)}" rx="{f(10*k)}" ry="{f(8*k)}" fill="#f3efe8"/>'
            f'<circle cx="{f(x+8*k)}" cy="{f(y-16*k)}" r="{f(6*k)}" fill="#f3efe8"/>'
            f'<ellipse cx="{f(x+6*k)}" cy="{f(y-28*k)}" rx="{f(2.2*k)}" ry="{f(7*k)}" fill="#f3efe8"/>'
            f'<ellipse cx="{f(x+10*k)}" cy="{f(y-28*k)}" rx="{f(2.2*k)}" ry="{f(7*k)}" fill="#f3efe8"/>'
            f'<circle cx="{f(x+10*k)}" cy="{f(y-17*k)}" r="{f(1*k)}" fill="{DARK}"/>'
            f'<circle cx="{f(x-10*k)}" cy="{f(y-8*k)}" r="{f(3*k)}" fill="#fff"/>')


def horse(x, y, k=1.0, d=1):
    c = "#8a5a36"
    p = []
    for lx in (-22, -14, 14, 22):
        p.append(f'<path d="M{f(x+d*lx*k)},{f(y-30*k)} L{f(x+d*lx*k)},{f(y)}" stroke="{c}" stroke-width="{f(5*k)}" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="{f(x)}" cy="{f(y-38*k)}" rx="{f(30*k)}" ry="{f(14*k)}" fill="{c}"/>')
    p.append(f'<path d="M{f(x+d*22*k)},{f(y-44*k)} L{f(x+d*34*k)},{f(y-70*k)}" stroke="{c}" stroke-width="{f(12*k)}" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="{f(x+d*40*k)}" cy="{f(y-70*k)}" rx="{f(11*k)}" ry="{f(6*k)}" fill="{c}" transform="rotate({d*25} {f(x+d*40*k)} {f(y-70*k)})"/>')
    p.append(f'<path d="M{f(x+d*24*k)},{f(y-50*k)} Q{f(x+d*26*k)},{f(y-70*k)} {f(x+d*34*k)},{f(y-78*k)}" stroke="#3a2416" stroke-width="{f(4*k)}" fill="none"/>')
    p.append(f'<path d="M{f(x-d*30*k)},{f(y-42*k)} q{f(-d*10*k)},{f(10*k)} {f(-d*6*k)},{f(26*k)}" stroke="#3a2416" stroke-width="{f(4*k)}" fill="none"/>')
    p.append(f'<rect x="{f(x-12*k)}" y="{f(y-54*k)}" width="{f(24*k)}" height="{f(14*k)}" rx="{f(4*k)}" fill="#c0263a"/>')
    p.append(f'<circle cx="{f(x+d*42*k)}" cy="{f(y-72*k)}" r="{f(1.3*k)}" fill="{DARK}"/>')
    return "".join(p)


def sack(x, y, k=1.0, open_=False):
    """Leather sack; (x,y) is the bottom centre."""
    c = "#8b5e34"
    top = (f'<ellipse cx="{f(x)}" cy="{f(y-52*k)}" rx="{f(22*k)}" ry="{f(6*k)}" fill="#5e3d1f"/>' if open_ else
           f'<path d="M{f(x-6*k)},{f(y-50*k)} L{f(x-10*k)},{f(y-62*k)} L{f(x)},{f(y-58*k)} L{f(x+10*k)},{f(y-62*k)} L{f(x+6*k)},{f(y-50*k)} Z" fill="{c}"/>'
           f'<rect x="{f(x-8*k)}" y="{f(y-52*k)}" width="{f(16*k)}" height="{f(4*k)}" fill="#3e2a16"/>')
    body = (f'<path d="M{f(x-22*k)},{f(y-52*k)} Q{f(x-34*k)},{f(y-8*k)} {f(x-14*k)},{f(y)} L{f(x+14*k)},{f(y)} '
            f'Q{f(x+34*k)},{f(y-8*k)} {f(x+22*k)},{f(y-52*k)} Z" fill="{c}"/>'
            f'<path d="M{f(x-18*k)},{f(y-40*k)} q{f(4*k)},{f(4*k)} {f(8*k)},0 m{f(6*k)},{f(12*k)} q{f(4*k)},{f(4*k)} {f(8*k)},0" '
            f'stroke="#5e3d1f" stroke-width="{f(1.4*k)}" fill="none" stroke-dasharray="2 2"/>')
    if not open_:
        body = (f'<path d="M{f(x-6*k)},{f(y-50*k)} Q{f(x-36*k)},{f(y-30*k)} {f(x-18*k)},{f(y)} L{f(x+18*k)},{f(y)} '
                f'Q{f(x+36*k)},{f(y-30*k)} {f(x+6*k)},{f(y-50*k)} Z" fill="{c}"/>'
                f'<path d="M{f(x-14*k)},{f(y-24*k)} q{f(6*k)},{f(5*k)} {f(12*k)},0" stroke="#5e3d1f" stroke-width="{f(1.4*k)}" '
                f'fill="none" stroke-dasharray="2 2"/>')
    return body + top


def river(y=200, color="#5aa9d6", color2="#7cc3e6"):
    waves = "".join(f'<path d="M{x},{y+14+r*14} q10,-5 20,0 t20,0" stroke="#ffffff99" stroke-width="2" fill="none"/>'
                    for r in range(4) for x in range(10 + (r % 2) * 25, 400, 70))
    return (f'<path d="M0,{y} Q100,{y-8} 200,{y} T400,{y} L400,{H} L0,{H} Z" fill="{color}"/>'
            f'<path d="M0,{y+6} Q100,{y-2} 200,{y+6} T400,{y+6}" stroke="{color2}" stroke-width="4" fill="none"/>' + waves)


def notes(x, y, n=3, color="#7b4fb3"):
    out = []
    for i in range(n):
        nx, ny = x + i * 22, y - i * 14 - (i % 2) * 6
        out.append(f'<ellipse cx="{nx}" cy="{ny}" rx="5" ry="4" fill="{color}" transform="rotate(-20 {nx} {ny})"/>'
                   f'<path d="M{nx+4},{ny-1} L{nx+4},{ny-20} q6,2 9,8" stroke="{color}" stroke-width="2" fill="none"/>')
    return "".join(out)


def heart(x, y, s=1.0, c="#f06d8c"):
    return (f'<path d="M{f(x)},{f(y+6*s)} C{f(x-12*s)},{f(y-4*s)} {f(x-6*s)},{f(y-14*s)} {f(x)},{f(y-6*s)} '
            f'C{f(x+6*s)},{f(y-14*s)} {f(x+12*s)},{f(y-4*s)} {f(x)},{f(y+6*s)} Z" fill="{c}"/>')


