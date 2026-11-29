# -*- coding: utf-8 -*-
"""SJ261 韩奕二图：图一梁山、四牡、韩城；图二亲命、韩城、北伯。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, person, cloud, field, water,
                               horse_head, cart)
from gen_batch_235_244 import city, gate, altar
from gen_batch_255_257 import flag

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def moat(x, y, s=1.0):
    b = [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 76 * s, y, x - 38 * s, y - 10 * s, x, y,
            x + 38 * s, y + 10 * s, x + 76 * s, y), 0.18, DARK),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 76 * s, y + 14 * s, x - 38 * s, y + 4 * s, x, y + 14 * s,
            x + 38 * s, y + 24 * s, x + 76 * s, y + 14 * s), 0.14, LIGHT)]
    for i in range(6):
        b.append(line(x - 64 * s + i * 25 * s, y + 2 * s, x - 64 * s + i * 25 * s, y + 12 * s, 0.08, LIGHT))
    return b


def fig261a():
    return mfig("韩奕　梁山·四牡·韩城", "奕奕梁山，维禹甸之",
                [(lambda x, y: mountain(x, y + 18, 0.94) + field(x, y + 54, 0.46), "奕奕梁山"),
                 (lambda x, y: [horse_head(x - 60 + i * 40, y - 20, 0.40) for i in range(4)] +
                  cart(x, y + 54, 0.62) + flag(x - 70, y + 50, 0.34) + flag(x + 66, y + 48, 0.32), "四牡奕奕"),
                 (lambda x, y: city(x, y - 4, 0.70) + moat(x, y + 52, 0.76) +
                  field(x + 60, y + 26, 0.28), "溥彼韩城")],
                "图一 · 韩奕　奕奕梁山，维禹甸之", "奕奕梁山，维禹甸之。", "二百六十一")


def fig261b():
    return bfig("韩奕　亲命·韩城·北伯", "实墉实壑，实亩实藉",
                [("亲命", "王亲命之：缵戎祖考，无废朕命；册命是一次，守命是一生", "命"),
                 ("韩城", "燕师所完；墉、壑、亩、藉四样落地，国才不悬空", "城"),
                 ("北伯", "追、貊尽受；貔皮、赤豹、黄罴为贡；贡是臣服的凭证", "伯")],
                "命是一条链，不是一枚印。", "二百六十一")


FIGS = [("sj261a-han-yi", fig261a), ("sj261b-feng-jian", fig261b)]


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
