# -*- coding: utf-8 -*-
"""SJ285 武二图：图一武王、戈、胜殷；图二嗣武、遏刘、定功。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_235_244 import city

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def ge(x, y, s=1.0):
    """戈：竖柲，援向右，胡向下，内有穿。y 为柲之中。"""
    return [line(x, y + 54 * s, x, y - 46 * s, 0.16, DARK),
            p(f"M {x} {y-44*s} L {x+40*s} {y-42*s} L {x+30*s} {y-32*s} L {x} {y-34*s} Z", 0.14, DARK),
            p(f"M {x} {y-34*s} L {x} {y-16*s} L {x-8*s} {y-22*s} Z", 0.12, DARK),
            line(x - 10 * s, y - 44 * s, x - 10 * s, y - 38 * s, 0.06, LIGHT),
            line(x, y + 54 * s, x - 8 * s, y + 62 * s, 0.08, LIGHT)]


def ge_di(x, y, s=1.0):
    """止戈：戈横卧于地，援向左下，胡向下。y 为地。"""
    return [line(x - 56 * s, y - 10 * s, x + 44 * s, y - 10 * s, 0.16, DARK),
            p(f"M {x-52*s} {y-10*s} L {x-30*s} {y-2*s} L {x-32*s} {y+10*s} L {x-54*s} {y-2*s} Z", 0.12, DARK),
            p(f"M {x-42*s} {y-2*s} L {x-40*s} {y+12*s} L {x-48*s} {y+8*s} Z", 0.10, DARK),
            line(x + 44 * s, y - 10 * s, x + 50 * s, y - 16 * s, 0.08, LIGHT)]


def yue(x, y, s=1.0):
    """钺：竖柲，大斧横出，刃作弧形。y 为柲之中。"""
    return [line(x, y + 56 * s, x, y - 52 * s, 0.18, DARK),
            p(f"M {x+2*s} {y-46*s} Q {x+40*s} {y-48*s} {x+38*s} {y-22*s} "
              f"L {x+8*s} {y-18*s} L {x+2*s} {y-30*s} Z", 0.16, DARK),
            p(f"M {x+38*s} {y-26*s} Q {x+34*s} {y-38*s} {x+18*s} {y-42*s}", 0.08, LIGHT),
            line(x + 2 * s, y - 46 * s, x - 10 * s, y - 44 * s, 0.08, LIGHT)]


def crown(x, y, s=1.0):
    """冕：头顶横板、前旒五。y 为头顶。"""
    b = [line(x - 14 * s, y - 2 * s, x + 14 * s, y - 2 * s, 0.15, DARK),
         line(x - 14 * s, y - 2 * s, x - 12 * s, y - 12 * s, 0.09, DARK),
         line(x + 14 * s, y - 2 * s, x + 12 * s, y - 12 * s, 0.09, DARK),
         line(x - 12 * s, y - 12 * s, x + 12 * s, y - 12 * s, 0.09, DARK)]
    for k in range(5):
        xx = x - 8 * s + k * 4 * s
        b += [line(xx, y - 2 * s, xx, y + 7 * s, 0.04, LIGHT),
              circ(xx, y + 9 * s, 1.2 * s, 0.04, LIGHT)]
    return b


def fallen_flag(x, y, s=1.0):
    """倒旗：杆斜倚，旗面垂地。y 为杆底。"""
    return [line(x, y, x + 50 * s, y - 62 * s, 0.14, DARK),
            line(x + 34 * s, y - 42 * s, x + 56 * s, y - 38 * s, 0.10, DARK),
            p(f"M {x+34*s} {y-42*s} L {x+34*s} {y-10*s} L {x+52*s} {y-6*s} L {x+52*s} {y-38*s} Z", 0.10, DARK),
            line(x + 4 * s, y + 2 * s, x + 18 * s, y + 6 * s, 0.06, LIGHT)]


def fig285a():
    return mfig("武　武王·戈·胜殷", "于皇武王，无竞维烈",
                [(lambda x, y: person(x, y + 40, 112, 28) + crown(x, y - 74, 0.95) +
                  [line(x - 80, y + 40, x + 84, y + 40, 0.10, LIGHT)], "于皇武王"),
                 (lambda x, y: city(x - 18, y + 2, 0.96, 104, 50) + fallen_flag(x + 52, y + 44, 1.10) +
                  [line(x - 80, y + 44, x + 82, y + 44, 0.10, LIGHT)], "胜殷遏刘"),
                 (lambda x, y: [line(x - 78, y + 40, x + 76, y + 40, 0.10, LIGHT)] +
                  ge_di(x - 6, y + 40, 1.12) +
                  [line(x + 60, y + 40, x + 60, y - 4, 0.09, DARK),
                   p(f"M {x+60} {y-4} L {x+56} {y-22} L {x+62} {y-30} L {x+64} {y-12} Z", 0.07, LIGHT),
                   line(x + 60, y + 12, x + 52, y + 8, 0.05, LIGHT)], "耆定尔功")],
                "图一 · 武　于皇武王，无竞维烈", "于皇武王，无竞维烈。", "二百八十五")


def fig285b():
    return bfig("武　嗣武·遏刘·定功", "胜殷遏刘，耆定尔功",
                [("嗣武", "嗣武受之；受的是位，也是担", "嗣"),
                 ("遏刘", "胜殷遏刘；止不住杀，胜就是屠", "止"),
                 ("定功", "耆定尔功；定不住，是乱", "定")],
                "打胜不算完，止住杀才算完。", "二百八十五")


FIGS = [("sj285a-wu-wang", fig285a), ("sj285b-e-liu", fig285b)]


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
