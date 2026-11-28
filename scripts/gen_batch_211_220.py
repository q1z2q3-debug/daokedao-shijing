# -*- coding: utf-8 -*-
"""SJ211–SJ220 小雅甫田之什十篇二十图：图一名物，图二义理。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_batch_171_180 import (t, p, line, circ, rect, person, foot,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID, LINE_L,
                               mountain, tree, bird, flag, wine, deer, horse_head)
from gen_batch_201_210 import (field, granary, millet, water, cart, gui, dou, zu,
                               qin, sheng, qing, horse_profile, raincloud, snow,
                               road, bottle, bigjar, artemisia, thorn_bush)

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
            t(38, 62, "小 雅 · 甫 田 之 什", 9.0, RED, ls=1.0),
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


# ---------- 形 ----------
def L(*a, **k):
    return [line(*a, **k)]


def C(*a, **k):
    return [circ(*a, **k)]


def R(*a, **k):
    return [rect(*a, **k)]


def P(*a, **k):
    return [p(*a, **k)]



def cloud(x, y, s=1.0):
    return [p(f"M {x-54*s} {y-4*s} Q {x-40*s} {y-38*s} {x-10*s} {y-28*s} Q {x+8*s} {y-50*s} {x+30*s} {y-28*s} Q {x+58*s} {y-30*s} {x+56*s} {y-2*s} Q {x+26*s} {y+12*s} {x} {y+4*s} Q {x-28*s} {y+12*s} {x-54*s} {y-4*s} Z", 0.3, DARK)]


def flower_branch(x, y, s=1.0):
    b = [p(f"M {x-8*s} {y+34*s} Q {x-4*s} {y+4*s} {x+4*s} {y-30*s}", 0.24, DARK),
         p(f"M {x-2*s} {y+6*s} Q {x-22*s} {y-2*s} {x-36*s} {y-20*s}", 0.18, DARK),
         p(f"M {x+2*s} {y-8*s} Q {x+22*s} {y-14*s} {x+34*s} {y-30*s}", 0.18, DARK)]
    for i in range(4):
        xx=x-24*s+i*16*s; yy=y-4*s-(i%2)*10*s
        b += [p(f"M {xx} {yy} Q {xx-8*s} {yy-4*s} {xx-14*s} {yy-10*s} Q {xx-4*s} {yy-8*s} {xx} {yy} Z", 0.12, LIGHT),
              p(f"M {xx} {yy} Q {xx+8*s} {yy-4*s} {xx+14*s} {yy-10*s} Q {xx+4*s} {yy-8*s} {xx} {yy} Z", 0.12, LIGHT)]
    pts=[(x-36*s,y-20*s),(x-24*s,y-30*s),(x-10*s,y-22*s),(x+2*s,y-36*s),(x+18*s,y-26*s),(x+32*s,y-34*s),(x+30*s,y-14*s)]
    for (xx,yy) in pts:
        for j in range(5):
            a=j*2*math.pi/5
            b.append(circ(xx+4.4*s*math.cos(a), yy+4.4*s*math.sin(a), 2.0*s, 0.12, DARK))
        b.append(circ(xx, yy, 1.5*s, 0.1, LIGHT))
    return b


def mulberry_branch(x, y, s=1.0):
    b = [p(f"M {x-34*s} {y+34*s} Q {x-14*s} {y+8*s} {x+2*s} {y-34*s}", 0.24, DARK),
         p(f"M {x-12*s} {y+16*s} Q {x+12*s} {y+4*s} {x+34*s} {y-18*s}", 0.18, DARK),
         p(f"M {x-2*s} {y-8*s} Q {x-26*s} {y-16*s} {x-40*s} {y-30*s}", 0.16, DARK)]
    for i in range(5):
        xx=x-30*s+i*15*s; yy=y+8*s-(i%2)*12*s
        b.append(p(f"M {xx} {yy} Q {xx+8*s} {yy-12*s} {xx+14*s} {yy-8*s} Q {xx+6*s} {yy+2*s} {xx} {yy} Z", 0.14, LIGHT))
    for i in range(4):
        b.append(circ(x-24*s+i*17*s, y-18*s-(i%2)*6*s, 2.0*s, 0.14, RED))
    return b


def knee_guard(x, y, s=1.0):
    b = []
    for dx in (-24*s, 24*s):
        b += [p(f"M {x+dx-14*s} {y-26*s} Q {x+dx} {y-36*s} {x+dx+14*s} {y-26*s} L {x+dx+12*s} {y+26*s} L {x+dx-12*s} {y+26*s} Z", 0.24, RED),
              line(x+dx-14*s, y-10*s, x+dx+14*s, y-10*s, 0.16, DARK),
              line(x+dx-13*s, y+6*s, x+dx+13*s, y+6*s, 0.16, DARK)]
    b += [line(x-38*s, y-6*s, x-44*s, y-18*s, 0.12, LIGHT), line(x+38*s, y-6*s, x+44*s, y-18*s, 0.12, LIGHT)]
    return b


def pine(x, y, s=1.0):
    b = [line(x, y+38*s, x, y-34*s, 0.24, DARK),
         p(f"M {x-16*s} {y+14*s} Q {x-30*s} {y-14*s} {x-12*s} {y-36*s} Q {x} {y-48*s} {x+12*s} {y-36*s} Q {x+30*s} {y-14*s} {x+16*s} {y+14*s} Q {x} {y+24*s} {x-16*s} {y+14*s} Z", 0.2, DARK)]
    for i in range(6):
        b.append(line(x-14*s+i*5*s, y+8*s, x-20*s+i*6*s, y-20*s, 0.1, LIGHT))
    for i in range(4):
        b.append(line(x+8*s, y+4*s-i*10*s, x+20*s, y-8*s-i*10*s, 0.1, LIGHT))
    return b


def horncup(x, y, s=1.0):
    b = [p(f"M {x-52*s} {y+24*s} Q {x-46*s} {y-2*s} {x-20*s} {y-14*s} Q {x+12*s} {y-28*s} {x+42*s} {y-14*s} L {x+36*s} {y+4*s} Q {x+8*s} {y-2*s} {x-14*s} {y+6*s} Q {x-38*s} {y+14*s} {x-52*s} {y+24*s} Z", 0.3, DARK),
         p(f"M {x+42*s} {y-14*s} Q {x+42*s} {y+2*s} {x+36*s} {y+4*s}", 0.18, DARK),
         p(f"M {x-46*s} {y+6*s} Q {x-18*s} {y-4*s} {x+12*s} {y-12*s}", 0.1, LIGHT),
         p(f"M {x-38*s} {y+18*s} Q {x-10*s} {y+6*s} {x+22*s} {y-2*s}", 0.1, LIGHT),
         p(f"M {x+34*s} {y-10*s} Q {x+40*s} {y-24*s} {x+30*s} {y-34*s} Q {x+24*s} {y-22*s} {x+26*s} {y-12*s}", 0.14, DARK)]
    return b

def sheaf(x, y, s=1.0):
    b = []
    for i in range(5):
        xx = x - 20*s + i*10*s
        b.append(line(xx, y+26*s, xx-2*s, y-24*s, 0.18, DARK))
        b.append(line(xx-2*s, y-24*s, xx-8*s, y-34*s, 0.13, LIGHT))
        b.append(line(xx-2*s, y-24*s, xx+6*s, y-32*s, 0.13, LIGHT))
    b.append(line(x-26*s, y+6*s, x+26*s, y+6*s, 0.16, DARK))
    return b


def plow(x, y, s=1.0):
    b = [p(f"M {x-48*s} {y+18*s} Q {x-20*s} {y-4*s} {x+10*s} {y-18*s} L {x+18*s} {y-8*s} Q {x-8*s} {y+8*s} {x-40*s} {y+28*s} Z", 0.26, DARK),
         line(x-48*s, y+20*s, x-58*s, y+34*s, 0.2, DARK),
         line(x+10*s, y-18*s, x+40*s, y-32*s, 0.2, DARK),
         p(f"M {x+34*s} {y-34*s} L {x+48*s} {y-26*s} L {x+42*s} {y-14*s} Z", 0.24, DARK)]
    return b


def worm(x, y, s=1.0, curve=1):
    b = [p(f"M {x-24*s} {y} Q {x-10*s} {y-10*s*curve} {x} {y} Q {x+10*s} {y+10*s*curve} {x+24*s} {y}", 0.2, DARK),
         circ(x-25*s, y, 2.4*s, 0.18, DARK)]
    return b


def grasshopper(x, y, s=1.0):
    b = [p(f"M {x-18*s} {y+2*s} Q {x-4*s} {y-8*s} {x+18*s} {y-2*s}", 0.24, DARK),
         line(x-6*s, y-4*s, x-20*s, y-18*s, 0.16, LIGHT),
         line(x-2*s, y-2*s, x-16*s, y-20*s, 0.16, LIGHT),
         line(x+4*s, y+2*s, x+6*s, y+14*s, 0.16, DARK),
         line(x+12*s, y, x+16*s, y+12*s, 0.16, DARK)]
    return b


def target(x, y, s=1.0):
    b = [rect(x-34*s, y-40*s, 68*s, 80*s, 0.3, DARK),
         circ(x, y, 20*s, 0.24, DARK), circ(x, y, 10*s, 0.2, DARK),
         line(x-34*s, y-40*s, x-44*s, y-52*s, 0.18, DARK),
         line(x+34*s, y-40*s, x+44*s, y-52*s, 0.18, DARK)]
    for i in range(3):
        b.append(line(x-42*s+i*12*s, y+52*s, x-34*s+i*12*s, y+30*s, 0.14, LIGHT))
    return b


def arrow(x, y, s=1.0):
    return [line(x-40*s, y+8*s, x+34*s, y-14*s, 0.22, DARK),
            p(f"M {x+34*s} {y-14*s} L {x+24*s} {y-6*s} L {x+26*s} {y-18*s} Z", 0.22, DARK)]


def cap(x, y, s=1.0):
    b = [p(f"M {x-34*s} {y-6*s} Q {x-30*s} {y-30*s} {x} {y-34*s} Q {x+30*s} {y-30*s} {x+34*s} {y-6*s} L {x+28*s} {y+12*s} L {x-28*s} {y+12*s} Z", 0.3, DARK),
         line(x-34*s, y-6*s, x+34*s, y-6*s, 0.2, DARK),
         line(x, y-34*s, x, y-44*s, 0.18, DARK),
         line(x-8*s, y-44*s, x+8*s, y-44*s, 0.16, LIGHT)]
    return b


    b = []
    for k,dx in enumerate((-10,0,10)):
        b.append(p(f"M {x+dx*s-10*s} {y+32*s} Q {x+dx*s-22*s} {y+10*s} {x+dx*s-4*s} {y-4*s} Q {x+dx*s+12*s} {y-18*s} {x+dx*s+14*s} {y-34*s}", 0.16, DARK))
        for i in range(4):
            xx=x+dx*s-12*s+i*7*s; yy=y+22*s-i*10*s
            b.append(p(f"M {xx} {yy} Q {xx+6*s} {yy-4*s} {xx+8*s} {yy-10*s} Q {xx+2*s} {yy-4*s} {xx} {yy} Z", 0.1, LIGHT))
    return b



def vine(x, y, s=1.0):
    b = []
    for k, dx in enumerate((-10, 0, 10)):
        b.append(p(f"M {x+dx*s-10*s} {y+32*s} Q {x+dx*s-22*s} {y+10*s} {x+dx*s-4*s} {y-4*s} Q {x+dx*s+12*s} {y-18*s} {x+dx*s+14*s} {y-34*s}", 0.16, DARK))
        for i in range(4):
            xx = x+dx*s-12*s+i*7*s; yy = y+22*s-i*10*s
            b.append(p(f"M {xx} {yy} Q {xx+6*s} {yy-4*s} {xx+8*s} {yy-10*s} Q {xx+2*s} {yy-4*s} {xx} {yy} Z", 0.1, LIGHT))
    return b


def snowgrains(x, y, s=1.0):
    b = []
    for i in range(12):
        xx=x-40*s+(i*13*s)%80; yy=y-14*s+(i*17*s)%48
        b.append(circ(xx,yy,1.3*s,0.1,LIGHT))
    return b


def duck(x, y, s=1.0):
    b = [p(f"M {x-28*s} {y+10*s} Q {x-34*s} {y-12*s} {x-12*s} {y-18*s} Q {x+4*s} {y-22*s} {x+12*s} {y-8*s} Q {x+20*s} {y+4*s} {x+8*s} {y+12*s} L {x-26*s} {y+14*s} Z", 0.26, DARK),
         p(f"M {x+10*s} {y-12*s} Q {x+22*s} {y-22*s} {x+24*s} {y-30*s} Q {x+18*s} {y-28*s} {x+14*s} {y-24*s}", 0.18, DARK),
         line(x-30*s, y+12*s, x-42*s, y+22*s, 0.11, LIGHT)]
    return b


def net(x, y, s=1.0):
    b = [rect(x-44*s, y-34*s, 88*s, 68*s, 0.22, DARK)]
    for i in range(5):
        b.append(line(x-44*s+i*22*s, y-34*s, x-44*s+i*22*s, y+34*s, 0.12, LIGHT))
    for i in range(3):
        b.append(line(x-44*s, y-34*s+i*22*s, x+44*s, y-34*s+i*22*s, 0.12, LIGHT))
    return b


    b = [p(f"M {x-16*s} {y} Q {x} {y-10*s} {x+16*s} {y} Q {x} {y+8*s} {x-16*s} {y} Z", 0.26, DARK),
         p(f"M {x-6*s} {y-4*s} Q {x-18*s} {y-22*s} {x-30*s} {y-18*s}", 0.13, LIGHT),
         p(f"M {x+6*s} {y-4*s} Q {x+18*s} {y-22*s} {x+30*s} {y-18*s}", 0.13, LIGHT),
         circ(x+14*s, y-2*s, 2.4*s, 0.18, DARK)]
    for i in range(3):
        b.append(line(x-10*s+i*8*s, y+4*s, x-14*s+i*8*s, y+16*s, 0.11, LIGHT))
    return b



def fly(x, y, s=1.0):
    b = [p(f"M {x-16*s} {y} Q {x} {y-10*s} {x+16*s} {y} Q {x} {y+8*s} {x-16*s} {y} Z", 0.26, DARK),
         p(f"M {x-6*s} {y-4*s} Q {x-18*s} {y-22*s} {x-30*s} {y-18*s}", 0.13, LIGHT),
         p(f"M {x+6*s} {y-4*s} Q {x+18*s} {y-22*s} {x+30*s} {y-18*s}", 0.13, LIGHT),
         circ(x+14*s, y-2*s, 2.4*s, 0.18, DARK)]
    for i in range(3):
        b.append(line(x-10*s+i*8*s, y+4*s, x-14*s+i*8*s, y+16*s, 0.11, LIGHT))
    return b


def fence(x, y, s=1.0):
    b = [line(x-50*s, y+12*s, x+50*s, y+12*s, 0.2, DARK),
         line(x-50*s, y-8*s, x+50*s, y-8*s, 0.2, DARK)]
    for i in range(5):
        b.append(line(x-44*s+i*22*s, y-20*s, x-44*s+i*22*s, y+24*s, 0.16, DARK))
    return b


def drum(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-18*s} L {x-30*s} {y+16*s} Q {x} {y+28*s} {x+30*s} {y+16*s} L {x+30*s} {y-18*s}", 0.26, DARK),
         p(f"M {x-30*s} {y-18*s} Q {x} {y-30*s} {x+30*s} {y-18*s} Q {x} {y-6*s} {x-30*s} {y-18*s} Z", 0.24, DARK),
         line(x-30*s, y+16*s, x+30*s, y+16*s, 0.18, DARK),
         line(x-28*s, y-10*s, x-8*s, y+6*s, 0.1, LIGHT), line(x-8*s, y-10*s, x-28*s, y+6*s, 0.1, LIGHT),
         line(x+8*s, y-10*s, x+28*s, y+6*s, 0.1, LIGHT), line(x+28*s, y-10*s, x+8*s, y+6*s, 0.1, LIGHT),
         line(x-38*s, y-36*s, x-12*s, y-16*s, 0.2, DARK), line(x+38*s, y-36*s, x+14*s, y-16*s, 0.2, DARK),
         circ(x-40*s, y-38*s, 2.3*s, 0.12, DARK), circ(x+40*s, y-38*s, 2.3*s, 0.12, DARK)]
    return b


def flute(x, y, s=1.0):
    b = [line(x-42*s, y+2*s, x+38*s, y-10*s, 0.24, DARK),
         line(x-42*s, y+7*s, x+38*s, y-5*s, 0.24, DARK),
         line(x+38*s, y-10*s, x+46*s, y-12*s, 0.2, DARK)]
    for i in range(5):
        b.append(circ(x-28*s+i*14*s, y-1*s-i*2.6*s, 1.7*s, 0.12, DARK))
    for i in range(3):
        b.append(line(x-42*s, y+6*s+i*3*s, x-50*s, y+14*s+i*3*s, 0.1, LIGHT))
    return b


def six_flags(x, y, s=1.0):
    b = []
    for i in range(6):
        b += flag(x-70*s+i*28*s, y, 0.5)
    return b


def axle(x, y, s=1.0):
    b = [rect(x-24*s, y-10*s, 48*s, 20*s, 0.24, DARK),
         line(x+24*s, y, x+44*s, y-18*s, 0.2, DARK),
         line(x+44*s, y-18*s, x+52*s, y-22*s, 0.16, DARK),
         circ(x-8*s, y, 3*s, 0.14, DARK)]
    return b


def pheasant(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-2*s} Q {x-18*s} {y-22*s} {x+2*s} {y-18*s} Q {x+18*s} {y-14*s} {x+22*s} {y+6*s} Q {x+8*s} {y+16*s} {x-14*s} {y+14*s} Z", 0.24, DARK),
         p(f"M {x+18*s} {y-12*s} Q {x+28*s} {y-20*s} {x+34*s} {y-26*s} Q {x+30*s} {y-14*s} {x+24*s} {y-8*s}", 0.14, DARK),
         p(f"M {x-28*s} {y+4*s} Q {x-56*s} {y+18*s} {x-62*s} {y+2*s}", 0.14, LIGHT),
         line(x-6*s, y+14*s, x-8*s, y+30*s, 0.12, LIGHT),
         line(x+8*s, y+14*s, x+10*s, y+30*s, 0.12, LIGHT)]
    return b


def hay(x, y, s=1.0):
    b = []
    for i in range(6):
        b.append(line(x-28*s+i*10*s, y+4*s, x-22*s+i*10*s, y-12*s, 0.12, LIGHT))
    b.append(p(f"M {x-32*s} {y+6*s} Q {x} {y+18*s} {x+32*s} {y+6*s}", 0.16, LIGHT))
    return b


def f211a():
    return mfig("甫田　甫田·耘耔·仓庾", "倬彼甫田，岁取十千",
                [(lambda x, y: field(x-8, y-6, 0.9) + sheaf(x+44, y+16, 0.7), "岁取十千"),
                 (lambda x, y: field(x, y+18, 0.8) + person(x-30, y+4, 46, 16) + person(x+32, y+4, 46, 16) + L(x-52, y+28, x+52, y+28, 0.12, LIGHT), "或耘或耔"),
                 (lambda x, y: granary(x-34, y+8, 0.8) + R(x+6, y-26, 34, 24) + R(x+8, y+2, 34, 24), "如坻如京")],
                "图一 · 甫田　倬彼甫田，岁取十千", "倬彼甫田，岁取十千。", "二百一十一")


def f211b():
    return bfig("甫田　取·予·报", "我取其陈，食我农人",
                [("取", "岁取十千；取之有量，不夺农时", "取"),
                 ("予", "我取其陈，食我农人；先食农，后食新", "予"),
                 ("报", "报以介福，万寿无疆；田最终养人", "报")],
                "田可大，取不可独；仓盈而农饥，则田虽甫不为有年。", "二百一十一")


def f212a():
    return mfig("大田　覃耜·去虫·公田", "大田多稼，既种既戒",
                [(lambda x, y: plow(x-8, y+8, 0.95) + field(x+42, y+24, 0.45), "以我覃耜"),
                 (lambda x, y: millet(x-36, y+16, 0.8) + worm(x+4, y-14, 0.55) + worm(x+30, y+4, 0.4, -1) + grasshopper(x+46, y+18, 0.5), "去其螟螣"),
                 (lambda x, y: raincloud(x, y-22, 0.7) + field(x-38, y+26, 0.52) + field(x+34, y+26, 0.52) + L(x, y+2, x, y+40, 0.14, LIGHT), "雨我公田")],
                "图一 · 大田　大田多稼，既种既戒", "大田多稼，既种既戒。", "二百一十二")


def f212b():
    return bfig("大田　公·私·遗", "敛不可尽",
                [("公", "雨我公田；公田不是夺私，是先公后私", "公"),
                 ("私", "遂及我私；公私有别，雨无偏私", "私"),
                 ("遗", "遗秉滞穗，伊寡妇之利；留一把，比多收一担重", "遗")],
                "田可大，敛不可尽；遗秉滞穗，是农政的余地。", "二百一十二")


def f213a():
    return mfig("瞻彼洛矣　洛水·韎韐·六师", "维水泱泱，君子至止",
                [(lambda x, y: water(x, y+8, 160, 0.9) + L(x-64, y+34, x+56, y+34, 0.12, LIGHT), "维水泱泱"),
                 (lambda x, y: knee_guard(x, y+8, 1.0), "韎韐有奭"),
                 (lambda x, y: six_flags(x, y-6, 0.9), "以作六师")],
                "图一 · 瞻彼洛矣　维水泱泱，君子至止", "瞻彼洛矣，维水泱泱。", "二百一十三")


def f213b():
    return bfig("瞻彼洛矣　水·军·邦", "六师在礼，不在力",
                [("水", "洛水泱泱；军之盛，不在人多，在水有源", "水"),
                 ("军", "韎韐有奭，以作六师；军容从礼服见", "军"),
                 ("邦", "保其家室，保其家邦；不能保家，谈不上保邦", "邦")],
                "水可泱，军不可私；六师在礼，不在力。", "二百一十三")


def f214a():
    return mfig("裳裳者华　花·四骆·六辔", "其叶湑兮，六辔沃若",
                [(lambda x, y: flower_branch(x-4, y+12, 1.0), "其叶湑兮"),
                 (lambda x, y: horse_profile(x-50, y, 0.62) + horse_profile(x+0, y, 0.62) + horse_profile(x+50, y, 0.62) + horse_profile(x+95, y, 0.62), "乘其四骆"),
                 (lambda x, y: L(x-58, y+20, x+58, y-8, 0.14, LIGHT) + L(x-58, y+28, x+58, y, 0.14, LIGHT) + L(x-58, y+36, x+58, y+8, 0.14, LIGHT) + L(x-58, y+44, x+58, y+16, 0.14, LIGHT) + L(x-58, y+52, x+58, y+24, 0.14, LIGHT) + L(x-58, y+60, x+58, y+32, 0.14, LIGHT), "六辔沃若")],
                "图一 · 裳裳者华　其叶湑兮，六辔沃若", "裳裳者华，其叶湑兮。", "二百一十四")


def f214b():
    return bfig("裳裳者华　左·右·似", "不在位，在能似",
                [("左", "左之左之，君子宜之；能宜，才算有", "左"),
                 ("右", "右之右之，君子有之；能保有，才算全", "右"),
                 ("似", "维其有之，是以似之；似不是像，是嗣续", "似")],
                "华可盛，德不可替；左宜右有，不在位，在能似。", "二百一十四")


def f215a():
    return mfig("桑扈　羽·领·兕觥", "交交桑扈，有莺其羽",
                [(lambda x, y: bird(x-6, y+10, 0.85) + L(x-44, y+34, x+40, y+34, 0.12, LIGHT), "有莺其羽"),
                 (lambda x, y: mulberry_branch(x-24, y+14, 0.9) + bird(x+40, y+10, 0.65), "有莺其领"),
                 (lambda x, y: horncup(x, y+10, 1.0), "兕觥其觩")],
                "图一 · 桑扈　交交桑扈，有莺其羽", "交交桑扈，有莺其羽。", "二百一十五")


def f215b():
    return bfig("桑扈　屏·翰·宪", "屏翰在德，不在位",
                [("屏", "万邦之屏；能护，才叫屏，不是挡人", "屏"),
                 ("翰", "之屏之翰；能撑，才叫翰，不是辞藻", "翰"),
                 ("宪", "百辟为宪；自己守法，别人才法你", "宪")],
                "羽可文，礼不可废；屏翰在德，不在位。", "二百一十五")


def f216a():
    return mfig("鸳鸯　双鸟·网·乘马", "鸳鸯于飞，毕之罗之",
                [(lambda x, y: duck(x-34, y+14, 0.75) + duck(x+34, y+14, 0.75) + L(x-56, y+30, x+56, y+26, 0.12, LIGHT), "鸳鸯于飞"),
                 (lambda x, y: net(x, y, 0.85) + duck(x+30, y+24, 0.55), "毕之罗之"),
                 (lambda x, y: horse_profile(x-18, y+8, 0.8) + hay(x+44, y+20, 0.7), "乘马在廐")],
                "图一 · 鸳鸯　鸳鸯于飞，毕之罗之", "鸳鸯于飞，毕之罗之。", "二百一十六")


def f216b():
    return bfig("鸳鸯　罗·养·节", "取之有道，养之有节",
                [("罗", "毕之罗之；取物有法，才不伤物", "罗"),
                 ("养", "摧之秣之；养不是给，是给得对", "养"),
                 ("节", "福禄艾之、绥之；福不是一次给足，是长久养安", "节")],
                "鸟可罗，养不可纵；乘马有秣，福禄有节。", "二百一十六")


def f217a():
    return mfig("頍弁　弁·茑萝·霰雪", "有頍者弁，茑与女萝",
                [(lambda x, y: cap(x, y+8, 1.0), "有頍者弁"),
                 (lambda x, y: pine(x-14, y+10, 0.8) + vine(x-6, y+8, 0.8), "茑与女萝"),
                 (lambda x, y: cloud(x, y-16, 0.7) + snowgrains(x, y+18, 0.95), "先集维霰")],
                "图一 · 頍弁　有頍者弁，茑与女萝", "有頍者弁，实维伊何？", "二百一十七")


def f217b():
    return bfig("頍弁　亲·宴·危", "附则亲，疏则亡",
                [("亲", "兄弟匪他，兄弟甥舅；亲族由宴而聚", "亲"),
                 ("宴", "乐酒今夕，君子维宴；最后一宴，才最重", "宴"),
                 ("危", "死丧无日，无几相见；雪珠先落，大雪随后", "危")],
                "弁可頍，亲不可疏；茑萝附松，附则亲，疏则亡。", "二百一十七")


def f218a():
    return mfig("车舝　车舝·平林·高山", "间关车之舝兮，高山仰止",
                [(lambda x, y: cart(x, y+8, 0.8) + axle(x+62, y+28, 0.7), "间关车之舝兮"),
                 (lambda x, y: tree(x-34, y+14, 0.5) + tree(x+28, y+14, 0.5) + pheasant(x+2, y+8, 0.8), "有集维鷮"),
                 (lambda x, y: mountain(x-8, y+26, 0.65) + road(x+42, y+18, 0.55), "高山景行")],
                "图一 · 车舝　间关车之舝兮，高山仰止", "间关车之舝兮，思娈季女逝兮。", "二百一十八")


def f218b():
    return bfig("车舝　德音·新昬·行", "高山景行，仰而后行",
                [("德音", "匪饥匪渴，德音来括；婚姻的第一礼，是德", "德"),
                 ("新昬", "觏尔新昬，以慰我心；合二姓之好", "昬"),
                 ("行", "高山仰止，景行行止；德不是看的，是走的", "行")],
                "车可舝，德不可缺；高山景行，仰而后行。", "二百一十八")


def f219a():
    return mfig("青蝇　蝇·樊棘榛·三口", "营营青蝇，止于樊",
                [(lambda x, y: fly(x, y+8, 0.95) + L(x-44, y+30, x+40, y+28, 0.12, LIGHT), "营营青蝇"),
                 (lambda x, y: fence(x-32, y+18, 0.65) + thorn_bush(x+36, y+22, 0.6), "止于樊棘榛"),
                 (lambda x, y: person(x-34, y+10, 42, 15) + person(x+0, y+10, 42, 15) + person(x+34, y+10, 42, 15) + L(x-52, y+28, x+52, y+28, 0.12, LIGHT), "构我二人")],
                "图一 · 青蝇　营营青蝇，止于樊", "营营青蝇，止于樊。", "二百一十九")


def f219b():
    return bfig("青蝇　信·乱·构", "听者之过",
                [("信", "无信谗言；治谗的第一法，是不听", "信"),
                 ("乱", "谗人罔极，交乱四国；听一句，乱一片", "乱"),
                 ("构", "构我二人；谗言专挑最近的关系下手", "构")],
                "蝇可止，谗不可听；三止而谗不止，听者之过。", "二百一十九")


def f220a():
    return mfig("宾之初筵　笾豆·大侯·钥舞", "笾豆有楚，大侯既抗",
                [(lambda x, y: dou(x-40, y+10, 0.65) + gui(x+10, y+10, 0.7) + L(x-56, y+32, x+56, y+32, 0.12, LIGHT), "笾豆有楚"),
                 (lambda x, y: target(x, y-4, 0.85) + arrow(x-28, y+30, 0.7), "大侯既抗"),
                 (lambda x, y: flute(x-24, y+18, 0.65) + drum(x+38, y+12, 0.65), "钥舞笙鼓")],
                "图一 · 宾之初筵　笾豆有楚，大侯既抗", "宾之初筵，左右秩秩。", "二百二十")


def f220b():
    return bfig("宾之初筵　未醉·既醉·监史", "三爵之后，监史在侧",
                [("未醉", "威仪反反、抑抑；酒未入口，礼先立", "未"),
                 ("既醉", "威仪幡幡、怭怭；酒一入口，人就现形", "醉"),
                 ("监史", "既立之监，或佐之史；礼不是信任，是制度", "监")],
                "酒可饮，礼不可失；三爵之后，监史在侧。", "二百二十")


FIGS = [
    ("sj211a-fu-tian", f211a), ("sj211b-qu-chen", f211b),
    ("sj212a-da-tian", f212a), ("sj212b-yi-bing", f212b),
    ("sj213a-luo-shui", f213a), ("sj213b-liu-shi", f213b),
    ("sj214a-shang-shang", f214a), ("sj214b-zuo-you", f214b),
    ("sj215a-sang-hu", f215a), ("sj215b-ping-han", f215b),
    ("sj216a-yuan-yang", f216a), ("sj216b-jie-yang", f216b),
    ("sj217a-kui-bian", f217a), ("sj217b-qin-qi", f217b),
    ("sj218a-che-xia", f218a), ("sj218b-de-yin", f218b),
    ("sj219a-qing-ying", f219a), ("sj219b-chan-yan", f219b),
    ("sj220a-chu-yan", f220a), ("sj220b-zui-li", f220b),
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
