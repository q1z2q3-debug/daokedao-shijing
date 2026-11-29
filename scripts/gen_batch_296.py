# -*- coding: utf-8 -*-
"""SJ296 般二图：图一陟山、乔岳、翕河；图二陟山、翕河、敷天。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 闵 予 小 子 之 什"
_base.BANNER = BANNER


def peak(x, y, s=1.0, h=94, w=64, sharp=False):
    """山：三角轮廓，加山脊、山足。y 为山脚。"""
    if sharp:
        body = p(f"M {x-w*s} {y} L {x} {y-h*s} L {x+w*s} {y} Z", 0.13, DARK)
    else:
        body = p(f"M {x-w*s} {y} Q {x-w*s*0.6} {y-h*s*0.7} {x} {y-h*s} "
                 f"Q {x+w*s*0.6} {y-h*s*0.7} {x+w*s} {y} Z", 0.13, DARK)
    b = [body,
         p(f"M {x} {y-h*s} L {x+10*s} {y-h*s*0.55} L {x-4*s} {y-h*s*0.4} L {x+6*s} {y}", 0.05, LIGHT),
         line(x - w * s, y, x + w * s, y, 0.06, LIGHT)]
    return b


def river(x, y, s=1.0):
    """河：双岸夹一流，支流来合。y 为河心。"""
    b = [p(f"M {x-78*s} {y-8*s} Q {x-40*s} {y-16*s} {x} {y-6*s} "
           f"Q {x+36*s} {y+2*s} {x+78*s} {y-10*s}", 0.13, DARK),
         p(f"M {x-78*s} {y+8*s} Q {x-40*s} {y} {x} {y+8*s} "
           f"Q {x+36*s} {y+16*s} {x+78*s} {y+6*s}", 0.13, DARK),
         p(f"M {x-30*s} {y-46*s} Q {x-26*s} {y-24*s} {x-6*s} {y-10*s}", 0.09, DARK),
         p(f"M {x-44*s} {y-46*s} Q {x-34*s} {y-20*s} {x-14*s} {y-6*s}", 0.09, DARK)]
    for k in range(3):
        b.append(line(x - 40 * s + k * 34 * s, y + 2 * s, x - 30 * s + k * 34 * s, y + 6 * s, 0.04, LIGHT))
    return b


def fig296a():
    return mfig("般　陟山·乔岳·翕河", "陟其高山，嶞山乔岳",
                [(lambda x, y: [line(x - 78, y + 40, x + 78, y + 40, 0.10, LIGHT)] +
                  peak(x - 10, y + 40, 0.86, 96, 52, sharp=True) +
                  [line(x + 44, y + 40, x + 44, y + 22, 0.06, LIGHT)], "陟其高山"),
                 (lambda x, y: [line(x - 80, y + 40, x + 80, y + 40, 0.12, DARK)] +
                  peak(x - 34, y + 40, 0.72, 78, 40, sharp=True) +
                  peak(x + 36, y + 40, 0.78, 62, 52, sharp=False), "嶞山乔岳"),
                 (lambda x, y: [line(x - 80, y + 56, x + 80, y + 56, 0.08, LIGHT)] +
                  river(x, y + 16, 1.0), "允犹翕河")],
                "图一 · 般　陟其高山，嶞山乔岳", "陟其高山，嶞山乔岳。", "二百九十六")


def fig296b():
    return bfig("般　陟山·翕河·敷天", "敷天之下，裒时之对",
                [("陟山", "登高才看得远；坐着的王，看不见边", "山"),
                 ("翕河", "河是合的，不是一条；水会合才成大河", "河"),
                 ("敷天", "遍不是巡一遍，是心里有一张全图；问过才有人答", "天")],
                "天下不是画在地图上的，是走上去看下来的。", "二百九十六")


FIGS = [("sj296a-shan-yue", fig296a), ("sj296b-fu-tian", fig296b)]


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
