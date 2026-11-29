# -*- coding: utf-8 -*-
"""SJ300 閟宫二图：图一闭门、松柏、泰山；图二姜嫄、后稷、复宇。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID, mountain, tree, cloud, person)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "鲁 颂 · 駉 之 什"
_base.BANNER = BANNER


def gate(x, y, s=1.0, shut=True):
    """閟宫之门：双扇、门楣、门枢。y 为门底。"""
    h, w = 92 * s, 46 * s
    b = [p(f"M {x-w} {y} L {x-w} {y-h} L {x+w} {y-h} L {x+w} {y} Z", 0.18, DARK),
         p(f"M {x-w-12*s} {y-h} L {x+w+12*s} {y-h} L {x+w+8*s} {y-h-14*s} L {x-w-8*s} {y-h-14*s} Z", 0.14, DARK),
         line(x, y - h + 2 * s, x, y - 2 * s, 0.14, DARK),
         line(x - w + 6 * s, y - h + 8 * s, x - w + 6 * s, y - 6 * s, 0.06, LIGHT),
         line(x + w - 6 * s, y - h + 8 * s, x + w - 6 * s, y - 6 * s, 0.06, LIGHT),
         circ(x - 10 * s, y - h / 2, 2.4 * s, 0.10, DARK),
         circ(x + 10 * s, y - h / 2, 2.4 * s, 0.10, DARK)]
    for kk in range(3):
        b.append(line(x - w + 4 * s, y - 20 * s - kk * 20 * s, x + w - 4 * s, y - 20 * s - kk * 20 * s, 0.04, LIGHT))
    b += [line(x - w - 4 * s, y, x + w + 4 * s, y, 0.14, DARK),
          line(x - w - 12 * s, y + 10 * s, x + w + 12 * s, y + 10 * s, 0.10, DARK),
          line(x - w - 20 * s, y + 20 * s, x + w + 20 * s, y + 20 * s, 0.08, LIGHT)]
    return b


def pine(x, y, s=1.0):
    """松柏：直干、侧枝短密、针叶短线。y 为根。"""
    b = [line(x, y, x, y - 100 * s, 0.16, DARK)]
    for kk in range(5):
        yy = y - 30 * s - kk * 15 * s
        ln = (26 - kk * 4) * s
        b += [line(x, yy, x - ln, yy - 8 * s, 0.14, DARK),
              line(x, yy, x + ln, yy - 8 * s, 0.14, DARK)]
        for j in range(3):
            b.append(line(x - ln + j * ln / 3, yy - 6 * s, x - ln + j * ln / 3 - 6 * s, yy - 16 * s, 0.06, LIGHT))
            b.append(line(x + ln - j * ln / 3, yy - 6 * s, x + ln - j * ln / 3 + 6 * s, yy - 16 * s, 0.06, LIGHT))
    b.append(p(f"M {x-8*s} {y-100*s} Q {x} {y-110*s} {x+8*s} {y-100*s}", 0.10, DARK))
    return b


def fig300a():
    return mfig("閟宫　闭门·松柏·泰山", "閟宫有侐，实实枚枚",
                [(lambda x, y: [line(x - 80, y + 40, x + 80, y + 40, 0.12, LIGHT)] +
                  gate(x, y + 40, 0.98), "閟宫有侐"),
                 (lambda x, y: [line(x - 76, y + 40, x + 76, y + 40, 0.10, LIGHT)] +
                  pine(x - 30, y + 40, 0.92) + pine(x + 26, y + 40, 0.86), "徂来之松，新甫之柏"),
                 (lambda x, y: [line(x - 84, y + 44, x + 84, y + 44, 0.12, DARK)] +
                  mountain(x - 34, y + 44, 0.90) + mountain(x + 34, y + 44, 0.74), "泰山岩岩")],
                "图一 · 閟宫　閟宫有侐，实实枚枚", "閟宫有侐，实实枚枚。", "三百")


def fig300b():
    return bfig("閟宫　姜嫄·后稷·复宇", "是生后稷，降之百福",
                [("姜嫄", "从一位母亲说起；国的开头是一个孩子", "嫄"),
                 ("后稷", "教民稼穑；国的第一件本事是吃饭", "稷"),
                 ("复宇", "复的是地方，不是权；建的是记性", "宇")],
                "底气不在有多少兵，在记得自己从哪一座庙里出来。", "三百")


FIGS = [("sj300a-bi-gong", fig300a), ("sj300b-zhou-gong", fig300b)]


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
