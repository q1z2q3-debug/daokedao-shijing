# -*- coding: utf-8 -*-
"""SJ260 烝民二图：图一物、则、柔嘉、补衮；图二物则、柔嘉、补衮。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, person, cloud, field, water, food_bowl)
from gen_batch_235_244 import altar, zhang
from gen_batch_245_254 import basket, grain

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def square_tool(x, y, s=1.0):
    """曲尺：长边竖直，短边横出，带刻度。"""
    b = [line(x - 34 * s, y + 58 * s, x - 34 * s, y - 50 * s, 0.26, DARK),
         line(x - 34 * s, y + 58 * s, x + 48 * s, y + 58 * s, 0.26, DARK),
         line(x - 26 * s, y + 58 * s, x - 26 * s, y - 22 * s, 0.12, LIGHT)]
    for i in range(6):
        b.append(line(x - 34 * s, y - 40 * s + i * 15 * s, x - 25 * s, y - 40 * s + i * 15 * s, 0.09, LIGHT))
    for i in range(5):
        b.append(line(x - 20 * s + i * 13 * s, y + 58 * s, x - 20 * s + i * 13 * s, y + 49 * s, 0.09, LIGHT))
    return b


def compass_tool(x, y, s=1.0):
    """圆规：两脚、圆心、弧。"""
    b = [circ(x, y, 30 * s, 0.20, LIGHT),
         line(x, y - 34 * s, x - 18 * s, y + 34 * s, 0.20, DARK),
         line(x, y - 34 * s, x + 18 * s, y + 34 * s, 0.20, DARK),
         circ(x, y - 36 * s, 3.2 * s, 0.18, INK),
         circ(x, y, 2.2 * s, 0.14, INK)]
    return b


def robe_patch(x, y, s=1.0):
    """衮衣：交领、宽袖、胸前一方补片。"""
    b = [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
           (x - 26 * s, y - 52 * s, x + 26 * s, y - 52 * s, x + 38 * s, y + 60 * s,
            x - 38 * s, y + 60 * s, x - 38 * s, y - 10 * s, x - 26 * s, y - 52 * s), 0.26, DARK),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
           (x - 26 * s, y - 52 * s, x - 64 * s, y - 28 * s, x - 56 * s, y + 2 * s,
            x - 38 * s, y - 12 * s), 0.24, DARK),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
           (x + 26 * s, y - 52 * s, x + 64 * s, y - 28 * s, x + 56 * s, y + 2 * s,
            x + 38 * s, y - 12 * s), 0.24, DARK),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f" %
           (x - 30 * s, y - 52 * s, x, y - 26 * s, x + 30 * s, y - 52 * s), 0.18, DARK),
         line(x - 8 * s, y + 8 * s, x + 8 * s, y + 8 * s, 0.16, DARK),
         line(x - 8 * s, y + 8 * s, x - 8 * s, y + 30 * s, 0.16, DARK),
         line(x + 8 * s, y + 8 * s, x + 8 * s, y + 30 * s, 0.16, DARK),
         line(x - 8 * s, y + 30 * s, x + 8 * s, y + 30 * s, 0.16, DARK)]
    for i in range(4):
        b.append(line(x - 8 * s + i * 5.4 * s, y + 8 * s, x - 8 * s + i * 5.4 * s, y + 30 * s, 0.06, LIGHT))
    b += [line(x + 58 * s, y - 4 * s, x + 72 * s, y + 14 * s, 0.10, LIGHT),
          circ(x + 74 * s, y + 16 * s, 2.4 * s, 0.10, LIGHT)]
    return b


def fig260a():
    return mfig("烝民　有物·柔嘉·补衮", "天生烝民，有物有则",
                [(lambda x, y: food_bowl(x - 4, y + 42, 0.68) + square_tool(x - 50, y + 4, 0.66) +
                  compass_tool(x + 48, y - 26, 0.54) +
                  [line(x - 72, y + 62, x + 72, y + 62, 0.10, LIGHT)], "有物有则"),
                 (lambda x, y: person(x - 6, y + 56, 96, 26) + zhang(x + 44, y + 8, 0.66) +
                  [line(x - 58, y + 62, x + 58, y + 62, 0.10, LIGHT)], "柔嘉维则"),
                 (lambda x, y: robe_patch(x, y + 4, 0.82) +
                  [line(x - 66, y + 64, x + 66, y + 64, 0.10, LIGHT)], "衮职有阙")],
                "图一 · 烝民　天生烝民，有物有则", "天生烝民，有物有则。", "二百六十")


def fig260b():
    return bfig("烝民　物则·柔嘉·补衮", "衮职有阙，维仲山甫补之",
                [("物则", "万物各有其则；没有则，物只是材料，不是器", "则"),
                 ("柔嘉", "柔不是软，嘉不是甜；柔嘉而有则，才是德", "柔"),
                 ("补衮", "补的是王职的缺，不是衣裳的洞；补一针，衮才完整", "补")],
                "则立，物成；补一针，衮才完整。", "二百六十")


FIGS = [("sj260a-you-wu", fig260a), ("sj260b-bu-gun", fig260b)]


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
