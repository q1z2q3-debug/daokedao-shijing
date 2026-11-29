# -*- coding: utf-8 -*-
"""SJ280 有瞽二图：图一瞽者在庭、业虡崇牙、八器；图二有瞽、设虡、合祖。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_211_220 import drum, flute
from gen_batch_201_210 import qing

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def blind(x, y, s=1.0):
    """瞽者：人加目带与杖。y 为足底。"""
    b = person(x, y, 104 * s, 26 * s)
    b += [line(x - 13 * s, y - 98 * s, x + 13 * s, y - 97 * s, 0.22, DARK),
          line(x + 24 * s, y - 2 * s, x + 24 * s, y - 58 * s, 0.09, DARK),
          line(x + 24 * s, y - 56 * s, x + 16 * s, y - 62 * s, 0.07, LIGHT)]
    return b


def rack(x, y, s=1.0, feathers=True):
    """业虡：二柱一横板，板上有崇牙，顶上树羽。y 为足底。"""
    b = [line(x - 54 * s, y, x - 54 * s, y - 92 * s, 0.16, DARK),
         line(x + 54 * s, y, x + 54 * s, y - 92 * s, 0.16, DARK),
         line(x - 66 * s, y - 92 * s, x + 66 * s, y - 92 * s, 0.16, DARK),
         line(x - 66 * s, y - 80 * s, x + 66 * s, y - 80 * s, 0.14, DARK),
         line(x - 46 * s, y, x - 54 * s, y - 12 * s, 0.10, LIGHT),
         line(x + 46 * s, y, x + 54 * s, y - 12 * s, 0.10, LIGHT)]
    for k in range(5):
        xx = x - 44 * s + k * 22 * s
        b += [line(xx, y - 78 * s, xx, y - 94 * s, 0.15, DARK),
              line(xx - 4 * s, y - 94 * s, xx + 4 * s, y - 94 * s, 0.08, LIGHT)]
    for k in range(3):
        xx = x - 24 * s + k * 24 * s
        b += [line(xx, y - 78 * s, xx, y - 66 * s, 0.06, LIGHT),
              p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (xx - 7 * s, y - 66 * s, xx - 8 * s, y - 56 * s, xx, y - 54 * s,
                 xx + 8 * s, y - 56 * s, xx + 7 * s, y - 66 * s), 0.09, LIGHT)]
    if feathers:
        for k in range(3):
            xx = x - 34 * s + k * 34 * s
            b += plume(xx, y - 92 * s, 0.9)
    return b


def plume(x, y, s=1.0):
    b = [line(x, y, x, y - 46 * s, 0.08, LIGHT)]
    for k in range(4):
        yy = y - 12 * s - k * 9 * s
        b += [line(x, yy, x - 9 * s, yy - 12 * s, 0.07, LIGHT),
              line(x, yy, x + 9 * s, yy - 12 * s, 0.07, LIGHT)]
    return b


def box(x, y, s=1.0):
    """柷：方匣，上有柄。y 为足底。"""
    return [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
              (x - 22 * s, y, x - 22 * s, y - 40 * s, x + 22 * s, y - 40 * s,
               x + 22 * s, y, x - 22 * s, y), 0.16, DARK),
            line(x - 22 * s, y - 28 * s, x + 22 * s, y - 28 * s, 0.10, LIGHT),
            line(x, y - 40 * s, x, y - 54 * s, 0.10, DARK)]


def drum_frame(x, y, s=1.0):
    b = [line(x - 44 * s, y, x - 44 * s, y - 96 * s, 0.14, DARK),
         line(x + 44 * s, y, x + 44 * s, y - 96 * s, 0.14, DARK),
         line(x - 56 * s, y - 96 * s, x + 56 * s, y - 96 * s, 0.14, DARK),
         line(x - 30 * s, y - 96 * s, x - 30 * s, y - 62 * s, 0.07, LIGHT),
         line(x + 30 * s, y - 96 * s, x + 30 * s, y - 62 * s, 0.07, LIGHT)]
    b += drum(x, y - 32 * s, 0.66 * s)
    return b


def fig280a():
    return mfig("有瞽　瞽者在庭·业虡崇牙·八器", "有瞽有瞽，在周之庭",
                [(lambda x, y: blind(x + 6, y + 40, 1.02) +
                  [line(x - 78, y + 40, x + 78, y + 40, 0.10, LIGHT),
                   line(x - 78, y + 40, x - 70, y + 58, 0.06, LIGHT),
                   line(x + 78, y + 40, x + 70, y + 58, 0.06, LIGHT)], "在周之庭"),
                 (lambda x, y: rack(x, y + 40, 0.96), "设业设虡"),
                 (lambda x, y: drum_frame(x - 20, y + 40, 0.86) +
                  [line(x + 64, y - 66, x + 64, y - 40, 0.06, LIGHT)] +
                  qing(x + 64, y - 14, 0.52) + box(x + 64, y + 40, 0.56), "应田县鼓")],
                "图一 · 有瞽　有瞽有瞽，在周之庭", "有瞽有瞽，在周之庭。", "二百八十")


def fig280b():
    return bfig("有瞽　有瞽·设虡·合祖", "既备乃奏，箫管备举",
                [("有瞽", "瞽者在庭，无目而听；看不见的人，耳朵最不谎", "瞽"),
                 ("设虡", "设业设虡，崇牙树羽；架子摆正，声才有位", "虡"),
                 ("合祖", "既备乃奏，肃雝和鸣；先祖是听，客观其成", "祖")],
                "乐不是拿来好看的，是拿来给祖听的。", "二百八十")


FIGS = [("sj280a-you-gu", fig280a), ("sj280b-he-ming", fig280b)]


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
