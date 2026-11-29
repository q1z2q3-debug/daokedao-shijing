# -*- coding: utf-8 -*-
"""SJ281 潜二图：图一漆沮、多鱼、享祀；图二潜水、六鱼、祀福。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, fish)
from gen_batch_171_180 import wine

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def table(x, y, s=1.0):
    return [line(x - 46 * s, y, x + 46 * s, y, 0.18, DARK),
            line(x - 38 * s, y, x - 38 * s, y + 20 * s, 0.12, DARK),
            line(x + 38 * s, y, x + 38 * s, y + 20 * s, 0.12, DARK),
            line(x - 40 * s, y - 4 * s, x + 40 * s, y - 4 * s, 0.10, LIGHT)]


def smoke(x, y, s=1.0):
    return [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
              (x, y, x + 5 * s, y - 16 * s, x - 3 * s, y - 30 * s,
               x - 10 * s, y - 42 * s, x - 2 * s, y - 54 * s), 0.07, LIGHT)]


def fig281a():
    return mfig("潜　漆沮·多鱼·享祀", "猗与漆沮，潜有多鱼",
                [(lambda x, y: water(x, y + 36, 154) +
                  fish(x - 56, y - 34, 0.50) + fish(x - 18, y - 38, 0.46, flip=True) +
                  fish(x + 22, y - 32, 0.50) + fish(x + 58, y - 38, 0.44, flip=True) +
                  fish(x - 38, y - 8, 0.46, flip=True) + fish(x + 4, y - 4, 0.42) +
                  fish(x + 44, y - 10, 0.44, flip=True), "潜有多鱼"),
                 (lambda x, y: fish(x - 26, y - 4, 1.14, head_big=True, long_tail=True) +
                  fish(x + 36, y + 10, 0.76) +
                  fish(x + 6, y + 34, 0.46, flip=True) + fish(x + 58, y + 34, 0.40), "有鳣有鲔"),
                 (lambda x, y: [line(x - 76, y + 40, x + 76, y + 40, 0.10, LIGHT)] +
                  table(x - 10, y + 16, 0.98) +
                  fish(x - 10, y - 6, 0.70) +
                  wine(x + 58, y + 38, 0.50) +
                  [line(x - 46, y + 16, x - 46, y - 4, 0.05, LIGHT), smoke(x - 46, y - 4, 0.9)], "以享以祀")],
                "图一 · 潜　猗与漆沮，潜有多鱼", "猗与漆沮，潜有多鱼。", "二百八十一")


def fig281b():
    return bfig("潜　潜水·六鱼·祀福", "以享以祀，以介景福",
                [("潜水", "猗与漆沮，潜有多鱼；水好鱼多，深水藏鱼", "潜"),
                 ("六鱼", "有鳣有鲔，鲦鲿鰋鲤；大鱼敬祖，细鱼养人", "鱼"),
                 ("祀福", "以享以祀，以介景福；第一网不进锅，先进庙", "福")],
                "鱼不是先给人吃的，是先给祖的。", "二百八十一")


FIGS = [("sj281a-qian-yu", fig281a), ("sj281b-jing-fu", fig281b)]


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
