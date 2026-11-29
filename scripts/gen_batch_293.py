# -*- coding: utf-8 -*-
"""SJ293 酌二图：图一养晦、大介、王造；图二维养晦、甲介、允师。760×540，白描不填面。"""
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


def sun(x, y, s=1.0):
    b = [circ(x, y, 22 * s, 0.10, DARK)]
    for k in range(8):
        import math
        a = k * math.pi / 4
        b.append(line(x + 28 * s * math.cos(a), y + 28 * s * math.sin(a),
                      x + 38 * s * math.cos(a), y + 38 * s * math.sin(a), 0.04, LIGHT))
    return b


def veil(x, y, s=1.0):
    """云：三重卷，横遮。y 为云心。"""
    b = []
    for k in (-1, 0, 1):
        b.append(p(f"M {x-46*s+k*30*s} {y+6*s} Q {x-36*s+k*30*s} {y-14*s} {x-16*s+k*30*s} {y-2*s} "
                   f"Q {x-2*s+k*30*s} {y-16*s} {x+12*s+k*30*s} {y+2*s} "
                   f"Q {x+8*s+k*30*s} {y+10*s} {x-40*s+k*30*s} {y+10*s} Z", 0.09, DARK))
    return b


def armor(x, y, s=1.0):
    """甲：胸甲、护肩、束带。y 为下缘。"""
    return [p(f"M {x-22*s} {y-56*s} Q {x-26*s} {y-30*s} {x-22*s} {y} L {x+22*s} {y} "
              f"Q {x+26*s} {y-30*s} {x+22*s} {y-56*s} Z", 0.13, DARK),
            p(f"M {x-22*s} {y-56*s} Q {x-34*s} {y-50*s} {x-30*s} {y-38*s}", 0.10, DARK),
            p(f"M {x+22*s} {y-56*s} Q {x+34*s} {y-50*s} {x+30*s} {y-38*s}", 0.10, DARK),
            line(x - 20 * s, y - 30 * s, x + 20 * s, y - 30 * s, 0.06, LIGHT),
            line(x - 20 * s, y - 14 * s, x + 20 * s, y - 14 * s, 0.06, LIGHT),
            circ(x, y - 40 * s, 4 * s, 0.05, LIGHT)]


def ge(x, y, s=1.0):
    """戈：长柲、横援带尖、下垂胡。y 为柲底。"""
    return [line(x, y, x, y - 104 * s, 0.13, DARK),
            line(x, y - 90 * s, x + 36 * s, y - 96 * s, 0.12, DARK),
            p(f"M {x+36*s} {y-96*s} L {x+48*s} {y-99*s} L {x+36*s} {y-91*s} Z", 0.05, DARK),
            p(f"M {x} {y-84*s} L {x-2*s} {y-46*s} L {x+8*s} {y-50*s} L {x+4*s} {y-84*s} Z", 0.06, LIGHT),
            line(x - 6 * s, y - 4 * s, x + 6 * s, y - 4 * s, 0.05, LIGHT)]


def shield(x, y, s=1.0):
    """干：长方盾，上有三饰。y 为下缘。"""
    return [p(f"M {x-20*s} {y-62*s} L {x+20*s} {y-62*s} L {x+20*s} {y-6*s} Q {x} {y+4*s} {x-20*s} {y-6*s} Z", 0.11, DARK),
            line(x - 14 * s, y - 50 * s, x + 14 * s, y - 50 * s, 0.04, LIGHT),
            line(x - 14 * s, y - 34 * s, x + 14 * s, y - 34 * s, 0.04, LIGHT),
            line(x, y - 62 * s, x, y - 70 * s, 0.06, LIGHT)]


def fig293a():
    return mfig("酌　养晦·大介·王造", "于铄王师，遵养时晦",
                [(lambda x, y: [line(x - 72, y + 40, x + 72, y + 40, 0.10, LIGHT)] +
                  sun(x, y - 20, 1.0) + veil(x, y + 2, 1.05), "遵养时晦"),
                 (lambda x, y: [line(x - 66, y + 40, x + 66, y + 40, 0.10, LIGHT)] +
                  armor(x, y + 40, 1.25), "是用大介"),
                 (lambda x, y: [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)] +
                  ge(x - 20, y + 40, 1.0) + shield(x + 46, y + 40, 0.94), "蹻蹻王之造")],
                "图一 · 酌　于铄王师，遵养时晦", "于铄王师，遵养时晦。", "二百九十三")


def fig293b():
    return bfig("酌　养晦·甲介·允师", "实维尔公，允师",
                [("养晦", "盛而不用才叫盛；晦不是无能，是不亮牌", "晦"),
                 ("大介", "天时大亮才披甲；动要一次成，不动则已", "甲"),
                 ("允师", "功自己打，宠天给；可师法的是那份能等", "师")],
                "能等，才配得上赢。", "二百九十三")


FIGS = [("sj293a-zun-yang", fig293a), ("sj293b-yun-shi", fig293b)]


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
