# -*- coding: utf-8 -*-
"""SJ277 噫嘻二图：图一昭假、率农、万耦；图二率农、开田、耦耕。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_269 import mian
from gen_batch_201_210 import dou
from gen_batch_211_220 import plow

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def smoke(x, y, s=1.0):
    b = []
    for k in (-1, 0, 1):
        b.append(p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                   (x + k * 7 * s, y, x + k * 7 * s - 6 * s, y - 12 * s, x + k * 7 * s, y - 24 * s,
                    x + k * 7 * s + 7 * s, y - 36 * s, x + k * 7 * s + 2 * s, y - 48 * s), 0.08, LIGHT))
    return b


def seeds(x, y, s=1.0, n=6):
    b = []
    for i in range(n):
        b.append(circ(x + (i % 3) * 7 * s - 7 * s, y + (i // 3) * 7 * s, 1.4 * s, 0.10, DARK))
    return b


def fig277a():
    return mfig("噫嘻　昭假·率农·万耦", "噫嘻成王，既昭假尔",
                [(lambda x, y: [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                  (x - 96, y - 4, x, y - 96, x + 96, y - 4), 0.12, LIGHT)] +
                  person(x - 42, y + 56, 58, 16) + mian(x - 42, y + 56 - 0.925 * 58, 0.68) +
                  dou(x + 44, y + 44, 0.42) + smoke(x + 44, y + 26, 0.9), "既昭假尔"),
                 (lambda x, y: field(x, y + 50, 0.78) + person(x - 52, y + 56, 44, 12) +
                  person(x, y + 56, 48, 13) + person(x + 52, y + 56, 44, 12) +
                  seeds(x - 52, y + 26, 0.8) + seeds(x, y + 26, 0.8), "率时农夫"),
                 (lambda x, y: field(x, y + 52, 0.86) +
                  person(x - 62, y + 56, 40, 11) + person(x - 32, y + 56, 40, 11) +
                  person(x + 32, y + 56, 40, 11) + person(x + 62, y + 56, 40, 11), "十千维耦")],
                "图一 · 噫嘻　噫嘻成王，既昭假尔", "噫嘻成王，既昭假尔。", "二百七十七")


def fig277b():
    return bfig("噫嘻　率农·开田·耦耕", "十千维耦",
                [("昭假", "噫嘻成王，既昭假尔；昭假不是喊天，是先做给天看", "天"),
                 ("率农", "率时农夫，播厥百谷；王率，农才不散；种百谷，不种一谷", "农"),
                 ("万耦", "骏发尔私，终三十里；亦服尔耕，十千维耦；耦是二人并耕，一万对", "耦")],
                "祈谷不是求天，是把万人组织起来下田。", "二百七十七")


FIGS = [("sj277a-yi-xi", fig277a), ("sj277b-qi-gu", fig277b)]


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
