# -*- coding: utf-8 -*-
"""SJ276 臣工二图：图一臣工、保介、钱镈；图二敬公、农时、农具。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)
from gen_batch_269 import mian, jade
from gen_batch_245_254 import grain

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def qian(x, y, s=1.0, lean=0):
    """钱：铲，直柄方刃。"""
    return [line(x, y - 40 * s, x + lean, y + 30 * s, 0.16, DARK),
            p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
              (x + lean - 9 * s, y + 28 * s, x + lean + 9 * s, y + 28 * s,
               x + lean + 7 * s, y + 50 * s, x + lean - 7 * s, y + 50 * s), 0.14, DARK),
            line(x + lean, y + 28 * s, x + lean, y + 4 * s, 0.08, LIGHT)]


def bo(x, y, s=1.0, lean=0):
    """镈：锄，横刃宽口。"""
    return [line(x, y - 40 * s, x + lean, y + 26 * s, 0.16, DARK),
            p("M %.1f %.1f Q %.1f %.1f %.1f %.1f L %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
              (x + lean - 16 * s, y + 26 * s, x + lean, y + 34 * s, x + lean + 16 * s, y + 26 * s,
               x + lean + 14 * s, y + 48 * s, x + lean, y + 52 * s, x + lean - 14 * s, y + 48 * s), 0.14, DARK)]


def zhi(x, y, s=1.0):
    """铚：镰，弯刃短柄。"""
    return [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
              (x - 22 * s, y + 20 * s, x - 8 * s, y - 4 * s, x + 16 * s, y - 8 * s,
              x + 16 * s, y + 2 * s, x - 4 * s, y + 8 * s), 0.14, DARK),
            line(x - 22 * s, y + 20 * s, x - 36 * s, y + 34 * s, 0.14, DARK)]


def sprouts(x, y, s=1.0):
    b = []
    for k in (-1, 0, 1):
        b += [line(x + k * 10 * s, y + 18 * s, x + k * 10 * s, y - 8 * s, 0.10, DARK),
              line(x + k * 10 * s, y - 2 * s, x + k * 10 * s - 6 * s, y - 8 * s, 0.08, LIGHT),
              line(x + k * 10 * s, y - 2 * s, x + k * 10 * s + 6 * s, y - 8 * s, 0.08, LIGHT)]
    return b


def fig276a():
    return mfig("臣工　臣工·保介·钱镈", "嗟嗟臣工，敬尔在公",
                [(lambda x, y: person(x - 46, y + 56, 62, 17) + mian(x - 46, y + 56 - 0.925 * 62, 0.72) +
                  person(x + 12, y + 56, 48, 14) + jade(x + 12, y + 24, 0.62) +
                  person(x + 54, y + 56, 46, 13) + jade(x + 54, y + 24, 0.60), "嗟嗟臣工"),
                 (lambda x, y: field(x - 44, y + 48, 0.46) + field(x + 44, y + 48, 0.46) +
                  person(x, y + 56, 50, 13), "如何新畬"),
                 (lambda x, y: qian(x - 58, y + 40, 0.82, 6) + bo(x - 8, y + 40, 0.82, 2) +
                  zhi(x + 42, y + 30, 0.82) + grain(x + 78, y + 58, 0.32) +
                  [line(x - 80, y + 60, x + 88, y + 60, 0.10, LIGHT)], "庤乃钱镈")],
                "图一 · 臣工　嗟嗟臣工，敬尔在公", "嗟嗟臣工，敬尔在公。", "二百七十六")


def fig276b():
    return bfig("臣工　敬公·农时·农具", "庤乃钱镈，奄观铚艾",
                [("敬公", "嗟嗟臣工，敬尔在公；王釐尔成，来咨来茹；公事不是官事，是众人吃饭的事", "敬"),
                 ("农时", "维莫之春，如何新畬；农时不等人的客套；新旧都要问，不问地就荒", "时"),
                 ("农具", "庤乃钱镈，奄观铚艾；工具不到手，劝农是空话；看收割，是看一年的收成", "具")],
                "劝农不是喊口号，是把农具发下去。", "二百七十六")


FIGS = [("sj276a-chen-gong", fig276a), ("sj276b-quan-nong", fig276b)]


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
