# -*- coding: utf-8 -*-
"""SJ274 执竞二图：图一武王、成康、醉饱；图二成康、钟鼓、福反。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_262 import spear

from gen_batch_161_170 import banner
from gen_batch_235_244 import bell
from gen_batch_171_180 import drum, wine

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def ge(x, y, s=1.0):
    """戈：竖柲，横刃，刃后一穿。"""
    return [line(x, y + 52 * s, x, y - 44 * s, 0.18, DARK),
            p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
              (x, y - 44 * s, x + 34 * s, y - 40 * s, x + 22 * s, y - 32 * s, x, y - 34 * s), 0.16, DARK),
            line(x + 8 * s, y - 30 * s, x + 8 * s, y - 22 * s, 0.08, LIGHT),
            line(x, y + 52 * s, x - 8 * s, y + 60 * s, 0.10, LIGHT)]


def land(x, y, w=64, h=36):
    """四方：一区之地，四角立标识。"""
    b = [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
           (x - w, y, x + w, y, x + w, y + h, x - w, y + h), 0.14, DARK)]
    b += [line(x, y, x, y + h, 0.08, LIGHT), line(x - w, y + h / 2, x + w, y + h / 2, 0.08, LIGHT)]
    for dx, dy in ((-w, 0), (w, 0), (-w, h), (w, h)):
        b.append(line(x + dx, y + dy, x + dx, y + dy - 7, 0.10, DARK))
        b.append(circ(x + dx, y + dy - 8, 2.2, 0.10, DARK))
    return b


def fig274a():
    return mfig("执竞　武王·成康·醉饱", "执竞武王，无竞维烈",
                [(lambda x, y: person(x - 26, y + 56, 62, 17) + ge(x + 38, y + 56, 0.80), "执竞武王"),
                 (lambda x, y: land(x, y + 40, 62, 34) +
                  person(x - 34, y + 40, 50, 13) + person(x + 34, y + 40, 50, 13), "奄有四方"),
                 (lambda x, y: bell(x - 54, y + 8, 0.58) + drum(x + 4, y + 10, 0.52) +
                  wine(x + 54, y + 46, 0.36) +
                  [line(x - 84, y + 64, x + 74, y + 64, 0.10, LIGHT)], "钟鼓醉饱")],
                "图一 · 执竞　执竞武王，无竞维烈", "执竞武王，无竞维烈。", "二百七十四")


def fig274b():
    return bfig("执竞　成康·钟鼓·福反", "既醉既饱，福禄来反",
                [("执竞", "执竞武王，无竞维烈；强到不用打，才叫竞", "武"),
                 ("成康", "不显成康，上帝是皇；奄有四方；四方是守下来的", "承"),
                 ("醉饱", "既醉既饱，福禄来反；祭不是求福，是受福；福是自己回来的", "福")],
                "福不是求来的，是吃完喝完自己回来的。", "二百七十四")


FIGS = [("sj274a-zhi-jing", fig274a), ("sj274b-fu-lu", fig274b)]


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
