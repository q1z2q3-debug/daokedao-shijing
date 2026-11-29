# -*- coding: utf-8 -*-
"""SJ266 清庙二图：图一清庙、多士、在天；图二清庙、秉德、无射。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, cart)
from gen_batch_263 import temple
from gen_batch_255_257 import ding, stripped_mulberry
from gen_batch_258 import praying
from gen_batch_138_141 import star

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def hu(x, y, s=1.0):
    """笏：上圆下方，持于胸。"""
    return [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
              (x - 5 * s, y + 18 * s, x - 6 * s, y - 6 * s, x, y - 12 * s,
               x + 6 * s, y - 6 * s, x + 5 * s, y + 18 * s), 0.12, DARK),
            line(x - 3 * s, y + 2 * s, x + 3 * s, y + 2 * s, 0.08, LIGHT)]


def fig266a():
    return mfig("清庙　清庙·多士·在天", "于穆清庙，肃雝显相",
                [(lambda x, y: temple(x, y - 2, 0.66) + ding(x + 42, y + 40, 0.44), "于穆清庙"),
                 (lambda x, y: person(x - 62, y + 50, 46, 13) + hu(x - 62, y + 38, 0.62) +
                  person(x, y + 50, 48, 13) + hu(x, y + 38, 0.64) +
                  person(x + 62, y + 50, 46, 13) + hu(x + 62, y + 38, 0.62), "济济多士"),
                 (lambda x, y: star(x + 30, y - 50, 9) + cloud(x - 38, y - 38, 0.38) +
                  praying(x, y + 54, 56, 15), "对越在天")],
                "图一 · 清庙　于穆清庙，肃雝显相", "于穆清庙，肃雝显相。", "二百六十六")


def fig266b():
    return bfig("清庙　清庙·秉德·无射", "秉文之德",
                [("清庙", "于穆清庙，肃雝显相；庙不在大，在静；静庙不空，因为有相", "庙"),
                 ("秉德", "济济多士，秉文之德；文王不在庙里，在人身上", "德"),
                 ("无射", "对越在天，骏奔走在庙；不显不承，无射于人斯；人不厌，德才立", "承")],
                "祭不在声，在敬；敬不在仪，在承。", "二百六十六")


FIGS = [("sj266a-qing-miao", fig266a), ("sj266b-bing-de", fig266b)]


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
