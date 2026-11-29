# -*- coding: utf-8 -*-
"""SJ282 雝二图：图一辟公、天子、广牡；图二雝肃、分位、考妣。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, ox2)
from gen_batch_171_180 import wine

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def ox3(x, y, s=1.0):
    """广牡：牛，y 为地面。"""
    b = [p(f"M {x-46*s} {y-22*s} Q {x-46*s} {y-44*s} {x-24*s} {y-46*s} "
           f"L {x+14*s} {y-46*s} Q {x+30*s} {y-44*s} {x+30*s} {y-24*s} "
           f"L {x+30*s} {y-10*s} Q {x+4*s} {y-8*s} {x-30*s} {y-8*s} "
           f"Q {x-46*s} {y-10*s} {x-46*s} {y-22*s}", 0.20, DARK),
         p(f"M {x+30*s} {y-40*s} L {x+52*s} {y-34*s} "
           f"L {x+52*s} {y-16*s} L {x+30*s} {y-14*s}", 0.16, DARK),
         p(f"M {x+40*s} {y-38*s} Q {x+46*s} {y-52*s} {x+34*s} {y-56*s}", 0.10, DARK),
         p(f"M {x+48*s} {y-36*s} Q {x+58*s} {y-50*s} {x+50*s} {y-54*s}", 0.10, LIGHT),
         line(x+46*s, y-22*s, x+46*s, y-18*s, 0.06, LIGHT),
         p(f"M {x-46*s} {y-34*s} Q {x-60*s} {y-22*s} {x-58*s} {y-4*s}", 0.10, LIGHT)]
    for k in range(4):
        xx = x - 34 * s + k * 22 * s
        b.append(line(xx, y - 8 * s, xx, y, 0.14, DARK))
    return b


def crown(x, y, s=1.0):
    """冕：头顶横板，前有旒五。y 为头顶。"""
    b = [line(x - 13 * s, y - 4 * s, x + 13 * s, y - 4 * s, 0.16, DARK),
         line(x - 13 * s, y - 4 * s, x - 11 * s, y - 12 * s, 0.10, DARK),
         line(x + 13 * s, y - 4 * s, x + 11 * s, y - 12 * s, 0.10, DARK),
         line(x - 11 * s, y - 12 * s, x + 11 * s, y - 12 * s, 0.10, DARK)]
    for k in range(5):
        xx = x - 8 * s + k * 4 * s
        b += [line(xx, y - 4 * s, xx, y + 5 * s, 0.05, LIGHT),
              circ(xx, y + 7 * s, 1.3 * s, 0.05, LIGHT)]
    return b


def jade(x, y, s=1.0):
    """圭：上尖下方。y 为底。"""
    return [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
              (x - 8 * s, y, x - 8 * s, y - 34 * s, x, y - 40 * s,
               x + 8 * s, y - 34 * s, x + 8 * s, y), 0.13, DARK)]


def tablet(x, y, s=1.0, h=1.0):
    return [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
              (x - 11 * s, y - 70 * s * h, x + 11 * s, y - 70 * s * h,
               x + 11 * s, y, x - 11 * s, y), 0.16, DARK),
            line(x - 9 * s, y - 62 * s * h, x + 9 * s, y - 62 * s * h, 0.06, LIGHT),
            line(x - 9 * s, y - 48 * s * h, x + 9 * s, y - 48 * s * h, 0.06, LIGHT),
            line(x - 14 * s, y, x + 14 * s, y, 0.10, LIGHT)]


def fig282a():
    return mfig("雝　辟公·天子·广牡", "相维辟公，天子穆穆",
                [(lambda x, y: person(x - 58, y + 40, 92, 24) +
                  person(x + 58, y + 40, 92, 24) +
                  person(x, y + 40, 118, 30) + crown(x, y - 78, 0.95) +
                  [line(x - 92, y + 40, x + 92, y + 40, 0.10, LIGHT)], "相维辟公"),
                 (lambda x, y: ox3(x - 8, y + 44, 1.18) +
                  [line(x - 88, y + 44, x + 88, y + 44, 0.10, LIGHT)], "于荐广牡"),
                 (lambda x, y: [line(x - 62, y + 38, x + 62, y + 38, 0.16, DARK),
                                line(x - 52, y + 38, x - 52, y + 54, 0.10, DARK),
                                line(x + 52, y + 38, x + 52, y + 54, 0.10, DARK)] +
                  tablet(x - 30, y + 38, 1.35, 1.0) + jade(x - 52, y + 38, 0.62) +
                  tablet(x + 30, y + 38, 1.35, 0.86) + wine(x + 54, y + 38, 0.42), "既右烈考")],
                "图一 · 雝　相维辟公，天子穆穆", "相维辟公，天子穆穆。", "二百八十二")


def fig282b():
    return bfig("雝　雝肃·分位·考妣", "既右烈考，亦右文母",
                [("雝肃", "有来雝雝，至止肃肃；来时要和，到时才敬", "雝"),
                 ("分位", "相维辟公，天子穆穆；位置一乱，敬就散", "位"),
                 ("考妣", "既右烈考，亦右文母；只祭父不祭母，礼缺一半", "妣")],
                "祭祖不是只祭父，是把母也请上来。", "二百八十二")


FIGS = [("sj282a-yong-yong", fig282a), ("sj282b-kao-bi", fig282b)]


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
