# -*- coding: utf-8 -*-
"""SJ269 烈文二图：图一辟公、无封靡、维人；图二烈文、无封靡、人德。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, cart)
from gen_batch_259 import house_temple
from gen_batch_245_254 import grain
from gen_batch_201_210 import dou

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def mian(x, hy, s=1.0):
    """冕：平板、二旒。"""
    b = [line(x - 20 * s, hy - 12 * s, x + 20 * s, hy - 12 * s, 0.18, DARK),
         line(x - 14 * s, hy - 12 * s, x - 10 * s, hy - 4 * s, 0.10, DARK),
         line(x + 14 * s, hy - 12 * s, x + 10 * s, hy - 4 * s, 0.10, DARK),
         circ(x - 20 * s, hy - 2 * s, 2.0 * s, 0.10, DARK),
         circ(x + 20 * s, hy - 2 * s, 2.0 * s, 0.10, DARK)]
    return b


def jade(x, y, s=1.0):
    """圭：上锐下方，诸侯所执。"""
    return [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
              (x - 5 * s, y + 24 * s, x - 5 * s, y - 6 * s, x, y - 14 * s,
               x + 5 * s, y - 6 * s, x + 5 * s, y + 24 * s), 0.12, DARK),
            line(x - 3 * s, y + 4 * s, x + 3 * s, y + 4 * s, 0.08, LIGHT)]


def fig269a():
    return mfig("烈文　辟公·无封靡·维人", "烈文辟公，锡兹祉福",
                [(lambda x, y: person(x - 48, y + 54, 62, 18) + mian(x - 48, y + 54 - 0.925 * 62, 0.72) +
                  person(x + 12, y + 54, 48, 14) + jade(x + 12, y + 22, 0.72) +
                  person(x + 58, y + 54, 46, 13) + jade(x + 58, y + 22, 0.70), "烈文辟公"),
                 (lambda x, y: house_temple(x - 24, y - 4, 0.48) + field(x + 36, y + 22, 0.48) +
                  dou(x + 36, y + 56, 0.36) + [line(x - 68, y + 56, x + 68, y + 56, 0.10, LIGHT)], "无封靡"),
                 (lambda x, y: person(x - 70, y + 56, 38, 11) + person(x - 40, y + 56, 38, 11) +
                  person(x, y + 52, 52, 15) + person(x + 40, y + 56, 38, 11) +
                  person(x + 70, y + 56, 38, 11), "无竞维人")],
                "图一 · 烈文　烈文辟公，锡兹祉福", "烈文辟公，锡兹祉福。", "二百六十九")


def fig269b():
    return bfig("烈文　烈文·无封靡·人德", "无竞维人",
                [("烈文", "烈文辟公，锡兹祉福；有功有文，才称辟公；无功无德，不配受福", "烈"),
                 ("无封靡", "无封靡于尔邦，维王其崇之；国不奢，王才崇；崇是俭出来的", "俭"),
                 ("人德", "无竞维人，四方其训之；不显维德，百辟其刑之；得人最强，修德最显", "德")],
                "封建不是分蛋糕，是立契约。", "二百六十九")


FIGS = [("sj269a-lie-wen", fig269a), ("sj269b-ren-de", fig269b)]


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
