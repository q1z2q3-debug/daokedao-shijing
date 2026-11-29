# -*- coding: utf-8 -*-
"""SJ305 殷武二图：图一商邑、景山、寝成；图二不僭不滥、封建、孔安。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID, mountain)
from gen_batch_300 import pine

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "商 颂 · 那 之 什"
_base.BANNER = BANNER


def walled(x, y, s=1.0):
    """商邑：城墙、五垛、双扇门、角楼。y 为墙脚。"""
    b = [p(f"M {x-80*s} {y} L {x-80*s} {y-50*s} L {x+80*s} {y-50*s} L {x+80*s} {y} Z", 0.17, DARK),
         line(x - 80 * s, y - 50 * s, x - 80 * s, y - 66 * s, 0.12, DARK),
         line(x + 80 * s, y - 50 * s, x + 80 * s, y - 66 * s, 0.12, DARK),
         line(x - 80 * s, y - 66 * s, x + 80 * s, y - 66 * s, 0.12, DARK)]
    for kk in range(5):
        cx = x - 64 * s + kk * 32 * s
        b.append(p(f"M {cx-7*s} {y-50*s} L {cx-7*s} {y-62*s} L {cx+7*s} {y-62*s} L {cx+7*s} {y-50*s}", 0.10, DARK))
    b += [p(f"M {x-18*s} {y} L {x-18*s} {y-34*s} Q {x} {y-44*s} {x+18*s} {y-34*s} L {x+18*s} {y}", 0.14, DARK),
          line(x, y - 40 * s, x, y, 0.08, LIGHT),
          line(x - 70 * s, y - 24 * s, x - 30 * s, y - 24 * s, 0.05, LIGHT),
          line(x + 30 * s, y - 24 * s, x + 70 * s, y - 24 * s, 0.05, LIGHT)]
    return b


def hall(x, y, s=1.0):
    """寝：屋脊、两坡、四柱、台基。y 为台基底。"""
    b = [p(f"M {x-82*s} {y-6*s} L {x-82*s} {y} L {x+82*s} {y} L {x+82*s} {y-6*s}", 0.14, DARK),
         p(f"M {x-72*s} {y-52*s} L {x} {y-84*s} L {x+72*s} {y-52*s}", 0.18, DARK),
         line(x, y - 84 * s, x, y - 92 * s, 0.10, DARK),
         line(x - 88 * s, y - 84 * s, x - 86 * s, y - 92 * s, 0.08, LIGHT),
         line(x + 88 * s, y - 84 * s, x + 86 * s, y - 92 * s, 0.08, LIGHT)]
    for kk in range(3):
        cx = x - 46 * s + kk * 46 * s
        b.append(line(cx, y - 6 * s, cx, y - 56 * s, 0.13, DARK))
    b += [line(x - 60 * s, y - 50 * s, x + 60 * s, y - 50 * s, 0.08, LIGHT),
          line(x - 20 * s, y - 6 * s, x - 20 * s, y - 46 * s, 0.06, LIGHT),
          line(x + 20 * s, y - 6 * s, x + 20 * s, y - 46 * s, 0.06, LIGHT)]
    return b


def fig305a():
    return mfig("殷武　商邑·景山·寝成", "商邑翼翼，四方之极",
                [(lambda x, y: [line(x - 84, y + 40, x + 84, y + 40, 0.12, LIGHT)] +
                  walled(x, y + 40, 0.96), "商邑翼翼"),
                 (lambda x, y: [line(x - 80, y + 40, x + 80, y + 40, 0.12, DARK)] +
                  mountain(x - 52, y + 40, 0.62) + pine(x + 4, y + 40, 0.62) + pine(x + 42, y + 40, 0.74), "陟彼景山"),
                 (lambda x, y: [line(x - 84, y + 44, x + 84, y + 44, 0.12, LIGHT)] +
                  hall(x, y + 44, 1.0), "寝成孔安")],
                "图一 · 殷武　商邑翼翼，四方之极", "寝成孔安。", "三百〇五")


def fig305b():
    return bfig("殷武　不僭不滥·封建·孔安", "不僭不滥，不敢怠遑",
                [("不僭不滥", "差与溢，两个字就是全篇的界", "滥"),
                 ("封建", "封而建之，福才落地；不封不建，福是空的", "封"),
                 ("孔安", "打完了，建完了，人才安；全书最后三字", "安")],
                "一部《诗》三百五篇，最后一个韵脚，是「安」字。", "三百〇五")


FIGS = [("sj305a-shang-yi", fig305a), ("sj305b-qin-cheng", fig305b)]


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
