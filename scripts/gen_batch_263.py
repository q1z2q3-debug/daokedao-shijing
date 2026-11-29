# -*- coding: utf-8 -*-
"""SJ263 常武二图：图一太祖命将、王旅如川、徐方来庭；图二命将、威服、还归。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird_fly, person, cloud, field, water)
from gen_batch_235_244 import city, gate, altar
from gen_batch_245_254 import basket, grain
from gen_batch_255_257 import flag


ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def temple(x, y, s=1.0):
    """太祖庙：一檐、二柱、一台。"""
    b = [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f" %
           (x - 40 * s, y + 8 * s, x, y - 28 * s, x + 40 * s, y + 8 * s), 0.26, DARK),
         line(x - 44 * s, y + 8 * s, x + 44 * s, y + 8 * s, 0.20, DARK),
         line(x - 24 * s, y + 8 * s, x - 24 * s, y + 50 * s, 0.22, DARK),
         line(x + 24 * s, y + 8 * s, x + 24 * s, y + 50 * s, 0.22, DARK),
         line(x - 34 * s, y + 50 * s, x + 34 * s, y + 50 * s, 0.18, DARK),
         line(x, y - 28 * s, x, y - 10 * s, 0.12, LIGHT),
         line(x - 10 * s, y + 20 * s, x + 10 * s, y + 20 * s, 0.08, LIGHT)]
    return b


def fig263a():
    return mfig("常武　命将·王旅·来庭", "赫赫明明，王命卿士",
                [(lambda x, y: temple(x - 62, y - 4, 0.56) + person(x - 2, y + 48, 62, 18) +
                  person(x + 48, y + 48, 54, 16) + flag(x + 82, y + 42, 0.28) +
                  [line(x - 82, y + 62, x + 82, y + 62, 0.10, LIGHT)], "太祖命将"),
                 (lambda x, y: bird_fly(x - 24, y - 30, 0.72) + mountain(x + 44, y + 20, 0.54) +
                  water(x - 26, y + 48, 82) + flag(x + 76, y + 18, 0.28), "王旅如川"),
                 (lambda x, y: gate(x, y - 6, 0.78) + person(x - 38, y + 52, 52, 15) +
                  person(x + 38, y + 52, 52, 15) + basket(x + 62, y + 36, 0.30) +
                  grain(x - 64, y + 26, 0.28) + [line(x - 70, y + 64, x + 70, y + 64, 0.10, LIGHT)], "徐方来庭")],
                "图一 · 常武　赫赫明明，王命卿士", "赫赫明明，王命卿士。", "二百六十三")


def fig263b():
    return bfig("常武　命将·威服·还归", "徐方来庭，王曰还归",
                [("命将", "太祖庙命南仲、皇父；整六师，修戎，先警后戒", "命"),
                 ("威服", "如雷如霆，阚如虓虎；能惊则不滥杀，执虏而止", "威"),
                 ("还归", "徐方来庭，王曰还归；胜而不留，才是常武", "归")],
                "威而不黩，胜而不留。", "二百六十三")


FIGS = [("sj263a-chang-wu", fig263a), ("sj263b-hai-gui", fig263b)]


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, fn in FIGS:
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 540" '
               'width="760" height="540">\n' + fn() + "\n</svg>\n")
        path = os.path.join(OUT, key + ".svg")
        open(path, "w", encoding="utf-8").write(svg)
        print("wrote", path, len(svg))


if __name__ == "__main__":
    main()
