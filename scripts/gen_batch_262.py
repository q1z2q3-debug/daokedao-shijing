# -*- coding: utf-8 -*-
"""SJ262 江汉二图：图一江汉、圭瓒、疆理；图二武功、疆理、文德。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, person, cloud, field, water, wine)
from gen_batch_235_244 import altar, zhang
from gen_batch_245_254 import basket, grain
from gen_batch_255_257 import flag

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def ladle(x, y, s=1.0):
    """圭瓒：玉柄勺，勺在左，柄向右上。"""
    b = [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
           (x - 22 * s, y + 8 * s, x - 22 * s, y + 24 * s, x, y + 26 * s,
            x + 22 * s, y + 24 * s, x + 22 * s, y + 8 * s), 0.24, DARK),
         line(x - 22 * s, y + 8 * s, x + 22 * s, y + 8 * s, 0.18, DARK),
         line(x + 20 * s, y + 8 * s, x + 56 * s, y - 24 * s, 0.22, GOLD),
         line(x + 24 * s, y + 4 * s, x + 58 * s, y - 20 * s, 0.10, LIGHT),
         line(x - 8 * s, y + 16 * s, x + 8 * s, y + 16 * s, 0.08, LIGHT)]
    return b


def spear(x, y, s=1.0, lean=0):
    b = [line(x, y + 50 * s, x + lean, y - 36 * s, 0.14, DARK),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
           (x + lean, y - 36 * s, x + lean - 5 * s, y - 22 * s,
            x + lean + 5 * s, y - 22 * s), 0.14, DARK)]
    return b


def post(x, y, s=1.0):
    return [line(x, y + 26 * s, x, y - 22 * s, 0.18, DARK),
            circ(x, y - 24 * s, 3.0 * s, 0.12, INK)]


def fig262a():
    return mfig("江汉　武夫·圭瓒·疆理", "江汉浮浮，武夫滔滔",
                [(lambda x, y: water(x, y + 48, 120) +
                  person(x - 44, y + 52, 64, 18) + person(x, y + 52, 64, 18) + person(x + 44, y + 52, 64, 18) +
                  spear(x - 62, y + 46, 0.56, -4) + spear(x - 20, y + 46, 0.56, 2) +
                  spear(x + 22, y + 46, 0.56, -2) + spear(x + 62, y + 46, 0.56, 4) +
                  flag(x - 84, y + 44, 0.30) + flag(x + 84, y + 44, 0.30), "武夫滔滔"),
                 (lambda x, y: altar(x - 18, y + 34, 0.58) + ladle(x - 32, y - 16, 0.72) +
                  wine(x + 44, y + 24, 0.60) + grain(x + 34, y - 18, 0.34), "圭瓒秬鬯"),
                 (lambda x, y: field(x, y + 8, 0.78) +
                  post(x - 62, y - 28, 0.62) + post(x + 62, y - 28, 0.62) +
                  post(x - 62, y + 44, 0.62) + post(x + 62, y + 44, 0.62) +
                  water(x, y + 62, 110) + [line(x - 80, y + 54, x + 80, y + 54, 0.08, LIGHT)], "于疆于理")],
                "图一 · 江汉　江汉浮浮，武夫滔滔", "江汉浮浮，武夫滔滔。", "二百六十二")


def fig262b():
    return bfig("江汉　武功·疆理·文德", "矢其文德，洽此四国",
                [("武功", "江汉浮浮，武夫滔滔；不是安游，是淮夷来索、来陈兵", "武"),
                 ("疆理", "式辟四方，彻我疆土；于疆于理，至于南海；开辟之后先定界", "疆"),
                 ("文德", "矢其文德，洽此四国；武功的收尾不是凯旋，是文德", "文")],
                "打下来，还要理出来。", "二百六十二")


FIGS = [("sj262a-jiang-han", fig262a), ("sj262b-wen-de", fig262b)]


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
