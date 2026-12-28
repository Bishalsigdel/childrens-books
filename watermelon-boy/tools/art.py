"""Draws the SVG illustrations for "The Watermelon Boy".

Run: python3 art.py  (writes ../img/*.svg)
These are stand-in pictures. Pictures added to build.py PICTURES replace them.
"""
import math
import os
import random

from artlib import (DARK, GOLD, H, W, f, flowers, hills, house, lin, moon, person, pine, rad,
                    river, stars, sun, svg, tree)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img")

GRANDPA = dict(shirt="#7a6a52", pants="#4f4536", hair="#d8d3cb", beard="#ece8e0")
GRANDMA = dict(shirt="#b84a3c", dress=True, longhair=True, hair="#bdb6ac")
TARBUJ = dict(shirt="#3f9a4a", pants="#2c5a3c")
MESSENGER = dict(shirt="#9a8a6a", pants="#6a5c44", turban="#d9c9a0", beard="#3a2a20")
VILLAGER = dict(shirt="#c98b2b", pants="#7a5420")
OGRE_SKIN = "#7bb35a"


# ---------------------------------------------------------------- props
def watermelon(x, y, r=20, open_=False, glow=False):
    p = []
    if glow:
        p.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r*2.4)}" fill="url(#glow)"/>')
    if not open_:
        p.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r*1.25)}" ry="{f(r)}" fill="#3f8f3a"/>')
        for i in range(-2, 3):
            p.append(f'<path d="M{f(x+i*r*0.4)},{f(y-r*0.98)} Q{f(x+i*r*0.62)},{f(y)} {f(x+i*r*0.4)},{f(y+r*0.98)}" '
                     f'stroke="#1f5e22" stroke-width="{f(r*0.16)}" fill="none"/>')
        p.append(f'<ellipse cx="{f(x-r*0.45)}" cy="{f(y-r*0.45)}" rx="{f(r*0.35)}" ry="{f(r*0.18)}" fill="#ffffff33"/>')
        return "".join(p)
    for s in (-1, 1):
        cx = x + s * r * 0.9
        p.append(f'<path d="M{f(cx-r)},{f(y)} A{f(r)},{f(r)} 0 0 0 {f(cx+r)},{f(y)} Z" fill="#3f8f3a"/>')
        p.append(f'<path d="M{f(cx-r*0.86)},{f(y)} A{f(r*0.86)},{f(r*0.86)} 0 0 0 {f(cx+r*0.86)},{f(y)} Z" fill="#f2f0c8"/>')
        p.append(f'<path d="M{f(cx-r*0.78)},{f(y)} A{f(r*0.78)},{f(r*0.78)} 0 0 0 {f(cx+r*0.78)},{f(y)} Z" fill="#e8434f"/>')
        for i in range(5):
            a = math.pi * (0.2 + i * 0.15)
            p.append(f'<ellipse cx="{f(cx+math.cos(a)*r*0.45)}" cy="{f(y+math.sin(a)*r*0.45)}" rx="{f(r*0.05)}" ry="{f(r*0.08)}" fill="{DARK}"/>')
    return "".join(p)


def box(x, y, w=60, h=34, open_=False):
    """(x,y) is bottom centre."""
    p = [f'<rect x="{f(x-w/2)}" y="{f(y-h)}" width="{f(w)}" height="{f(h)}" rx="3" fill="#a8703f"/>']
    for i in range(3):
        lx = x - w / 2 + 10 + i * (w - 20) / 2
        p.append(f'<path d="M{f(lx-4)},{f(y-h/2)} q4,-8 8,0 q-4,8 -8,0" fill="#4f9a4a"/>')
        p.append(f'<circle cx="{f(lx+6)}" cy="{f(y-h/2-6)}" r="2" fill="#e2413b"/>')
    if open_:
        p.append(f'<path d="M{f(x-w/2)},{f(y-h)} L{f(x-w/2-8)},{f(y-h-22)} L{f(x+w/2-8)},{f(y-h-22)} L{f(x+w/2)},{f(y-h)} Z" fill="#8a5a36"/>')
    else:
        p.append(f'<rect x="{f(x-w/2-3)}" y="{f(y-h-8)}" width="{f(w+6)}" height="10" rx="3" fill="#8a5a36"/>')
        p.append(f'<rect x="{f(x-2)}" y="{f(y-h-8)}" width="4" height="{f(h+8)}" fill="{GOLD}"/>')
        p.append(f'<path d="M{f(x)},{f(y-h-8)} q-8,-8 -10,0 q2,5 10,0 q8,-8 10,0 q-2,5 -10,0" fill="none" stroke="{GOLD}" stroke-width="2.5"/>')
    return "".join(p)


def baby(x, y, k=1.0):
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(13*k)}" ry="{f(9*k)}" fill="#fff6ea"/>'
            f'<circle cx="{f(x)}" cy="{f(y-13*k)}" r="{f(9*k)}" fill="#e8b48a"/>'
            f'<path d="M{f(x-9*k)},{f(y-14*k)} Q{f(x)},{f(y-27*k)} {f(x+9*k)},{f(y-14*k)} Q{f(x)},{f(y-19*k)} {f(x-9*k)},{f(y-14*k)} Z" fill="#2b1d14"/>'
            f'<circle cx="{f(x-3*k)}" cy="{f(y-13*k)}" r="{f(1.3*k)}" fill="{DARK}"/>'
            f'<circle cx="{f(x+3*k)}" cy="{f(y-13*k)}" r="{f(1.3*k)}" fill="{DARK}"/>'
            f'<path d="M{f(x-3*k)},{f(y-9*k)} Q{f(x)},{f(y-6*k)} {f(x+3*k)},{f(y-9*k)}" stroke="#8a3b2c" stroke-width="{f(1.2*k)}" fill="none"/>'
            f'<circle cx="{f(x-6*k)}" cy="{f(y-10*k)}" r="{f(1.8*k)}" fill="#f07c7c" opacity=".5"/>'
            f'<circle cx="{f(x+6*k)}" cy="{f(y-10*k)}" r="{f(1.8*k)}" fill="#f07c7c" opacity=".5"/>'
            f'<circle cx="{f(x-13*k)}" cy="{f(y-4*k)}" r="{f(3*k)}" fill="#e8b48a"/>'
            f'<circle cx="{f(x+13*k)}" cy="{f(y-4*k)}" r="{f(3*k)}" fill="#e8b48a"/>')


def rope(x, y, k=1.0):
    return "".join(f'<ellipse cx="{f(x)}" cy="{f(y-i*2.5*k)}" rx="{f((10-i)*k)}" ry="{f((5-i*0.3)*k)}" fill="none" '
                   f'stroke="#b08a4a" stroke-width="{f(2.4*k)}"/>' for i in range(4))


def stick(x1, y1, x2, y2):
    return f'<path d="M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}" stroke="#5a3a22" stroke-width="3.5" stroke-linecap="round"/>'


def woodpile(x, y, k=1.0):
    p = []
    for row, n in enumerate((4, 3, 2)):
        for i in range(n):
            cx = x + (i - (n - 1) / 2) * 11 * k
            cy = y - 5 * k - row * 9 * k
            p.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(5*k)}" fill="#a8703f" stroke="#6b4426" stroke-width="{f(1.2*k)}"/>'
                     f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(2*k)}" fill="#d9b48a"/>')
    return "".join(p)


def campfire(x, y, k=1.0):
    return (f'<circle cx="{f(x)}" cy="{f(y-14*k)}" r="{f(60*k)}" fill="url(#fireglow)"/>'
            f'<path d="M{f(x-18*k)},{f(y)} L{f(x+18*k)},{f(y-8*k)} M{f(x+18*k)},{f(y)} L{f(x-18*k)},{f(y-8*k)}" stroke="#6b4426" stroke-width="{f(5*k)}" stroke-linecap="round"/>'
            f'<path d="M{f(x-12*k)},{f(y-4*k)} Q{f(x-14*k)},{f(y-24*k)} {f(x)},{f(y-40*k)} Q{f(x+14*k)},{f(y-24*k)} {f(x+12*k)},{f(y-4*k)} Z" fill="#f28c28"/>'
            f'<path d="M{f(x-6*k)},{f(y-4*k)} Q{f(x-7*k)},{f(y-16*k)} {f(x)},{f(y-26*k)} Q{f(x+7*k)},{f(y-16*k)} {f(x+6*k)},{f(y-4*k)} Z" fill="#ffd34d"/>')


def chilli(x, y, k=1.0, a=0):
    return (f'<g transform="rotate({a} {f(x)} {f(y)})"><path d="M{f(x)},{f(y)} q{f(10*k)},{f(2*k)} {f(16*k)},{f(12*k)} '
            f'q{f(-10*k)},{f(-4*k)} {f(-16*k)},{f(-8*k)} Z" fill="#d62828"/>'
            f'<path d="M{f(x)},{f(y+1*k)} l{f(-4*k)},{f(-3*k)}" stroke="#3f8f3a" stroke-width="{f(2*k)}"/></g>')


# ---------------------------------------------------------------- animals and friends
def eye(x, y, r=1.6):
    return (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{DARK}"/>'
            f'<circle cx="{f(x+r*0.35)}" cy="{f(y-r*0.35)}" r="{f(r*0.35)}" fill="#fff"/>')


def crow(x, y, k=1.0, d=1, fly=False):
    c, c2 = "#26262e", "#3c3c48"
    p = [f'<path d="M{f(x-d*10*k)},{f(y)} L{f(x-d*22*k)},{f(y+2*k)} L{f(x-d*20*k)},{f(y+7*k)} Z" fill="{c}"/>',
         f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(12*k)}" ry="{f(8*k)}" fill="{c}"/>']
    if fly:
        p.append(f'<path d="M{f(x-4*k)},{f(y-3*k)} Q{f(x-10*k)},{f(y-24*k)} {f(x-24*k)},{f(y-26*k)} Q{f(x-12*k)},{f(y-10*k)} {f(x+4*k)},{f(y-2*k)} Z" fill="{c2}"/>')
    else:
        p.append(f'<ellipse cx="{f(x-d*2*k)}" cy="{f(y-1*k)}" rx="{f(8*k)}" ry="{f(5*k)}" fill="{c2}"/>')
        for lx in (-3, 3):
            p.append(f'<path d="M{f(x+lx*k)},{f(y+7*k)} l0,{f(6*k)}" stroke="#e3a43a" stroke-width="{f(1.5*k)}"/>')
    p.append(f'<circle cx="{f(x+d*10*k)}" cy="{f(y-6*k)}" r="{f(6.5*k)}" fill="{c}"/>')
    p.append(f'<path d="M{f(x+d*15*k)},{f(y-8*k)} L{f(x+d*24*k)},{f(y-5*k)} L{f(x+d*15*k)},{f(y-3*k)} Z" fill="#4a4a52"/>')
    p.append(f'<circle cx="{f(x+d*12*k)}" cy="{f(y-7.5*k)}" r="{f(1.8*k)}" fill="#fff"/><circle cx="{f(x+d*12.4*k)}" cy="{f(y-7.5*k)}" r="{f(1*k)}" fill="{DARK}"/>')
    return "".join(p)


def fox(x, y, k=1.0, d=1, sit=False):
    c = "#e07a2e"
    p = []
    # tail
    p.append(f'<path d="M{f(x-d*16*k)},{f(y-16*k)} Q{f(x-d*40*k)},{f(y-20*k)} {f(x-d*38*k)},{f(y-40*k)} '
             f'Q{f(x-d*26*k)},{f(y-26*k)} {f(x-d*12*k)},{f(y-22*k)} Z" fill="{c}"/>')
    p.append(f'<circle cx="{f(x-d*37*k)}" cy="{f(y-37*k)}" r="{f(5*k)}" fill="#fff"/>')
    for lx in (-12, -6, 8, 14):
        p.append(f'<path d="M{f(x+d*lx*k)},{f(y-14*k)} L{f(x+d*lx*k)},{f(y)}" stroke="#3a2a20" stroke-width="{f(3.4*k)}" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="{f(x)}" cy="{f(y-18*k)}" rx="{f(18*k)}" ry="{f(9*k)}" fill="{c}"/>')
    p.append(f'<ellipse cx="{f(x+d*4*k)}" cy="{f(y-14*k)}" rx="{f(9*k)}" ry="{f(4*k)}" fill="#fbe9d6"/>')
    hx, hy = x + d * 20 * k, y - 28 * k
    p.append(f'<path d="M{f(hx-d*8*k)},{f(hy-6*k)} L{f(hx-d*6*k)},{f(hy-18*k)} L{f(hx)},{f(hy-8*k)} Z" fill="{c}"/>')
    p.append(f'<path d="M{f(hx+d*2*k)},{f(hy-8*k)} L{f(hx+d*6*k)},{f(hy-19*k)} L{f(hx+d*9*k)},{f(hy-5*k)} Z" fill="{c}"/>')
    p.append(f'<path d="M{f(hx-d*10*k)},{f(hy)} Q{f(hx)},{f(hy-12*k)} {f(hx+d*8*k)},{f(hy-4*k)} L{f(hx+d*18*k)},{f(hy+3*k)} '
             f'Q{f(hx+d*4*k)},{f(hy+10*k)} {f(hx-d*10*k)},{f(hy)} Z" fill="{c}"/>')
    p.append(f'<path d="M{f(hx-d*2*k)},{f(hy+3*k)} L{f(hx+d*18*k)},{f(hy+3*k)} Q{f(hx+d*4*k)},{f(hy+10*k)} {f(hx-d*2*k)},{f(hy+3*k)} Z" fill="#fbe9d6"/>')
    p.append(f'<circle cx="{f(hx+d*18*k)}" cy="{f(hy+2.5*k)}" r="{f(2*k)}" fill="{DARK}"/>')
    p.append(eye(hx + d * 3 * k, hy - 3 * k, 1.7 * k))
    return "".join(p)


def tiger(x, y, k=1.0, d=1, paw=False):
    c = "#f08a24"
    p = []
    p.append(f'<path d="M{f(x-d*32*k)},{f(y-30*k)} Q{f(x-d*52*k)},{f(y-34*k)} {f(x-d*50*k)},{f(y-60*k)}" stroke="{c}" '
             f'stroke-width="{f(5*k)}" fill="none" stroke-linecap="round"/>')
    for lx in (-24, -14, 14, 24):
        if paw and lx == 24:
            continue
        p.append(f'<rect x="{f(x+d*lx*k-5*k)}" y="{f(y-30*k)}" width="{f(10*k)}" height="{f(30*k)}" rx="{f(4*k)}" fill="{c}"/>')
    p.append(f'<ellipse cx="{f(x)}" cy="{f(y-36*k)}" rx="{f(36*k)}" ry="{f(17*k)}" fill="{c}"/>')
    p.append(f'<ellipse cx="{f(x)}" cy="{f(y-28*k)}" rx="{f(24*k)}" ry="{f(7*k)}" fill="#fff3e0"/>')
    for i in range(6):
        sx = x - 24 * k + i * 9 * k
        p.append(f'<path d="M{f(sx)},{f(y-52*k)} q{f(3*k)},{f(8*k)} {f(-1*k)},{f(14*k)}" stroke="{DARK}" stroke-width="{f(3*k)}" fill="none" stroke-linecap="round"/>')
    hx, hy = x + d * 36 * k, y - 50 * k
    if paw:
        p.append(f'<path d="M{f(x+d*26*k)},{f(y-30*k)} Q{f(x+d*40*k)},{f(y-24*k)} {f(x+d*52*k)},{f(y-20*k)}" stroke="{c}" stroke-width="{f(10*k)}" stroke-linecap="round" fill="none"/>')
        p.append(f'<circle cx="{f(x+d*54*k)}" cy="{f(y-20*k)}" r="{f(7*k)}" fill="#fff3e0"/>')
        p.append(f'<path d="M{f(x+d*54*k)},{f(y-22*k)} l{f(d*8*k)},{f(-10*k)}" stroke="#5a3a22" stroke-width="{f(2*k)}"/>')
    for s in (-1, 1):
        p.append(f'<circle cx="{f(hx+s*12*k)}" cy="{f(hy-14*k)}" r="{f(6*k)}" fill="{c}"/><circle cx="{f(hx+s*12*k)}" cy="{f(hy-14*k)}" r="{f(3*k)}" fill="#fff3e0"/>')
    p.append(f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(18*k)}" fill="{c}"/>')
    for s in (-1, 1):
        p.append(f'<path d="M{f(hx+s*17*k)},{f(hy-2*k)} l{f(-s*7*k)},{f(1*k)} M{f(hx+s*17*k)},{f(hy+5*k)} l{f(-s*7*k)},{f(-1*k)}" stroke="{DARK}" stroke-width="{f(2.4*k)}" stroke-linecap="round"/>')
    p.append(f'<path d="M{f(hx-4*k)},{f(hy-17*k)} l{f(2*k)},{f(7*k)} M{f(hx+4*k)},{f(hy-17*k)} l{f(-2*k)},{f(7*k)} M{f(hx)},{f(hy-18*k)} l0,{f(8*k)}" stroke="{DARK}" stroke-width="{f(2.2*k)}" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="{f(hx)}" cy="{f(hy+8*k)}" rx="{f(11*k)}" ry="{f(8*k)}" fill="#fff3e0"/>')
    p.append(eye(hx - 7 * k, hy - 3 * k, 2.2 * k) + eye(hx + 7 * k, hy - 3 * k, 2.2 * k))
    p.append(f'<path d="M{f(hx-3*k)},{f(hy+3*k)} L{f(hx+3*k)},{f(hy+3*k)} L{f(hx)},{f(hy+6*k)} Z" fill="#d0566a"/>')
    p.append(f'<path d="M{f(hx-5*k)},{f(hy+9*k)} Q{f(hx)},{f(hy+13*k)} {f(hx+5*k)},{f(hy+9*k)}" stroke="{DARK}" stroke-width="{f(1.4*k)}" fill="none"/>')
    return "".join(p)


def eagle(x, y, k=1.0, d=1, fly=True):
    c, c2 = "#7a4e2a", "#5e3a1e"
    p = []
    if fly:
        for s in (-1, 1):
            p.append(f'<path d="M{f(x)},{f(y)} Q{f(x+s*20*k)},{f(y-26*k)} {f(x+s*56*k)},{f(y-20*k)} '
                     f'L{f(x+s*48*k)},{f(y-12*k)} L{f(x+s*52*k)},{f(y-6*k)} L{f(x+s*42*k)},{f(y-2*k)} L{f(x+s*44*k)},{f(y+4*k)} '
                     f'Q{f(x+s*20*k)},{f(y+4*k)} {f(x)},{f(y+8*k)} Z" fill="{c2 if s < 0 else c}"/>')
    p.append(f'<path d="M{f(x-7*k)},{f(y+14*k)} L{f(x)},{f(y+28*k)} L{f(x+7*k)},{f(y+14*k)} Z" fill="#f3efe8"/>')
    p.append(f'<ellipse cx="{f(x)}" cy="{f(y+4*k)}" rx="{f(10*k)}" ry="{f(14*k)}" fill="{c}"/>')
    if not fly:
        p.append(f'<ellipse cx="{f(x-d*4*k)}" cy="{f(y+6*k)}" rx="{f(8*k)}" ry="{f(12*k)}" fill="{c2}"/>')
    hx, hy = x + d * 3 * k, y - 12 * k
    p.append(f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(8*k)}" fill="#f3efe8"/>')
    p.append(f'<path d="M{f(hx+d*6*k)},{f(hy-2*k)} Q{f(hx+d*14*k)},{f(hy)} {f(hx+d*10*k)},{f(hy+6*k)} L{f(hx+d*5*k)},{f(hy+3*k)} Z" fill="#f2b33d"/>')
    p.append(eye(hx + d * 3 * k, hy - 2 * k, 1.5 * k))
    return "".join(p)


def walking_tree(x, y, k=1.0, leaf="#4f9a4a", dry=False, mood="happy"):
    trunk = "#7a5236"
    leaf = "#a08a4a" if dry else leaf
    p = []
    # roots as legs
    for s in (-1, 1):
        p.append(f'<path d="M{f(x+s*8*k)},{f(y-20*k)} Q{f(x+s*16*k)},{f(y-6*k)} {f(x+s*26*k)},{f(y)}" stroke="{trunk}" stroke-width="{f(7*k)}" fill="none" stroke-linecap="round"/>')
        p.append(f'<path d="M{f(x+s*4*k)},{f(y-18*k)} Q{f(x+s*6*k)},{f(y-4*k)} {f(x+s*12*k)},{f(y+1*k)}" stroke="{trunk}" stroke-width="{f(5*k)}" fill="none" stroke-linecap="round"/>')
    p.append(f'<path d="M{f(x-16*k)},{f(y-16*k)} L{f(x-12*k)},{f(y-90*k)} L{f(x+12*k)},{f(y-90*k)} L{f(x+16*k)},{f(y-16*k)} Z" fill="{trunk}"/>')
    # branch arms
    for s in (-1, 1):
        p.append(f'<path d="M{f(x+s*12*k)},{f(y-62*k)} Q{f(x+s*34*k)},{f(y-62*k)} {f(x+s*42*k)},{f(y-84*k)}" stroke="{trunk}" stroke-width="{f(6*k)}" fill="none" stroke-linecap="round"/>')
    for dx, dy, r in ((0, -120, 36), (-34, -104, 26), (34, -104, 26), (-18, -140, 24), (20, -138, 24), (-46, -88, 16), (46, -88, 16)):
        p.append(f'<circle cx="{f(x+dx*k)}" cy="{f(y+dy*k)}" r="{f(r*k)}" fill="{leaf}"/>')
    p.append(f'<circle cx="{f(x-10*k)}" cy="{f(y-132*k)}" r="{f(12*k)}" fill="#ffffff22"/>')
    # face
    for s in (-1, 1):
        p.append(f'<ellipse cx="{f(x+s*6*k)}" cy="{f(y-54*k)}" rx="{f(3*k)}" ry="{f(3.6*k)}" fill="#fff6ea"/>')
        p.append(f'<circle cx="{f(x+s*6*k)}" cy="{f(y-53.5*k)}" r="{f(1.8*k)}" fill="{DARK}"/>')
        p.append(f'<path d="M{f(x+s*2*k)},{f(y-60*k)} L{f(x+s*10*k)},{f(y-61*k)}" stroke="#4a3020" stroke-width="{f(2*k)}" stroke-linecap="round"/>')
    if mood == "happy":
        p.append(f'<path d="M{f(x-6*k)},{f(y-44*k)} Q{f(x)},{f(y-38*k)} {f(x+6*k)},{f(y-44*k)}" stroke="#4a3020" stroke-width="{f(2*k)}" fill="none" stroke-linecap="round"/>')
    else:
        p.append(f'<path d="M{f(x-5*k)},{f(y-41*k)} Q{f(x)},{f(y-45*k)} {f(x+5*k)},{f(y-41*k)}" stroke="#4a3020" stroke-width="{f(2*k)}" fill="none" stroke-linecap="round"/>')
    for i in range(4):
        p.append(f'<path d="M{f(x-10*k+i*6*k)},{f(y-30*k)} q{f(2*k)},{f(-8*k)} 0,{f(-14*k)}" stroke="#5e3e28" stroke-width="{f(1.2*k)}" fill="none"/>')
    return "".join(p)


def ogre(x, y, k=1.0, mood="angry", arms="down", red=False, club=True):
    skin = "#d9503c" if red else OGRE_SKIN
    p = []
    if club and arms == "down":
        p.append(f'<path d="M{f(x+20*k)},{f(y-34*k)} L{f(x+36*k)},{f(y-2*k)}" stroke="#6b4426" stroke-width="{f(9*k)}" stroke-linecap="round"/>')
    p.append(person(x, y, k, shirt="#6b4a2e", pants="#5a3a22", skin=skin, hair="#2f3a1e", arms=arms, mood=mood))
    hx, hy = x, y - 76 * k
    for s in (-1, 1):
        p.append(f'<path d="M{f(hx+s*8*k)},{f(hy-11*k)} Q{f(hx+s*14*k)},{f(hy-22*k)} {f(hx+s*10*k)},{f(hy-27*k)} Q{f(hx+s*8*k)},{f(hy-18*k)} {f(hx+s*4*k)},{f(hy-12*k)} Z" fill="#f3e4c0"/>')
        p.append(f'<path d="M{f(hx+s*4*k)},{f(hy+8*k)} L{f(hx+s*5.5*k)},{f(hy+3*k)} L{f(hx+s*7*k)},{f(hy+8*k)} Z" fill="#fff6dc"/>')
    return "".join(p)


def bush(x, y, k=1.0, color="#5a8f3a"):
    return "".join(f'<circle cx="{f(x+dx*k)}" cy="{f(y+dy*k)}" r="{f(r*k)}" fill="{color}"/>'
                   for dx, dy, r in ((-16, -10, 14), (0, -18, 16), (16, -10, 14), (0, -6, 14)))


def cliff(x0, x1, top, color="#9c8f84", shade="#857a70"):
    return (f'<path d="M{x0},{H} L{x0},{top+20} Q{x0+10},{top} {(x0+x1)/2},{top-4} Q{x1-10},{top} {x1},{top+16} L{x1},{H} Z" fill="{color}"/>'
            + "".join(f'<path d="M{f(x0+15+i*(x1-x0-30)/4)},{f(top+30+i*20)} l18,-6" stroke="{shade}" stroke-width="3" stroke-linecap="round"/>' for i in range(5)))


def forest_bg(seed=1, y=200, color="#2f6d43"):
    rnd = random.Random(seed)
    return "".join(pine(rnd.uniform(0, 400), y - rnd.uniform(0, 20), rnd.uniform(0.8, 1.4), color) for _ in range(12))


GLOW = rad("glow", "#fff6b0", "#fff6b0", 0.9) + rad("fireglow", "#ffb347", "#ffb347", 0.55)


def day_sky(top="#bfe3f5", bottom="#fdf3e1"):
    return lin("sky", top, bottom) + GLOW


def night_sky():
    return lin("sky", "#141b3a", "#2c3a6a") + GLOW


def bg():
    return f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'


# ---------------------------------------------------------------- scenes
def cover():
    b = (bg() + sun(60, 50, 20) + hills("#7fbf5a", 210, "#9dd472")
         + walking_tree(300, 222, 0.95)
         + eagle(110, 70, 0.9, d=1)
         + tiger(306, 246, 0.85, d=-1)
         + person(196, 240, 1.35, arms="up", **TARBUJ)
         + crow(220, 104, 0.8, d=1)
         + fox(108, 246, 0.95, d=1)
         + watermelon(160, 236, 13)
         + flowers(16, 4, 230, 255))
    return svg(b, day_sky())


def s01_home():
    b = (bg() + forest_bg(2, 200) + hills("#7fbf5a", 214, "#94cf6a")
         + house(110, 214, 1.4, wall="#c9a073", roof="#8a5a36")
         + woodpile(200, 224, 1.0)
         + person(250, 236, 1.2, arms="down", **GRANDPA) + stick(266, 232, 272, 160)
         + person(300, 236, 1.15, arms="hold", **GRANDMA)
         + flowers(10, 3, 228, 252))
    return svg(b, day_sky())


def s02_box():
    b = (bg() + sun(340, 40, 16) + forest_bg(3, 170, "#3f7d4f")
         + f'<rect y="170" width="400" height="30" fill="#8fc96a"/>'
         + river(196)
         + f'<ellipse cx="80" cy="200" rx="34" ry="10" fill="#a9a29a"/>'
         + person(70, 200, 1.0, arms="fwd", d=1, **GRANDMA)
         + f'<rect x="86" y="182" width="22" height="10" rx="3" fill="#e6d8c0"/>'
         + person(300, 236, 1.1, arms="reach", d=-1, **GRANDPA) + stick(266, 176, 226, 222)
         + box(210, 234, 54, 28))
    return svg(b, day_sky())


def s03_baby():
    b = (f'<rect width="{W}" height="{H}" fill="#f1d9b8"/><rect y="200" width="{W}" height="60" fill="#b98a5c"/>'
         + f'<rect x="20" y="40" width="70" height="60" rx="6" fill="#8a5a36"/><rect x="26" y="46" width="58" height="48" fill="#bfe3f5"/>'
         + box(200, 212, 110, 34, open_=True)
         + watermelon(200, 176, 28, open_=True, glow=True)
         + baby(200, 172, 1.2)
         + person(108, 236, 1.2, arms="fwd", d=1, mood="open", **GRANDPA)
         + person(300, 236, 1.15, arms="up", mood="happy", **GRANDMA))
    return svg(b, f'{GLOW}')


def s04_growing():
    b = (bg() + forest_bg(4, 196) + hills("#7fbf5a", 214, "#94cf6a")
         + house(330, 212, 1.2, wall="#c9a073", roof="#8a5a36")
         + f'<g transform="rotate(-8 170 150)"><rect x="40" y="140" width="250" height="20" rx="10" fill="#8a5a36"/>'
           f'<circle cx="290" cy="150" r="10" fill="#d9b48a" stroke="#6b4426" stroke-width="2"/></g>'
         + person(170, 238, 1.3, arms="up", **TARBUJ)
         + person(330, 240, 0.9, arms="up", mood="open", **GRANDPA)
         + person(370, 240, 0.85, arms="hold", **GRANDMA))
    return svg(b, day_sky())


def s05_messenger():
    b = (bg() + forest_bg(5, 196, "#2f5d43") + hills("#6aa94e", 214, "#7fbf5a")
         + house(90, 214, 1.5, wall="#c9a073", roof="#8a5a36")
         + person(180, 236, 1.1, arms="hold", mood="sad", **GRANDMA)
         + person(220, 236, 1.15, arms="down", mood="sad", **GRANDPA)
         + person(270, 236, 1.25, arms="down", mood="happy", **TARBUJ)
         + person(340, 236, 1.15, arms="point", d=-1, mood="sad", **MESSENGER))
    return svg(b, day_sky("#f6c58f", "#fde7c8"))


def s06_departure():
    b = (bg() + sun(330, 60, 18, "#ffcf66") + hills("#86c460", 200, "#9dd472")
         + f'<path d="M170,260 Q220,220 300,200 Q340,192 400,196 L400,206 Q330,206 300,214 Q240,232 230,260 Z" fill="#d9b88a"/>'
         + house(70, 214, 1.3, wall="#c9a073", roof="#8a5a36")
         + person(120, 236, 1.0, arms="up", **GRANDPA)
         + person(150, 236, 0.95, arms="up", **GRANDMA)
         + person(270, 226, 1.25, arms="up", d=-1, **TARBUJ)
         + rope(262, 186, 1.0) + stick(298, 222, 304, 150)
         + f'<ellipse cx="282" cy="196" rx="8" ry="6" fill="#c98b2b"/>')
    return svg(b, day_sky("#ffd9a8", "#fff3dc"))


def s07_crow():
    net = "".join(f'<path d="M{200+i*12},70 L{180+i*12},150" stroke="#e6d8c0" stroke-width="1.5"/>' for i in range(8)) + \
          "".join(f'<path d="M180,{80+i*12} L300,{80+i*12}" stroke="#e6d8c0" stroke-width="1.5"/>' for i in range(7))
    b = (bg() + forest_bg(7, 200) + hills("#7fbf5a", 220, "#94cf6a")
         + bush(250, 180, 3.0, "#4f7f35")
         + "".join(f'<path d="M{200+i*20},{100+(i%3)*20} l6,-4" stroke="#3a2a20" stroke-width="2"/>' for i in range(6))
         + crow(245, 114, 1.4, d=-1, fly=True)
         + f'<g opacity=".8">{net}</g>'
         + person(140, 240, 1.3, arms="reach", d=1, **TARBUJ))
    return svg(b, day_sky())


def s08_fox():
    b = (bg() + sun(60, 40, 16) + forest_bg(8, 150)
         + f'<rect y="140" width="400" height="120" fill="#8fc96a"/>'
         + f'<path d="M150,160 L250,160 L240,250 L160,250 Z" fill="#6b4a2e"/><path d="M160,250 L240,250 L236,240 L164,240 Z" fill="#4a3020"/>'
         + f'<path d="M206,160 Q204,200 208,232" stroke="#b08a4a" stroke-width="3" fill="none"/>'
         + fox(196, 250, 1.0, d=1)
         + person(300, 166, 1.2, arms="reach", d=-1, **TARBUJ)
         + crow(330, 60, 0.8, d=-1, fly=True)
         + flowers(12, 8, 150, 250, 260, 395))
    return svg(b, day_sky())


def s09_tiger():
    b = (f'<rect width="{W}" height="{H}" fill="url(#sky)"/>' + moon(340, 40, 14, "#1d2c4a") + stars(16, 9, 90)
         + forest_bg(9, 200, "#1f3f2f") + f'<rect y="200" width="400" height="60" fill="#3f6a3a"/>'
         + tiger(160, 240, 1.4, d=1, paw=True)
         + person(300, 240, 1.2, arms="reach", d=-1, **TARBUJ)
         + fox(360, 248, 0.6, d=-1) + crow(318, 144, 0.6, d=-1))
    return svg(b, lin("sky", "#1d2c4a", "#3e5a7a"))


def s10_eagle():
    b = (bg() + hills("#7fbf5a", 240, "#94cf6a")
         + cliff(20, 220, 40)
         + f'<rect x="150" y="80" width="80" height="10" rx="4" fill="#857a70"/>'
         + f'<path d="M180,78 Q195,90 214,78 Z" fill="#8a6237"/><circle cx="190" cy="76" r="5" fill="#e6d8c0"/><circle cx="204" cy="76" r="5" fill="#e6d8c0"/>'
         + f'<path d="M200,40 L200,230" stroke="#b08a4a" stroke-width="3"/>'
         + person(214, 190, 1.0, arms="up", **TARBUJ)
         + eagle(310, 70, 1.4, d=-1)
         + tiger(250, 256, 0.7, d=-1)
         + fox(340, 250, 0.7, d=-1))
    return svg(b, day_sky())


def s11_tree():
    b = (bg() + sun(340, 40, 20, "#ffbf3a")
         + f'<path d="M0,190 Q120,170 240,190 T400,186 L400,260 L0,260 Z" fill="#c9a86a"/>'
         + "".join(f'<path d="M{x},{y} l8,6 l-4,8" stroke="#a5884f" stroke-width="2" fill="none"/>' for x, y in ((40, 220), (330, 210), (90, 240), (360, 246)))
         + f'<path d="M0,214 Q80,226 150,236" stroke="#5aa9d6" stroke-width="7" fill="none" stroke-linecap="round"/>'
         + walking_tree(200, 246, 1.25, dry=False)
         + person(90, 244, 1.1, arms="up", **TARBUJ)
         + tiger(320, 252, 0.75, d=-1) + fox(40, 252, 0.6, d=1)
         + eagle(330, 80, 0.8, d=-1) + crow(70, 120, 0.7, fly=True))
    return svg(b, day_sky("#f7dca0", "#fdf0d0"))


def s12_plan():
    b = (bg() + moon(60, 40, 14, "#141b3a") + stars(26, 12, 120)
         + walking_tree(340, 220, 0.9)
         + f'<rect y="200" width="400" height="60" fill="#2f4a30"/>'
         + campfire(200, 236, 1.1)
         + person(130, 240, 1.1, arms="point", d=1, **TARBUJ)
         + fox(260, 244, 0.85, d=-1)
         + tiger(320, 252, 0.7, d=-1)
         + crow(170, 186, 0.7, d=1)
         + eagle(240, 120, 0.7, d=-1, fly=False))
    return svg(b, night_sky())


def s13_shadow():
    shadow = ("<g fill='#11131f' opacity='.85'>"
              "<ellipse cx='250' cy='150' rx='70' ry='26'/>"
              "<path d='M250,140 Q180,60 120,70 Q170,100 210,140 Z'/><path d='M250,140 Q320,60 380,70 Q330,100 290,140 Z'/>"
              "<rect x='238' y='60' width='24' height='80' rx='10'/><circle cx='250' cy='48' r='18'/>"
              "<path d='M236,32 L238,14 L246,26 L250,10 L254,26 L262,14 L264,32 Z'/>"
              "<circle cx='190' cy='90' r='26'/><circle cx='310' cy='90' r='26'/></g>")
    b = (bg() + stars(20, 13, 60)
         + cliff(110, 400, 0, "#d6cdbf", "#c2b8aa") + shadow
         + f'<rect y="210" width="400" height="50" fill="#2f3a2a"/>'
         + campfire(250, 238, 1.1)
         + ogre(60, 246, 0.9, mood="cry", arms="up", club=False))
    return svg(b, night_sky())


def s14_feast():
    melons = "".join(watermelon(x, 236, 12) for x in (180, 210, 240, 270))
    b = (bg() + moon(340, 36, 14, "#141b3a") + stars(20, 14, 100)
         + cliff(0, 120, 60, "#5a5560", "#4a4550")
         + f'<path d="M30,260 L30,150 Q60,120 90,150 L90,260 Z" fill="#1a1a22"/>'
         + f'<rect y="214" width="400" height="46" fill="#2f4a30"/>'
         + ogre(110, 250, 1.6, mood="open", arms="up", red=True, club=False)
         + watermelon(158, 104, 11)
         + melons + chilli(300, 220, 1.0, 20) + chilli(320, 230, 1.0, -30) + chilli(150, 226, 0.9, 60)
         + fox(350, 252, 0.8, d=-1)
         + "".join(f'<path d="M{70+i*20},{100-i%2*6} q-6,-10 0,-20" stroke="#ccc" stroke-width="3" fill="none" opacity=".7"/>' for i in range(4)))
    return svg(b, night_sky())


def s15_river():
    rocks = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#857a70"/>' for x, y, r in ((40, 120, 16), (80, 104, 14), (300, 110, 18), (350, 124, 14), (150, 90, 10), (250, 96, 12)))
    b = (bg() + sun(360, 34, 14)
         + f'<path d="M0,90 L400,90 L400,140 L0,140 Z" fill="#3f6fa0"/>'
         + rocks
         + f'<path d="M120,120 Q200,150 280,120 L330,260 L70,260 Z" fill="#5aa9d6"/>'
         + "".join(f'<path d="M{110+i*30},{160+i%2*30} q10,-6 20,0" stroke="#fff" stroke-width="3" fill="none"/>' for i in range(7))
         + f'<path d="M0,190 L70,200 L60,260 L0,260 Z" fill="#7fbf5a"/><path d="M400,190 L330,200 L340,260 L400,260 Z" fill="#7fbf5a"/>'
         + f'<g transform="rotate(-30 200 200)">{ogre(200, 240, 0.9, mood="open", arms="up", club=False)}</g>'
         + eagle(80, 50, 0.8, d=1) + f'<path d="M60,70 L110,40" stroke="#6b4426" stroke-width="6" stroke-linecap="round"/>'
         + person(30, 240, 0.9, arms="up", **VILLAGER) + person(370, 240, 0.9, arms="up", d=-1, shirt="#b84a3c", dress=True, longhair=True))
    return svg(b, day_sky())


def s16_home():
    b = (bg() + sun(60, 40, 16) + forest_bg(16, 190) + hills("#7fbf5a", 210, "#94cf6a")
         + walking_tree(340, 214, 0.85)
         + house(110, 206, 1.2, wall="#c9a073", roof="#8a5a36")
         + ogre(250, 222, 1.3, mood="happy", arms="down", club=False)
         + person(160, 244, 1.0, arms="up", **GRANDPA)
         + person(196, 244, 0.95, arms="up", **GRANDMA)
         + person(84, 246, 1.15, arms="up", **TARBUJ)
         + crow(84, 138, 0.6) + eagle(200, 70, 0.7)
         + fox(30, 252, 0.6, d=1) + tiger(330, 254, 0.7, d=-1)
         + watermelon(240, 244, 10) + watermelon(262, 246, 9)
         + flowers(16, 16, 232, 256))
    return svg(b, day_sky())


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
    print("wrote", len(SCENES), "images")
