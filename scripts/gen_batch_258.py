# -*- coding: utf-8 -*-
"""SJ258 云汉二图：图一天河、旱土、圭璧；图二天听、民命、王躬。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, person, cloud, field, water)
from gen_batch_235_244 import altar, zhang
from gen_batch_255_257 import flag, valley

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def stars(x, y, s=1.0, n=9):
    b = []
    for i in range(n):
        u = -1 + 2 * i / (n - 1)
        b.append(circ(x + u * 56 * s, y - (1 - u * u) * 34 * s, (2.2 + (i % 3) * 0.9) * s, 0.14, LIGHT))
    return b


def praying(x, base_y, ht=88, wd=26):
    hr = ht * 0.075
    b = [circ(x, base_y - ht + hr, hr, 0.40, INK),
         line(x, base_y - ht + 2 * hr, x, base_y - ht * 0.78, 0.30, DARK),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
           (x - wd * 0.55, base_y - ht * 0.78, x - wd, base_y - ht * 0.40,
            x - wd * 0.88, base_y, x + wd * 0.88, base_y,
            x + wd, base_y - ht * 0.40, x + wd * 0.55, base_y - ht * 0.78), 0.34, DARK),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f" %
           (x - wd * 0.55, base_y - ht * 0.78, x, base_y - ht * 0.62,
            x + wd * 0.55, base_y - ht * 0.78), 0.22, DARK),
         line(x - wd * 0.78, base_y - ht * 0.66, x - wd * 1.28, base_y - ht * 1.02, 0.22, DARK),
         line(x + wd * 0.78, base_y - ht * 0.66, x + wd * 1.28, base_y - ht * 1.02, 0.22, DARK),
         circ(x - wd * 1.30, base_y - ht * 1.03, 2.6, 0.16, INK),
         circ(x + wd * 1.30, base_y - ht * 1.03, 2.6, 0.16, INK),
         line(x - wd * 0.42, base_y, x - wd * 0.55, base_y + 8, 0.14, LIGHT),
         line(x + wd * 0.42, base_y, x + wd * 0.55, base_y + 8, 0.14, LIGHT)]
    return b


def sun(x, y, s=1.0):
    b = [circ(x, y, 30 * s, 0.22)]
    for i in range(8):
        a = i * math.pi / 4
        b.append(line(x + math.cos(a) * 38 * s, y + math.sin(a) * 38 * s,
                      x + math.cos(a) * 50 * s, y + math.sin(a) * 50 * s, 0.12, LIGHT))
    return b


def cracked_field(x, y, s=1.0):
    b = [L(x - 78 * s, y + 30 * s, x + 78 * s, y + 30 * s, 0.16, LIGHT)]
    for i in range(7):
        xx = x - 66 * s + i * 22 * s
        b.append(p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                   (xx, y + 30 * s, xx + 6 * s, y + 8 * s, xx - 4 * s, y - 10 * s,
                    xx + 4 * s, y - 26 * s), 0.11, LIGHT))
    return b


def bi(x, y, s=1.0):
    return [circ(x, y, 26 * s, 0.22), circ(x, y, 8 * s, 0.18)]


def fig258a():
    return mfig("云汉　天河·旱魃·圭璧", "倬彼云汉，昭回于天",
                [(lambda x, y: [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                  (x - 86, y - 34, x, y - 108, x + 86, y - 34), 0.14, LIGHT),
                                 p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                  (x - 80, y - 22, x, y - 92, x + 80, y - 22), 0.10, LIGHT)] +
                  stars(x, y - 54, 1.0, 11) +
                  praying(x, y + 62, 84, 25) + L(x - 62, y + 70, x + 62, y + 70, 0.10, LIGHT), "倬彼云汉"),
                 (lambda x, y: sun(x, y - 26, 0.86) + cracked_field(x, y + 34, 0.92) +
                  [line(x - 58, y + 54, x + 58, y + 54, 0.10, LIGHT)], "旱既太甚"),
                 (lambda x, y: altar(x, y + 24, 0.62) + zhang(x - 26, y - 6, 0.62) +
                  bi(x + 34, y - 2, 0.82) + [line(x - 58, y + 46, x + 58, y + 46, 0.10, LIGHT)], "圭璧既卒")],
                "图一 · 云汉　倬彼云汉，昭回于天", "倬彼云汉，昭回于天。", "二百五十八")


def fig258b():
    return bfig("云汉　天听·民命·王躬", "大命近止，无弃尔成",
                [("天听", "天河昭回，圭璧已尽；能祭的都祭了，天仍不响", "天"),
                 ("民命", "旱魃如焚，黎民无孑遗；命已贴土，仍要救", "命"),
                 ("王躬", "宁丁我躬，无弃尔成；天不答，王自己背", "躬")],
                "天没答，人先不许自己散。", "二百五十八")


FIGS = [("sj258a-yun-han", fig258a), ("sj258b-han-bo", fig258b)]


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
