# -*- coding: utf-8 -*-
"""SJ290 载芟二图：图一芟柞、千耦、馌妇；图二载获、为酒、振古。760×540，白描不填面。"""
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


def stem(x, y, s=1.0, h=1.0):
    """禾：一茎一穗，穗上有芒。y 为根。"""
    b = [line(x, y, x + 2 * s, y - 56 * s * h, 0.09, DARK)]
    for k in range(3):
        b.append(p(f"M {x+2*s} {y-(34+k*8)*s*h} Q {x-14*s} {y-(42+k*8)*s*h} {x-22*s} {y-(54+k*8)*s*h}", 0.05, LIGHT))
    b.append(p(f"M {x+2*s} {y-56*s*h} Q {x-6*s} {y-70*s*h} {x+2*s} {y-82*s*h} "
               f"Q {x+9*s} {y-70*s*h} {x+2*s} {y-56*s*h} Z", 0.08, DARK))
    for k in (-1, 0, 1):
        b.append(line(x + 2 * s + k * 5 * s, y - 82 * s * h, x + 2 * s + k * 8 * s, y - 94 * s * h, 0.04, LIGHT))
    return b


def sickle(x, y, s=1.0):
    """镰：弯刃与短柄。y 为刃根。"""
    return [line(x, y, x - 16 * s, y + 12 * s, 0.11, DARK),
            p(f"M {x} {y} Q {x+26*s} {y-26*s} {x+48*s} {y-6*s} "
              f"Q {x+28*s} {y-10*s} {x} {y+6*s} Z", 0.09, DARK)]


def plough(x, y, s=1.0):
    """耜：长柄、踏板、宽刃。y 为刃尖。"""
    return [line(x + 6 * s, y - 12 * s, x + 6 * s, y - 54 * s, 0.12, DARK),
            line(x - 10 * s, y - 46 * s, x + 22 * s, y - 46 * s, 0.06, LIGHT),
            p(f"M {x-6*s} {y} L {x+20*s} {y} L {x+16*s} {y-16*s} L {x-2*s} {y-16*s} Z", 0.10, DARK)]


def stump(x, y, s=1.0):
    """树桩：断干、锯口、露根。y 为地面。"""
    return [p(f"M {x-14*s} {y} L {x-10*s} {y-40*s} L {x-4*s} {y-46*s} L {x+4*s} {y-42*s} "
              f"L {x+10*s} {y-44*s} L {x+14*s} {y} Z", 0.12, DARK),
            line(x - 16 * s, y, x - 26 * s, y + 4 * s, 0.06, LIGHT),
            line(x + 16 * s, y, x + 26 * s, y + 4 * s, 0.06, LIGHT),
            p(f"M {x-10*s} {y-40*s} L {x-6*s} {y-34*s} L {x} {y-40*s} L {x+6*s} {y-34*s} "
              f"L {x+10*s} {y-40*s}", 0.06, LIGHT)]


def cutgrass(x, y, s=1.0):
    b = []
    for k in range(3):
        b.append(p(f"M {x-12*s+k*12*s} {y} Q {x-20*s+k*12*s} {y-14*s} {x-10*s+k*12*s} {y-22*s}", 0.06, LIGHT))
    return b


def basket(x, y, s=1.0):
    """篮：半圆提梁、斜壁。y 为底。"""
    return [p(f"M {x-24*s} {y-24*s} Q {x} {y-32*s} {x+24*s} {y-24*s} Q {x} {y-16*s} {x-24*s} {y-24*s} Z", 0.10, DARK),
            line(x - 24 * s, y - 24 * s, x - 16 * s, y, 0.12, DARK),
            line(x + 24 * s, y - 24 * s, x + 16 * s, y, 0.12, DARK),
            line(x - 16 * s, y, x + 16 * s, y, 0.10, DARK),
            p(f"M {x-24*s} {y-24*s} Q {x} {y-58*s} {x+24*s} {y-24*s}", 0.08, DARK),
            line(x - 18 * s, y - 12 * s, x + 18 * s, y - 12 * s, 0.05, LIGHT),
            line(x - 24 * s, y - 24 * s, x - 16 * s, y, 0.04, LIGHT)]


def zun(x, y, s=1.0):
    """尊：鼓腹、圈足、双耳。y 为底。"""
    return [p(f"M {x-22*s} {y} L {x-14*s} {y-20*s} Q {x-26*s} {y-42*s} {x-12*s} {y-54*s} "
              f"L {x+12*s} {y-54*s} Q {x+26*s} {y-42*s} {x+14*s} {y-20*s} L {x+22*s} {y} Z", 0.10, DARK),
            line(x - 12 * s, y - 54 * s, x + 12 * s, y - 54 * s, 0.08, DARK),
            line(x - 22 * s, y - 6 * s, x + 22 * s, y - 6 * s, 0.05, LIGHT)]


def tablet(x, y, s=1.0, h=1.0):
    return [p(f"M {x-9*s} {y-58*s*h} L {x+9*s} {y-58*s*h} L {x+9*s} {y} L {x-9*s} {y} Z", 0.12, DARK),
            p(f"M {x-15*s} {y-64*s*h} L {x+15*s} {y-64*s*h} L {x+10*s} {y-56*s*h} L {x-10*s} {y-56*s*h} Z", 0.07, DARK),
            line(x - 15 * s, y, x + 15 * s, y, 0.08, DARK)]


def fig290a():
    return mfig("载芟　芟柞·千耦·馌妇", "载芟载柞，其耕泽泽",
                [(lambda x, y: [line(x - 72, y + 40, x + 72, y + 40, 0.10, LIGHT)] +
                  person(x - 44, y + 40, 82, 25) + stump(x - 4, y + 40, 1.28) +
                  cutgrass(x + 34, y + 40, 1.3) + cutgrass(x + 56, y + 40, 1.1), "载芟载柞"),
                 (lambda x, y: [line(x - 74, y + 40, x + 74, y + 40, 0.12, DARK),
                                line(x - 50, y + 42, x - 44, y + 32, 0.04, LIGHT),
                                line(x - 20, y + 42, x - 14, y + 32, 0.04, LIGHT),
                                line(x + 10, y + 42, x + 16, y + 32, 0.04, LIGHT)] +
                  person(x - 40, y + 38, 80, 25) + plough(x - 56, y + 40, 0.84) +
                  person(x + 26, y + 38, 80, 25) + plough(x + 60, y + 40, 0.84), "千耦其耘"),
                 (lambda x, y: [line(x - 76, y + 40, x + 76, y + 40, 0.10, LIGHT),
                                circ(x + 34, y + 14, 9, 0.05, LIGHT)] +
                  person(x - 16, y + 40, 84, 25) + basket(x + 36, y + 30, 0.92), "有嗿其馌")],
                "图一 · 载芟　载芟载柞，其耕泽泽", "载芟载柞，其耕泽泽。", "二百九十")


def fig290b():
    return bfig("载芟　载获·为酒·振古", "匪今斯今，振古如兹",
                [("载获", "从一穗到万亿及秭；数再大，也是从一粒起", "获"),
                 ("为酒", "粮变酒，酒敬祖妣；收成第一口不进自己嘴", "酒"),
                 ("振古", "匪今斯今；一季的丰，接的是千年的手", "古")],
                "丰年不是一年的收成，是自古如此的手艺。", "二百九十")


FIGS = [("sj290a-zai-shan", fig290a), ("sj290b-zhen-gu", fig290b)]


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
