# -*- coding: utf-8 -*-
"""SJ295 赉二图：图一勤止、应受、绎思；图二勤止、敷布、绎思。760×540，白描不填面。"""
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


def tablet(x, y, s=1.0, h=1.0):
    return [p(f"M {x-10*s} {y-58*s*h} L {x+10*s} {y-58*s*h} L {x+10*s} {y} L {x-10*s} {y} Z", 0.12, DARK),
            p(f"M {x-16*s} {y-64*s*h} L {x+16*s} {y-64*s*h} L {x+10*s} {y-56*s*h} L {x-10*s} {y-56*s*h} Z", 0.07, DARK),
            line(x - 16 * s, y, x + 16 * s, y, 0.08, DARK)]


def skein(x, y, s=1.0):
    """丝束：三绞悬丝，一缕抽出。y 为束底。"""
    b = [p(f"M {x-26*s} {y} Q {x-34*s} {y-30*s} {x-18*s} {y-46*s} "
           f"Q {x} {y-58*s} {x+18*s} {y-46*s} Q {x+34*s} {y-30*s} {x+26*s} {y} "
           f"Q {x} {y+8*s} {x-26*s} {y} Z", 0.11, DARK)]
    for k in (-1, 0, 1):
        b.append(p(f"M {x+k*12*s} {y-2*s} Q {x+k*18*s} {y-24*s} {x+k*10*s} {y-40*s}", 0.05, LIGHT))
    b.append(p(f"M {x+24*s} {y-36*s} Q {x+60*s} {y-34*s} {x+86*s} {y-16*s}", 0.11, DARK))
    b.append(circ(x + 26 * s, y - 36 * s, 4 * s, 0.06, LIGHT))
    return b


def cloth(x, y, s=1.0):
    """布：展布于案，两端垂角。y 为案线。"""
    return [p(f"M {x-46*s} {y-46*s} L {x+46*s} {y-50*s} L {x+40*s} {y} L {x-40*s} {y} Z", 0.11, DARK),
            p(f"M {x-46*s} {y-46*s} L {x-56*s} {y-20*s} L {x-44*s} {y-4*s}", 0.07, DARK),
            p(f"M {x+46*s} {y-50*s} L {x+58*s} {y-24*s} L {x+46*s} {y-6*s}", 0.07, DARK),
            line(x - 34 * s, y - 32 * s, x + 34 * s, y - 36 * s, 0.04, LIGHT),
            line(x - 34 * s, y - 18 * s, x + 32 * s, y - 22 * s, 0.04, LIGHT)]


def fig295a():
    return mfig("赉　勤止·应受·绎思", "文王既勤止，我应受之",
                [(lambda x, y: [line(x - 64, y + 40, x + 64, y + 40, 0.10, LIGHT)] +
                  tablet(x, y + 40, 1.5, 1.0) +
                  [line(x - 40, y + 40, x + 40, y + 40, 0.06, DARK)], "文王既勤止"),
                 (lambda x, y: [line(x - 68, y + 40, x + 68, y + 40, 0.10, LIGHT)] +
                  person(x - 30, y + 40, 84, 25) + tablet(x + 34, y + 40, 1.3, 1.0), "我应受之"),
                 (lambda x, y: [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)] +
                  skein(x - 8, y + 34, 1.1), "敷时绎思")],
                "图一 · 赉　文王既勤止，我应受之", "文王既勤止，我应受之。", "二百九十五")


def fig295b():
    return bfig("赉　勤止·敷布·绎思", "敷时绎思，我徂维求定",
                [("勤止", "先人之勤是账，不是传说；账不清，赏不明", "勤"),
                 ("敷布", "布出去还要抽得清；赏得糊涂，等于没赏", "布"),
                 ("绎思", "一次分不完，还要再理；定不是压住，是各得其所", "绎")],
                "受不是接过来就完，是接过来还要分出去。", "二百九十五")


FIGS = [("sj295a-lai-feng", fig295a), ("sj295b-fen-ming", fig295b)]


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
