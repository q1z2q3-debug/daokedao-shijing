# -*- coding: utf-8 -*-
"""SJ278 振鹭二图：图一鹭飞、客至、夙夜；图二客容、无斁、终誉。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water, cart, bird_fly)
from gen_batch_269 import jade
from gen_batch_268 import lamp

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 臣 工 之 什"
_base.BANNER = BANNER


def moon(x, y, s=1.0):
    return [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
              (x + 10 * s, y - 10 * s, x - 16 * s, y, x + 10 * s, y + 10 * s,
              x + 2 * s, y, x + 10 * s, y - 10 * s), 0.14, DARK)]


def reeds(x, y, s=1.0):
    b = []
    for k in (-1, 0, 1):
        b += [line(x + k * 9 * s, y, x + k * 9 * s + 2 * s, y - 46 * s, 0.12, DARK),
              line(x + k * 9 * s + 2 * s, y - 44 * s, x + k * 9 * s - 3 * s, y - 52 * s, 0.08, LIGHT),
              line(x + k * 9 * s + 2 * s, y - 44 * s, x + k * 9 * s + 7 * s, y - 52 * s, 0.08, LIGHT)]
    return b


def fig278a():
    return mfig("振鹭　鹭飞·客至·夙夜", "振鹭于飞，于彼西雝",
                [(lambda x, y: water(x, y + 46, 120) + reeds(x + 70, y + 48, 0.9) +
                  bird_fly(x - 30, y + 4, 0.62) + bird_fly(x + 10, y - 14, 0.52) +
                  bird_fly(x + 46, y + 2, 0.46), "振鹭于飞"),
                 (lambda x, y: person(x - 26, y + 56, 62, 17) + jade(x - 26, y + 24, 0.64) +
                  person(x + 30, y + 56, 48, 14) + jade(x + 30, y + 26, 0.54), "我客戾止"),
                 (lambda x, y: tree(x + 50, y + 52, 0.52) + person(x - 40, y + 56, 48, 13) +
                  lamp(x + 4, y + 42, 0.62) + moon(x - 44, y - 28, 0.9), "夙夜终誉")],
                "图一 · 振鹭　振鹭于飞，于彼西雝", "振鹭于飞，于彼西雝。", "二百七十八")


def fig278b():
    return bfig("振鹭　客容·无斁·终誉", "在彼无恶，在此无斁",
                [("振鹭", "振鹭于飞，鹭白因不染；客清因不争", "鹭"),
                 ("客容", "我客戾止，亦有斯容；容不是衣裳，是举止", "容"),
                 ("无斁", "在彼无恶，在此无斁；庶几夙夜，以永终誉；在哪儿都不招厌，才是真客", "誉")],
                "客之美，不在白羽，在无恶无斁。", "二百七十八")


FIGS = [("sj278a-zhen-lu", fig278a), ("sj278b-ke-rong", fig278b)]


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
