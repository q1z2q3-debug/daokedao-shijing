# -*- coding: utf-8 -*-
"""SJ284 有客二图：图一白马、萋且、絷马；图二客来、留客、福平。760×540，白描不填面。"""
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
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def horse(x, y, s=1.0, rope=False):
    """白马：身、颈、头、耳、鬃、四足、尾。y 为地。"""
    b = [p(f"M {x-42*s} {y-34*s} Q {x-46*s} {y-54*s} {x-16*s} {y-56*s} "
           f"L {x+12*s} {y-56*s} Q {x+26*s} {y-54*s} {x+26*s} {y-36*s} "
           f"L {x+26*s} {y-36*s} Q {x-8*s} {y-26*s} {x-42*s} {y-32*s} Z", 0.18, DARK),
         p(f"M {x+24*s} {y-52*s} L {x+36*s} {y-82*s} L {x+52*s} {y-76*s} "
           f"L {x+62*s} {y-68*s} L {x+62*s} {y-60*s} Q {x+54*s} {y-54*s} {x+40*s} {y-54*s}", 0.16, DARK),
         p(f"M {x+34*s} {y-82*s} L {x+36*s} {y-92*s} L {x+42*s} {y-84*s}", 0.08, DARK),
         p(f"M {x+46*s} {y-78*s} L {x+50*s} {y-88*s} L {x+54*s} {y-78*s}", 0.08, DARK),
         p(f"M {x-42*s} {y-50*s} Q {x-60*s} {y-38*s} {x-58*s} {y-12*s}", 0.10, LIGHT),
         line(x+58*s, y-68*s, x+58*s, y-62*s, 0.05, LIGHT)]
    for k in range(4):
        xx = x - 32 * s + k * 19 * s
        b.append(line(xx, y - 34 * s, xx, y, 0.19, DARK))
    for k in range(3):
        b.append(line(x+28*s+k*3*s, y-56*s+k*6*s, x+24*s+k*3*s, y-50*s+k*6*s, 0.05, LIGHT))
    if rope:
        b += [circ(x + 18*s, y - 16*s, 7*s, 0.09, DARK),
              circ(x + 36*s, y - 16*s, 7*s, 0.09, DARK),
              line(x + 12*s, y - 16*s, x + 42*s, y - 16*s, 0.06, LIGHT),
              line(x + 36*s, y - 16*s, x + 62*s, y - 40*s, 0.10, DARK),
              line(x + 62*s, y - 40*s, x + 62*s, y, 0.10, DARK),
              line(x + 56*s, y, x + 68*s, y, 0.08, LIGHT)]
    return b


def jade_disc(x, y, s=1.0):
    return [circ(x, y, 12 * s, 0.10, DARK), circ(x, y, 4 * s, 0.08, LIGHT)]


def fig284a():
    return mfig("有客　白马·萋且·絷马", "有客有客，亦白其马",
                [(lambda x, y: person(x - 42, y + 40, 94, 24) + horse(x + 34, y + 40, 1.10) +
                  [line(x - 84, y + 40, x + 88, y + 40, 0.10, LIGHT)], "亦白其马"),
                 (lambda x, y: person(x - 54, y + 40, 74, 18) + person(x - 8, y + 40, 84, 20) +
                  person(x + 44, y + 40, 70, 17) +
                  circ(x - 54, y + 6, 2.2, 0.10, DARK) + circ(x - 8, y + 2, 2.4, 0.10, DARK) +
                  circ(x + 44, y + 8, 2.0, 0.10, DARK) +
                  [line(x - 76, y + 40, x + 82, y + 40, 0.10, LIGHT)], "有萋有且"),
                 (lambda x, y: horse(x - 6, y + 40, 1.10, rope=True) +
                  [line(x - 80, y + 40, x + 82, y + 40, 0.10, LIGHT)], "以絷其马")],
                "图一 · 有客　有客有客，亦白其马", "有客有客，亦白其马。", "二百八十四")


def fig284b():
    return bfig("有客　客来·留客·福平", "既有淫威，降福孔夷",
                [("客来", "有客有客，亦白其马；连呼两声，是喜也是不敢信", "客"),
                 ("留客", "授之絷，以絷其马；不是禁足，是给个理由多住", "絷"),
                 ("福平", "既有淫威，降福孔夷；待客公平，福才平", "夷")],
                "好客不是把客留下，是让客想留就留。", "二百八十四")


FIGS = [("sj284a-you-ke", fig284a), ("sj284b-zhi-ma", fig284b)]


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
