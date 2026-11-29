# -*- coding: utf-8 -*-
"""SJ287 访落二图：图一问始、昭考、判涣；图二访落、判涣、保明。760×540，白描不填面。"""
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


def tablet(x, y, s=1.0, h=1.0):
    return [p(f"M {x-10*s} {y-64*s*h} L {x+10*s} {y-64*s*h} L {x+10*s} {y} L {x-10*s} {y} Z", 0.14, DARK),
            p(f"M {x-17*s} {y-70*s*h} L {x+17*s} {y-70*s*h} L {x+11*s} {y-62*s*h} L {x-11*s} {y-62*s*h} Z", 0.08, DARK),
            line(x - 17 * s, y, x + 17 * s, y, 0.10, DARK),
            line(x - 14 * s, y - 30 * s * h, x + 14 * s, y - 30 * s * h, 0.05, LIGHT),
            line(x - 14 * s, y, x + 14 * s, y, 0.08, LIGHT)]


def fork(x, y, s=1.0):
    """水分流：一出而二散。y 为分流点。"""
    b = [line(x - 64 * s, y - 6 * s, x - 8 * s, y - 2 * s, 0.13, DARK),
         line(x - 64 * s, y + 8 * s, x - 8 * s, y + 4 * s, 0.13, DARK),
         line(x - 8 * s, y - 2 * s, x + 54 * s, y - 28 * s, 0.13, DARK),
         line(x - 8 * s, y + 4 * s, x + 54 * s, y - 18 * s, 0.13, DARK),
         line(x - 8 * s, y + 4 * s, x + 52 * s, y + 30 * s, 0.13, DARK),
         line(x - 8 * s, y + 10 * s, x + 52 * s, y + 40 * s, 0.13, DARK)]
    for k in range(3):
        b.append(line(x - 46 * s + k * 22 * s, y - 2 * s, x - 40 * s + k * 22 * s, y + 6 * s, 0.05, LIGHT))
    return b


def sun(x, y, s=1.0):
    b = [circ(x, y, 26 * s, 0.12, DARK)]
    for k in range(8):
        import math
        a = k * math.pi / 4
        b.append(line(x + 32 * s * math.cos(a), y + 32 * s * math.sin(a),
                      x + 46 * s * math.cos(a), y + 46 * s * math.sin(a), 0.06, LIGHT))
    return b


def fig287a():
    return mfig("访落　问始·昭考·判涣", "访予落止，率时昭考",
                [(lambda x, y: person(x - 34, y + 40, 104, 25) +
                  [line(x - 66, y + 40, x + 66, y + 40, 0.10, LIGHT)] +
                  tablet(x + 40, y + 40, 1.55, 1.10), "访予落止"),
                 (lambda x, y: fork(x, y + 4, 1.10) + [line(x - 84, y + 40, x + 84, y + 40, 0.08, LIGHT)], "继犹判涣"),
                 (lambda x, y: sun(x, y - 34, 0.96) +
                  [line(x - 74, y + 6, x - 34, y + 6, 0.05, LIGHT),
                   line(x + 34, y + 6, x + 74, y + 6, 0.05, LIGHT)] +
                  tablet(x, y + 40, 1.42, 1.06), "以保明其身")],
                "图一 · 访落　访予落止，率时昭考", "访予落止，率时昭考。", "二百八十七")


def fig287b():
    return bfig("访落　访落·判涣·保明", "维予小子，未堪家多难",
                [("访落", "问在始，不在终；问的是父的路，不是自己的路", "访"),
                 ("判涣", "继谋尚散；散着才要收，收在庙不在朝", "涣"),
                 ("保明", "休矣皇考，以保明其身；求的不是保位，是保身", "保")],
                "新王不敢自专，要向庙里讨个主意。", "二百八十七")


FIGS = [("sj287a-fang-luo", fig287a), ("sj287b-bao-ming", fig287b)]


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
