# -*- coding: utf-8 -*-
"""SJ304 长发二图：图一洪水、禹土、秉钺；图二不刚不柔、优优、阿衡。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID, water, field, mountain, person)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "商 颂 · 那 之 什"
_base.BANNER = BANNER


def flood(x, y, s=1.0):
    """洪水：三重波线，浪头高起，远处一点山。"""
    b = [p(f"M {x-82*s} {y} Q {x-50*s} {y-30*s} {x-16*s} {y-6*s} "
           f"Q {x+10*s} {y+14*s} {x+34*s} {y-14*s} Q {x+58*s} {y-34*s} {x+82*s} {y-10*s}", 0.18, DARK),
         p(f"M {x-82*s} {y+16*s} Q {x-48*s} {y-8*s} {x-14*s} {y+8*s} "
           f"Q {x+12*s} {y+26*s} {x+38*s} {y+6*s} Q {x+60*s} {y-12*s} {x+82*s} {y+8*s}", 0.12, DARK),
         p(f"M {x-82*s} {y+32*s} Q {x-46*s} {y+12*s} {x-12*s} {y+26*s} "
           f"Q {x+14*s} {y+42*s} {x+40*s} {y+26*s} Q {x+62*s} {y+12*s} {x+82*s} {y+26*s}", 0.08, LIGHT)]
    return b


def axes(x, y, s=1.0):
    """钺：竖柄、方斧身带弧刃、缚绳两道。y 为柄底。"""
    b = [line(x, y, x, y - 104 * s, 0.16, DARK),
         p(f"M {x-2*s} {y-70*s} L {x+44*s} {y-70*s} L {x+56*s} {y-88*s} L {x+44*s} {y-104*s} "
           f"L {x-2*s} {y-104*s} Z", 0.17, DARK),
         p(f"M {x+40*s} {y-96*s} Q {x+52*s} {y-88*s} {x+40*s} {y-78*s}", 0.07, LIGHT),
         line(x - 4 * s, y - 96 * s, x + 10 * s, y - 74 * s, 0.07, LIGHT),
         line(x + 2 * s, y - 98 * s, x + 14 * s, y - 76 * s, 0.05, LIGHT)]
    return b


def furrow(x, y, s=1.0):
    """禹敷下土：方田三垄、水渠一道。y 为地平。"""
    b = [line(x - 78 * s, y - 46 * s, x + 78 * s, y - 46 * s, 0.16, DARK),
         line(x - 78 * s, y - 46 * s, x - 78 * s, y, 0.14, DARK),
         line(x + 78 * s, y - 46 * s, x + 78 * s, y, 0.14, DARK)]
    for kk in range(4):
        b.append(line(x - 78 * s, y - 8 * s - kk * 12 * s, x + 78 * s, y - 8 * s - kk * 12 * s, 0.07, LIGHT))
    b.append(p(f"M {x-80*s} {y+8*s} Q {x} {y+2*s} {x+80*s} {y+8*s}", 0.12, DARK))
    for kk in range(2):
        b.append(line(x - 26 * s + kk * 52 * s, y - 46 * s, x - 26 * s + kk * 52 * s, y, 0.05, LIGHT))
    for kk in range(3):
        b.append(line(x - 50 * s + kk * 12 * s, y + 2 * s, x - 46 * s + kk * 12 * s, y + 8 * s, 0.05, LIGHT))
    return b


def flame(x, y, s=1.0):
    """火：三簇焰，尖锋向上，内焰短一线。y 为焰底。"""
    b = []
    for kk, off in enumerate((-34, 0, 32)):
        h = 76 + (kk % 2) * 18
        b.append(p(f"M {x+off*s-14*s} {y} Q {x+off*s-20*s} {y-h*0.5*s} {x+off*s+2*s} {y-h*s} "
                   f"Q {x+off*s+18*s} {y-h*0.55*s} {x+off*s+14*s} {y} Z", 0.16, DARK))
        b.append(p(f"M {x+off*s-4*s} {y-6*s} Q {x+off*s-6*s} {y-h*0.45*s} {x+off*s+2*s} {y-h*0.6*s} "
                   f"Q {x+off*s+8*s} {y-h*0.4*s} {x+off*s+6*s} {y-6*s}", 0.06, LIGHT))
    return b


def fig304a():
    return mfig("长发　洪水·禹土·烈火", "洪水芒芒，禹敷下土方",
                [(lambda x, y: [line(x - 80, y + 46, x + 80, y + 46, 0.08, LIGHT)] +
                  flood(x, y + 8, 0.94), "洪水芒芒"),
                 (lambda x, y: furrow(x, y + 40, 1.0), "禹敷下土方"),
                 (lambda x, y: [line(x - 76, y + 44, x + 76, y + 44, 0.10, LIGHT)] +
                  flame(x, y + 44, 1.0), "如火烈烈")],
                "图一 · 长发　洪水芒芒，禹敷下土方", "不竞不絿，不刚不柔。", "三百〇四")


def fig304b():
    return bfig("长发　不刚不柔·优优·阿衡", "敷政优优，百禄是遒",
                [("不刚不柔", "全篇的骨；不急不缓，不刚不柔", "柔"),
                 ("优优", "政要宽裕；优优不是慢，是有余地", "优"),
                 ("阿衡", "天降卿士；国的长，长在有人扶", "衡")],
                "国运长短，不看它打得赢几场，看它有没有这八个字。", "三百〇四")


FIGS = [("sj304a-chang-fa", fig304a), ("sj304b-bu-gang", fig304b)]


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
