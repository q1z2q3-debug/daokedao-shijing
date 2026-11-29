# -*- coding: utf-8 -*-
"""SJ265 召旻二图：图一天灾、内讧、国蹙；图二天灾、内讧、无旧。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, person, cloud, field, water, cart)
from gen_batch_235_244 import city, gate
from gen_batch_245_254 import basket, grain
from gen_batch_255_257 import stripped_mulberry
from gen_batch_258 import praying
from gen_batch_263 import temple

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def sun(x, y, r=14):
    b = [circ(x, y, r, 0.18, DARK)]
    for k in range(8):
        a = k * math.pi / 4
        b.append(line(x + (r + 4) * math.cos(a), y + (r + 4) * math.sin(a),
                      x + (r + 12) * math.cos(a), y + (r + 12) * math.sin(a), 0.10, LIGHT))
    return b


def crack(x, y, s=1.0):
    return [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
              (x, y, x + 8 * s, y + 6 * s, x + 6 * s, y + 18 * s,
               x + 13 * s, y + 24 * s, x + 10 * s, y + 36 * s), 0.10, LIGHT),
            p("M %.1f %.1f L %.1f %.1f L %.1f %.1f" %
              (x + 26 * s, y + 4 * s, x + 32 * s, y + 9 * s,
               x + 29 * s, y + 18 * s), 0.10, LIGHT)]


def arrow(x1, y1, x2, y2, w=0.10):
    a = math.atan2(y2 - y1, x2 - x1)
    b = [line(x1, y1, x2, y2, w, DARK)]
    for k in (1, -1):
        b.append(line(x2, y2, x2 - 7 * math.cos(a - k * 0.5), y2 - 7 * math.sin(a - k * 0.5), w, DARK))
    return b


def fig265a():
    return mfig("召旻　天灾·内讧·国蹙", "旻天疾威，天笃降丧",
                [(lambda x, y: sun(x + 58, y - 54, 12) + field(x + 24, y + 18, 0.66) +
                  crack(x + 18, y + 18, 0.70) + crack(x + 44, y + 30, 0.50) +
                  person(x - 44, y + 56, 54, 15) + basket(x - 28, y + 54, 0.44) +
                  person(x - 72, y + 56, 52, 14), "天降饥馑"),
                 (lambda x, y: temple(x - 14, y - 2, 0.62) +
                  person(x - 36, y + 58, 54, 15) + person(x + 30, y + 58, 54, 15) +
                  [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                     (x - 4, y + 30, x - 10, y + 38, x - 2, y + 44, x - 8, y + 52, x - 2, y + 58),
                     0.12, RED)], "蟊贼内讧"),
                 (lambda x, y: field(x, y + 10, 0.86) +
                  [circ(x - 53, y - 23, 2.4, 0.10, DARK), circ(x + 53, y - 23, 2.4, 0.10, DARK),
                   circ(x - 53, y + 43, 2.4, 0.10, DARK), circ(x + 53, y + 43, 2.4, 0.10, DARK)] +
                  [line(x - 32, y - 14, x - 32, y + 34, 0.10, RED), line(x + 32, y - 14, x + 32, y + 34, 0.10, RED),
                   line(x - 32, y - 14, x + 32, y - 14, 0.10, RED), line(x - 32, y + 34, x + 32, y + 34, 0.10, RED)] +
                  arrow(x - 62, y + 10, x - 36, y + 10) + arrow(x + 62, y + 10, x + 36, y + 10), "日蹙百里")],
                "图一 · 召旻　旻天疾威，天笃降丧", "旻天疾威，天笃降丧。", "二百六十五")


def fig265b():
    return bfig("召旻　天灾·内讧·无旧", "日蹙国百里",
                [("天灾", "旻天疾威，降丧饥馑，民卒流亡，居圉卒荒；天灾是引子，不是全部", "灾"),
                 ("内讧", "蟊贼内讧，昬椓靡共，溃溃回遹，实靖夷我邦；国先烂在里面", "讧"),
                 ("无旧", "召公日辟百里，今也日蹙百里；不尚有旧，国无老成", "旧")],
                "国蹙，不蹙于地，蹙于无人。", "二百六十五")


FIGS = [("sj265a-zhao-min", fig265a), ("sj265b-ri-cu", fig265b)]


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
