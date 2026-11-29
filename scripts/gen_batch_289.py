# -*- coding: utf-8 -*-
"""SJ289 小毖二图：图一惩毖、辛螫、集蓼；图二惩毖、桃虫、集蓼。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 闵 予 小 子 之 什"
_base.BANNER = BANNER


def bee(x, y, s=1.0):
    """蜂：椭圆身、三横纹、双翅、触角。"""
    b = [p(f"M {x-16*s} {y} Q {x-8*s} {y-11*s} {x+8*s} {y-9*s} "
           f"Q {x+18*s} {y-4*s} {x+20*s} {y} Q {x+16*s} {y+9*s} {x} {y+10*s} "
           f"Q {x-12*s} {y+8*s} {x-16*s} {y} Z", 0.18, DARK)]
    for k in (-6, 0, 6):
        b.append(line(x + k * s, y - 8 * s, x + k * s - 1 * s, y + 9 * s, 0.09, DARK))
    b.append(p(f"M {x-2*s} {y-10*s} Q {x-14*s} {y-26*s} {x+4*s} {y-18*s} Q {x-2*s} {y-12*s} {x-2*s} {y-10*s} Z", 0.09, LIGHT))
    b.append(p(f"M {x+2*s} {y-10*s} Q {x+16*s} {y-26*s} {x-2*s} {y-18*s} Q {x+2*s} {y-12*s} {x+2*s} {y-10*s} Z", 0.09, LIGHT))
    b.append(line(x + 18 * s, y - 4 * s, x + 26 * s, y - 10 * s, 0.05, LIGHT))
    b.append(line(x + 18 * s, y + 3 * s, x + 27 * s, y + 1 * s, 0.05, LIGHT))
    return b


def bug(x, y, s=1.0):
    """虫：三节身、触角、足。"""
    b = [circ(x - 14 * s, y + 2 * s, 7 * s, 0.09, DARK),
         circ(x, y + 4 * s, 6 * s, 0.09, DARK),
         circ(x + 12 * s, y + 6 * s, 5 * s, 0.09, DARK)]
    for k in (-1, 1):
        b.append(line(x - 18 * s, y - 4 * s, x - 24 * s, y - 14 * s, 0.05, LIGHT))
        b.append(line(x - 10 * s, y + 10 * s, x - 14 * s, y + 20 * s, 0.05, LIGHT))
        b.append(line(x + 4 * s, y + 12 * s, x + 2 * s, y + 22 * s, 0.05, LIGHT))
    return b


def reeds(x, y, s=1.0):
    b = []
    for k in range(5):
        xx = x - 32 * s + k * 16 * s
        b.append(line(xx, y, xx + (k - 2) * 4 * s, y - (40 + k * 8) * s, 0.10, DARK))
        b.append(p(f"M {xx+(k-2)*3*s} {y-(40+k*8)*s} Q {xx+(k-2)*4*s} {y-(50+k*8)*s} "
                   f"{xx+(k-2)*3*s} {y-(58+k*8)*s}", 0.08, LIGHT))
        for j in (0, 1):
            b.append(p(f"M {xx+(k-2)*2*s} {y-(24+j*14+k*4)*s} Q {xx+(k-2)*2*s-14*s} {y-(30+j*14+k*4)*s} "
                       f"{xx+(k-2)*2*s-4*s} {y-(36+j*14+k*4)*s}", 0.06, LIGHT))
    return b


def fig289a():
    return mfig("小毖　惩毖·辛螫·集蓼", "予其惩，而毖后患",
                [(lambda x, y: [line(x + 40, y + 40, x + 40, y - 26, 0.18, DARK),
                                circ(x + 40, y - 30, 6, 0.10, DARK),
                                p(f"M {x+40} {y-24} Q {x+54} {y-12} {x+50} {y+2}", 0.06, LIGHT)] +
                  person(x - 4, y + 40, 88, 25) +
                  [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)], "予其惩"),
                 (lambda x, y: bee(x + 26, y - 42, 0.95) + bee(x - 40, y - 24, 0.75) + bee(x + 40, y - 12, 0.62) +
                  person(x + 6, y + 40, 84, 25) +
                  [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)], "自求辛螫"),
                 (lambda x, y: reeds(x + 14, y + 40, 1.15) + person(x - 34, y + 40, 74, 25) +
                  [line(x - 74, y + 40, x + 74, y + 40, 0.10, LIGHT)], "集于蓼")],
                "图一 · 小毖　予其惩，而毖后患", "予其惩，而毖后患。", "二百八十九")


def fig289b():
    return bfig("小毖　惩毖·桃虫·集蓼", "肇允彼桃虫，拚飞维鸟",
                [("惩毖", "惩不是罚人，是罚自己记住；毖在事前", "惩"),
                 ("桃虫", "小鸟曾是小虫；小患会长大，且长得比你想得快", "虫"),
                 ("集蓼", "蓼味辛；担不起，还往草里钻，苦是自己找的", "蓼")],
                "后患不是等来的，是没记住前痛。", "二百八十九")


FIGS = [("sj289a-feng-shi", fig289a), ("sj289b-ji-liao", fig289b)]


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
