# -*- coding: utf-8 -*-
"""SJ272 我将二图：图一羊牛、刑典、夙夜；图二将享、刑典、保之。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, cart, ox)
from gen_batch_245_254 import sheep, house
from gen_batch_258 import stars
from gen_batch_201_210 import dou

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def tablet(x, y, s=1.0):
    return [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
              (x - 11 * s, y - 36 * s, x + 11 * s, y - 36 * s,
               x + 11 * s, y + 38 * s, x - 11 * s, y + 38 * s), 0.16, DARK),
            line(x - 6 * s, y - 24 * s, x + 6 * s, y - 24 * s, 0.08, LIGHT),
            line(x - 6 * s, y - 14 * s, x + 6 * s, y - 14 * s, 0.08, LIGHT),
            line(x - 6 * s, y - 4 * s, x + 6 * s, y - 4 * s, 0.08, LIGHT),
            line(x - 6 * s, y + 8 * s, x + 6 * s, y + 8 * s, 0.08, LIGHT),
            line(x - 6 * s, y + 20 * s, x + 6 * s, y + 20 * s, 0.08, LIGHT)]


def fig272a():
    return mfig("我将　羊牛·刑典·夙夜", "我将我享，维羊维牛",
                [(lambda x, y: sheep(x - 50, y + 50, 0.58) + ox(x + 48, y + 50, 0.54) +
                  [line(x - 82, y + 72, x + 82, y + 72, 0.10, LIGHT)], "维羊维牛"),
                 (lambda x, y: [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                  (x - 92, y - 6, x, y - 88, x + 92, y - 6), 0.12, LIGHT)] +
                  tablet(x + 22, y + 20, 0.66) + person(x - 48, y + 56, 54, 14), "仪式刑文王之典"),
                 (lambda x, y: stars(x - 20, y - 10, 0.62, 4) +
                  house(x + 34, y + 24, 0.40) + person(x - 44, y + 56, 50, 13), "夙夜畏威")],
                "图一 · 我将　我将我享，维羊维牛", "我将我享，维羊维牛。", "二百七十二")


def fig272b():
    return bfig("我将　将享·刑典·保之", "仪式刑文王之典",
                [("将享", "我将我享，维羊维牛，维天其右之；礼要有形，没有形，敬无处落；牲是礼，不是价", "献"),
                 ("刑典", "仪式刑文王之典，日靖四方；祭不在羊牛，在法度；安不是安一次，是天天安", "典"),
                 ("保之", "我其夙夜，畏天之威，于时保之；畏不是怕，是敬；敬不是跪，是守", "保")],
                "祭不是求福，是把自己摆进法度。", "二百七十二")


FIGS = [("sj272a-jiang-xiang", fig272a), ("sj272b-xing-dian", fig272b)]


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
