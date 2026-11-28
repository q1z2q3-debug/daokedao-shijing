# -*- coding: utf-8 -*-
"""SJ181–SJ190 小雅鸿雁之什十篇二十图：图一名物，图二义理。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_batch_171_180 import (t, p, line, circ, rect, person, foot,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID, LINE_L,
                               fish, falcon, flag, bell, wine, deer, mountain, tree, plant, herb, horse_head)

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
            t(38, 62, "小 雅 · 鸿 雁 之 什", 9.0, RED, ls=1.0),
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


def mfig(title, sub, items, foot_text, quote, zh_no):
    s = head(title, sub, zh_no)
    xs = (54, 274, 496)
    for i, (fn, cap) in enumerate(items):
        x = xs[i]
        s += panel(x, 150, 210, 260)
        r = fn(x + 105, 360)
        s += [r] if isinstance(r, str) else r
        s.append(t(x + 105, 426, cap, 7.8, DARK, "middle"))
    s += foot(foot_text, quote)
    return "".join(s)


def water(x, y, w=120, color=LIGHT):
    b = []
    for i in range(3):
        b.append(p(f"M {x-w/2} {y+i*10} Q {x-w/4} {y-6+i*10} {x} {y+i*10} Q {x+w/4} {y+6+i*10} {x+w/2} {y+i*10}", 0.2, color))
    return b


def goose(x, y, s=1.0, flap=False):
    """鸿雁：厚身、长颈、扁喙、蹼足；飞行时双翼展开。"""
    b = [p(f"M {x-32*s} {y-10*s} Q {x-12*s} {y-28*s} {x+16*s} {y-22*s} Q {x+34*s} {y-16*s} {x+30*s} {y-2*s} Q {x+22*s} {y+14*s} {x-6*s} {y+14*s} Q {x-26*s} {y+12*s} {x-32*s} {y-10*s} Z", 0.32, INK),
         p(f"M {x-30*s} {y-8*s} L {x-46*s} {y-18*s} L {x-42*s} {y-2*s} Z", 0.2, INK),
         p(f"M {x+16*s} {y-18*s} Q {x+30*s} {y-44*s} {x+26*s} {y-68*s} L {x+34*s} {y-70*s} Q {x+40*s} {y-44*s} {x+30*s} {y-10*s} Z", 0.3, INK),
         circ(x+30*s, y-72*s, 7*s, 0.22, INK),
         p(f"M {x+36*s} {y-72*s} L {x+50*s} {y-69*s} L {x+36*s} {y-65*s} Z", 0.18, INK),
         line(x+8*s, y+14*s, x+6*s, y+28*s, 0.22, INK),
         line(x-8*s, y+14*s, x-10*s, y+28*s, 0.22, INK),
         line(x+6*s, y+28*s, x, y+29*s, 0.16, INK),
         line(x-10*s, y+28*s, x-16*s, y+29*s, 0.16, INK)]
    if flap:
        b += [p(f"M {x-6*s} {y-18*s} Q {x-36*s} {y-44*s} {x-58*s} {y-30*s} Q {x-34*s} {y-14*s} {x-8*s} {y-6*s} Z", 0.26, INK),
              p(f"M {x+4*s} {y-16*s} Q {x+18*s} {y-44*s} {x+38*s} {y-48*s} Q {x+30*s} {y-20*s} {x+8*s} {y-4*s} Z", 0.26, INK),
              line(x-42*s, y-32*s, x-20*s, y-18*s, 0.18, LIGHT),
              line(x+18*s, y-40*s, x+32*s, y-30*s, 0.18, LIGHT)]
    else:
        b += [p(f"M {x-12*s} {y-16*s} Q {x+2*s} {y-30*s} {x+18*s} {y-18*s} Q {x+8*s} {y-6*s} {x-10*s} {y-2*s} Z", 0.22, LIGHT),
              p(f"M {x-8*s} {y-12*s} Q {x+2*s} {y-18*s} {x+12*s} {y-12*s}", 0.18, LIGHT)]
    return b


def torch(x, y, s=1.0):
    b = [line(x, y, x, y-90*s, 0.34, DARK),
         line(x-22*s, y, x+22*s, y, 0.22, DARK),
         p(f"M {x-18*s} {y-92*s} Q {x} {y-82*s} {x+18*s} {y-92*s} L {x+12*s} {y-112*s} L {x-12*s} {y-112*s} Z", 0.3, DARK),
         p(f"M {x} {y-112*s} Q {x-18*s} {y-142*s} {x} {y-168*s} Q {x+16*s} {y-142*s} {x} {y-112*s} Z", 0.28, RED),
         p(f"M {x} {y-118*s} Q {x-6*s} {y-136*s} {x} {y-150*s}", 0.18, LIGHT),
         line(x-10*s, y-4*s, x-16*s, y+6*s, 0.2, LIGHT),
         line(x+10*s, y-4*s, x+16*s, y+6*s, 0.2, LIGHT)]
    return b


def wall(x, y, s=1.0, rows=3, cols=4):
    b = [rect(x-60*s, y-70*s, 120*s, 70*s, 0.32, DARK)]
    for r in range(rows):
        yy = y - 70*s + r*23*s
        b.append(line(x-60*s, yy, x+60*s, yy, 0.2, LIGHT))
        off = 0 if r % 2 == 0 else 15*s
        for c in range(cols):
            xx = x-60*s + off + c*30*s
            if x-60*s < xx < x+60*s:
                b.append(line(xx, yy, xx, yy+23*s, 0.18, LIGHT))
    b.append(line(x-60*s, y, x+60*s, y, 0.34, DARK))
    return b


def crane(x, y, s=1.0):
    """鹤：厚身、折翼、尾羽、长颈、长喙、长足。"""
    b = [p(f"M {x-34*s} {y-8*s} Q {x-18*s} {y-32*s} {x+16*s} {y-26*s} Q {x+36*s} {y-18*s} {x+28*s} {y-2*s} Q {x+16*s} {y+14*s} {x-10*s} {y+14*s} Q {x-30*s} {y+8*s} {x-34*s} {y-8*s} Z", 0.32, INK),
         p(f"M {x-34*s} {y-8*s} L {x-52*s} {y-24*s} L {x-48*s} {y-2*s} L {x-56*s} {y+4*s}", 0.2, INK),
         p(f"M {x-18*s} {y-22*s} Q {x+2*s} {y-42*s} {x+18*s} {y-20*s} Q {x+4*s} {y-8*s} {x-16*s} {y-8*s} Z", 0.24, LIGHT),
         line(x-8*s, y-30*s, x+4*s, y-16*s, 0.16, LIGHT),
         line(x+2*s, y-32*s, x+14*s, y-18*s, 0.16, LIGHT),
         p(f"M {x+14*s} {y-22*s} Q {x+26*s} {y-60*s} {x+22*s} {y-96*s} L {x+32*s} {y-98*s} Q {x+38*s} {y-60*s} {x+28*s} {y-10*s} Z", 0.28, INK),
         circ(x+27*s, y-100*s, 8*s, 0.24, INK),
         p(f"M {x+34*s} {y-100*s} L {x+62*s} {y-105*s} L {x+34*s} {y-93*s} Z", 0.18, INK),
         line(x, y+14*s, x-2*s, y+42*s, 0.24, INK),
         line(x-12*s, y+14*s, x-14*s, y+42*s, 0.24, INK),
         line(x-2*s, y+42*s, x-8*s, y+43*s, 0.16, INK),
         line(x-14*s, y+42*s, x-20*s, y+43*s, 0.16, INK)]
    return b


def rock(x, y, s=1.0):
    b = [p(f"M {x-44*s} {y} L {x-38*s} {y-34*s} L {x-16*s} {y-58*s} L {x+12*s} {y-48*s} L {x+34*s} {y-22*s} L {x+42*s} {y} Z", 0.34, DARK),
         p(f"M {x-30*s} {y-16*s} Q {x-6*s} {y-32*s} {x+20*s} {y-20*s}", 0.2, LIGHT),
         p(f"M {x-8*s} {y-4*s} L {x-4*s} {y-28*s}", 0.18, LIGHT)]
    return b


def armor(x, y, s=1.0):
    """甲胄：盔、肩、胸甲、腰带、裙甲，见制不见人。"""
    b = [
        # 盔
        p(f"M {x-18*s} {y-112*s} Q {x} {y-132*s} {x+18*s} {y-112*s} L {x+14*s} {y-92*s} L {x-14*s} {y-92*s} Z", 0.3, INK),
        p(f"M {x-20*s} {y-108*s} Q {x-30*s} {y-92*s} {x-22*s} {y-82*s}", 0.22, LIGHT),
        p(f"M {x+20*s} {y-108*s} Q {x+30*s} {y-92*s} {x+22*s} {y-82*s}", 0.22, LIGHT),
        line(x, y-130*s, x, y-146*s, 0.24, RED),
        p(f"M {x} {y-146*s} Q {x-8*s} {y-156*s} {x-14*s} {y-150*s}", 0.18, RED),
        # 肩甲
        p(f"M {x-34*s} {y-70*s} Q {x-64*s} {y-64*s} {x-58*s} {y-40*s} Q {x-44*s} {y-34*s} {x-28*s} {y-44*s}", 0.3, INK),
        p(f"M {x+34*s} {y-70*s} Q {x+64*s} {y-64*s} {x+58*s} {y-40*s} Q {x+44*s} {y-34*s} {x+28*s} {y-44*s}", 0.3, INK),
        # 胸甲
        p(f"M {x-28*s} {y-78*s} L {x-34*s} {y-40*s} L {x-28*s} {y+6*s} L {x+28*s} {y+6*s} L {x+34*s} {y-40*s} L {x+28*s} {y-78*s} L {x+10*s} {y-86*s} L {x} {y-70*s} L {x-10*s} {y-86*s} Z", 0.34, INK),
        line(x-26*s, y-60*s, x+26*s, y-60*s, 0.2, LIGHT),
        line(x-28*s, y-36*s, x+28*s, y-36*s, 0.2, LIGHT),
        line(x-28*s, y-12*s, x+28*s, y-12*s, 0.24, DARK),
        # 裙甲
        line(x-26*s, y+4*s, x-32*s, y+34*s, 0.24, DARK),
        line(x, y+4*s, x, y+38*s, 0.24, DARK),
        line(x+26*s, y+4*s, x+32*s, y+34*s, 0.24, DARK),
        line(x-32*s, y+34*s, x+32*s, y+34*s, 0.26, DARK),
    ]
    return b


def colt(x, y, s=1.0):
    """白马：厚身、短颈、大头、四长足、鬃尾。"""
    b = [p(f"M {x-50*s} {y-40*s} Q {x-36*s} {y-64*s} {x-4*s} {y-62*s} Q {x+24*s} {y-60*s} {x+34*s} {y-40*s} L {x+28*s} {y-10*s} Q {x-2*s} {y-2*s} {x-36*s} {y-10*s} Z", 0.32, INK),
         p(f"M {x+22*s} {y-56*s} Q {x+30*s} {y-76*s} {x+38*s} {y-86*s} L {x+52*s} {y-88*s} Q {x+48*s} {y-70*s} {x+36*s} {y-42*s}", 0.3, INK),
         p(f"M {x+48*s} {y-90*s} L {x+70*s} {y-86*s} Q {x+76*s} {y-82*s} {x+68*s} {y-78*s} L {x+50*s} {y-82*s} Z", 0.24, INK),
         circ(x+58*s, y-86*s, 3*s, 0.18, LIGHT),
         p(f"M {x+54*s} {y-92*s} L {x+56*s} {y-110*s} L {x+46*s} {y-100*s}", 0.18, INK),
         p(f"M {x+62*s} {y-92*s} L {x+70*s} {y-112*s} L {x+76*s} {y-104*s}", 0.18, INK),
         p(f"M {x+26*s} {y-78*s} Q {x+30*s} {y-96*s} {x+34*s} {y-100*s}", 0.18, LIGHT),
         p(f"M {x+28*s} {y-68*s} Q {x+32*s} {y-84*s} {x+36*s} {y-88*s}", 0.18, LIGHT)]
    for dx in (18, 2, -22, -38):
        b.append(line(x+dx*s, y-8*s, x+dx*s-1*s, y+38*s, 0.24, INK))
        b.append(line(x+dx*s-1*s, y+38*s, x+dx*s-8*s, y+39*s, 0.16, INK))
    b.append(p(f"M {x-50*s} {y-36*s} Q {x-66*s} {y-52*s} {x-64*s} {y-22*s} Q {x-60*s} {y-6*s} {x-48*s} {y-10*s}", 0.2, INK))
    b.append(p(f"M {x-46*s} {y-58*s} Q {x-44*s} {y-76*s} {x-36*s} {y-84*s}", 0.2, INK))
    return b


def sheep(x, y, s=1.0):
    """羊：云身、大垂耳、弯角、四足。"""
    b = [p(f"M {x-32*s} {y-24*s} Q {x-36*s} {y-44*s} {x-20*s} {y-48*s} Q {x-16*s} {y-66*s} {x+2*s} {y-62*s} Q {x+18*s} {y-68*s} {x+22*s} {y-50*s} Q {x+34*s} {y-48*s} {x+30*s} {y-28*s} Q {x+22*s} {y-10*s} {x-2*s} {y-12*s} Q {x-24*s} {y-10*s} {x-32*s} {y-24*s} Z", 0.3, INK),
         circ(x+36*s, y-38*s, 13*s, 0.26, INK),
         p(f"M {x+26*s} {y-40*s} L {x+10*s} {y-46*s} L {x+22*s} {y-52*s} Z", 0.2, INK),
         p(f"M {x+46*s} {y-42*s} L {x+60*s} {y-48*s} L {x+50*s} {y-54*s} Z", 0.2, INK),
         p(f"M {x+42*s} {y-50*s} Q {x+36*s} {y-66*s} {x+44*s} {y-60*s}", 0.18, INK),
         p(f"M {x+50*s} {y-50*s} Q {x+58*s} {y-66*s} {x+52*s} {y-60*s}", 0.18, INK),
         p(f"M {x+42*s} {y-32*s} L {x+52*s} {y-30*s}", 0.16, LIGHT),
         p(f"M {x-32*s} {y-26*s} Q {x-44*s} {y-34*s} {x-42*s} {y-18*s}", 0.18, INK)]
    for dx in (16, 2, -18):
        b.append(line(x+dx*s, y-10*s, x+dx*s, y+28*s, 0.2, INK))
    return b


def cow(x, y, s=1.0):
    """牛：长方身、宽头、双角、垂耳、四足、尾。"""
    b = [p(f"M {x-48*s} {y-34*s} Q {x-40*s} {y-60*s} {x-8*s} {y-58*s} Q {x+24*s} {y-56*s} {x+36*s} {y-38*s} L {x+30*s} {y-8*s} Q {x-2*s} {y+2*s} {x-36*s} {y-8*s} Z", 0.32, INK),
         p(f"M {x+34*s} {y-44*s} Q {x+44*s} {y-66*s} {x+56*s} {y-66*s} L {x+68*s} {y-60*s} L {x+66*s} {y-34*s} Q {x+54*s} {y-30*s} {x+44*s} {y-26*s} Q {x+40*s} {y-34*s} {x+36*s} {y-30*s}", 0.28, INK),
         p(f"M {x+42*s} {y-66*s} Q {x+32*s} {y-84*s} {x+44*s} {y-76*s}", 0.18, INK),
         p(f"M {x+56*s} {y-66*s} Q {x+66*s} {y-84*s} {x+60*s} {y-74*s}", 0.18, INK),
         p(f"M {x+46*s} {y-52*s} L {x+36*s} {y-44*s} L {x+46*s} {y-40*s}", 0.18, INK),
         p(f"M {x+64*s} {y-42*s} L {x+72*s} {y-40*s}", 0.16, LIGHT),
         p(f"M {x-48*s} {y-30*s} Q {x-60*s} {y-44*s} {x-58*s} {y-18*s} Q {x-54*s} {y-4*s} {x-46*s} {y-8*s}", 0.2, INK),
         p(f"M {x-4*s} {y-6*s} Q {x+2*s} {y+10*s} {x-6*s} {y+14*s} Q {x-12*s} {y+8*s} {x-10*s} {y-4*s}", 0.16, LIGHT)]
    for dx in (22, 6, -20, -34):
        b.append(line(x+dx*s, y-6*s, x+dx*s, y+30*s, 0.22, INK))
    return b


def house(x, y, s=1.0):
    b = [p(f"M {x-92*s} {y-62*s} L {x} {y-132*s} L {x+92*s} {y-62*s}", 0.36, DARK),
         line(x-86*s, y-62*s, x+86*s, y-62*s, 0.26, DARK),
         line(x-70*s, y-58*s, x-70*s, y+24*s, 0.24, DARK),
         line(x+70*s, y-58*s, x+70*s, y+24*s, 0.24, DARK),
         line(x-38*s, y-58*s, x-38*s, y+24*s, 0.2, LIGHT),
         line(x+38*s, y-58*s, x+38*s, y+24*s, 0.2, LIGHT),
         rect(x-22*s, y-40*s, 44*s, 64*s, 0.28, DARK),
         line(x, y-40*s, x, y+24*s, 0.2, LIGHT),
         line(x-92*s, y+24*s, x+92*s, y+24*s, 0.3, DARK),
         line(x-58*s, y+24*s, x-58*s, y+44*s, 0.2, LIGHT),
         line(x+58*s, y+24*s, x+58*s, y+44*s, 0.2, LIGHT)]
    return b


def yellow_bird(x, y, s=1.0):
    return [p(f"M {x-14*s} {y-8*s} Q {x} {y-24*s} {x+16*s} {y-14*s} Q {x+26*s} {y-6*s} {x+16*s} {y+4*s} Q {x-2*s} {y+8*s} {x-14*s} {y-8*s} Z", 0.28, INK),
            circ(x+16*s, y-20*s, 6*s, 0.2, INK),
            p(f"M {x+22*s} {y-20*s} L {x+34*s} {y-18*s} L {x+22*s} {y-14*s} Z", 0.18, INK),
            p(f"M {x-10*s} {y-10*s} L {x-26*s} {y-22*s} L {x-22*s} {y-8*s} Z", 0.2, INK),
            line(x+2*s, y+4*s, x+2*s, y+16*s, 0.18, INK),
            line(x+2*s, y+16*s, x-2*s, y+18*s, 0.14, INK)]


def old_mother(x, y, s=1.0):
    """老母：头髻、披肩、坐身、膝上食器、蒸汽。"""
    b = [circ(x, y-76*s, 11*s, 0.24, INK),
         circ(x-7*s, y-88*s, 6*s, 0.18, INK),
         p(f"M {x-10*s} {y-66*s} Q {x} {y-58*s} {x+10*s} {y-66*s}", 0.2, INK),
         p(f"M {x-26*s} {y-52*s} Q {x} {y-66*s} {x+26*s} {y-52*s} Q {x+36*s} {y-24*s} {x+30*s} {y+4*s} L {x-30*s} {y+4*s} Q {x-36*s} {y-24*s} {x-26*s} {y-52*s} Z", 0.3, INK),
         line(x-22*s, y-30*s, x-34*s, y-6*s, 0.2, LIGHT),
         line(x+22*s, y-30*s, x+34*s, y-6*s, 0.2, LIGHT),
         p(f"M {x-38*s} {y+4*s} Q {x} {y+16*s} {x+38*s} {y+4*s} L {x+34*s} {y+20*s} L {x-34*s} {y+20*s} Z", 0.26, DARK),
         p(f"M {x-18*s} {y+20*s} Q {x} {y+10*s} {x+18*s} {y+20*s}", 0.2, LIGHT),
         p(f"M {x-6*s} {y+2*s} Q {x-10*s} {y-8*s} {x-4*s} {y-14*s}", 0.16, LIGHT),
         p(f"M {x+6*s} {y+2*s} Q {x+10*s} {y-8*s} {x+4*s} {y-14*s}", 0.16, LIGHT)]
    return b


def path(x, y, s=1.0):
    b = [p(f"M {x-80*s} {y+20*s} L {x-30*s} {y-90*s} L {x+30*s} {y-90*s} L {x+80*s} {y+20*s}", 0.28, DARK),
         line(x-60*s, y+2*s, x+60*s, y+2*s, 0.18, LIGHT),
         line(x-40*s, y-30*s, x+40*s, y-30*s, 0.18, LIGHT)]
    return b


def broad_tree(x, y, s=1.0):
    """阔叶树：干、枝、五簇叶、叶脉。"""
    b = [p(f"M {x-7*s} {y} L {x-4*s} {y-62*s} L {x+4*s} {y-62*s} L {x+7*s} {y} Z", 0.36, DARK),
         p(f"M {x} {y-56*s} Q {x-28*s} {y-72*s} {x-40*s} {y-52*s}", 0.24, DARK),
         p(f"M {x} {y-56*s} Q {x+28*s} {y-72*s} {x+40*s} {y-52*s}", 0.24, DARK),
         p(f"M {x} {y-64*s} L {x} {y-90*s}", 0.22, DARK)]
    for i,(dx,dy,r) in enumerate(((-28,-58,18),(-6,-78,20),(22,-64,17),(-18,-44,15),(18,-42,14))):
        b.append(p(f"M {x+dx*s-r*s} {y+dy*s} Q {x+dx*s-r*s} {y+(dy-r)*s} {x+dx*s} {y+(dy-r)*s} Q {x+dx*s+r*s} {y+(dy-r)*s} {x+dx*s+r*s} {y+dy*s} Q {x+dx*s+r*s} {y+(dy+r)*s} {x+dx*s} {y+(dy+r)*s} Q {x+dx*s-r*s} {y+(dy+r)*s} {x+dx*s-r*s} {y+dy*s} Z", 0.2, LIGHT))
        for k in range(3):
            b.append(line(x+dx*s-r*s+4*s+k*5*s, y+(dy+r)*s-2*s, x+dx*s-r*s+7*s+k*5*s, y+(dy+r)*s+5*s, 0.14, LIGHT))
    return b


def herder(x, y, s=1.0):
    """牧人：斗笠、短衣、执杖、牧鞭。"""
    b = [p(f"M {x-20*s} {y-92*s} L {x} {y-112*s} L {x+20*s} {y-92*s} Z", 0.3, DARK),
         circ(x, y-84*s, 8*s, 0.22, INK),
         p(f"M {x-16*s} {y-72*s} Q {x} {y-84*s} {x+16*s} {y-72*s}", 0.2, LIGHT),
         p(f"M {x-18*s} {y-70*s} L {x-22*s} {y-20*s} L {x+22*s} {y-20*s} L {x+18*s} {y-70*s} Z", 0.3, INK),
         line(x-16*s, y-54*s, x-34*s, y-26*s, 0.22, INK),
         line(x+16*s, y-54*s, x+34*s, y-28*s, 0.22, INK),
         line(x+32*s, y-28*s, x+48*s, y-70*s, 0.24, DARK),
         p(f"M {x+48*s} {y-70*s} Q {x+42*s} {y-84*s} {x+30*s} {y-78*s}", 0.18, DARK),
         line(x-8*s, y-20*s, x-10*s, y+4*s, 0.22, INK),
         line(x+8*s, y-20*s, x+10*s, y+4*s, 0.22, INK)]
    return b


def f181a():
    return mfig("鸿雁　雁飞成行", "雁可集，民不可散",
                [(lambda x, y: goose(x, y, 0.9, True) + water(x, y+30, 150), "鸿雁于飞"),
                 (lambda x, y: goose(x+30, y-40, 0.8) + goose(x-20, y+10, 0.7) + water(x, y+42, 160), "集于中泽"),
                 (lambda x, y: wall(x, y+10, 0.9), "百堵皆作")],
                "图一 · 鸿雁　鸿雁于飞，集于中泽", "鸿雁于飞，肃肃其羽。", "一百八十一")


def f181b():
    return bfig("鸿雁　劳来还定", "安宅在劳后",
                [("肃肃", "羽声肃肃；雁行有序，民散无行", "兴"),
                 ("中泽", "雁集中泽；民筑百堵，终得安宅", "止"),
                 ("安宅", "劳而见谓骄；哲人知劳，愚人不知", "终")],
                "雁可集，民不可散；百堵皆作，安宅在劳后。", "一百八十一")


def f182a():
    return mfig("庭燎　夜三候", "夜可尽，礼不可尽",
                [(lambda x, y: torch(x, y, 1.2), "夜未央"),
                 (lambda x, y: torch(x-28, y-10, 0.9) + torch(x+28, y+10, 0.9), "庭燎晣晣"),
                 (lambda x, y: flag(x, y+20, 1.0, "zhao") + bell(x+40, y+10, 0.8), "言观其旗")],
                "图一 · 庭燎　夜未央，庭燎之光", "夜如何其？夜未央。", "一百八十二")


def f182b():
    return bfig("庭燎　待贤以诚", "敬在久，不在忙",
                [("未央", "夜未中而燎已光；待贤先备", "备"),
                 ("未艾", "夜未尽而燎不衰；久而不怠", "久"),
                 ("向晨", "夜向晨而礼未散；见旗知至", "敬")],
                "夜可尽，礼不可尽；庭燎三改，敬在旗前。", "一百八十二")


def f183a():
    return mfig("沔水　朝宗于海", "水有归，人无归",
                [(lambda x, y: water(x, y+10, 170) + [p(f"M {x-80} {y+40} L {x-80} {y-60} M {x+80} {y+40} L {x+80} {y-60}", 0.2, LIGHT)], "朝宗于海"),
                 (lambda x, y: falcon(x, y-30, 1.5) + [line(x, y+20, x, y+60, 0.24, DARK)], "飞隼载止"),
                 (lambda x, y: person(x-24, y+20, 92, 20) + person(x+28, y+20, 92, 20), "邦人诸友")],
                "图一 · 沔水　沔彼流水，朝宗于海", "沔彼流水，朝宗于海。", "一百八十三")


def f183b():
    return bfig("沔水　止谗于先", "谗言未兴先戒",
                [("朝宗", "水趋海而有归；人不念乱则无归", "归"),
                 ("不迹", "不循轨者起行；乱在失度", "乱"),
                 ("讹言", "谣言不惩，谗言将兴；戒在友先", "警")],
                "水可朝宗，言不可纵；隼飞有止，讹言无惩。", "一百八十三")


def f184a():
    return mfig("鹤鸣　声闻于野", "贤不必在朝",
                [(lambda x, y: crane(x, y+10, 1.2) + water(x, y+52, 150), "鹤鸣九皋"),
                 (lambda x, y: fish(x-26, y-20, 0.8) + fish(x+28, y+14, 0.8) + water(x, y+54, 160), "鱼潜在渊"),
                 (lambda x, y: tree(x, y+20, 1.0) + rock(x+40, y+20, 0.9), "它山之石")],
                "图一 · 鹤鸣　鹤鸣九皋，鱼潜在渊", "鹤鸣于九皋，声闻于野。", "一百八十四")


def f184b():
    return bfig("鹤鸣　求贤不问地", "声不可掩，材不可弃",
                [("声闻", "鹤在深泽而声闻于野；隐不可掩", "声"),
                 ("潜见", "鱼在渊而或在渚；潜而能出", "材"),
                 ("攻玉", "石在他山而可攻玉；远而有用", "用")],
                "鹤可隐，声不可掩；石可远，玉不可缺。", "一百八十四")


def f185a():
    return mfig("祈父　王之爪牙", "爪牙可调，母饔不可无",
                [(lambda x, y: armor(x, y, 1.1), "予王之爪牙"),
                 (lambda x, y: line(x, y+40, x, y-70, 0.28, DARK) + p(f"M {x} {y-70} L {x-12} {y-56} L {x+12} {y-56} Z", 0.22, DARK), "转予于恤"),
                 (lambda x, y: old_mother(x, y+20, 1.0), "有母尸饔")],
                "图一 · 祈父　予王之爪牙，胡转予于恤", "祈父，予王之爪牙。", "一百八十五")


def f185b():
    return bfig("祈父　责在司马", "调非其任，则失爪牙",
                [("爪牙", "卫士为王所倚；调于忧则失所", "任"),
                 ("恤", "忧患加于不当加；靡所止居", "调"),
                 ("尸饔", "母无主炊；役之痛在母", "孝")],
                "爪牙可调，母饔不可无；祈父不聪，忧在尸饔。", "一百八十五")


def f186a():
    return mfig("白驹　皎皎在野", "驹可絷，贤不可留",
                [(lambda x, y: horse_head(x, y+66, 1.05) + [line(x-18, y-2, x+20, y-16, 0.2, DARK)], "皎皎白驹"),
                 (lambda x, y: plant(x, y+26, 1.1, 3, False) + plant(x+42, y+26, 0.9, 3, False), "食我场苗"),
                 (lambda x, y: [line(x-44, y-54, x-44, y+52, 0.24, DARK), p(f"M {x-44} {y-40} Q {x-10} {y-28} {x+30} {y-40}", 0.2, DARK)], "絷之维之")],
                "图一 · 白驹　皎皎白驹，食我场苗", "皎皎白驹，食我场苗。", "一百八十六")


def f186b():
    return bfig("白驹　留贤不得", "留是礼，放是敬",
                [("留", "絷维系留，以永今朝；留其身先问其心", "礼"),
                 ("放", "空谷生刍，其人如玉；不能留不可不送", "敬"),
                 ("音", "毋金玉尔音而有遐心；人去音不可断", "望")],
                "驹可絷，贤不可留；空谷一束，音不可断。", "一百八十六")


def f187a():
    return mfig("黄鸟　戒啄", "鸟可戒，邦不可留",
                [(lambda x, y: yellow_bird(x, y, 1.3) + broad_tree(x+40, y+18, 0.72), "无集于榖"),
                 (lambda x, y: yellow_bird(x, y-10, 1.1) + [line(x-30, y+30, x+30, y+30, 0.2, LIGHT)], "无啄我粟"),
                 (lambda x, y: broad_tree(x-20, y+20, 0.78) + broad_tree(x+30, y+20, 0.7), "复我邦族")],
                "图一 · 黄鸟　无集于榖，无啄我粟", "黄鸟黄鸟，无集于榖。", "一百八十七")


def f187b():
    return bfig("黄鸟　去邦归亲", "去得有名，才不失礼",
                [("戒", "黄鸟戒啄；客居先自戒", "戒"),
                 ("去", "此邦不可与处；言旋言归", "去"),
                 ("归", "邦族、诸兄、诸父；归是复亲", "亲")],
                "鸟可戒，邦不可留；言归不是逃，是复亲。", "一百八十七")


def f188a():
    return mfig("我行其野　樗与野菜", "所依非良，则归是正",
                [(lambda x, y: path(x, y+26, 1.0) + tree(x+20, y+20, 0.85, False), "蔽芾其樗"),
                 (lambda x, y: herb(x, y+20, 1.1, 7, False), "言采其蓫"),
                 (lambda x, y: herb(x, y+20, 1.15, 9, False), "言采其葍")],
                "图一 · 我行其野　蔽芾其樗，言就尔居", "我行其野，蔽芾其樗。", "一百八十八")


def f188b():
    return bfig("我行其野　旧姻与新特", "旧姻可念，新特不可求",
                [("旧姻", "因婚而就；尔不我畜则复邦家", "旧"),
                 ("新特", "不思旧姻，求尔新特；弃旧是异心", "异"),
                 ("归", "成不以富，亦祗以异；归有尊严", "归")],
                "樗可荫，不可依；旧姻可念，新特不可求。", "一百八十八")


def f189a():
    return mfig("斯干　水山与室", "室成不是终，人成才是终",
                [(lambda x, y: mountain(x-20, y+20, 0.7) + water(x, y+50, 150), "秩秩斯干"),
                 (lambda x, y: house(x, y+10, 0.85), "筑室百堵"),
                 (lambda x, y: rect(x-54, y-42, 10, 82, 0.34) + rect(x+44, y-42, 10, 82, 0.34) + line(x-54, y-42, x+54, y-42, 0.24, DARK), "君子攸宁")],
                "图一 · 斯干　秩秩斯干，幽幽南山", "秩秩斯干，幽幽南山。", "一百八十九")


def f189b():
    return bfig("斯干　梦与男女", "室成而人成",
                [("梦", "寝而占梦；熊罴虺蛇是兆不是兽", "兆"),
                 ("男", "弄璋、朱芾；生男之望在室家", "璋"),
                 ("女", "弄瓦、酒食；生女之望在无遗忧", "瓦")],
                "室可筑，人不可纵；熊罴虺蛇，梦在德先。", "一百八十九")


def f190a():
    return mfig("无羊　牧之盛", "牧之盛不在数，在生气",
                [(lambda x, y: sheep(x-38, y+8, 0.92) + sheep(x+38, y-4, 0.82), "三百维群"),
                 (lambda x, y: cow(x, y+6, 1.0), "九十其犉"),
                 (lambda x, y: herder(x, y+10, 1.05), "牧人来思")],
                "图一 · 无羊　三百维群，九十其犉", "谁谓尔无羊？三百维群。", "一百九十")


def f190b():
    return bfig("无羊　梦入丰年", "牧之终不在牲，在民",
                [("鱼梦", "众维鱼矣；鱼众是丰年之兆", "丰"),
                 ("旗梦", "旐维旟矣；旗众是室家之兆", "家"),
                 ("溱溱", "室家溱溱；民庶而后家众", "众")],
                "羊可数，民不可欺；鱼旐入梦，丰年在我。", "一百九十")


FIGS = [
    ("sj181a-hong-yan", f181a), ("sj181b-an-zhai", f181b),
    ("sj182a-ting-liao", f182a), ("sj182b-dai-xian", f182b),
    ("sj183a-mian-shui", f183a), ("sj183b-chan-yan", f183b),
    ("sj184a-he-ming", f184a), ("sj184b-ta-shan", f184b),
    ("sj185a-qi-fu", f185a), ("sj185b-shi-yong", f185b),
    ("sj186a-bai-ju", f186a), ("sj186b-kong-gu", f186b),
    ("sj187a-huang-niao", f187a), ("sj187b-fu-bang", f187b),
    ("sj188a-wo-xing", f188a), ("sj188b-jiu-yin", f188b),
    ("sj189a-si-gan", f189a), ("sj189b-meng-zhao", f189b),
    ("sj190a-wu-yang", f190a), ("sj190b-feng-nian", f190b),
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
