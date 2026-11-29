# -*- coding: utf-8 -*-
"""SJ299 泮水二图：图一采芹、其旗、献馘；图二明德、献功、好音。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, flag, water)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "鲁 颂 · 駉 之 什"
_base.BANNER = BANNER


def cress(x, y, s=1.0):
    """芹：丛生羽状细叶，自水中升起。y 为水线。"""
    b = []
    for kk in range(5):
        dx = (-26 + kk * 13) * s
        h = (38 + (kk % 3) * 12) * s
        tipx, tipy = x + dx + (6 if kk % 2 else -6) * s, y - h
        b.append(line(x + dx, y, tipx, tipy, 0.10, DARK))
        for j in range(3):
            b.append(line(tipx, tipy, tipx + (-10 + j * 9) * s, tipy - (10 - abs(j - 1) * 3) * s, 0.06, LIGHT))
    b.append(line(x - 34 * s, y, x - 20 * s, y, 0.06, LIGHT))
    b.append(line(x + 20 * s, y, x + 34 * s, y, 0.06, LIGHT))
    return b


def bow_arrows(x, y, s=1.0):
    """角弓与束矢：一张弓、三矢为一束。y 为地。"""
    b = [p(f"M {x-34*s} {y-10*s} Q {x-52*s} {y-46*s} {x-28*s} {y-74*s} "
           f"Q {x-6*s} {y-58*s} {x-8*s} {y-24*s} Q {x-16*s} {y-12*s} {x-34*s} {y-10*s}", 0.16, DARK),
         line(x - 34 * s, y - 10 * s, x - 6 * s, y - 70 * s, 0.06, LIGHT)]
    for kk in range(3):
        b += [line(x + 8 * s + kk * 7 * s, y, x + 34 * s + kk * 7 * s, y - 62 * s, 0.09, DARK),
              p(f"M {x+34*s+kk*7*s} {y-62*s} L {x+42*s+kk*7*s} {y-52*s} L {x+34*s+kk*7*s} {y-50*s} Z", 0.07, DARK)]
    for kk in range(2):
        b.append(line(x + 4 * s, y - 20 * s - kk * 10 * s, x + 30 * s, y - 20 * s - kk * 10 * s, 0.06, LIGHT))
    return b


def ear_mark(x, y, s=1.0):
    """馘：左耳形与刀。"""
    b = [p(f"M {x-10*s} {y-30*s} Q {x-22*s} {y-40*s} {x-24*s} {y-20*s} "
           f"Q {x-24*s} {y-2*s} {x-10*s} {y+2*s} Q {x+8*s} {y+2*s} {x+8*s} {y-14*s} "
           f"Q {x+8*s} {y-28*s} {x-10*s} {y-30*s} Z", 0.14, DARK),
         p(f"M {x-6*s} {y-20*s} Q {x+2*s} {y-16*s} {x-4*s} {y-8*s}", 0.08, LIGHT),
         line(x + 22 * s, y + 8 * s, x + 40 * s, y - 40 * s, 0.16, DARK),
         line(x + 18 * s, y + 10 * s, x + 22 * s, y + 8 * s, 0.08, LIGHT)]
    return b


def ear_mark(x, y, s=1.0):
    """馘：一只左耳（立耳形）与一柄短刀。"""
    b = [p(f"M {x-10*s} {y-40*s} Q {x-26*s} {y-46*s} {x-26*s} {y-24*s} "
           f"Q {x-26*s} {y-8*s} {x-8*s} {y} Q {x+6*s} {y-6*s} {x+6*s} {y-24*s} "
           f"Q {x+6*s} {y-40*s} {x-10*s} {y-40*s} Z", 0.14, DARK),
         p(f"M {x-20*s} {y-34*s} Q {x-12*s} {y-24*s} {x-18*s} {y-14*s}", 0.08, LIGHT),
         p(f"M {x-4*s} {y-30*s} Q {x+4*s} {y-24*s} {x-2*s} {y-16*s}", 0.06, LIGHT),
         p(f"M {x+30*s} {y+6*s} L {x+44*s} {y-32*s} L {x+50*s} {y-34*s} L {x+40*s} {y+6*s} Z", 0.12, DARK),
         line(x + 26 * s, y + 10 * s, x + 32 * s, y + 6 * s, 0.09, DARK)]
    return b


def jug(x, y, s=1.0):
    """酒壶：鼓腹、束颈、盖、双耳、圈足。y 为足底。"""
    b = [p(f"M {x-16*s} {y} L {x-22*s} {y-12*s} Q {x-30*s} {y-36*s} {x-18*s} {y-54*s} "
           f"L {x-14*s} {y-62*s} L {x+14*s} {y-62*s} L {x+18*s} {y-54*s} "
           f"Q {x+30*s} {y-36*s} {x+22*s} {y-12*s} L {x+16*s} {y} Z", 0.16, DARK),
         p(f"M {x-14*s} {y-62*s} Q {x} {y-72*s} {x+14*s} {y-62*s}", 0.12, DARK),
         p(f"M {x-18*s} {y-50*s} Q {x-30*s} {y-42*s} {x-24*s} {y-30*s}", 0.10, DARK),
         p(f"M {x+18*s} {y-50*s} Q {x+30*s} {y-42*s} {x+24*s} {y-30*s}", 0.10, DARK),
         line(x - 22 * s, y - 6 * s, x + 22 * s, y - 6 * s, 0.06, LIGHT),
         line(x - 22 * s, y - 34 * s, x + 22 * s, y - 34 * s, 0.05, LIGHT)]
    return b


def fig299a():
    return mfig("泮水　采芹·其旗·饮酒", "思乐泮水，薄采其芹",
                [(lambda x, y: [p(f"M {x-84} {y+34} Q {x} {y+6} {x+84} {y+34}", 0.20, LIGHT)] +
                  cress(x - 34, y + 30, 0.86) + cress(x + 8, y + 34, 0.94) + cress(x + 48, y + 28, 0.80), "薄采其芹"),
                 (lambda x, y: [line(x - 84, y + 40, x + 84, y + 40, 0.10, LIGHT)] +
                  person(x - 30, y + 40, 96, 24) + flag(x + 26, y + 40, 1.05), "言观其旗"),
                 (lambda x, y: [line(x - 76, y + 36, x + 76, y + 36, 0.10, LIGHT)] +
                  jug(x - 34, y + 38, 0.98) + jug(x + 34, y + 38, 0.82), "在泮饮酒")],
                "图一 · 泮水　采芹·其旗·在泮饮酒", "载色载笑，匪怒伊教。", "二百九十九")


def fig299b():
    return bfig("泮水　明德·献功·好音", "既作泮宫，淮夷攸服",
                [("明德", "敬明其德；明德是学宫的底，不是墙", "德"),
                 ("献功", "功不拿到讼庭，拿到学里；功也要经学核", "功"),
                 ("好音", "连鸮都来听；一个地方好不好，看连鸮来不来", "音")],
                "教不是怒；修学宫，是修一个可以把话说清的地方。", "二百九十九")


FIGS = [("sj299a-pan-shui", fig299a), ("sj299b-jing-de", fig299b)]


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, fn in FIGS:
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 540" '
               'width="760" height="540">\n' + fn() + "\n</svg>\n")
        path_ = os.path.join(OUT, key + ".svg")
        open(path_, "w", encoding="utf-8").write(svg)
        print("wrote", path_, len(svg))


if __name__ == "__main__":
    main()
