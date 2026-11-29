# -*- coding: utf-8 -*-
"""SJ291 良耜二图：图一筐筥、笠纠、如墉；图二百室、妇子、续古。760×540，白描不填面。"""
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


def basket_sq(x, y, s=1.0):
    """方筐：矩形壁、提梁、织线。y 为底。"""
    return [p(f"M {x-26*s} {y-30*s} L {x+26*s} {y-30*s} L {x+20*s} {y} L {x-20*s} {y} Z", 0.11, DARK),
            line(x - 26 * s, y - 30 * s, x + 26 * s, y - 30 * s, 0.07, DARK),
            p(f"M {x-26*s} {y-30*s} Q {x} {y-86*s} {x+26*s} {y-30*s}", 0.09, DARK),
            line(x - 22 * s, y - 18 * s, x + 18 * s, y - 18 * s, 0.04, LIGHT),
            line(x - 10 * s, y - 30 * s, x - 8 * s, y, 0.04, LIGHT),
            line(x + 8 * s, y - 30 * s, x + 6 * s, y, 0.04, LIGHT)]


def basket_rd(x, y, s=1.0):
    return [p(f"M {x-22*s} {y-22*s} Q {x} {y-30*s} {x+22*s} {y-22*s} Q {x} {y-14*s} {x-22*s} {y-22*s} Z", 0.10, DARK),
            line(x - 22 * s, y - 22 * s, x - 15 * s, y, 0.11, DARK),
            line(x + 22 * s, y - 22 * s, x + 15 * s, y, 0.11, DARK),
            line(x - 15 * s, y, x + 15 * s, y, 0.09, DARK),
            p(f"M {x-22*s} {y-22*s} Q {x} {y-76*s} {x+22*s} {y-22*s}", 0.09, DARK)]


def hat(x, y, s=1.0):
    """斗笠：锥顶、宽檐、绳结。y 为檐口。"""
    return [p(f"M {x-50*s} {y} L {x} {y-56*s} L {x+50*s} {y} Q {x} {y+10*s} {x-50*s} {y} Z", 0.11, DARK),
            line(x, y - 56 * s, x, y - 64 * s, 0.06, LIGHT),
            line(x - 30 * s, y - 6 * s, x + 30 * s, y - 6 * s, 0.05, LIGHT),
            p(f"M {x-8*s} {y-2*s} Q {x} {y+6*s} {x+8*s} {y-2*s}", 0.05, LIGHT)]


def sheaf(x, y, s=1.0):
    """禾束：立束、腰系。y 为根。"""
    b = [p(f"M {x-17*s} {y} Q {x-7*s} {y-30*s} {x-19*s} {y-62*s}", 0.09, DARK),
         p(f"M {x+17*s} {y} Q {x+7*s} {y-30*s} {x+19*s} {y-62*s}", 0.09, DARK),
         p(f"M {x-19*s} {y-62*s} L {x+19*s} {y-62*s}", 0.05, LIGHT),
         line(x - 9 * s, y - 30 * s, x + 9 * s, y - 30 * s, 0.09, DARK),
         line(x - 6 * s, y - 34 * s, x + 6 * s, y - 25 * s, 0.04, LIGHT)]
    for k in (-1, 0, 1):
        b.append(line(x + k * 8 * s, y - 62 * s, x + k * 11 * s, y - 74 * s, 0.04, LIGHT))
    return b


def house(x, y, s=1.0):
    """仓屋：坡顶、屋身、仓门。y 为地面。"""
    return [p(f"M {x-46*s} {y-56*s} L {x} {y-86*s} L {x+46*s} {y-56*s}", 0.12, DARK),
            p(f"M {x-40*s} {y-56*s} L {x-40*s} {y} L {x+40*s} {y} L {x+40*s} {y-56*s}", 0.10, DARK),
            p(f"M {x-12*s} {y} L {x-12*s} {y-32*s} L {x+12*s} {y-32*s} L {x+12*s} {y} Z", 0.08, DARK),
            line(x - 40 * s, y - 20 * s, x + 40 * s, y - 20 * s, 0.04, LIGHT)]


def tablet(x, y, s=1.0, h=1.0):
    return [p(f"M {x-10*s} {y-60*s*h} L {x+10*s} {y-60*s*h} L {x+10*s} {y} L {x-10*s} {y} Z", 0.12, DARK),
            p(f"M {x-16*s} {y-66*s*h} L {x+16*s} {y-66*s*h} L {x+10*s} {y-58*s*h} L {x-10*s} {y-58*s*h} Z", 0.07, DARK),
            line(x - 16 * s, y, x + 16 * s, y, 0.08, DARK)]


def rick(x, y, s=1.0):
    """禾堆：墙状草垛，层线分明。y 为地。"""
    b = [p(f"M {x-62*s} {y} L {x+62*s} {y} L {x+44*s} {y-70*s} L {x-44*s} {y-70*s} Z", 0.13, DARK),
         p(f"M {x-44*s} {y-70*s} Q {x} {y-88*s} {x+44*s} {y-70*s}", 0.09, DARK)]
    for k in range(3):
        b.append(line(x - 56 * s + k * 4 * s, y - 18 * s - k * 18 * s, x + 56 * s - k * 4 * s, y - 18 * s - k * 18 * s, 0.05, LIGHT))
    for k in range(5):
        b.append(line(x - 44 * s + k * 22 * s, y - 70 * s, x - 50 * s + k * 24 * s, y - 80 * s, 0.04, LIGHT))
    return b


def fig291a():
    return mfig("良耜　筐筥·笠纠·如墉", "载筐及筥，其饟伊黍",
                [(lambda x, y: [line(x - 76, y + 40, x + 76, y + 40, 0.10, LIGHT),
                                circ(x - 30, y + 6, 6, 0.04, LIGHT)] +
                  basket_sq(x - 34, y + 34, 1.12) + basket_rd(x + 34, y + 34, 1.1), "载筐及筥"),
                 (lambda x, y: hat(x, y + 34, 1.25) +
                  [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)], "其笠伊纠"),
                 (lambda x, y: [line(x - 78, y + 40, x + 78, y + 40, 0.12, DARK)] +
                  rick(x, y + 40, 1.0), "其崇如墉")],
                "图一 · 良耜　载筐及筥，其饟伊黍", "载筐及筥，其饟伊黍。", "二百九十一")


def fig291b():
    return bfig("良耜　百室·妇子·续古", "以似以续，续古之人",
                [("百室", "其崇如墉，其比如栉；丰不是感觉，是数得出的形", "仓"),
                 ("妇子", "百室盈而妇子宁；宁不是闲，是不用再担心", "宁"),
                 ("续古", "杀犉牡以报；续的不是礼，是人", "续")],
                "报不是还神，是把这一年的手艺交给下一年。", "二百九十一")


FIGS = [("sj291a-liang-si", fig291a), ("sj291b-bai-shi", fig291b)]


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
