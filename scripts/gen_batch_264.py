# -*- coding: utf-8 -*-
"""SJ264 瞻卬二图：图一瞻天、夺田、人亡；图二天怒、人亡、救后。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, person, cloud, field, water, cart)
from gen_batch_235_244 import city, gate
from gen_batch_245_254 import basket, grain
from gen_batch_255_257 import stripped_mulberry
from gen_batch_258 import praying

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def sack(x, y, s=1.0):
    b = [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
           (x - 12 * s, y - 12 * s, x - 18 * s, y + 20 * s, x, y + 24 * s,
            x + 18 * s, y + 20 * s, x + 12 * s, y - 12 * s), 0.20, DARK),
         line(x - 10 * s, y - 12 * s, x + 10 * s, y - 12 * s, 0.14, DARK),
         line(x, y - 12 * s, x + 4 * s, y - 24 * s, 0.10, LIGHT)]
    return b


def fig264a():
    return mfig("瞻卬　瞻天·夺田·人亡", "瞻卬昊天，则不我惠",
                [(lambda x, y: cloud(x - 18, y - 50, 0.56) + cloud(x + 30, y - 42, 0.38) +
                  praying(x, y + 58, 84, 24) +
                  [line(x - 70, y + 66, x + 70, y + 66, 0.10, LIGHT)], "瞻卬昊天"),
                 (lambda x, y: field(x - 44, y + 12, 0.58) + cart(x + 40, y + 52, 0.54) +
                  grain(x + 34, y + 38, 0.34) + grain(x + 50, y + 40, 0.26) +
                  person(x + 80, y + 54, 52, 14), "土田民人"),
                 (lambda x, y: city(x + 40, y - 8, 0.56) + stripped_mulberry(x - 80, y + 12, 0.40) +
                  person(x - 12, y + 58, 56, 15) + sack(x - 18, y + 34, 0.50) +
                  person(x - 46, y + 58, 52, 14) + sack(x - 52, y + 34, 0.46), "人之云亡")],
                "图一 · 瞻卬　瞻卬昊天，则不我惠", "瞻卬昊天，则不我惠。", "二百六十四")


def fig264b():
    return bfig("瞻卬　天怒·人亡·救后", "人之云亡，邦国殄瘁",
                [("天怒", "瞻卬昊天，降此大厉；邦无定，士民病；天怒是回声，不是起点", "天"),
                 ("人亡", "人之云亡，邦国殄瘁；不是没人，是能做事的人走了", "亡"),
                 ("救后", "无忝皇祖，式救尔后；骂到最后，仍留一救，这是凡伯的底线", "救")],
                "国亡先亡人，人亡先亡心。", "二百六十四")


FIGS = [("sj264a-zhan-ang", fig264a), ("sj264b-ren-wang", fig264b)]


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
