# -*- coding: utf-8 -*-
"""SJ267 维天之命二图：图一天命、文德、收之；图二天命、文德、收笃。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, cart)
from gen_batch_245_254 import basket, grain
from gen_batch_258 import bi, praying
from gen_batch_138_141 import star

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def fig267a():
    return mfig("维天之命　天命·文德·收之", "维天之命，于穆不已",
                [(lambda x, y: [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                  (x - 78, y - 34, x, y - 100, x + 78, y - 34), 0.12, LIGHT)] +
                  star(x - 64, y - 50, 5) + star(x - 32, y - 68, 6) + star(x + 2, y - 76, 6) +
                  star(x + 38, y - 66, 5) + star(x + 66, y - 48, 5) +
                  cloud(x - 40, y + 24, 0.34), "天命不已"),
                 (lambda x, y: bi(x, y + 4, 0.92) + [line(x - 60, y + 62, x + 60, y + 62, 0.10, LIGHT)], "文德之纯"),
                 (lambda x, y: [line(x - 18, y - 40, x - 15, y - 32, 0.08, DARK), line(x - 4, y - 50, x - 1, y - 42, 0.08, DARK),
                   line(x + 12, y - 36, x + 15, y - 28, 0.08, DARK), line(x + 24, y - 48, x + 27, y - 40, 0.08, DARK),
                   line(x - 30, y - 26, x - 27, y - 18, 0.08, DARK), line(x + 32, y - 22, x + 35, y - 14, 0.08, DARK)] +
                  basket(x, y + 28, 0.72) + person(x, y + 56, 58, 16), "我其收之")],
                "图一 · 维天之命　维天之命，于穆不已", "维天之命，于穆不已。", "二百六十七")


def fig267b():
    return bfig("维天之命　天命·文德·收笃", "我其收之",
                [("天命", "维天之命，于穆不已；天命不是一次，是不停；天不断，人才有得接", "命"),
                 ("文德", "于乎不显，文王之德之纯；纯是不杂，不是寡；一色到底，才叫纯", "纯"),
                 ("收笃", "假以溢我，我其收之；骏惠我文王，曾孙笃之；受得住，才接得下", "收")],
                "天命不已，在人能收。", "二百六十七")


FIGS = [("sj267a-tian-ming", fig267a), ("sj267b-shou-zhi", fig267b)]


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
