# -*- coding: utf-8 -*-
"""SJ292 丝衣二图：图一衣冠、鼎鼒、兕觥；图二丝衣、鼎鼐、不吴不敖。760×540，白描不填面。"""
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


def robe(x, y, s=1.0):
    """衣：挂于衣架，交领宽袖，下摆垂。y 为下摆。"""
    return [p(f"M {x-16*s} {y-104*s} L {x+16*s} {y-104*s} L {x+10*s} {y} L {x-10*s} {y} Z", 0.06, LIGHT),
            p(f"M {x-30*s} {y-84*s} L {x-14*s} {y-104*s} L {x} {y-92*s} L {x+14*s} {y-104*s} "
              f"L {x+30*s} {y-84*s} L {x+22*s} {y-18*s} L {x-22*s} {y-18*s} Z", 0.12, DARK),
            p(f"M {x-44*s} {y-84*s} L {x-30*s} {y-84*s} L {x-34*s} {y-56*s} L {x-46*s} {y-56*s} Z", 0.08, DARK),
            p(f"M {x+30*s} {y-84*s} L {x+44*s} {y-84*s} L {x+46*s} {y-56*s} L {x+34*s} {y-56*s} Z", 0.08, DARK),
            p(f"M {x-14*s} {y-104*s} L {x} {y-88*s} L {x+14*s} {y-104*s}", 0.08, DARK),
            line(x - 22 * s, y - 18 * s, x + 22 * s, y - 18 * s, 0.06, LIGHT)]


def cap_bi(x, y, s=1.0):
    """爵弁：平顶方冠，前有檐。y 为底。"""
    return [p(f"M {x-22*s} {y} L {x+22*s} {y} L {x+20*s} {y-22*s} L {x-20*s} {y-22*s} Z", 0.12, DARK),
            line(x - 20 * s, y - 22 * s, x + 20 * s, y - 22 * s, 0.08, DARK),
            line(x - 22 * s, y - 6 * s, x + 22 * s, y - 6 * s, 0.05, LIGHT),
            p(f"M {x-26*s} {y-2*s} L {x+26*s} {y-2*s}", 0.06, LIGHT)]


def ding(x, y, s=1.0, w=34, h=34):
    """鼎：鼓腹、双耳、三足。y 为足底。"""
    return [p(f"M {x-w*s} {y-24*s} Q {x-w*s+4*s} {y-h*s-24*s} {x} {y-h*s-24*s} "
              f"Q {x+w*s-4*s} {y-h*s-24*s} {x+w*s} {y-24*s} Q {x} {y-14*s} {x-w*s} {y-24*s} Z", 0.12, DARK),
            p(f"M {x-w*s+8*s} {y-h*s-16*s} L {x-w*s+8*s} {y-h*s-40*s} L {x-w*s+22*s} {y-h*s-40*s} "
              f"L {x-w*s+22*s} {y-h*s-16*s}", 0.08, DARK),
            p(f"M {x+w*s-8*s} {y-h*s-16*s} L {x+w*s-8*s} {y-h*s-40*s} L {x+w*s-22*s} {y-h*s-40*s} "
              f"L {x+w*s-22*s} {y-h*s-16*s}", 0.08, DARK),
            line(x - w * s + 10 * s, y - 20 * s, x - w * s + 8 * s, y, 0.09, DARK),
            line(x + w * s - 10 * s, y - 20 * s, x + w * s - 8 * s, y, 0.09, DARK),
            line(x, y - 14 * s, x, y, 0.09, DARK)]


def gong(x, y, s=1.0):
    """兕觥：角杯，左尖右口。y 为底。"""
    return [p(f"M {x-46*s} {y-10*s} Q {x-6*s} {y-34*s} {x+30*s} {y-38*s} "
              f"Q {x+40*s} {y-30*s} {x+34*s} {y-8*s} Q {x-6*s} {y-2*s} {x-46*s} {y-10*s} Z", 0.13, DARK),
            p(f"M {x+30*s} {y-38*s} Q {x+40*s} {y-30*s} {x+34*s} {y-8*s}", 0.06, LIGHT),
            line(x - 30 * s, y - 10 * s, x + 18 * s, y - 24 * s, 0.04, LIGHT)]


def tablet(x, y, s=1.0, h=1.0):
    return [p(f"M {x-9*s} {y-56*s*h} L {x+9*s} {y-56*s*h} L {x+9*s} {y} L {x-9*s} {y} Z", 0.12, DARK),
            p(f"M {x-15*s} {y-62*s*h} L {x+15*s} {y-62*s*h} L {x+9*s} {y-54*s*h} L {x-9*s} {y-54*s*h} Z", 0.07, DARK),
            line(x - 15 * s, y, x + 15 * s, y, 0.08, DARK)]


def fig292a():
    return mfig("丝衣　衣冠·鼎鼒·兕觥", "丝衣其紑，载弁俅俅",
                [(lambda x, y: [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)] +
                  robe(x, y + 40, 1.0) + cap_bi(x + 52, y + 34, 1.0), "丝衣其紑"),
                 (lambda x, y: [line(x - 74, y + 40, x + 74, y + 40, 0.12, DARK)] +
                  ding(x - 36, y + 40, 0.86, 30, 26) + ding(x + 26, y + 40, 1.05, 38, 34), "鼐鼎及鼒"),
                 (lambda x, y: [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)] +
                  gong(x, y + 40, 1.25) +
                  [line(x - 62, y + 34, x - 40, y + 34, 0.05, LIGHT), circ(x - 30, y + 26, 3, 0.04, LIGHT)], "兕觥其觩")],
                "图一 · 丝衣　丝衣其紑，载弁俅俅", "丝衣其紑，载弁俅俅。", "二百九十二")


def fig292b():
    return bfig("丝衣　丝衣·鼎鼐·不吴不敖", "不吴不敖，胡考之休",
                [("丝衣", "衣洁冠正；衣不是给人看的，是给神看的", "衣"),
                 ("鼎鼐", "大鼎小鼎各有位；大的不压小的，序是分寸", "鼎"),
                 ("不敖", "祭到最后比的是不出声；礼上最怕太熟", "敬")],
                "祭完还敬，才算敬到底。", "二百九十二")


FIGS = [("sj292a-si-yi", fig292a), ("sj292b-bu-wu", fig292b)]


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
