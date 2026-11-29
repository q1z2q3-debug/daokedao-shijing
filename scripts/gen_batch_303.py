# -*- coding: utf-8 -*-
"""SJ303 玄鸟二图：图一玄鸟、龙旗、邦畿；图二生商、正域、民止。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID, flag, cloud, person)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "商 颂 · 那 之 什"
_base.BANNER = BANNER


def swallow(x, y, s=1.0):
    """燕：细长身、头小、双翼斜上、剪刀尾、下坠虚线。y 为身中。"""
    b = [p(f"M {x-18*s} {y-4*s} Q {x-4*s} {y-14*s} {x+16*s} {y-10*s} "
           f"Q {x+26*s} {y-4*s} {x+16*s} {y+6*s} Q {x-2*s} {y+10*s} {x-18*s} {y+4*s} Z", 0.15, DARK),
         p(f"M {x+2*s} {y-10*s} L {x-22*s} {y-44*s} L {x-8*s} {y-6*s} Z", 0.12, DARK),
         p(f"M {x+14*s} {y-10*s} L {x+40*s} {y-42*s} L {x+20*s} {y-2*s} Z", 0.12, DARK),
         p(f"M {x-18*s} {y+2*s} L {x-44*s} {y+2*s} L {x-20*s} {y+8*s} "
           f"M {x-18*s} {y+4*s} L {x-42*s} {y+12*s} L {x-18*s} {y+8*s}", 0.10, DARK),
         circ(x + 20 * s, y - 8 * s, 1.5 * s, 0.07, DARK)]
    for kk in range(3):
        b.append(line(x + 4 * s, y - 42 * s - kk * 12 * s, x - 12 * s, y - 48 * s - kk * 12 * s, 0.05, LIGHT))
    return b


def long_flag(x, y, s=1.0):
    """龙旗：长杆、交龙纹旗面、飘带。y 为杆底。"""
    b = [line(x, y, x, y - 108 * s, 0.18, DARK),
         p(f"M {x} {y-108*s} L {x+58*s} {y-104*s} L {x+54*s} {y-52*s} L {x} {y-56*s} Z", 0.16, DARK),
         p(f"M {x+12*s} {y-96*s} Q {x+26*s} {y-84*s} {x+16*s} {y-72*s} "
           f"Q {x+34*s} {y-62*s} {x+44*s} {y-72*s}", 0.10, DARK),
         p(f"M {x+10*s} {y-70*s} Q {x+24*s} {y-60*s} {x+40*s} {y-58*s}", 0.07, LIGHT),
         p(f"M {x} {y-104*s} L {x-22*s} {y-96*s} L {x-18*s} {y-88*s} L {x} {y-94*s}", 0.07, LIGHT)]
    return b


def plots(x, y, s=1.0):
    """邦畿：井字田界、四界、中郭。y 为地平。"""
    b = [line(x - 78 * s, y - 58 * s, x + 78 * s, y - 58 * s, 0.14, DARK),
         line(x - 78 * s, y - 58 * s, x - 78 * s, y, 0.14, DARK),
         line(x + 78 * s, y - 58 * s, x + 78 * s, y, 0.14, DARK),
         p(f"M {x-12*s} {y-58*s} L {x-12*s} {y-72*s} L {x+12*s} {y-72*s} L {x+12*s} {y-58*s}", 0.14, DARK)]
    for kk in range(3):
        b.append(line(x - 78 * s + kk * 52 * s, y - 58 * s, x - 78 * s + kk * 52 * s, y, 0.06, LIGHT))
    for kk in range(2):
        b.append(line(x - 78 * s, y - 20 * s - kk * 20 * s, x + 78 * s, y - 20 * s - kk * 20 * s, 0.06, LIGHT))
    for kk in range(3):
        b.append(line(x - 40 * s + kk * 40 * s, y, x - 40 * s + kk * 40 * s, y + 8 * s, 0.06, DARK))
    return b


def fig303a():
    return mfig("玄鸟　玄鸟·龙旗·邦畿", "天命玄鸟，降而生商",
                [(lambda x, y: [line(x - 76, y + 44, x + 76, y + 44, 0.10, LIGHT)] +
                  swallow(x + 6, y - 2, 1.30), "天命玄鸟"),
                 (lambda x, y: [line(x - 84, y + 44, x + 84, y + 44, 0.12, LIGHT)] +
                  long_flag(x + 2, y + 44, 1.02), "龙旗十乘"),
                 (lambda x, y: plots(x, y + 36, 1.02), "邦畿千里")],
                "图一 · 玄鸟　天命玄鸟，降而生商", "邦畿千里，维民所止。", "三百〇三")


def fig303b():
    return bfig("玄鸟　生商·正域·民止", "方命厥后，奄有九有",
                [("生商", "一只鸟落下来，落下了一个国；国从天上来", "商"),
                 ("正域", "治不是打；域是治出来的，先告后取", "域"),
                 ("民止", "疆界以民为尺；民不住的地方，画进图里也是空的", "止")],
                "国的开头是天上掉下来的，国的边界是百姓落脚的地方。", "三百〇三")


FIGS = [("sj303a-xuan-niao", fig303a), ("sj303b-min-zhi", fig303b)]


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
