# -*- coding: utf-8 -*-
"""SJ270 天作二图：图一高山、荒之、夷行；图二高山、康之、夷行。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, cart)
from gen_batch_181_190 import path
from gen_batch_154_160 import axe

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 清 庙 之 什"
_base.BANNER = BANNER


def fig270a():
    return mfig("天作　高山·荒之·夷行", "天作高山，大王荒之",
                [(lambda x, y: mountain(x, y + 44, 0.72) + cloud(x - 40, y - 46, 0.38) +
                  cloud(x + 36, y - 36, 0.28) + [line(x - 70, y + 50, x + 70, y + 50, 0.10, LIGHT)], "天作高山"),
                 (lambda x, y: mountain(x + 8, y + 10, 0.42) + field(x + 10, y + 46, 0.54) +
                  person(x - 54, y + 56, 52, 15) + axe(x + 66, y + 56, "fu", 0.38), "大王荒之"),
                 (lambda x, y: mountain(x, y - 18, 0.54) +
                  [line(x - 84, y + 48, x + 84, y + 48, 0.18, DARK),
                   line(x - 84, y + 58, x + 84, y + 58, 0.18, DARK),
                   line(x - 30, y + 53, x - 10, y + 53, 0.08, LIGHT),
                   line(x, y + 53, x + 20, y + 53, 0.08, LIGHT),
                   line(x + 30, y + 53, x + 50, y + 53, 0.08, LIGHT)] +
                  person(x - 18, y + 52, 44, 12) + person(x + 18, y + 52, 44, 12), "岐有夷之行")],
                "图一 · 天作　天作高山，大王荒之", "天作高山，大王荒之。", "二百七十")


def fig270b():
    return bfig("天作　高山·康之·夷行", "岐有夷之行",
                [("高山", "天作高山，大王荒之；山是天给的，地是人开的；天给条件", "山"),
                 ("康之", "彼作矣，文王康之；开创之后，要能安；打下来不算，安下来才算", "安"),
                 ("夷行", "彼徂矣，岐有夷之行；子孙保之；开国不是占山，是开路", "路")],
                "天给山，人开路；路在，国才在。", "二百七十")


FIGS = [("sj270a-tian-zuo", fig270a), ("sj270b-kai-lu", fig270b)]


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
