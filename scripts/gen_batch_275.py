# -*- coding: utf-8 -*-
"""SJ275 思文二图：图一后稷、立民、来牟；图二立民、无界、常道。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_245_254 import grain

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def post(x, y, s=1.0):
    return [line(x, y, x, y - 34 * s, 0.18, DARK), circ(x, y - 36 * s, 3.2 * s, 0.12, INK)]


def fig275a():
    return mfig("思文　后稷·立民·来牟", "思文后稷，克配彼天",
                [(lambda x, y: [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                  (x - 94, y - 2, x, y - 92, x + 94, y - 2), 0.12, LIGHT)] +
                  field(x + 40, y + 48, 0.58) + person(x - 52, y + 56, 52, 14) +
                  grain(x - 10, y + 58, 0.44), "思文后稷"),
                 (lambda x, y: person(x - 52, y + 56, 44, 12) + person(x, y + 56, 48, 13) +
                  person(x + 52, y + 56, 44, 12), "立我烝民"),
                 (lambda x, y: grain(x, y + 16, 0.62) + post(x - 58, y + 58, 0.62) + post(x + 58, y + 58, 0.62) +
                  [line(x - 86, y + 54, x - 22, y + 54, 0.14, DARK),
                   line(x + 22, y + 54, x + 86, y + 54, 0.14, DARK)], "无此疆尔界")],
                "图一 · 思文　思文后稷，克配彼天", "思文后稷，克配彼天。", "二百七十五")


def fig275b():
    return bfig("思文　立民·无界·常道", "立我烝民，莫匪尔极",
                [("配天", "思文后稷，克配彼天；配天不是靠神，是靠让人站住", "天"),
                 ("立民", "立我烝民，莫匪尔极；人先有饭吃，才站得住；极则落到每一口饭里", "民"),
                 ("无界", "贻我来牟，无此疆尔界，陈常于时夏；德不分界，麦不分疆；划了界，就有人饿", "界")],
                "配天不是靠神，是靠让人站住。", "二百七十五")


FIGS = [("sj275a-si-wen", fig275a), ("sj275b-wu-jie", fig275b)]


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
