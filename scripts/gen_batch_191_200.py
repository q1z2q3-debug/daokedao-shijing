# -*- coding: utf-8 -*-
"""SJ191–SJ200 小雅节南山之什十篇二十图：图一名物，图二义理。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_batch_181_190 import rock, house
from gen_batch_171_180 import (t, p, line, circ, rect, person, foot,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID, LINE_L,
                               fish, mountain, tree, plant, grass, herb,
                               sun, bird, flag, wine, deer, horse_head, ride)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")


def head(title, sub, zh_no, zhuo=False):
    paper = ZPAPER if zhuo else PAPER
    ink = ZINK if zhuo else INK
    mid = ZMID if zhuo else DARK
    border = ZMID if zhuo else LINE_L
    return ['<rect width="760" height="540" fill="%s"/>' % paper,
            '<rect x="10" y="10" width="740" height="520" fill="none" stroke="%s" stroke-width="0.6"/>' % border,
            '<rect x="22" y="28" width="716" height="470" fill="none" stroke="%s" stroke-width="0.8"/>' % border,
            t(38, 62, "小 雅 · 节 南 山 之 什", 9.0, RED, ls=1.0),
            t(380, 72, title, 24.5, ink, "middle", "bold", 1.4),
            t(722, 62, "诗三百五篇 · 之%s" % zh_no, 8.6, mid, "end", ls=1),
            line(38, 100, 722, 100, 0.35, GOLD),
            t(380, 122, sub, 10.2, mid, "middle", ls=1)]


def bfig(title, sub, rows, conclusion, zh_no):
    s = head(title, sub, zh_no, True)
    ys = (190, 260, 330)
    for i, row in enumerate(rows):
        y = ys[i]
        s.append(line(44, y + 22, 716, y + 22, 0.3, ZMID))
        s.append(t(62, y, row[0], 10.4, ZINK, "start", "bold"))
        s.append(t(226, y, row[1], 10.8, ZINK, "start"))
        s.append(t(566, y, row[2], 9.4, ZMID, "start"))
    s.append(line(204, 168, 204, 352, 0.55, RED))
    s.append(line(50, 392, 710, 392, 0.35, GOLD))
    s.append(t(380, 418, conclusion, 11.2, RED, "middle", "bold", 0.6))
    s.append(t(380, 486, "图二 · 义理", 8.6, ZMID, "middle"))
    s.append('<rect x="676" y="492" width="22" height="22" fill="%s" opacity="0.13"/>' % SEAL)
    s.append(t(687, 507, "润", 8.8, SEAL, "middle"))
    return "".join(s)


def panel(x, y, w, h):
    return [rect(x, y, w, h, 0.35, LINE_L),
            line(x+10, y+10, x+18, y+10, 0.22, GOLD),
            line(x+10, y+10, x+10, y+18, 0.22, GOLD)]


def flat(r):
    if isinstance(r, str):
        return [r]
    out = []
    for x in r:
        out += flat(x)
    return out


def mfig(title, sub, items, foot_text, quote, zh_no):
    s = head(title, sub, zh_no)
    xs = (54, 274, 496)
    for i, (fn, cap) in enumerate(items):
        x = xs[i]
        s += panel(x, 150, 210, 260)
        cx = x + 105
        s.append('<g transform="translate(%.1f,305) scale(1.22) translate(-%.1f,-305)">' % (cx, cx))
        s += flat(fn(cx, 305))
        s.append('</g>')
        s.append(t(cx, 426, cap, 7.8, DARK, "middle"))
    s += foot(foot_text, quote)
    return "".join(s)


def water(x, y, w=120, color=LIGHT):
    b = []
    for i in range(3):
        b.append(p(f"M {x-w/2} {y+i*10} Q {x-w/4} {y-6+i*10} {x} {y+i*10} Q {x+w/4} {y+6+i*10} {x+w/2} {y+i*10}", 0.2, color))
    return b


def disc(x, y, r, color=INK, op=1.0):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (x, y, r, color, op)


def P(*a, **k):
    return [p(*a, **k)]


def L(*a, **k):
    return [line(*a, **k)]


def R(*a, **k):
    return [rect(*a, **k)]


def C(*a, **k):
    return [circ(*a, **k)]


def D(*a, **k):
    return [disc(*a, **k)]


def cloud(x, y, s=1.0, rain=0):
    b = [p(f"M {x-55*s} {y} Q {x-40*s} {y-34*s} {x-10*s} {y-24*s} Q {x+8*s} {y-46*s} {x+30*s} {y-24*s} Q {x+58*s} {y-26*s} {x+56*s} {y+2*s} Q {x+26*s} {y+16*s} {x} {y+8*s} Q {x-28*s} {y+16*s} {x-55*s} {y} Z", 0.3, DARK)]
    for i in range(rain):
        xx = x - 34*s + i*17*s
        b.append(line(xx, y+18*s, xx-5*s, y+42*s, 0.18, LIGHT))
    return b


def balance(x, y, s=1.0):
    b = [line(x, y-58*s, x, y+58*s, 0.34, DARK),
         line(x-50*s, y+58*s, x+50*s, y+58*s, 0.26, DARK),
         line(x-64*s, y-52*s, x+64*s, y-52*s, 0.3, DARK),
         circ(x, y-58*s, 5*s, 0.2, DARK)]
    for dx in (-58, 58):
        b += [line(x+dx*s, y-52*s, x+dx*s, y-6*s, 0.2, DARK),
              p(f"M {x+dx*s-18*s} {y-6*s} Q {x+dx*s} {y+14*s} {x+dx*s+18*s} {y-6*s}", 0.24, DARK),
              line(x+dx*s-18*s, y-6*s, x+dx*s+18*s, y-6*s, 0.2, DARK)]
    return b


def scroll(x, y, s=1.0):
    b = [rect(x-30*s, y-42*s, 60*s, 84*s, 0.26, DARK),
         rect(x-39*s, y-44*s, 9*s, 88*s, 0.24, DARK),
         rect(x+30*s, y-44*s, 9*s, 88*s, 0.24, DARK),
         p(f"M {x-39*s} {y-44*s} Q {x-44*s} {y} {x-39*s} {y+44*s}", 0.18, LIGHT),
         p(f"M {x+39*s} {y-44*s} Q {x+44*s} {y} {x+39*s} {y+44*s}", 0.18, LIGHT),
         line(x-20*s, y-24*s, x+20*s, y-24*s, 0.16, LIGHT),
         line(x-20*s, y-10*s, x+20*s, y-10*s, 0.16, LIGHT),
         line(x-20*s, y+4*s, x+8*s, y+4*s, 0.16, LIGHT)]
    return b


def mouth(x, y, s=1.0, open=True):
    b = [p(f"M {x-26*s} {y} Q {x} {y-16*s} {x+26*s} {y} Q {x} {y+18*s} {x-26*s} {y} Z", 0.28, DARK),
         line(x-16*s, y-2*s, x+16*s, y-2*s, 0.2, LIGHT)]
    if open:
        b.append(p(f"M {x-12*s} {y} Q {x} {y+8*s} {x+12*s} {y} Q {x} {y-4*s} {x-12*s} {y} Z", 0.16, LIGHT))
    return b


def crow(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-4*s} Q {x-10*s} {y-24*s} {x+18*s} {y-16*s} Q {x+34*s} {y-8*s} {x+24*s} {y+4*s} Q {x+4*s} {y+16*s} {x-18*s} {y+10*s} Z", 0.28, DARK),
         circ(x+26*s, y-20*s, 8*s, 0.22, DARK),
         p(f"M {x+34*s} {y-20*s} L {x+56*s} {y-17*s} L {x+34*s} {y-13*s} Z", 0.18, DARK),
         p(f"M {x-26*s} {y+2*s} L {x-50*s} {y+18*s} L {x-36*s} {y-2*s} Z", 0.2, DARK),
         line(x-8*s, y+12*s, x-10*s, y+28*s, 0.18, DARK),
         line(x+8*s, y+12*s, x+6*s, y+28*s, 0.18, DARK)]
    return b


def frost(x, y, s=1.0):
    b = []
    for i in range(5):
        xx = x - 36*s + i*18*s
        b.append(line(xx, y+24*s, xx, y-24*s, 0.2, DARK))
        b.append(line(xx, y-8*s, xx-10*s, y-20*s, 0.16, LIGHT))
        b.append(line(xx, y-12*s, xx+10*s, y-24*s, 0.16, LIGHT))
    for i in range(6):
        b.append(circ(x-40*s+i*16*s, y+30*s, 1.5*s, 0.14, LIGHT))
    return b


def grain_bowl(x, y, s=1.0, empty=False):
    b = [p(f"M {x-32*s} {y} L {x+32*s} {y} L {x+22*s} {y+26*s} L {x-22*s} {y+26*s} Z", 0.3, DARK),
         line(x-36*s, y, x+36*s, y, 0.22, DARK)]
    if not empty:
        for i in range(4):
            b.append(p(f"M {x-18*s+i*12*s} {y+4*s} Q {x-14*s+i*12*s} {y-10*s} {x-8*s+i*12*s} {y+2*s}", 0.16, LIGHT))
    return b


def city(x, y, s=1.0):
    b = [rect(x-58*s, y-34*s, 116*s, 70*s, 0.3, DARK),
         rect(x-14*s, y-10*s, 28*s, 46*s, 0.26, DARK),
         line(x-58*s, y-34*s, x+58*s, y-34*s, 0.28, DARK)]
    for i in range(3):
        b.append(rect(x-58*s+i*40*s, y-50*s, 20*s, 16*s, 0.2, DARK))
    b.append(line(x-14*s, y-10*s, x+14*s, y-10*s, 0.18, LIGHT))
    return b


def old_man(x, y, s=1.0):
    b = [circ(x, y-44*s, 10*s, 0.24, DARK),
         p(f"M {x-16*s} {y-30*s} L {x+16*s} {y-30*s} L {x+22*s} {y+24*s} L {x-22*s} {y+24*s} Z", 0.28, DARK),
         line(x-6*s, y-8*s, x-8*s, y+22*s, 0.18, LIGHT),
         line(x+6*s, y-8*s, x+8*s, y+22*s, 0.18, LIGHT),
         p(f"M {x-8*s} {y-40*s} Q {x} {y-24*s} {x+8*s} {y-40*s}", 0.2, DARK),
         line(x+22*s, y-18*s, x+34*s, y+26*s, 0.2, DARK)]
    return b


def cart(x, y, s=1.0):
    b = [rect(x-32*s, y-32*s, 64*s, 30*s, 0.28, DARK),
         circ(x-30*s, y+2*s, 15*s, 0.28, DARK),
         circ(x+30*s, y+2*s, 15*s, 0.28, DARK),
         line(x-24*s, y-32*s, x-18*s, y-52*s, 0.2, DARK),
         line(x+24*s, y-32*s, x+18*s, y-52*s, 0.2, DARK),
         line(x-18*s, y-52*s, x+18*s, y-52*s, 0.2, DARK)]
    b += horse_head(x+76*s, y-38*s, 0.75)
    return b


def turtle(x, y, s=1.0):
    b = [p(f"M {x-46*s} {y} Q {x-30*s} {y-34*s} {x} {y-36*s} Q {x+30*s} {y-34*s} {x+46*s} {y} Q {x+30*s} {y+18*s} {x} {y+20*s} Q {x-30*s} {y+18*s} {x-46*s} {y} Z", 0.3, DARK),
         circ(x+50*s, y-10*s, 8*s, 0.22, DARK),
         p(f"M {x+54*s} {y-8*s} L {x+70*s} {y-5*s} L {x+54*s} {y-2*s} Z", 0.16, DARK)]
    for i in range(3):
        b.append(line(x-30*s+i*30*s, y-30*s, x-20*s+i*20*s, y+16*s, 0.16, LIGHT))
    for i in range(2):
        b.append(line(x-38*s, y-10*s+i*16*s, x+38*s, y-10*s+i*16*s, 0.16, LIGHT))
    return b


def lightning(x, y, s=1.0):
    return [p(f"M {x} {y-60*s} L {x-14*s} {y-20*s} L {x+6*s} {y-20*s} L {x-10*s} {y+24*s} L {x+18*s} {y-14*s} L {x-2*s} {y-14*s} L {x+12*s} {y-60*s} Z", 0.3, DARK)]


def ice(x, y, s=1.0):
    b = [line(x-70*s, y-10*s, x+70*s, y-10*s, 0.28, DARK),
         line(x-70*s, y+20*s, x+70*s, y+20*s, 0.28, DARK),
         line(x-34*s, y-10*s, x-18*s, y+20*s, 0.2, LIGHT),
         line(x-18*s, y+20*s, x-8*s, y-10*s, 0.2, LIGHT),
         line(x+20*s, y-10*s, x+34*s, y+20*s, 0.2, LIGHT),
         line(x+34*s, y+20*s, x+52*s, y-10*s, 0.2, LIGHT)]
    return b


def abyss(x, y, s=1.0):
    b = [p(f"M {x-80*s} {y-40*s} L {x-52*s} {y-40*s} L {x-18*s} {y+34*s} L {x+18*s} {y+34*s} L {x+52*s} {y-40*s} L {x+80*s} {y-40*s}", 0.3, DARK)]
    for i in range(3):
        b.append(p(f"M {x-54*s} {y+6*s+i*9*s} Q {x-30*s} {y+i*9*s} {x-6*s} {y+6*s+i*9*s} Q {x+18*s} {y+12*s+i*9*s} {x+42*s} {y+6*s+i*9*s}", 0.16, LIGHT))
    return b


def dove(x, y, s=1.0):
    b = [p(f"M {x-28*s} {y-4*s} Q {x-8*s} {y-24*s} {x+18*s} {y-14*s} Q {x+30*s} {y-6*s} {x+18*s} {y+6*s} Q {x-4*s} {y+12*s} {x-24*s} {y+6*s} Z", 0.28, DARK),
         circ(x+24*s, y-18*s, 7*s, 0.22, DARK),
         p(f"M {x+31*s} {y-18*s} L {x+45*s} {y-15*s} L {x+31*s} {y-12*s} Z", 0.16, DARK),
         p(f"M {x-24*s} {y+4*s} L {x-44*s} {y+16*s} L {x-30*s} {y+20*s} Z", 0.2, DARK),
         p(f"M {x-4*s} {y-14*s} Q {x+4*s} {y-30*s} {x+16*s} {y-18*s} Q {x+4*s} {y-6*s} {x-4*s} {y-14*s} Z", 0.2, LIGHT)]
    return b


def wasp(x, y, s=1.0):
    b = [circ(x, y, 8*s, 0.26, DARK),
         p(f"M {x-4*s} {y-4*s} Q {x-18*s} {y-20*s} {x-8*s} {y+2*s} Z", 0.18, LIGHT),
         p(f"M {x+4*s} {y-4*s} Q {x+18*s} {y-20*s} {x+8*s} {y+2*s} Z", 0.18, LIGHT),
         line(x-6*s, y+4*s, x-8*s, y+14*s, 0.16, DARK),
         line(x+6*s, y+4*s, x+8*s, y+14*s, 0.16, DARK)]
    b += [p(f"M {x-24*s} {y+22*s} Q {x-10*s} {y+10*s} {x+6*s} {y+22*s} Q {x+16*s} {y+30*s} {x+26*s} {y+22*s}", 0.2, LIGHT)]
    return b


def child(x, y, s=1.0):
    b = [circ(x, y-44*s, 10*s, 0.24, DARK),
         p(f"M {x-14*s} {y-30*s} L {x+14*s} {y-30*s} L {x+18*s} {y+20*s} L {x-18*s} {y+20*s} Z", 0.28, DARK),
         line(x-18*s, y+20*s, x-24*s, y+44*s, 0.2, DARK),
         line(x+18*s, y+20*s, x+24*s, y+44*s, 0.2, DARK)]
    b += scroll(x+26*s, y-10*s, 0.45)
    return b


def axe(x, y, s=1.0):
    return [line(x-34*s, y+34*s, x+22*s, y-30*s, 0.24, DARK),
            p(f"M {x+22*s} {y-30*s} Q {x+44*s} {y-44*s} {x+50*s} {y-18*s} Q {x+34*s} {y-8*s} {x+22*s} {y-30*s} Z", 0.28, DARK)]


def boat(x, y, s=1.0):
    return [p(f"M {x-54*s} {y} Q {x} {y+30*s} {x+54*s} {y} Q {x+30*s} {y+10*s} {x} {y+10*s} Q {x-30*s} {y+10*s} {x-54*s} {y} Z", 0.28, DARK),
            line(x, y-4*s, x, y-48*s, 0.2, DARK),
            p(f"M {x} {y-44*s} L {x+28*s} {y-32*s} L {x} {y-20*s} Z", 0.2, LIGHT)]


def rabbit(x, y, s=1.0):
    b = [p(f"M {x-28*s} {y-2*s} Q {x-12*s} {y-22*s} {x+16*s} {y-16*s} Q {x+30*s} {y-4*s} {x+20*s} {y+10*s} Q {x-4*s} {y+18*s} {x-24*s} {y+8*s} Z", 0.28, DARK),
         circ(x+20*s, y-18*s, 7*s, 0.22, DARK),
         p(f"M {x+22*s} {y-22*s} L {x+18*s} {y-50*s} L {x+28*s} {y-48*s} L {x+28*s} {y-20*s} Z", 0.2, DARK),
         p(f"M {x+14*s} {y-22*s} L {x+8*s} {y-48*s} L {x+18*s} {y-46*s} L {x+22*s} {y-20*s} Z", 0.2, DARK)]
    return b


def dog(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-6*s} Q {x-10*s} {y-26*s} {x+16*s} {y-18*s} Q {x+30*s} {y-6*s} {x+22*s} {y+12*s} L {x-24*s} {y+12*s} Z", 0.28, DARK),
         circ(x+24*s, y-22*s, 8*s, 0.22, DARK),
         p(f"M {x+30*s} {y-22*s} L {x+44*s} {y-18*s} L {x+30*s} {y-14*s} Z", 0.16, DARK),
         line(x-18*s, y+12*s, x-20*s, y+32*s, 0.18, DARK),
         line(x+10*s, y+12*s, x+12*s, y+32*s, 0.18, DARK),
         p(f"M {x-26*s} {y-4*s} Q {x-40*s} {y-18*s} {x-44*s} {y-4*s}", 0.18, DARK)]
    return b


def temple(x, y, s=1.0):
    b = [p(f"M {x-70*s} {y-40*s} L {x} {y-72*s} L {x+70*s} {y-40*s} L {x+58*s} {y-30*s} L {x} {y-58*s} L {x-58*s} {y-30*s} Z", 0.3, DARK),
         rect(x-58*s, y-30*s, 116*s, 52*s, 0.28, DARK)]
    for i in range(4):
        b.append(line(x-42*s+i*28*s, y-28*s, x-42*s+i*28*s, y+22*s, 0.2, DARK))
    return b


def xun(x, y, s=1.0):
    b = [p(f"M {x} {y-42*s} Q {x+30*s} {y-30*s} {x+28*s} {y+6*s} Q {x+26*s} {y+30*s} {x} {y+34*s} Q {x-26*s} {y+30*s} {x-28*s} {y+6*s} Q {x-30*s} {y-30*s} {x} {y-42*s} Z", 0.3, DARK),
         circ(x-8*s, y-8*s, 2.2*s, 0.2, LIGHT),
         circ(x+8*s, y-8*s, 2.2*s, 0.2, LIGHT),
         circ(x, y+10*s, 2.2*s, 0.2, LIGHT)]
    return b


def chi(x, y, s=1.0):
    b = [rect(x-54*s, y-8*s, 108*s, 16*s, 0.28, DARK),
         p(f"M {x-54*s} {y} Q {x-58*s} {y-10*s} {x-46*s} {y-10*s}", 0.18, DARK),
         p(f"M {x+54*s} {y} Q {x+58*s} {y-10*s} {x+46*s} {y-10*s}", 0.18, DARK)]
    for i in range(4):
        b.append(circ(x-30*s+i*20*s, y-2*s, 2*s, 0.16, LIGHT))
    return b


def pig(x, y, s=1.0):
    b = [p(f"M {x-28*s} {y-8*s} Q {x-8*s} {y-28*s} {x+18*s} {y-20*s} Q {x+32*s} {y-4*s} {x+22*s} {y+10*s} L {x-24*s} {y+10*s} Z", 0.28, DARK),
         circ(x+26*s, y-20*s, 8*s, 0.22, DARK),
         p(f"M {x+32*s} {y-20*s} L {x+44*s} {y-18*s} L {x+32*s} {y-14*s} Z", 0.16, DARK),
         line(x-18*s, y+10*s, x-20*s, y+30*s, 0.18, DARK),
         line(x+8*s, y+10*s, x+10*s, y+30*s, 0.18, DARK)]
    return b


def chicken(x, y, s=1.0):
    b = [p(f"M {x-22*s} {y-8*s} Q {x-4*s} {y-34*s} {x+16*s} {y-24*s} Q {x+28*s} {y-10*s} {x+16*s} {y+8*s} Q {x-6*s} {y+16*s} {x-20*s} {y+6*s} Z", 0.28, DARK),
         circ(x+16*s, y-34*s, 7*s, 0.22, DARK),
         p(f"M {x+18*s} {y-42*s} Q {x+20*s} {y-54*s} {x+26*s} {y-48*s} Q {x+24*s} {y-40*s} {x+18*s} {y-42*s} Z", 0.18, RED),
         p(f"M {x+23*s} {y-34*s} L {x+38*s} {y-30*s} L {x+23*s} {y-28*s} Z", 0.16, DARK),
         line(x-6*s, y+8*s, x-8*s, y+26*s, 0.16, DARK),
         line(x+8*s, y+8*s, x+10*s, y+26*s, 0.16, DARK)]
    return b


def road_grass(x, y, s=1.0):
    b = [line(x-78*s, y+32*s, x+78*s, y-32*s, 0.24, DARK),
         line(x-78*s, y+40*s, x+78*s, y-24*s, 0.24, DARK)]
    for i in range(5):
        xx = x - 56*s + i*28*s
        yy = y + 8*s - i*7*s
        b += [line(xx, yy+16*s, xx-2*s, yy-2*s, 0.18, LIGHT),
              line(xx, yy+16*s, xx-9*s, yy+4*s, 0.16, LIGHT),
              line(xx, yy+16*s, xx+7*s, yy+3*s, 0.16, LIGHT)]
    return b


def simple_tree(x, y, s=1.0):
    b = [line(x, y, x, y-64*s, 0.3, DARK),
         line(x, y-34*s, x-24*s, y-56*s, 0.24, DARK),
         line(x, y-40*s, x+22*s, y-62*s, 0.24, DARK),
         line(x, y-24*s, x-18*s, y-30*s, 0.2, DARK)]
    for dx, dy in ((-24,-60),(-8,-72),(12,-70),(28,-56),(-28,-42),(22,-40)):
        b.append(p(f"M {x+dx*s} {y+dy*s} Q {x+(dx-10)*s} {y+(dy-16)*s} {x+dx*s} {y+(dy-26)*s} Q {x+(dx+10)*s} {y+(dy-16)*s} {x+dx*s} {y+dy*s} Z", 0.16, LIGHT))
    return b


def small_house(x, y, s=1.0):
    w, h = 54*s, 42*s
    b = [rect(x-w/2, y-h, w, h, 0.28, DARK),
         p(f"M {x-w/2-8*s} {y-h} L {x} {y-h-28*s} L {x+w/2+8*s} {y-h} Z", 0.3, DARK),
         rect(x-8*s, y-24*s, 16*s, 24*s, 0.22, DARK),
         line(x-w/2-8*s, y-h, x+w/2+8*s, y-h, 0.22, DARK)]
    return b


def reed(x, y, s=1.0):
    b = []
    for i in range(3):
        xx = x - 18*s + i*18*s
        b += [line(xx, y+24*s, xx, y-34*s, 0.2, DARK),
              p(f"M {xx} {y-6*s} L {xx-12*s} {y-18*s} L {xx} {y-14*s} Z", 0.16, LIGHT),
              p(f"M {xx} {y-18*s} L {xx+12*s} {y-30*s} L {xx} {y-26*s} Z", 0.16, LIGHT)]
    return b


def rabbit(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-8*s} Q {x-10*s} {y-30*s} {x+18*s} {y-22*s} Q {x+34*s} {y-8*s} {x+24*s} {y+8*s} Q {x-2*s} {y+16*s} {x-26*s} {y+8*s} Z", 0.3, DARK),
         circ(x+22*s, y-30*s, 9*s, 0.24, DARK),
         p(f"M {x+18*s} {y-38*s} Q {x+12*s} {y-68*s} {x+20*s} {y-70*s} Q {x+26*s} {y-60*s} {x+26*s} {y-38*s} Z", 0.22, DARK),
         p(f"M {x+28*s} {y-38*s} Q {x+30*s} {y-66*s} {x+38*s} {y-64*s} Q {x+40*s} {y-54*s} {x+36*s} {y-38*s} Z", 0.22, DARK),
         line(x-16*s, y+10*s, x-18*s, y+28*s, 0.18, DARK),
         line(x+10*s, y+10*s, x+12*s, y+28*s, 0.18, DARK),
         circ(x-34*s, y, 5*s, 0.18, DARK)]
    return b


def dog(x, y, s=1.0):
    b = [p(f"M {x-32*s} {y-10*s} Q {x-8*s} {y-32*s} {x+18*s} {y-24*s} Q {x+34*s} {y-10*s} {x+26*s} {y+8*s} L {x-26*s} {y+8*s} Z", 0.3, DARK),
         circ(x+24*s, y-30*s, 10*s, 0.24, DARK),
         p(f"M {x+32*s} {y-30*s} L {x+48*s} {y-25*s} L {x+32*s} {y-20*s} Z", 0.18, DARK),
         p(f"M {x+18*s} {y-38*s} L {x+12*s} {y-52*s} L {x+22*s} {y-46*s} Z", 0.18, DARK),
         line(x-20*s, y+8*s, x-22*s, y+30*s, 0.18, DARK),
         line(x+8*s, y+8*s, x+10*s, y+30*s, 0.18, DARK),
         p(f"M {x-30*s} {y-8*s} Q {x-46*s} {y-22*s} {x-48*s} {y-6*s}", 0.18, DARK)]
    return b


def brocade(x, y, s=1.0):
    b = [rect(x-58*s, y-44*s, 116*s, 88*s, 0.28, DARK)]
    for i in range(3):
        for j in range(3):
            b.append(p(f"M {x-36*s+i*36*s} {y-30*s+j*28*s} L {x-20*s+i*36*s} {y-16*s+j*28*s} L {x-36*s+i*36*s} {y-2*s+j*28*s} L {x-52*s+i*36*s} {y-16*s+j*28*s} Z", 0.16, LIGHT))
    return b


def basket_star(x, y, s=1.0):
    b = [p(f"M {x-44*s} {y-10*s} L {x+44*s} {y-10*s} L {x+30*s} {y+34*s} L {x-30*s} {y+34*s} Z", 0.3, DARK)]
    for i in range(4):
        b.append(circ(x-26*s+i*17*s, y-28*s, 2.2*s, 0.2, DARK))
    b.append(line(x-44*s, y-10*s, x+44*s, y-10*s, 0.24, DARK))
    return b


def fish_trap(x, y, s=1.0):
    b = [p(f"M {x-50*s} {y-22*s} L {x-36*s} {y+22*s} L {x+36*s} {y+22*s} L {x+50*s} {y-22*s} Z", 0.3, DARK)]
    for i in range(5):
        b.append(line(x-42*s+i*18*s, y-18*s, x-32*s+i*14*s, y+18*s, 0.16, LIGHT))
    for i in range(3):
        b.append(line(x-44*s, y-10*s+i*14*s, x+44*s, y-10*s+i*14*s, 0.16, LIGHT))
    return b


def gate(x, y, s=1.0):
    b = [rect(x-34*s, y-54*s, 68*s, 88*s, 0.3, DARK),
         rect(x-22*s, y-36*s, 44*s, 70*s, 0.24, DARK),
         line(x-34*s, y-54*s, x+34*s, y-54*s, 0.26, DARK),
         line(x-4*s, y-36*s, x-4*s, y+34*s, 0.16, LIGHT)]
    return b


def wind(x, y, s=1.0):
    b = []
    for i in range(3):
        b.append(p(f"M {x-50*s} {y-20*s+i*20*s} Q {x-10*s} {y-34*s+i*20*s} {x+26*s} {y-20*s+i*20*s} Q {x+44*s} {y-10*s+i*20*s} {x+30*s} {y-4*s+i*20*s}", 0.18, LIGHT))
    return b


def tri(x, y, s=1.0):
    b = [p(f"M {x-6*s} {y+26*s} L {x+6*s} {y+26*s} L {x+2*s} {y+6*s} L {x-2*s} {y+6*s} Z", 0.24, DARK),
         circ(x, y+2*s, 4*s, 0.18, DARK),
         line(x-2*s, y+6*s, x-8*s, y+22*s, 0.16, DARK)]
    b += dog(x+44*s, y+14*s, 0.55) + pig(x-46*s, y+14*s, 0.55) + chicken(x, y-34*s, 0.5)
    return b


def f191a():
    return mfig("节南山　山势与国钧", "维石岩岩，秉国之均",
                [(lambda x, y: mountain(x-10, y+18, 0.78) + L(x-54, y+30, x+40, y+18, 0.14, LIGHT) + L(x-40, y+42, x+30, y+30, 0.14, LIGHT) + rock(x+52, y+8, 0.55), "维石岩岩"),
                 (lambda x, y: balance(x, y+6, 0.85), "秉国之均"),
                 (lambda x, y: scroll(x, y+10, 0.9), "家父作诵")],
                "图一 · 节南山　维石岩岩，秉国之均", "节彼南山，维石岩岩。", "一百九十一")


def f191b():
    return bfig("节南山　势·位·责", "不平则国倾",
                [("势", "南山岩岩，师尹赫赫；位高则民瞻", "仰"),
                 ("位", "秉国之均，四方是维；均一倾则四方斜", "均"),
                 ("责", "家父作诵，以究王讻；不作兵而作诗", "诵")],
                "山可仰，政不可不平；家父作诵，究王讻而不诛王。", "一百九十一")


def f192a():
    return mfig("正月　霜·言·乌", "天时失，人言起",
                [(lambda x, y: frost(x, y+10, 0.9), "正月繁霜"),
                 (lambda x, y: mouth(x-36, y-10, 0.7) + mouth(x+34, y+8, 0.6) + L(x-10, y+18, x+18, y-14, 0.16, LIGHT), "民之讹言"),
                 (lambda x, y: small_house(x-8, y+16, 0.9) + crow(x+34, y-52, 0.55), "瞻乌爰止")],
                "图一 · 正月　正月繁霜，民之讹言", "正月繁霜，我心忧伤。", "一百九十二")


def f192b():
    return bfig("正月　天时·人言·宗周", "宗周之灭，不在天而在口",
                [("天时", "正月繁霜，天失其常", "霜"),
                 ("人言", "民之讹言，口失其准", "言"),
                 ("宗周", "赫赫宗周，褒姒烕之；国失其正", "烕")],
                "霜可降，言不可纵；宗周之灭，不在天而在口。", "一百九十二")


def f193a():
    return mfig("十月之交　日食·震电·川沸", "天变三见",
                [(lambda x, y: sun(x, y-8, 30) + D(x, y-8, 17, INK, 1), "日有食之"),
                 (lambda x, y: mountain(x-24, y+22, 0.62) + lightning(x+26, y-14, 0.7), "烨烨震电"),
                 (lambda x, y: water(x, y+18, 140), "百川沸腾")],
                "图一 · 十月之交　日有食之，百川沸腾", "十月之交，朔月辛卯。", "一百九十三")


def f193b():
    return bfig("十月之交　向都·老臣·车马", "皇父之圣，在自谋不在谋国",
                [("向都", "皇父作都于向，择三有事，多藏", "向"),
                 ("老臣", "不慭遗一老，俾守我王", "老"),
                 ("车马", "择有车马，以居徂向；私徙而公空", "车")],
                "都可作，王不可弃；皇父之圣，在自谋不在谋国。", "一百九十三")


def f194a():
    return mfig("雨无正　天雨·饥馑·四国", "雨多而非为政",
                [(lambda x, y: cloud(x, y-16, 0.9, 4), "浩浩昊天"),
                 (lambda x, y: grain_bowl(x, y+8, 0.9, True), "降丧饥馑"),
                 (lambda x, y: flag(x-58, y+20, 0.55) + flag(x+2, y+20, 0.55) + flag(x+62, y+20, 0.55), "斩伐四国")],
                "图一 · 雨无正　浩浩昊天，降丧饥馑", "浩浩昊天，不骏其德。", "一百九十四")


def f194b():
    return bfig("雨无正　天·人·言", "乱不在饥，在无人任事",
                [("天", "浩浩昊天，不骏其德；降丧饥馑", "天"),
                 ("人", "正大夫离居，三事莫肯夙夜", "人"),
                 ("言", "听言则荅，谮言则退；能言者休", "言")],
                "天可呼，人不可靠；乱不在饥，在无人任事。", "一百九十四")


def f195a():
    return mfig("小旻　龟·庭·道谋", "谋夫孔多，断者无人",
                [(lambda x, y: turtle(x, y+10, 0.85) + P(f"M {x-20} {y-4} L {x-6} {y-16} L {x+8} {y-2} L {x+22} {y-14}", 0.16, LIGHT), "我龟既厌"),
                 (lambda x, y: mouth(x-40, y-4, 0.55) + mouth(x, y+10, 0.55) + mouth(x+40, y-4, 0.55), "发言盈庭"),
                 (lambda x, y: house(x, y+16, 0.55) + L(x-80, y+58, x+80, y+30, 0.22, DARK), "筑室于道")],
                "图一 · 小旻　谋夫孔多，发言盈庭", "谋夫孔多，是用不集。", "一百九十五")


def f195b():
    return bfig("小旻　深渊·薄冰·战战", "惧在未败",
                [("渊", "如临深渊，不敢暴虎", "渊"),
                 ("冰", "如履薄冰，不敢冯河", "冰"),
                 ("战", "战战兢兢，人知其一，莫知其他", "战")],
                "谋可众，断不可众；临渊履冰，惧在未败。", "一百九十五")


def f196a():
    return mfig("小宛　鸠·螟蛉·脊令", "小而能继",
                [(lambda x, y: dove(x, y+4, 0.85), "宛彼鸣鸠"),
                 (lambda x, y: wasp(x, y-14, 0.85), "螟蛉有子"),
                 (lambda x, y: bird(x+12, y+10, 0.62) + bird(x-28, y-4, 0.5), "脊令载鸣")],
                "图一 · 小宛　宛彼鸣鸠，翰飞戾天", "宛彼鸣鸠，翰飞戾天。", "一百九十六")


def f196b():
    return bfig("小宛　菽·教子·夙夜", "天命不又，在夙夜",
                [("菽", "中原有菽，庶民采之；养在日常", "菽"),
                 ("教", "螟蛉有子，蜾蠃负之；教在继志", "教"),
                 ("夙夜", "夙兴夜寐，毋忝尔所生", "夜")],
                "宛可小，教不可断；天命不又，在夙夜。", "一百九十六")


def f197a():
    return mfig("小弁　鸒斯·周道·桑梓", "归飞有路，我行无归",
                [(lambda x, y: crow(x-34, y-10, 0.6) + crow(x+30, y+10, 0.55), "弁彼鸒斯"),
                 (lambda x, y: road_grass(x, y+6, 0.9), "鞫为茂草"),
                 (lambda x, y: simple_tree(x, y+22, 0.9) + simple_tree(x+40, y+26, 0.7), "维桑与梓")],
                "图一 · 小弁　弁彼鸒斯，归飞提提", "弁彼鸒斯，归飞提提。", "一百九十七")


def f197b():
    return bfig("小弁　谗口·伐木·舟流", "耳属于垣，言不可易",
                [("谗", "君子信谗，如或酬之", "谗"),
                 ("木", "伐木掎矣，析薪扦矣；言有牵合", "木"),
                 ("舟", "譬彼舟流，不知所届；心无所止", "舟")],
                "山可高，泉可深；耳属于垣，言不可易。", "一百九十七")


def f198a():
    return mfig("巧言　簧口·毚兔·寝庙", "巧言如簧，颜之厚矣",
                [(lambda x, y: mouth(x, y+6, 0.9) + reed(x-44, y+26, 0.9) + reed(x+42, y+26, 0.9), "巧言如簧"),
                 (lambda x, y: rabbit(x-32, y+12, 0.65) + dog(x+38, y+10, 0.65), "跃跃毚兔"),
                 (lambda x, y: temple(x, y+18, 0.62), "奕奕寝庙")],
                "图一 · 巧言　巧言如簧，颜之厚矣", "巧言如簧，颜之厚矣。", "一百九十八")


def f198b():
    return bfig("巧言　河麋·无勇·乱阶", "无拳无勇，却能乱国",
                [("河麋", "彼何人斯，居河之麋；无拳无勇", "麋"),
                 ("乱阶", "职为乱阶；谗非有力，借势为力", "阶"),
                 ("厚颜", "巧言如簧，颜之厚矣", "颜")],
                "兔可获，谗不可纵；无拳无勇，却能乱国。", "一百九十八")


def f199a():
    return mfig("何人斯　梁·门·飘风", "闻其声，不见其身",
                [(lambda x, y: fish_trap(x, y+8, 0.8) + water(x, y+46, 130), "胡逝我梁"),
                 (lambda x, y: gate(x, y+16, 0.85), "不入我门"),
                 (lambda x, y: wind(x, y+8, 0.9), "其为飘风")],
                "图一 · 何人斯　胡逝我梁，不入我门", "彼何人斯？胡逝我梁，不入我门？", "一百九十九")


def f199b():
    return bfig("何人斯　门·风·声", "声同而心异",
                [("门", "胡逝我梁，不入我门；门可入而心不入", "门"),
                 ("风", "其为飘风，胡不自北？胡不自南？", "风"),
                 ("声", "伯氏吹埙，仲氏吹篪；声同而心异", "声")],
                "门可入，心不可测；埙篪同声，谗口异心。", "一百九十九")


def f200a():
    return mfig("巷伯　贝锦·南箕·谗口", "谗言有纹，越织越像真",
                [(lambda x, y: brocade(x, y+8, 0.85), "成是贝锦"),
                 (lambda x, y: basket_star(x, y+6, 0.85) + C(x-28, y-30, 2, 0.18, DARK) + C(x+30, y-30, 2, 0.18, DARK), "成是南箕"),
                 (lambda x, y: mouth(x-30, y-6, 0.6) + mouth(x+32, y+8, 0.55), "彼谮人者")],
                "图一 · 巷伯　萋兮斐兮，成是贝锦", "萋兮斐兮，成是贝锦。", "二百")


def f200b():
    return bfig("巷伯　豺虎·有北·有昊", "三投不私，归之于天",
                [("豺虎", "投畀豺虎，豺虎不食", "虎"),
                 ("有北", "投畀有北，有北不受", "北"),
                 ("有昊", "投畀有昊；天裁不在人手", "昊")],
                "锦可织，谗不可织；三投不私，归之于天。", "二百")


FIGS = [
    ("sj191a-jie-nan-shan", f191a), ("sj191b-jia-fu", f191b),
    ("sj192a-fan-shuang", f192a), ("sj192b-zong-zhou", f192b),
    ("sj193a-shi-yue", f193a), ("sj193b-huang-fu", f193b),
    ("sj194a-yu-wu-zheng", f194a), ("sj194b-qi-xue", f194b),
    ("sj195a-mou-you", f195a), ("sj195b-lin-yuan", f195b),
    ("sj196a-ming-jiu", f196a), ("sj196b-jiao-zi", f196b),
    ("sj197a-yu-si", f197a), ("sj197b-xin-chan", f197b),
    ("sj198a-qiao-yan", f198a), ("sj198b-chan-ren", f198b),
    ("sj199a-he-ren-si", f199a), ("sj199b-xun-chi", f199b),
    ("sj200a-bei-jin", f200a), ("sj200b-san-tou", f200b),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, fn in FIGS:
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 540" '
               'width="760" height="540">\n' + fn() + "\n</svg>\n")
        path = os.path.join(OUT, key + ".svg")
        open(path, "w", encoding="utf-8").write(svg)
        print("wrote", path, len(svg))


if __name__ == "__main__":
    main()
