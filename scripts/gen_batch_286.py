# -*- coding: utf-8 -*-
"""SJ286 闵予小子二图：图一在疚、皇考、庭止；图二夙夜、敬止、继序。760×540，白描不填面。"""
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


def mat(x, y, s=1.0):
    """空席：一张铺地之席，无人。y 为席边。"""
    b = [p(f"M {x-46*s} {y} L {x+40*s} {y} L {x+52*s} {y-22*s} L {x-34*s} {y-22*s} Z", 0.14, DARK),
         p(f"M {x-38*s} {y-4*s} L {x+33*s} {y-4*s} L {x+44*s} {y-18*s} L {x-26*s} {y-18*s} Z", 0.06, LIGHT)]
    for k in range(4):
        b.append(line(x - 36 * s + k * 20 * s, y - 5 * s, x - 28 * s + k * 20 * s, y - 17 * s, 0.05, LIGHT))
    return b


def lamp(x, y, s=1.0):
    """灯：座、柱、盘、芯、焰。y 为座。"""
    return [line(x - 18 * s, y, x + 18 * s, y, 0.16, DARK),
            line(x, y, x, y - 10 * s, 0.12, DARK),
            p(f"M {x-22*s} {y-14*s} Q {x} {y-6*s} {x+22*s} {y-14*s}", 0.12, DARK),
            line(x, y - 14 * s, x, y - 24 * s, 0.07, LIGHT),
            p(f"M {x} {y-24*s} Q {x-7*s} {y-34*s} {x} {y-48*s} "
              f"Q {x+7*s} {y-34*s} {x} {y-24*s} Z", 0.12, DARK)]


def moon(x, y, s=1.0):
    return [p(f"M {x+10*s} {y-14*s} Q {x-16*s} {y} {x+10*s} {y+14*s} "
              f"Q {x+2*s} {y} {x+10*s} {y-14*s} Z", 0.12, DARK)]


def tablet(x, y, s=1.0, h=1.0):
    return [p(f"M {x-10*s} {y-64*s*h} L {x+10*s} {y-64*s*h} L {x+10*s} {y} L {x-10*s} {y} Z", 0.14, DARK),
            line(x - 14 * s, y - 64 * s * h, x + 14 * s, y - 64 * s * h, 0.07, DARK),
            line(x - 14 * s, y - 30 * s * h, x + 14 * s, y - 30 * s * h, 0.05, LIGHT),
            line(x - 8 * s, y - 56 * s * h, x + 8 * s, y - 56 * s * h, 0.05, LIGHT),
            line(x - 8 * s, y - 46 * s * h, x + 8 * s, y - 46 * s * h, 0.05, LIGHT),
            line(x - 14 * s, y, x + 14 * s, y, 0.08, LIGHT)]


def fig286a():
    return mfig("闵予小子　在疚·皇考·庭止", "闵予小子，遭家不造",
                [(lambda x, y: person(x - 40, y + 40, 100, 25) + mat(x + 34, y + 34, 1.35) +
                  [line(x - 84, y + 40, x + 84, y + 40, 0.10, LIGHT)], "嬛嬛在疚"),
                 (lambda x, y: [line(x - 62, y + 40, x + 62, y + 40, 0.16, DARK)] +
                  tablet(x - 26, y + 40, 1.30, 1.16) + tablet(x + 26, y + 40, 1.30, 0.96), "念兹皇祖"),
                 (lambda x, y: [line(x - 60, y + 40, x + 60, y + 40, 0.10, LIGHT)] +
                  [line(x - 52, y + 34, x - 52, y - 30, 0.06, LIGHT),
                   p(f"M {x-52} {y-34} L {x-58} {y-20} L {x-46} {y-20} Z", 0.06, LIGHT),
                   line(x + 52, y - 20, x + 52, y + 34, 0.06, LIGHT),
                   p(f"M {x+52} {y+40} L {x+46} {y+26} L {x+58} {y+26} Z", 0.06, LIGHT)] +
                  tablet(x, y + 40, 1.32, 1.06), "陟降庭止")],
                "图一 · 闵予小子　闵予小子，遭家不造", "闵予小子，遭家不造。", "二百八十六")


def fig286b():
    return bfig("闵予小子　夙夜·敬止·继序", "维予小子，夙夜敬止",
                [("在疚", "遭家不造，嬛嬛在疚；接的是半截工程", "疚"),
                 ("考祖", "念兹皇祖，陟降庭止；庙不是房子，是记忆", "祖"),
                 ("继序", "继序思不忘；继的是序，不是位", "序")],
                "王位不是继承来的，是接过来的。", "二百八十六")


FIGS = [("sj286a-min-yu", fig286a), ("sj286b-ji-xu", fig286b)]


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
