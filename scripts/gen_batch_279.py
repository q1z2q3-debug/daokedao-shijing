# -*- coding: utf-8 -*-
"""SJ279 丰年二图：图一黍稌、高廪、酒醴；图二高廪、酒醴、百礼。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_201_210 import granary
from gen_batch_171_180 import wine
from gen_batch_245_254 import grain

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def ladder(x, y, s=1.0):
    b = [line(x, y, x - 14 * s, y - 46 * s, 0.14, DARK),
         line(x + 13 * s, y, x - 1 * s, y - 46 * s, 0.14, DARK)]
    for k in range(4):
        b.append(line(x - 3 * s - k * 3.3 * s, y - 10 * s - k * 11 * s,
                      x + 10 * s - k * 3.3 * s, y - 10 * s - k * 11 * s, 0.07, LIGHT))
    return b


def smoke(x, y, s=1.0):
    return [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
              (x, y, x + 5 * s, y - 18 * s, x - 3 * s, y - 32 * s,
               x - 11 * s, y - 44 * s, x - 2 * s, y - 56 * s), 0.08, LIGHT)]


def heap(x, y, s=1.0):
    return [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
              (x - 26 * s, y, x - 14 * s, y - 26 * s, x, y - 26 * s,
              x + 14 * s, y - 26 * s, x + 26 * s, y), 0.14, DARK),
            line(x - 26 * s, y, x + 26 * s, y, 0.10, LIGHT)]


def tablet(x, y, s=1.0):
    return [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
              (x - 7 * s, y - 34 * s, x + 7 * s, y - 34 * s,
               x + 7 * s, y, x - 7 * s, y), 0.14, DARK),
            line(x - 5 * s, y - 24 * s, x + 5 * s, y - 24 * s, 0.06, LIGHT),
            line(x - 5 * s, y - 16 * s, x + 5 * s, y - 16 * s, 0.06, LIGHT)]


def fig279a():
    return mfig("丰年　黍稌·高廪·酒醴", "丰年多黍多稌，亦有高廪",
                [(lambda x, y: granary(x - 22, y - 1, 1.38) +
                  heap(x + 58, y + 40, 1.16) + heap(x + 92, y + 40, 0.82) +
                  [line(x - 104, y + 40, x + 106, y + 40, 0.10, LIGHT)], "亦有高廪"),
                 (lambda x, y: wine(x - 42, y + 34, 1.55) + wine(x + 24, y + 34, 1.22) +
                  smoke(x - 44, y - 30, 0.9) + smoke(x + 24, y - 22, 0.7) +
                  heap(x + 74, y + 40, 0.72), "为酒为醴"),
                 (lambda x, y: [line(x - 74, y + 40, x + 74, y + 40, 0.18, DARK),
                                line(x - 58, y + 40, x - 58, y + 58, 0.11, DARK),
                                line(x + 58, y + 40, x + 58, y + 58, 0.11, DARK)] +
                  tablet(x - 42, y + 40, 2.00) + tablet(x + 42, y + 40, 2.00) +
                  [line(x - 49, y - 26, x - 35, y - 26, 0.07, LIGHT),
                   line(x + 35, y - 26, x + 49, y - 26, 0.07, LIGHT)] +
                  wine(x + 6, y + 38, 0.60) +
                  [line(x - 12, y + 38, x - 12, y - 16, 0.05, LIGHT),
                   smoke(x - 12, y - 16, 1.0)], "烝畀祖妣")],
                "图一 · 丰年　丰年多黍多稌，亦有高廪", "丰年多黍多稌，亦有高廪。", "二百七十九")


def fig279b():
    return bfig("丰年　高廪·酒醴·百礼", "为酒为醴，烝畀祖妣",
                [("丰年", "黍多稌多，高廪万亿；丰年是人种出来的", "年"),
                 ("高廪", "亦有高廪，万亿及秭；仓里有粮，心里才不慌", "廪"),
                 ("百礼", "为酒为醴，烝畀祖妣；粮变酒，才成礼", "礼")],
                "丰年不是囤粮，是把粮变成酒，敬给祖。", "二百七十九")


FIGS = [("sj279a-feng-nian", fig279a), ("sj279b-bai-li", fig279b)]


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
