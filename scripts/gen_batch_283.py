# -*- coding: utf-8 -*-
"""SJ283 载见二图：图一龙旗、和铃、鞗革；图二求章、率见、纯嘏。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_201_210 import cart, horse_profile
from gen_batch_142_145 import horse

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def dragon_flag(x, y, s=1.0):
    """龙旗：杆、横木、旗面、交龙纹、飘带。y 为杆底。"""
    b = [line(x, y, x, y - 132 * s, 0.24, DARK),
         line(x - 10 * s, y, x + 10 * s, y, 0.14, DARK),
         line(x, y - 124 * s, x + 46 * s, y - 118 * s, 0.16, DARK),
         p(f"M {x+4*s} {y-118*s} L {x+52*s} {y-114*s} L {x+52*s} {y-74*s} L {x+4*s} {y-78*s} Z", 0.22, DARK),
         p(f"M {x+12*s} {y-96*s} Q {x+22*s} {y-106*s} {x+30*s} {y-96*s} Q {x+38*s} {y-86*s} {x+46*s} {y-95*s}", 0.08, LIGHT),
         p(f"M {x+10*s} {y-88*s} Q {x+26*s} {y-80*s} {x+46*s} {y-88*s}", 0.07, LIGHT),
         line(x + 52 * s, y - 108 * s, x + 66 * s, y - 102 * s, 0.06, LIGHT),
         line(x + 52 * s, y - 88 * s, x + 68 * s, y - 84 * s, 0.06, LIGHT)]
    return b


def bell(x, y, s=1.0):
    """和铃：轼上小铃。"""
    return [line(x, y - 18 * s, x, y - 8 * s, 0.06, LIGHT),
            p(f"M {x-7*s} {y-8*s} Q {x} {y+6*s} {x+7*s} {y-8*s} Z", 0.10, DARK),
            line(x - 3 * s, y + 2 * s, x + 3 * s, y + 2 * s, 0.05, LIGHT)]


def gate(x, y, s=1.0):
    """庙门：二柱一楣。y 为柱底。"""
    return [line(x - 52 * s, y, x - 52 * s, y - 96 * s, 0.20, DARK),
            line(x + 52 * s, y, x + 52 * s, y - 96 * s, 0.20, DARK),
            line(x - 64 * s, y - 96 * s, x + 64 * s, y - 96 * s, 0.20, DARK),
            line(x - 64 * s, y - 104 * s, x + 64 * s, y - 104 * s, 0.14, DARK),
            line(x - 52 * s, y - 96 * s, x - 60 * s, y - 112 * s, 0.10, LIGHT),
            line(x + 52 * s, y - 96 * s, x + 60 * s, y - 112 * s, 0.10, LIGHT)]


def tablet(x, y, s=1.0):
    return [p(f"M {x-10*s} {y-62*s} L {x+10*s} {y-62*s} L {x+10*s} {y} L {x-10*s} {y} Z", 0.13, DARK),
            line(x - 8 * s, y - 54 * s, x + 8 * s, y - 54 * s, 0.06, LIGHT),
            line(x - 8 * s, y - 44 * s, x + 8 * s, y - 44 * s, 0.06, LIGHT)]


def fig283a():
    return mfig("载见　龙旗·和铃·鞗革", "龙旗阳阳，和铃央央",
                [(lambda x, y: dragon_flag(x - 6, y + 42, 1.02), "龙旗阳阳"),
                 (lambda x, y: cart(x - 4, y + 34, 1.02) + bell(x - 4, y - 6, 1.0) +
                  [line(x - 78, y + 40, x + 78, y + 40, 0.06, LIGHT)] +
                  [line(x - 78, y + 44, x + 82, y + 44, 0.10, LIGHT)], "和铃央央"),
                 (lambda x, y: [p(f"M {x-62} {y-28} Q {x-10} {y-52} {x+62} {y-24}", 0.12, DARK),
                                p(f"M {x-62} {y-12} Q {x-8} {y-34} {x+62} {y-8}", 0.10, DARK),
                                circ(x - 44, y - 34, 2.6, 0.13, DARK),
                                circ(x - 6, y - 40, 2.6, 0.13, DARK),
                                circ(x + 32, y - 34, 2.6, 0.13, DARK),
                                circ(x - 40, y - 16, 2.0, 0.09, LIGHT),
                                circ(x + 2, y - 21, 2.0, 0.09, LIGHT),
                                circ(x + 42, y - 16, 2.0, 0.09, LIGHT),
                                circ(x - 66, y - 28, 5.0, 0.16, DARK),
                                circ(x + 66, y - 24, 5.0, 0.16, DARK)], "鞗革有鸧")],
                "图一 · 载见　龙旗阳阳，和铃央央", "龙旗阳阳，和铃央央。", "二百八十三")


def fig283b():
    return bfig("载见　求章·率见·纯嘏", "率见昭考，以孝以享",
                [("求章", "载见辟王，曰求厥章；来见王，是来受规矩", "章"),
                 ("率见", "率见昭考，以孝以享；见王不是目的，见父才是", "见"),
                 ("纯嘏", "俾缉熙于纯嘏；光明不断，福才不断", "嘏")],
                "见王，是为了见父。", "二百八十三")


FIGS = [("sj283a-zai-jian", fig283a), ("sj283b-shuai-jian", fig283b)]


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
