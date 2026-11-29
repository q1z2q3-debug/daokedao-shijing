# -*- coding: utf-8 -*-
"""SJ268 维清二图：图一清、缉熙、典；图二清、典、祯。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, cart)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def lamp(x, y, s=1.0):
    b = [line(x - 22 * s, y + 30 * s, x + 22 * s, y + 30 * s, 0.18, DARK),
         line(x, y + 30 * s, x, y + 4 * s, 0.16, DARK),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 16 * s, y + 4 * s, x - 10 * s, y + 14 * s, x, y + 14 * s,
            x + 10 * s, y + 14 * s, x + 16 * s, y + 4 * s), 0.16, DARK),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x, y - 4 * s, x - 7 * s, y - 20 * s, x, y - 34 * s,
            x + 7 * s, y - 20 * s, x, y - 4 * s), 0.18, DARK)]
    for k in (-1, 0, 1):
        b.append(line(x + k * 10 * s, y - 44 * s, x + k * 14 * s, y - 56 * s, 0.08, LIGHT))
    return b


def slips(x, y, s=1.0):
    b = [line(x - 44 * s, y + 24 * s, x + 44 * s, y + 24 * s, 0.18, DARK),
         line(x - 38 * s, y + 24 * s, x - 38 * s, y + 50 * s, 0.14, DARK),
         line(x + 38 * s, y + 24 * s, x + 38 * s, y + 50 * s, 0.14, DARK),
         line(x - 30 * s, y + 24 * s, x - 30 * s, y + 20 * s, 0.10, LIGHT),
         line(x + 30 * s, y + 24 * s, x + 30 * s, y + 20 * s, 0.10, LIGHT)]
    for i in range(6):
        xx = x - 30 * s + i * 12 * s
        b.append(line(xx, y + 18 * s, xx, y - 22 * s, 0.12, DARK))
    b += [line(x - 30 * s, y - 20 * s, x + 30 * s, y - 20 * s, 0.10, LIGHT),
          line(x - 30 * s, y + 16 * s, x + 30 * s, y + 16 * s, 0.10, LIGHT)]
    return b


def fig268a():
    return mfig("维清　清·缉熙·典", "维清缉熙，文王之典",
                [(lambda x, y: water(x, y + 18, 108, 1.05) +
                  [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                     (x - 40, y + 30, x - 20, y + 14, x, y + 30), 0.10, LIGHT),
                   p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                     (x, y + 30, x + 20, y + 14, x + 40, y + 30), 0.10, LIGHT)] +
                  [line(x - 60, y + 48, x + 60, y + 48, 0.10, LIGHT),
                   p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" % (x - 30, y + 32, x - 25, y + 27, x - 18, y + 32, x - 24, y + 37), 0.08, LIGHT),
                   p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" % (x + 8, y + 38, x + 14, y + 33, x + 22, y + 39, x + 15, y + 44), 0.08, LIGHT)], "维清"),
                 (lambda x, y: lamp(x - 50, y + 22, 0.44) + lamp(x, y + 8, 0.62) + lamp(x + 50, y + 22, 0.44), "缉熙"),
                 (lambda x, y: slips(x, y + 4, 0.82), "文王之典")],
                "图一 · 维清　维清缉熙，文王之典", "维清缉熙，文王之典。", "二百六十八")


def fig268b():
    return bfig("维清　清·典·祯", "迄用有成",
                [("清", "维清缉熙，文王之典；清是清明，缉熙是连续的光；一时清不算，代代清才算", "清"),
                 ("典", "文王之典，不在册上，在礼中；典是法，也是常行", "典"),
                 ("祯", "肇禋，迄用有成，维周之祯；有始有终，才是祯；祯是验，不是兆", "祯")],
                "清在一时，熙在代代。", "二百六十八")


FIGS = [("sj268a-wei-qing", fig268a), ("sj268b-you-cheng", fig268b)]


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, fn in FIGS:
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 540" '
               'width="760" height="540">\n' + fn() + "\n</svg>\n")
        path = os.path.join(OUT, key + ".svg")
        open(path, "w", encoding="utf-8").write(svg)
        print("wrote", path, len(svg))


if __name__ == "__main__":
    main()
