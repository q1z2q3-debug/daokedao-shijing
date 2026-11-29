# -*- coding: utf-8 -*-
"""SJ271 昊天有成命二图：图一成命、受之、夙夜；图二成命、夙夜、靖之。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, cart)
from gen_batch_269 import jade
from gen_batch_268 import lamp, slips
from gen_batch_258 import stars

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def tablet(x, y, s=1.0):
    """命简：一简直下，上系于天，下立在地，中一朱印。"""
    b = [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
           (x - 12 * s, y - 34 * s, x + 12 * s, y - 34 * s,
            x + 12 * s, y + 42 * s, x - 12 * s, y + 42 * s), 0.16, DARK),
         line(x, y - 74 * s, x, y - 34 * s, 0.10, LIGHT),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
           (x - 5 * s, y + 2 * s, x + 5 * s, y + 2 * s,
            x + 5 * s, y + 12 * s, x - 5 * s, y + 12 * s), 0.14, RED),
         line(x - 6 * s, y - 18 * s, x + 6 * s, y - 18 * s, 0.08, LIGHT),
         line(x - 6 * s, y - 10 * s, x + 6 * s, y - 10 * s, 0.08, LIGHT),
         line(x - 6 * s, y - 2 * s, x + 6 * s, y - 2 * s, 0.08, LIGHT)]
    return b


def crescent(x, y, s=1.0):
    return [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
              (x + 10 * s, y - 10 * s, x - 16 * s, y, x + 10 * s, y + 10 * s,
              x + 2 * s, y, x + 10 * s, y - 10 * s), 0.16, DARK)]


def fig271a():
    return mfig("昊天有成命　成命·受之·夙夜", "昊天有成命，二后受之",
                [(lambda x, y: [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                  (x - 100, y + 18, x, y - 92, x + 100, y + 18), 0.12, LIGHT)] +
                  stars(x, y - 34, 0.80, 7) + tablet(x, y + 8, 0.80), "昊天有成命"),
                 (lambda x, y: person(x - 30, y + 56, 56, 15) + jade(x - 30, y + 24, 0.64) +
                  person(x + 30, y + 56, 54, 14) + jade(x + 30, y + 24, 0.62), "二后受之"),
                 (lambda x, y: crescent(x - 48, y - 22, 0.70) +
                  person(x - 56, y + 56, 50, 13) + slips(x + 2, y + 30, 0.52) +
                  lamp(x + 54, y + 40, 0.64), "夙夜基命宥密")],
                "图一 · 昊天有成命　昊天有成命，二后受之", "昊天有成命，二后受之。", "二百七十一")


def fig271b():
    return bfig("昊天有成命　成命·夙夜·靖之", "夙夜基命宥密",
                [("成命", "昊天有成命，二后受之；命是天给的，也是人接的；天给，人受；不受，命就悬着", "命"),
                 ("夙夜", "成王不敢康，夙夜基命宥密；受命之后的第一件事，是不敢躺；宽以待人，静以治己", "基"),
                 ("靖之", "于缉熙，单厥心，肆其靖之；心不尽，命不亮；安是奠基奠出来的", "安")],
                "天命不是坐享，是夙夜奠基。", "二百七十一")


FIGS = [("sj271a-cheng-ming", fig271a), ("sj271b-su-ye", fig271b)]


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
