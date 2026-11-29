# -*- coding: utf-8 -*-
"""SJ273 时迈二图：图一行邦、戢兵、懿德；图二戢兵、求德、保之。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_161_170 import cart, banner
from gen_batch_262 import spear
from gen_batch_245_254 import bow, grain, arrow

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def fig273a():
    return mfig("时迈　行邦·戢兵·懿德", "时迈其邦，昊天其子之",
                [(lambda x, y: mountain(x + 54, y - 6, 0.36) +
                  cart(x - 18, y + 52, 0.62) + banner(x + 68, y + 58, 0.42) +
                  [line(x - 90, y + 70, x + 90, y + 70, 0.12, LIGHT),
                   line(x - 84, y + 78, x + 84, y + 78, 0.08, LIGHT)], "时迈其邦"),
                 (lambda x, y: spear(x - 22, y + 58, 0.70, 10) + spear(x - 8, y + 58, 0.70, 10) +
                  spear(x + 6, y + 58, 0.70, 10) +
                  [line(x - 34, y + 24, x + 18, y + 24, 0.16, DARK),
                   line(x - 34, y + 30, x + 18, y + 30, 0.10, LIGHT)] +
                  bow(x + 56, y + 24, 0.56) + arrow(x + 22, y + 24, 0.52) +
                  arrow(x - 30, y + 50, 0.48) + arrow(x - 30, y + 58, 0.48), "载戢干戈"),
                 (lambda x, y: grain(x, y + 14, 0.78) + person(x - 58, y + 56, 44, 12) +
                  person(x + 58, y + 56, 44, 12), "我求懿德")],
                "图一 · 时迈　时迈其邦，昊天其子之", "时迈其邦，昊天其子之。", "二百七十三")


def fig273b():
    return bfig("时迈　行邦·戢兵·懿德", "载戢干戈，载櫜弓矢",
                [("时迈", "时迈其邦，昊天其子之，实右序有周；不出门，不知天下；天助有序，不助无序", "行"),
                 ("戢兵", "载戢干戈，载櫜弓矢；打完了要知道收；收不住兵，兵就收你", "收"),
                 ("懿德", "我求懿德，肆于时夏，允王保之；武功之后要换文德；文德不是软，是长久", "德")],
                "巡守不是耀武，是收兵求德。", "二百七十三")


FIGS = [("sj273a-shi-mai", fig273a), ("sj273b-ji-bing", fig273b)]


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
