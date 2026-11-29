# -*- coding: utf-8 -*-
"""SJ298 有駜二图：图一乘黄、鹭舞、鼓咽咽；图二在公、醉归、诒孙。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, drum)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "鲁 颂 · 駉 之 什"
_base.BANNER = BANNER


def horse(x, y, s=1.0):
    """马：身、颈、头、鬃、四足、尾。y 为蹄底。沿用 SJ284 画法。"""
    b = [p(f"M {x-42*s} {y-34*s} Q {x-46*s} {y-54*s} {x-16*s} {y-56*s} "
           f"L {x+12*s} {y-56*s} Q {x+26*s} {y-54*s} {x+26*s} {y-36*s} "
           f"Q {x-8*s} {y-26*s} {x-42*s} {y-32*s} Z", 0.18, DARK),
         p(f"M {x+24*s} {y-52*s} L {x+36*s} {y-82*s} L {x+52*s} {y-76*s} "
           f"L {x+62*s} {y-68*s} L {x+62*s} {y-60*s} Q {x+54*s} {y-54*s} {x+40*s} {y-54*s}", 0.16, DARK),
         p(f"M {x+34*s} {y-82*s} L {x+36*s} {y-92*s} L {x+42*s} {y-84*s}", 0.08, DARK),
         line(x+56*s, y-68*s, x+58*s, y-62*s, 0.05, LIGHT),
         p(f"M {x-42*s} {y-50*s} Q {x-60*s} {y-38*s} {x-58*s} {y-12*s}", 0.10, LIGHT)]
    for k in range(4):
        xx = x - 32 * s + k * 19 * s
        b.append(line(xx, y - 34 * s, xx, y, 0.19, DARK))
    for k in range(3):
        b.append(line(x+28*s+k*3*s, y-56*s+k*6*s, x+24*s+k*3*s, y-50*s+k*6*s, 0.05, LIGHT))
    return b


def plume(x, y, s=1.0, up=1):
    """鹭羽：一根羽杆，两侧羽片，羽尖上扬或下垂。y 为羽根（手中）。"""
    top = (x + (14 if up else 6) * s, y - 66 * s)
    b = [line(x, y, top[0], top[1], 0.10, DARK),
         p(f"M {top[0]} {top[1]} Q {x+(26 if up else 22)*s} {y-(52 if up else 40)*s} "
           f"{x+(30 if up else 24)*s} {y-(34 if up else 24)*s}", 0.10, DARK),
         p(f"M {x+6*s} {y-52*s} Q {x+(30 if up else 24)*s} {y-(38 if up else 30)*s} "
           f"{x+(32 if up else 26)*s} {y-(14 if up else 10)*s}", 0.05, LIGHT)]
    return b


def fig298a():
    return mfig("有駜　乘黄·鹭舞·鼓咽咽", "有駜有駜，駜彼乘黄",
                [(lambda x, y: [line(x - 84, y + 40, x + 84, y + 40, 0.10, LIGHT)] +
                  horse(x - 50, y + 40, 0.82) + horse(x + 22, y + 40, 0.82) +
                  [line(x - 40, y - 4, x + 56, y - 4, 0.05, LIGHT)], "駜彼乘黄"),
                 (lambda x, y: [line(x - 80, y + 44, x + 80, y + 44, 0.10, LIGHT)] +
                  person(x - 40, y + 44, 96, 24) + plume(x - 30, y + 6, 1.0, up=1) +
                  person(x + 4, y + 44, 100, 25) + plume(x + 16, y + 8, 1.0, up=0) +
                  person(x + 46, y + 44, 94, 23) + plume(x + 56, y + 6, 1.0, up=1), "振振鹭"),
                 (lambda x, y: [line(x - 80, y + 48, x + 80, y + 48, 0.10, LIGHT)] +
                  drum(x, y + 26, 1.10), "鼓咽咽")],
                "图一 · 有駜　夙夜在公，在公明明", "鼓咽咽，醉言舞，于胥乐兮。", "二百九十八")


def fig298b():
    return bfig("有駜　在公·醉归·诒孙", "夙夜在公，在公饮酒",
                [("在公", "早晚都在公事上；在不是熬时间", "公"),
                 ("醉归", "醉而知归；醉不失序，是这一篇的分寸", "归"),
                 ("诒孙", "年年有收，福留给孙子；乐完了还要留", "孙")],
                "这一场酒不是喝给人看的，是喝给一年看的。", "二百九十八")


FIGS = [("sj298a-cheng-huang", fig298a), ("sj298b-zai-gong", fig298b)]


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
