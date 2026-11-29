# -*- coding: utf-8 -*-
"""SJ297 駉二图：图一在垧之野、十六色、以车彭彭；图二无疆、无斁、无邪。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "鲁 颂 · 駉 之 什"
_base.BANNER = BANNER


def horse(x, y, s=1.0, mane=0.0, spots=0):
    """马：一体轮廓，腿长约占全高四成。y 为蹄底；宽约 148s，高约 134s。"""
    k = s
    def q(dx, dy):
        return f"{x+dx*k} {y+dy*k}"
    outline = p(
        f"M {q(-55,-46)} Q {q(-62,-62)} {q(-60,-78)} Q {q(-58,-88)} {q(-44,-88)} "
        f"Q {q(-20,-90)} {q(8,-90)} L {q(24,-90)} "
        f"Q {q(32,-104)} {q(40,-120)} L {q(44,-130)} L {q(50,-134)} L {q(54,-132)} "
        f"Q {q(70,-126)} {q(82,-120)} Q {q(88,-114)} {q(86,-108)} Q {q(82,-104)} {q(70,-104)} "
        f"Q {q(62,-102)} {q(57,-96)} Q {q(50,-76)} {q(46,-58)} "
        f"Q {q(26,-50)} {q(6,-50)} Q {q(-16,-50)} {q(-32,-48)} "
        f"Q {q(-50,-48)} {q(-55,-46)} Z", 0.11, DARK)
    b = [outline,
         line(x + 38 * k, y - 88 * k, x + 36 * k, y - 98 * k, 0.05, LIGHT),
         line(x + 62 * k, y - 124 * k, x + 60 * k, y - 132 * k, 0.07, DARK),
         p(f"M {q(-60,-76)} Q {q(-74,-56)} {q(-72,-18)} Q {q(-70,-6)} {q(-78,-2)}", 0.09, DARK)]
    for dx in (-44, -30, 20, 34):
        b.append(line(x + dx * k, y - 46 * k, x + (dx - 6) * k, y - 2 * k, 0.09, DARK))
    if mane:
        for kk in range(6):
            b.append(line(x + (30 - kk * 3.2) * k, y - (96 + kk * 5.6) * k,
                          x + (38 - kk * 3.2) * k, y - (94 + kk * 5.6) * k, 0.05, LIGHT))
    if spots:
        for kk in range(spots):
            cx = x + (-34 + kk * 16) * k
            b.append(p(f"M {cx-8*k} {y-72*k} Q {cx} {y-80*k} {cx+8*k} {y-72*k}", 0.05, LIGHT))
    return b


def cart(x, y, s=1.0):
    """车：一舆、两轮、一辕、两马在前。y 为轮底。"""
    b = [circ(x - 22 * s, y - 20 * s, 20 * s, 0.12, DARK),
         circ(x + 22 * s, y - 20 * s, 20 * s, 0.12, DARK),
         p(f"M {x-44*s} {y-40*s} L {x-44*s} {y-52*s} L {x+44*s} {y-52*s} L {x+44*s} {y-40*s}", 0.11, DARK),
         line(x - 22 * s, y - 20 * s, x + 22 * s, y - 20 * s, 0.07, LIGHT),
         p(f"M {x+44*s} {y-46*s} L {x+62*s} {y-52*s}", 0.09, DARK)]
    for kk in range(6):
        b.append(line(x - 24 * s + kk * 9 * s, y - 52 * s, x - 20 * s + kk * 9 * s, y - 40 * s, 0.04, LIGHT))
    b += horse(x + 86 * s, y + 8 * s, 0.38 * s, mane=1)
    return b


def fig297a():
    return mfig("駉　在垧之野·十六色·以车彭彭", "駉駉牡马，在垧之野",
                [(lambda x, y: [line(x - 80, y + 20, x + 80, y + 20, 0.08, LIGHT),
                                line(x - 80, y + 34, x + 80, y + 34, 0.05, LIGHT)] +
                  horse(x - 58, y + 20, 0.36, mane=1) +
                  horse(x + 2, y + 20, 0.33, spots=2) +
                  horse(x + 58, y + 20, 0.31, mane=1), "在垧之野"),
                 (lambda x, y: [line(x - 80, y + 34, x + 80, y + 34, 0.10, LIGHT)] +
                  horse(x - 44, y + 34, 0.52, mane=1) +
                  horse(x + 38, y + 34, 0.52, spots=3), "十六色"),
                 (lambda x, y: [line(x - 84, y + 44, x + 84, y + 44, 0.10, LIGHT)] +
                  cart(x - 34, y + 44, 0.78), "以车彭彭")],
                "图一 · 駉　駉駉牡马，在垧之野", "思无疆，思马斯臧。", "二百九十七")


def fig297b():
    return bfig("駉　无疆·无斁·无邪", "思无疆，思无期，思无斁，思无邪",
                [("无疆", "念头没有边；无边的念头，才养得出无边的马", "疆"),
                 ("无斁", "念头不厌；人一厌，马就懒", "斁"),
                 ("无邪", "念头不斜；十六色收成一颗正心", "邪")],
                "养马不是养牲口，是养一种没有边的念头。", "二百九十七")


FIGS = [("sj297a-zai-shang", fig297a), ("sj297b-si-wu", fig297b)]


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
