# -*- coding: utf-8 -*-
"""SJ201–SJ210 小雅谷风之什十篇二十图：图一名物，图二义理。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_batch_171_180 import (t, p, line, circ, rect, person, foot,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID, LINE_L,
                               mountain, tree, plant, grass, herb,
                               sun, bird, flag, wine, deer, horse_head)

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
            t(38, 62, "小 雅 · 谷 风 之 什", 9.0, RED, ls=1.0),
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


# ---------- 自造形 ----------
def L(*a, **k):
    return [line(*a, **k)]


def C(*a, **k):
    return [circ(*a, **k)]


def R(*a, **k):
    return [rect(*a, **k)]


def P(*a, **k):
    return [p(*a, **k)]


def wind(x, y, s=1.0):
    b = []
    for i in range(3):
        b.append(p(f"M {x-56*s} {y-18*s+i*18*s} Q {x-16*s} {y-34*s+i*18*s} {x+18*s} {y-18*s+i*18*s} Q {x+42*s} {y-6*s+i*18*s} {x+28*s} {y+2*s+i*18*s}", 0.2, DARK))
    return b


def raincloud(x, y, s=1.0):
    b = [p(f"M {x-54*s} {y-4*s} Q {x-40*s} {y-38*s} {x-10*s} {y-28*s} Q {x+8*s} {y-50*s} {x+30*s} {y-28*s} Q {x+58*s} {y-30*s} {x+56*s} {y-2*s} Q {x+26*s} {y+12*s} {x} {y+4*s} Q {x-28*s} {y+12*s} {x-54*s} {y-4*s} Z", 0.3, DARK)]
    for i in range(4):
        xx = x - 34*s + i*20*s
        b.append(line(xx, y+14*s, xx-6*s, y+44*s, 0.18, LIGHT))
    return b


def bundle(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y} Q {x} {y-20*s} {x+30*s} {y} L {x+24*s} {y+26*s} L {x-24*s} {y+26*s} Z", 0.28, DARK),
         line(x-30*s, y, x-38*s, y-14*s, 0.18, LIGHT),
         line(x+30*s, y, x+38*s, y-14*s, 0.18, LIGHT),
         line(x-16*s, y+8*s, x+16*s, y+8*s, 0.18, LIGHT)]
    return b


def artemisia(x, y, s=1.0, flower=True):
    """蒿属：直茎、羽状细裂叶、顶端伞形小花。"""
    b = [line(x, y+26*s, x, y-44*s, 0.24, DARK)]
    for i in range(3):
        yy = y + 12*s - i*20*s
        for side in (-1, 1):
            b.append(line(x, yy, x+side*30*s, yy-10*s, 0.18, LIGHT))
            for j in range(3):
                b.append(line(x+side*(12+6*j)*s, yy-4*s-2*j*s, x+side*(16+6*j)*s, yy-14*s-4*j*s, 0.13, LIGHT))
                b.append(line(x+side*(12+6*j)*s, yy-4*s-2*j*s, x+side*(8+6*j)*s, yy-14*s+2*j*s, 0.13, LIGHT))
    if flower:
        for i in range(5):
            b.append(circ(x-8*s+i*4*s, y-48*s-(i%2)*3*s, 1.6*s, 0.14, DARK))
    return b


def gui(x, y, s=1.0):
    """簋：圈足、双耳、圆腹、盖沿，腹中一匕。"""
    b = [p(f"M {x-28*s} {y-18*s} Q {x-30*s} {y+16*s} {x-16*s} {y+22*s} L {x+16*s} {y+22*s} Q {x+30*s} {y+16*s} {x+28*s} {y-18*s} Z", 0.3, DARK),
         line(x-32*s, y-18*s, x+32*s, y-18*s, 0.24, DARK),
         p(f"M {x-18*s} {y+22*s} L {x-22*s} {y+34*s} L {x+22*s} {y+34*s} L {x+18*s} {y+22*s}", 0.24, DARK),
         p(f"M {x-28*s} {y-4*s} Q {x-44*s} {y+2*s} {x-40*s} {y+14*s} Q {x-34*s} {y+2*s} {x-26*s} {y+2*s}", 0.2, DARK),
         p(f"M {x+28*s} {y-4*s} Q {x+44*s} {y+2*s} {x+40*s} {y+14*s} Q {x+34*s} {y+2*s} {x+26*s} {y+2*s}", 0.2, DARK),
         p(f"M {x-20*s} {y-18*s} Q {x} {y-34*s} {x+20*s} {y-18*s}", 0.2, LIGHT),
         circ(x-8*s, y-26*s, 1.4*s, 0.12, LIGHT), circ(x+2*s, y-29*s, 1.4*s, 0.12, LIGHT), circ(x+11*s, y-25*s, 1.4*s, 0.12, LIGHT),
         line(x+6*s, y-26*s, x-2*s, y+2*s, 0.16, LIGHT),
         circ(x+8*s, y-27*s, 3*s, 0.16, DARK)]
    return b


def gouqi(x, y, s=1.0):
    """枸杞：木本，弓垂枝，细叶，朱果。"""
    b = [p(f"M {x-38*s} {y+30*s} Q {x-26*s} {y-4*s} {x-8*s} {y-36*s}", 0.26, DARK),
         p(f"M {x-8*s} {y-36*s} Q {x+10*s} {y-14*s} {x+14*s} {y+18*s}", 0.2, DARK),
         p(f"M {x-24*s} {y+4*s} Q {x+4*s} {y+10*s} {x+32*s} {y+32*s}", 0.18, DARK)]
    for i in range(5):
        xx = x-28*s+i*13*s; yy = y-2*s-i*6*s
        b += [line(xx, yy, xx-10*s, yy-6*s, 0.12, LIGHT), line(xx, yy, xx+9*s, yy-7*s, 0.12, LIGHT)]
    for i in range(4):
        b += [circ(x-14*s+i*11*s, y+16*s+(i%2)*8*s, 2.4*s, 0.18, RED)]
    return b


def horse_profile(x, y, s=1.0):
    """马头颈侧影：长面、厚唇、双立耳、鬃、颈；不画眼。"""
    b = [p(f"M {x+34*s} {y-12*s} Q {x+38*s} {y-6*s} {x+34*s} {y} Q {x+26*s} {y+6*s} {x+16*s} {y+2*s} Q {x+6*s} {y-2*s} {x+4*s} {y-14*s} L {x} {y-30*s} L {x-6*s} {y-40*s} L {x+8*s} {y-40*s} L {x+14*s} {y-28*s} L {x+28*s} {y-16*s} Z", 0.3, DARK),
         p(f"M {x+4*s} {y-14*s} Q {x-8*s} {y+6*s} {x-26*s} {y+32*s} L {x-4*s} {y+34*s} Q {x+8*s} {y+14*s} {x+16*s} {y+2*s}", 0.26, DARK),
         p(f"M {x-6*s} {y-40*s} L {x-12*s} {y-58*s} L {x+0*s} {y-44*s}", 0.24, DARK),
         p(f"M {x+6*s} {y-40*s} L {x+12*s} {y-54*s} L {x+16*s} {y-38*s}", 0.24, DARK),
         p(f"M {x+34*s} {y-3*s} Q {x+30*s} {y+1*s} {x+25*s} {y+2*s}", 0.14, LIGHT)]
    for i in range(3):
        b.append(p(f"M {x-10*s+i*4*s} {y-28*s+i*10*s} Q {x-22*s+i*3*s} {y-14*s+i*10*s} {x-20*s+i*3*s} {y+0*s+i*10*s}", 0.14, LIGHT))
    return b


def horse4(x, y, s=1.0):
    b = []
    for i in range(4):
        b += horse_profile(x-78*s+i*52*s, y-2*s+(i%2)*8*s, 0.78)
    return b


def thorn_bush(x, y, s=1.0):
    """蒺藜：伏地蔓枝、羽状小叶、三角刺。"""
    b = [p(f"M {x-44*s} {y+24*s} Q {x-18*s} {y+4*s} {x-6*s} {y-28*s}", 0.24, DARK),
         p(f"M {x-30*s} {y+18*s} Q {x+4*s} {y+22*s} {x+34*s} {y+8*s}", 0.22, DARK),
         p(f"M {x-10*s} {y+8*s} Q {x+8*s} {y-12*s} {x+22*s} {y-28*s}", 0.3, DARK)]
    for i in range(6):
        xx = x-34*s+i*12*s; yy = y+16*s-(i%3)*14*s
        b.append(line(xx, yy, xx-7*s, yy+9*s, 0.12, LIGHT))
        b.append(line(xx, yy, xx+7*s, yy+9*s, 0.12, LIGHT))
    for i in range(5):
        xx = x-26*s+i*13*s; yy = y+4*s-(i%2)*12*s
        b.append(p(f"M {xx-5*s} {yy} L {xx} {yy-7*s} L {xx+5*s} {yy} Z", 0.18, DARK))
    return b


def bianzhong(x, y, s=1.0):
    """编钟：合瓦形、悬纽、三十六枚、钟口内凹。"""
    b = [p(f"M {x-20*s} {y-44*s} L {x+20*s} {y-44*s} L {x+28*s} {y+20*s} Q {x+22*s} {y+30*s} {x+8*s} {y+26*s} L {x} {y+18*s} L {x-8*s} {y+26*s} Q {x-22*s} {y+30*s} {x-28*s} {y+20*s} Z", 0.32, DARK),
         rect(x-12*s, y-56*s, 24*s, 12*s, 0.24, DARK),
         line(x-6*s, y-56*s, x-8*s, y-66*s, 0.2, DARK),
         line(x+6*s, y-56*s, x+8*s, y-66*s, 0.2, DARK),
         line(x-4*s, y-66*s, x+4*s, y-66*s, 0.2, DARK)]
    for i in range(3):
        for j in range(4):
            b.append(circ(x-18*s+j*12*s, y-28*s+i*12*s, 1.8*s, 0.14, DARK))
    return b


def bottle(x, y, s=1.0):
    b = [p(f"M {x-10*s} {y-36*s} L {x+10*s} {y-36*s} L {x+12*s} {y-18*s} Q {x+26*s} {y-4*s} {x+22*s} {y+20*s} Q {x} {y+30*s} {x-22*s} {y+20*s} Q {x-26*s} {y-4*s} {x-12*s} {y-18*s} Z", 0.3, DARK),
         line(x-11*s, y-36*s, x+11*s, y-36*s, 0.2, DARK)]
    return b


def bigjar(x, y, s=1.0):
    b = [p(f"M {x-24*s} {y-42*s} L {x+24*s} {y-42*s} L {x+28*s} {y-16*s} Q {x+34*s} {y+18*s} {x} {y+28*s} Q {x-34*s} {y+18*s} {x-28*s} {y-16*s} Z", 0.32, DARK),
         line(x-24*s, y-42*s, x+24*s, y-42*s, 0.24, DARK),
         p(f"M {x-30*s} {y+2*s} Q {x} {y+10*s} {x+30*s} {y+2*s}", 0.16, LIGHT)]
    return b


def tall_plant(x, y, s=1.0, kind=0):
    b = [line(x, y+24*s, x, y-48*s, 0.26, DARK)]
    for i in range(3):
        yy = y - 6*s + i*16*s
        b.append(p(f"M {x} {yy} Q {x-18*s} {yy-10*s} {x-28*s} {yy-24*s} Q {x-10*s} {yy-14*s} {x} {yy} Z", 0.18, LIGHT))
        b.append(p(f"M {x} {yy} Q {x+18*s} {yy-10*s} {x+28*s} {yy-24*s} Q {x+10*s} {yy-14*s} {x} {yy} Z", 0.18, LIGHT))
    if kind == 1:
        for i in range(4):
            b.append(circ(x-8*s+i*6*s, y-52*s, 1.8*s, 0.16, DARK))
    return b


def road(x, y, s=1.0):
    return [line(x-80*s, y+34*s, x+80*s, y-30*s, 0.26, DARK),
            line(x-80*s, y+44*s, x+80*s, y-20*s, 0.26, DARK)]


def loom(x, y, s=1.0):
    b = [rect(x-40*s, y-44*s, 80*s, 72*s, 0.3, DARK),
         line(x-40*s, y-44*s, x-40*s, y+28*s, 0.24, DARK),
         line(x+40*s, y-44*s, x+40*s, y+28*s, 0.24, DARK)]
    for i in range(7):
        b.append(line(x-32*s+i*10*s, y-38*s, x-32*s+i*10*s, y+22*s, 0.14, LIGHT))
    for i in range(3):
        b.append(line(x-40*s, y-30*s+i*20*s, x+40*s, y-30*s+i*20*s, 0.14, LIGHT))
    return b


def star_dots(x, y, pts, s=1.0, join=False):
    b = []
    for dx, dy in pts:
        b.append(circ(x+dx*s, y+dy*s, 2.2*s, 0.2, DARK))
    if join:
        for i in range(len(pts)-1):
            b.append(line(x+pts[i][0]*s, y+pts[i][1]*s, x+pts[i+1][0]*s, y+pts[i+1][1]*s, 0.16, LIGHT))
    return b


def winnow(x, y, s=1.0):
    b = [p(f"M {x-50*s} {y-20*s} L {x+50*s} {y-20*s} L {x+36*s} {y+28*s} L {x-36*s} {y+28*s} Z", 0.3, DARK)]
    for i in range(5):
        b.append(line(x-40*s+i*18*s, y-14*s, x-30*s+i*14*s, y+22*s, 0.14, LIGHT))
    return b


def dipper(x, y, s=1.0):
    b = star_dots(x, y, ((-30,-20),(10,-24),(24,4),(-18,10)), s)
    for a, c in (((-30,-20),(-64,-26)), ((-64,-26),(-82,-4),)):
        b += [circ(x+a[0]*s, y+a[1]*s, 2.2*s, 0.2, DARK), line(x+a[0]*s, y+a[1]*s, x+c[0]*s, y+c[1]*s, 0.16, LIGHT)]
    b += [circ(x-82*s, y-4*s, 2.2*s, 0.2, DARK), line(x-30*s, y-20*s, x+10*s, y-24*s, 0.16, LIGHT),
          line(x+10*s, y-24*s, x+24*s, y+4*s, 0.16, LIGHT), line(x+24*s, y+4*s, x-18*s, y+10*s, 0.16, LIGHT),
          line(x-18*s, y+10*s, x-30*s, y-20*s, 0.16, LIGHT)]
    return b


def bed(x, y, s=1.0):
    b = [rect(x-48*s, y-12*s, 96*s, 26*s, 0.3, DARK),
         line(x-48*s, y-12*s, x-48*s, y+34*s, 0.2, DARK),
         line(x+48*s, y-12*s, x+48*s, y+34*s, 0.2, DARK),
         line(x-58*s, y-22*s, x-48*s, y-12*s, 0.18, LIGHT),
         p(f"M {x-40*s} {y-12*s} Q {x-20*s} {y-34*s} {x} {y-16*s} Q {x+16*s} {y-4*s} {x+30*s} {y-12*s}", 0.16, LIGHT)]
    return b


def cart(x, y, s=1.0):
    b = [rect(x-42*s, y-34*s, 84*s, 30*s, 0.28, DARK),
         circ(x-38*s, y+12*s, 22*s, 0.28, DARK),
         circ(x+38*s, y+12*s, 22*s, 0.28, DARK),
         line(x-42*s, y-34*s, x-54*s, y-50*s, 0.2, DARK),
         line(x+42*s, y-34*s, x+54*s, y-50*s, 0.2, DARK)]
    for i in range(6):
        b.append(line(x-28*s+i*11*s, y-30*s, x-28*s+i*11*s, y-6*s, 0.12, LIGHT))
    return b


def dust(x, y, s=1.0):
    b = []
    for i in range(7):
        b.append(circ(x-44*s+i*15*s, y+10*s-(i%3)*8*s, 2.0*s, 0.16, LIGHT))
    b += [p(f"M {x-50*s} {y+30*s} Q {x-10*s} {y+16*s} {x+28*s} {y+30*s} Q {x+46*s} {y+36*s} {x+54*s} {y+28*s}", 0.16, LIGHT)]
    return b


def bell(x, y, s=1.0):
    b = [p(f"M {x-22*s} {y-38*s} Q {x-28*s} {y-14*s} {x-30*s} {y+18*s} L {x+30*s} {y+18*s} Q {x+28*s} {y-14*s} {x+22*s} {y-38*s} Z", 0.3, DARK),
         line(x-22*s, y-38*s, x+22*s, y-38*s, 0.24, DARK),
         circ(x, y+12*s, 4*s, 0.18, DARK),
         line(x, y-38*s, x, y-52*s, 0.2, DARK)]
    return b


def water(x, y, w=140, s=1.0):
    b = []
    for i in range(3):
        b.append(p(f"M {x-w/2} {y+i*12*s} Q {x-w/4} {y-6*s+i*12*s} {x} {y+i*12*s} Q {x+w/4} {y+6*s+i*12*s} {x+w/2} {y+i*12*s}", 0.2, LIGHT))
    return b


def qin(x, y, s=1.0):
    b = [rect(x-60*s, y-13*s, 120*s, 26*s, 0.3, DARK),
         line(x-60*s, y-13*s, x-70*s, y-9*s, 0.18, DARK), line(x-70*s, y-9*s, x-70*s, y+9*s, 0.18, DARK),
         line(x+60*s, y-13*s, x+70*s, y-9*s, 0.18, DARK), line(x+70*s, y-9*s, x+70*s, y+9*s, 0.18, DARK)]
    for i in range(5):
        b.append(line(x-56*s, y-8*s+i*4*s, x+56*s, y-8*s+i*4*s, 0.14, LIGHT))
    return b


def sheng(x, y, s=1.0):
    b = [p(f"M {x-26*s} {y+22*s} Q {x} {y+8*s} {x+26*s} {y+22*s}", 0.22, DARK)]
    for i in range(7):
        xx = x - 24*s + i*8*s
        b.append(line(xx, y+19*s, xx, y-32*s-(i%3)*7*s, 0.17, DARK))
    b += [line(x-27*s, y+14*s, x+27*s, y+14*s, 0.16, LIGHT),
          line(x-24*s, y+22*s, x-24*s, y+30*s, 0.14, DARK), line(x+24*s, y+22*s, x+24*s, y+30*s, 0.14, DARK)]
    return b


def qing(x, y, s=1.0):
    b = [p(f"M {x-34*s} {y-10*s} Q {x-6*s} {y-34*s} {x+22*s} {y-26*s} L {x+32*s} {y+2*s} Q {x+8*s} {y+14*s} {x-4*s} {y+22*s} Q {x-22*s} {y+16*s} {x-34*s} {y-10*s} Z", 0.3, DARK),
         circ(x-4*s, y-18*s, 2.4*s, 0.18, DARK),
         line(x-4*s, y-18*s, x-2*s, y-44*s, 0.16, LIGHT)]
    return b


def thorn(x, y, s=1.0):
    b = [p(f"M {x-34*s} {y+26*s} Q {x-10*s} {y-30*s} {x+8*s} {y-38*s} Q {x+14*s} {y-10*s} {x+4*s} {y+20*s} Q {x+30*s} {y+8*s} {x+38*s} {y+20*s}", 0.28, DARK)]
    for i in range(5):
        xx = x-20*s+i*12*s; yy = y+10*s-i*8*s
        b.append(line(xx, yy, xx-8*s, yy-12*s, 0.14, LIGHT))
        b.append(line(xx, yy, xx+8*s, yy-10*s, 0.14, LIGHT))
    return b


def millet(x, y, s=1.0):
    b = []
    for i in range(3):
        xx = x-24*s+i*24*s
        b.append(line(xx, y+26*s, xx, y-42*s, 0.22, DARK))
        b.append(p(f"M {xx} {y-42*s} Q {xx-10*s} {y-56*s} {xx} {y-64*s} Q {xx+10*s} {y-56*s} {xx} {y-42*s} Z", 0.18, LIGHT))
        b.append(p(f"M {xx} {y-10*s} L {xx-14*s} {y-24*s} L {xx} {y-18*s} Z", 0.14, LIGHT))
    return b


def granary(x, y, s=1.0):
    b = [p(f"M {x-44*s} {y-12*s} L {x-36*s} {y-42*s} L {x+36*s} {y-42*s} L {x+44*s} {y-12*s} Z", 0.3, DARK),
         p(f"M {x-44*s} {y-12*s} L {x+44*s} {y-12*s} L {x+38*s} {y+30*s} L {x-38*s} {y+30*s} Z", 0.3, DARK),
         line(x-44*s, y-12*s, x+44*s, y-12*s, 0.2, DARK)]
    for i in range(4):
        b.append(line(x-30*s+i*20*s, y-36*s, x-30*s+i*20*s, y+24*s, 0.12, LIGHT))
    return b


def zu(x, y, s=1.0):
    b = [rect(x-44*s, y-18*s, 88*s, 18*s, 0.28, DARK),
         line(x-34*s, y, x-34*s, y+28*s, 0.2, DARK), line(x+34*s, y, x+34*s, y+28*s, 0.2, DARK),
         line(x-44*s, y-18*s, x-50*s, y-28*s, 0.18, LIGHT), line(x+44*s, y-18*s, x+50*s, y-28*s, 0.18, LIGHT)]
    return b


def dou(x, y, s=1.0):
    b = [p(f"M {x-28*s} {y-22*s} L {x+28*s} {y-22*s} L {x+20*s} {y+2*s} L {x-20*s} {y+2*s} Z", 0.28, DARK),
         line(x-10*s, y+2*s, x-10*s, y+30*s, 0.18, DARK),
         line(x+10*s, y+2*s, x+10*s, y+30*s, 0.18, DARK),
         line(x-18*s, y+30*s, x+18*s, y+30*s, 0.18, DARK)]
    return b


def field(x, y, s=1.0):
    b = [rect(x-62*s, y-38*s, 124*s, 76*s, 0.26, DARK)]
    for i in range(3):
        b.append(line(x-62*s, y-38*s+i*25*s, x+62*s, y-38*s+i*25*s, 0.14, LIGHT))
    for i in range(4):
        b.append(line(x-62*s+i*31*s, y-38*s, x-62*s+i*31*s, y+38*s, 0.14, LIGHT))
    return b


def snow(x, y, s=1.0):
    b = []
    for i in range(14):
        xx = x-54*s+(i*17*s)%108; yy = y-20*s+(i*23*s)%70
        b.append(circ(xx, yy, 1.5*s, 0.1, LIGHT))
    return b


def melon(x, y, s=1.0):
    b = [circ(x, y, 24*s, 0.3, DARK),
         p(f"M {x-34*s} {y+18*s} Q {x-14*s} {y+8*s} {x} {y+24*s} Q {x+18*s} {y+36*s} {x+34*s} {y+16*s}", 0.16, LIGHT),
         p(f"M {x} {y-24*s} Q {x-10*s} {y-40*s} {x-18*s} {y-28*s}", 0.16, LIGHT)]
    for i in range(3):
        b.append(line(x-12*s+i*10*s, y-12*s, x-16*s+i*10*s, y+12*s, 0.12, LIGHT))
    return b


def hut(x, y, s=1.0):
    b = [rect(x-26*s, y-24*s, 52*s, 44*s, 0.26, DARK),
         p(f"M {x-32*s} {y-24*s} L {x} {y-48*s} L {x+32*s} {y-24*s} Z", 0.26, DARK),
         rect(x-8*s, y-10*s, 16*s, 30*s, 0.18, DARK)]
    return b


def knife(x, y, s=1.0):
    b = [p(f"M {x-40*s} {y-8*s} L {x+18*s} {y-24*s} L {x+40*s} {y-4*s} L {x+16*s} {y+4*s} Z", 0.28, DARK),
         line(x-40*s, y-8*s, x-58*s, y+6*s, 0.2, DARK),
         circ(x+28*s, y+4*s, 3*s, 0.16, DARK)]
    return b


def sun_rays(x, y, s=1.0):
    b = [circ(x, y, 24*s, 0.3, DARK)]
    for i in range(8):
        a = i * 3.14159 / 4
        b.append(line(x+26*s*__import__('math').cos(a), y+26*s*__import__('math').sin(a), x+38*s*__import__('math').cos(a), y+38*s*__import__('math').sin(a), 0.18, LIGHT))
    return b


def frost_grass(x, y, s=1.0):
    b = []
    for i in range(4):
        xx = x-30*s+i*20*s
        b += [line(xx, y+26*s, xx, y-26*s, 0.2, DARK),
              line(xx, y-8*s, xx-8*s, y-18*s, 0.14, LIGHT),
              line(xx, y-12*s, xx+8*s, y-22*s, 0.14, LIGHT)]
    return b


def empty_bottle(x, y, s=1.0):
    return bottle(x, y, s) + [line(x-8*s, y-4*s, x+8*s, y-4*s, 0.12, LIGHT)]


def flag3(x, y, s=1.0):
    b = []
    for i in range(3):
        b += flag(x-60*s+i*58*s, y, 0.55)
    return b


def river(x, y, s=1.0):
    return water(x, y, 150, s)


def friend_pair(x, y, s=1.0, close=False):
    b = person(x-26*s, y+30*s, 52*s, 18*s) + person(x+26*s, y+30*s, 52*s, 18*s)
    if close:
        b.append(line(x-14*s, y+2*s, x+2*s, y+2*s, 0.2, LIGHT))
    return b


def f201a():
    return mfig("谷风　风·雨·弃", "习习谷风，维风及雨",
                [(lambda x, y: wind(x-8, y-14, 0.95) + raincloud(x+22, y+26, 0.8), "维风及雨"),
                 (lambda x, y: friend_pair(x, y-6, 0.95, True) + L(x-34, y+40, x+34, y+40, 0.14, LIGHT) + L(x-22, y+30, x-2, y+6, 0.16, LIGHT) + L(x+2, y+6, x+22, y+30, 0.16, LIGHT), "寘予于怀"),
                 (lambda x, y: road(x, y+12, 0.85) + bundle(x+16, y+16, 0.9) + L(x+44, y+26, x+54, y+30, 0.12, LIGHT), "弃予如遗")],
                "图一 · 谷风　习习谷风，维风及雨", "习习谷风，维风及雨。", "二百零一")


def f201b():
    return bfig("谷风　同患·共安·相弃", "忘大德，思小怨",
                [("同患", "将恐将惧，维予与女；风雨同舟", "共"),
                 ("共安", "将安将乐，女转弃予；安则转脸", "安"),
                 ("相弃", "忘我大德，思我小怨；大德一忘，小怨放大", "弃")],
                "风可雨，友不可弃；忘大德而思小怨，交之所以绝。", "二百零一")


def f202a():
    return mfig("蓼莪　莪·瓶罍·风", "蓼蓼者莪，匪莪伊蒿",
                [(lambda x, y: artemisia(x-42, y+12, 0.95, True) + artemisia(x+38, y+12, 0.88, True), "莪与蒿"),
                 (lambda x, y: bottle(x-24, y+18, 0.85) + bigjar(x+34, y+10, 0.9), "缾罄罍耻"),
                 (lambda x, y: mountain(x, y+18, 0.62) + wind(x+44, y-18, 0.65), "南山飘风")],
                "图一 · 蓼莪　蓼蓼者莪，匪莪伊蒿", "蓼蓼者莪，匪莪伊蒿。", "二百零二")


def f202b():
    return bfig("蓼莪　生·鞠·报", "欲报之德，昊天罔极",
                [("生", "父兮生我，母兮鞠我；生养是恩之始", "生"),
                 ("鞠", "拊我畜我，长我育我；顾复腹我，九恩连写", "鞠"),
                 ("报", "欲报之德，昊天罔极；恩无穷，报无及", "报")],
                "莪可蒿，恩不可报；昊天罔极，不在天，在无终养。", "二百零二")


def f203a():
    return mfig("大东　簋飧·周道·织女", "周道如砥，其直如矢",
                [(lambda x, y: gui(x-6, y+8, 0.95) + L(x-54, y+30, x+46, y+30, 0.14, LIGHT), "有饛簋飧"),
                 (lambda x, y: road(x, y+6, 1.0), "周道如砥"),
                 (lambda x, y: star_dots(x, y-8, ((-22,-18),(2,-26),(22,-6)), 0.9, True) + L(x-38, y+12, x-9, y+12, 0.12, LIGHT) + L(x-12, y+18, x+18, y+18, 0.12, LIGHT) + L(x+14, y+24, x+42, y+24, 0.12, LIGHT) + L(x+30, y-4, x+48, y+2, 0.14, LIGHT), "织女七襄")],
                "图一 · 大东　周道如砥，其直如矢", "周道如砥，其直如矢。", "二百零三")


def f203b():
    return bfig("大东　东人·西人·天象", "有名而无用",
                [("东人", "东人之子，职劳不来；织空而役不止", "东"),
                 ("西人", "西人之子，粲粲衣服；劳者不得，富者得官", "西"),
                 ("天象", "箕不能簸，斗不能挹；天器亦空，何况人官", "天")],
                "道可砥，役不可偏；箕斗在天，杼柚在地。", "二百零三")


def f204a():
    return mfig("四月　暑·秋·冬", "四月维夏，六月徂暑",
                [(lambda x, y: sun_rays(x, y-6, 0.95) + L(x-50, y+34, x+50, y+34, 0.16, LIGHT), "四月维夏"),
                 (lambda x, y: herb(x-32, y+14, 0.6) + herb(x+4, y+18, 0.5) + C(x+38, y+22, 1.8, 0.14, LIGHT), "百卉具腓"),
                 (lambda x, y: mountain(x, y+20, 0.62) + wind(x+38, y-10, 0.7), "冬日烈烈")],
                "图一 · 四月　四月维夏，六月徂暑", "四月维夏，六月徂暑。", "二百零四")


def f204b():
    return bfig("四月　暑·腓·独", "告哀不是求怜，是记岁",
                [("暑", "四月维夏，六月徂暑；天时越热，人越觉弃", "暑"),
                 ("腓", "秋日凄凄，百卉具腓；草病，人亦病", "腓"),
                 ("独", "民莫不谷，我独何害；众皆有养，我独受害", "独")],
                "日可暑，政不可酷；告哀不是求怜，是记岁。", "二百零四")


def f205a():
    return mfig("北山　采杞·四牡·床行", "陟彼北山，言采其杞",
                [(lambda x, y: mountain(x-26, y+18, 0.55) + gouqi(x+34, y+20, 0.72), "陟彼北山"),
                 (lambda x, y: horse4(x, y+4, 0.9) + L(x-62, y+38, x+62, y+38, 0.12, LIGHT), "四牡彭彭"),
                 (lambda x, y: bed(x-40, y+12, 0.8) + road(x+42, y+4, 0.5), "息偃与行")],
                "图一 · 北山　陟彼北山，言采其杞", "陟彼北山，言采其杞。", "二百零五")


def f205b():
    return bfig("北山　王土·不均·劳逸", "同一天下，不同一役",
                [("王土", "溥天之下，莫非王土；率土之滨，莫非王臣", "土"),
                 ("不均", "大夫不均，我从事独贤；不均不在名分，在分派", "均"),
                 ("劳逸", "或燕燕居息，或尽瘁事国；六「或」并排，不辩自明", "劳")],
                "土可广，役不可不均；北山采杞，劳者自记。", "二百零五")


def f206a():
    return mfig("无将大车　车·尘·忧", "无将大车，祇自尘兮",
                [(lambda x, y: cart(x, y+8, 0.9), "无将大车"),
                 (lambda x, y: dust(x, y+6, 0.95), "维尘冥冥"),
                 (lambda x, y: person(x, y+26, 58, 20) + P(f"M {x-18} {y-4} Q {x} {y-24} {x+18} {y-4}", 0.18, LIGHT), "祇自重兮")],
                "图一 · 无将大车　无将大车，祇自尘兮", "无将大车，祇自尘兮。", "二百零六")


def f206b():
    return bfig("无将大车　车·尘·忧", "尘在车后，忧在自心",
                [("车", "大车是牛车，不是将军；可推，非人人可推", "车"),
                 ("尘", "推车时不见尘，停下才见；小人之害，常在事后", "尘"),
                 ("忧", "无思百忧，祇自重兮；止手，也止心", "忧")],
                "车可推，小人不可将；尘在车后，忧在自心。", "二百零六")


def f207a():
    return mfig("小明　艽野·岁暮·采萧", "我征徂西，至于艽野",
                [(lambda x, y: mountain(x-30, y+22, 0.55) + grass(x+30, y+26, 0.7, 5), "至于艽野"),
                 (lambda x, y: C(x, y-14, 16, 0.28, DARK) + L(x-22, y+20, x+24, y+24, 0.14, LIGHT), "岁聿云莫"),
                 (lambda x, y: tall_plant(x-18, y+18, 0.8, 0) + tall_plant(x+26, y+18, 0.7, 1), "采萧获菽")],
                "图一 · 小明　我征徂西，至于艽野", "我征徂西，至于艽野。", "二百零七")


def f207b():
    return bfig("小明　往·归·靖共", "畏罪罟而不敢归",
                [("往", "昔我往矣，日月方除；初春出征，岁暮未还", "往"),
                 ("归", "岂不怀归？畏此罪罟；想归而不敢归，不是路远", "归"),
                 ("靖共", "靖共尔位，正直是与；不能退出，就守住", "守")],
                "天可照，仕不可苟；畏罪罟而不敢归，故以靖共自守。", "二百零七")


def f208a():
    return mfig("鼓钟　钟·淮水·琴瑟", "鼓钟将将，淮水汤汤",
                [(lambda x, y: bianzhong(x, y+14, 0.95), "鼓钟将将"),
                 (lambda x, y: water(x, y+8, 150, 0.9), "淮水汤汤"),
                 (lambda x, y: qing(x-30, y-24, 0.72) + qin(x-4, y+32, 0.78) + sheng(x+50, y+16, 0.72), "笙磬同音")],
                "图一 · 鼓钟　鼓钟将将，淮水汤汤", "鼓钟将将，淮水汤汤。", "二百零八")


def f208b():
    return bfig("鼓钟　声·水·德", "声在耳，德在心",
                [("声", "鼓钟将将、喈喈、钦钦；声越洪，思越远", "声"),
                 ("水", "淮水汤汤、湝湝、三洲；水越远，心越伤", "水"),
                 ("德", "淑人君子，其德不回；德不回，声才不回", "德")],
                "钟可鸣，德不可忘；淮水汤汤，声在耳，德在心。", "二百零八")


def f209a():
    return mfig("楚茨　茨·黍稷·俎豆", "楚楚者茨，言抽其棘",
                [(lambda x, y: thorn_bush(x-4, y+8, 0.95) + L(x-44, y+34, x+42, y+30, 0.14, LIGHT), "楚楚者茨"),
                 (lambda x, y: millet(x-30, y+16, 0.8) + granary(x+34, y+10, 0.65), "我仓既盈"),
                 (lambda x, y: zu(x-24, y+6, 0.7) + dou(x+34, y+6, 0.8), "为俎为豆")],
                "图一 · 楚茨　楚楚者茨，言抽其棘", "楚楚者茨，言抽其棘。", "二百零九")


def f209b():
    return bfig("楚茨　种·祭·燕", "神嗜饮食，所嗜在诚",
                [("种", "我蓺黍稷，仓盈庾亿；祭从田来", "种"),
                 ("祭", "絜尔牛羊，祝祭于祊；礼不是仪式，是次序", "祭"),
                 ("燕", "诸父兄弟，备言燕私；礼终不是散场，是亲近", "燕")],
                "茨可抽，礼不可废；神嗜饮食，所嗜在诚。", "二百零九")


def f210a():
    return mfig("信南山　甸·雨雪·瓜庐", "信彼南山，维禹甸之",
                [(lambda x, y: mountain(x-30, y+18, 0.55) + field(x+34, y+20, 0.55), "维禹甸之"),
                 (lambda x, y: raincloud(x, y-18, 0.8) + snow(x, y+12, 0.85), "雨雪雰雰"),
                 (lambda x, y: melon(x-22, y+6, 0.9) + melon(x+12, y+20, 0.7) + hut(x+44, y+12, 0.7), "疆埸有瓜")],
                "图一 · 信南山　信彼南山，维禹甸之", "信彼南山，维禹甸之。", "二百一十")


def f210b():
    return bfig("信南山　甸·田·祭", "禹功在亩，曾孙在礼",
                [("甸", "维禹甸之；一张田契，往上数到禹", "甸"),
                 ("田", "我疆我理，南东其亩；礼的根在土", "田"),
                 ("祭", "是烝是享，苾苾芬芬；祭从诚来", "祭")],
                "山可甸，田不可荒；禹功在亩，曾孙在礼。", "二百一十")


FIGS = [
    ("sj201a-gu-feng", f201a), ("sj201b-qi-yu", f201b),
    ("sj202a-liao-e", f202a), ("sj202b-wu-ji", f202b),
    ("sj203a-da-dong", f203a), ("sj203b-xi-dong", f203b),
    ("sj204a-si-yue", f204a), ("sj204b-gao-ai", f204b),
    ("sj205a-bei-shan", f205a), ("sj205b-bu-jun", f205b),
    ("sj206a-da-che", f206a), ("sj206b-wu-you", f206b),
    ("sj207a-xiao-ming", f207a), ("sj207b-jing-gong", f207b),
    ("sj208a-gu-zhong", f208a), ("sj208b-de-bu-wang", f208b),
    ("sj209a-chu-ci", f209a), ("sj209b-shen-xiang", f209b),
    ("sj210a-xin-nan-shan", f210a), ("sj210b-yu-gong", f210b),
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
