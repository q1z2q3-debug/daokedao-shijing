# -*- coding: utf-8 -*-
"""SJ288 敬之二图：图一天显、日监、日月将；图二敬之、日监、缉熙。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID,
                              mountain, tree, bird, person, cloud, field, water)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "周 颂 · 闵 予 小 子 之 什"
_base.BANNER = BANNER


def sun(x, y, s=1.0, rays=8):
    b = [circ(x, y, 20 * s, 0.12, DARK)]
    for k in range(rays):
        a = k * 2 * math.pi / rays
        b.append(line(x + 30 * s * math.cos(a), y + 30 * s * math.sin(a),
                      x + 42 * s * math.cos(a), y + 42 * s * math.sin(a), 0.05, LIGHT))
    return b


def moon(x, y, s=1.0):
    return [p(f"M {x+10*s} {y-14*s} Q {x-16*s} {y} {x+10*s} {y+14*s} "
              f"Q {x+2*s} {y} {x+10*s} {y-14*s} Z", 0.12, DARK)]


def eye(x, y, s=1.0):
    return [p(f"M {x-52*s} {y} Q {x} {y-30*s} {x+52*s} {y} Q {x} {y+30*s} {x-52*s} {y} Z", 0.13, DARK),
            circ(x, y, 12 * s, 0.10, DARK),
            circ(x, y, 4 * s, 0.06, DARK)]


def slips(x, y, s=1.0, n=7):
    """简册：一排竹简立于案。y 为下端。"""
    b = [line(x - 50 * s, y + 4 * s, x + 50 * s, y + 4 * s, 0.10, DARK),
         line(x - 50 * s, y + 4 * s, x + 50 * s, y - 2 * s, 0.04, LIGHT)]
    for k in range(n):
        xx = x - 42 * s + k * 14 * s
        b.append(line(xx, y, xx, y - 62 * s, 0.07, LIGHT))
    b.append(line(x - 44 * s, y - 54 * s, x + 44 * s, y - 54 * s, 0.06, DARK))
    b.append(line(x - 44 * s, y - 12 * s, x + 44 * s, y - 12 * s, 0.06, DARK))
    return b


def books(x, y, s=1.0):
    """书：两册叠置，侧见书口。y 为最下书底。"""
    b = []
    for k, (dx, w, h) in enumerate([(0, 58, 16), (4, 50, 14)]):
        yy = y - k * 18 * s
        b.append(p(f"M {x-w*s+dx*s} {yy-h*s} L {x+w*s+dx*s} {yy-h*s} "
                   f"L {x+w*s+dx*s} {yy} L {x-w*s+dx*s} {yy} Z", 0.11, DARK))
        b.append(line(x - w * s + dx * s, yy - h * s, x - w * s + dx * s + 7 * s, yy - h * s, 0.05, LIGHT))
        b.append(line(x - w * s + dx * s + 7 * s, yy - h * s, x - w * s + dx * s + 7 * s, yy, 0.05, LIGHT))
    b.append(line(x - 66 * s, y + 4 * s, x + 68 * s, y + 4 * s, 0.08, LIGHT))
    return b


def fig288a():
    return mfig("敬之　天显·日监·日月将", "敬之敬之，天维显思",
                [(lambda x, y: sun(x, y - 54, 1.05, 8) + person(x, y + 40, 62, 25) +
                  [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)], "天维显思"),
                 (lambda x, y: eye(x, y - 56, 1.0) +
                  [line(x, y - 16, x, y - 6, 0.06, LIGHT),
                   line(x, y + 2, x, y + 12, 0.06, LIGHT)] +
                  person(x, y + 40, 58, 25) +
                  [line(x - 66, y + 38, x + 66, y + 38, 0.10, LIGHT)], "日监在兹"),
                 (lambda x, y: sun(x - 44, y - 44, 0.92, 6) + moon(x + 34, y - 42, 1.15) +
                  books(x, y + 40, 1.0), "日就月将")],
                "图一 · 敬之　敬之敬之，天维显思", "敬之敬之，天维显思。", "二百八十八")


def fig288b():
    return bfig("敬之　敬之·日监·缉熙", "日就月将，学有缉熙于光明",
                [("敬之", "重言以申戒；说两句，是知道自己会忘", "敬"),
                 ("日监", "无曰高高在上；你做什么，它都记在兹", "监"),
                 ("缉熙", "日就月将；学问是攒的，不是等的", "熙")],
                "敬不是怕天，是知道有人一直在看。", "二百八十八")


FIGS = [("sj288a-jing-zhi", fig288a), ("sj288b-ri-jiu", fig288b)]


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
