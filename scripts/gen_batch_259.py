# -*- coding: utf-8 -*-
"""SJ259 崧高二图：图一崧高、岳降、谢邑；图二幹、藩、粮。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_255_257 as _p
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, person, cloud, field, water)
from gen_batch_235_244 import city, gate, altar
from gen_batch_245_254 import granary2, basket, grain

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def peak(x, y, s=1.0):
    """主峰带次峰，顶有云。"""
    b = [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
           (x - 84 * s, y + 64 * s, x - 44 * s, y - 10 * s, x - 22 * s, y + 22 * s,
            x, y - 58 * s, x + 24 * s, y + 20 * s, x + 46 * s, y - 8 * s), 0.28, DARK),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f" %
           (x + 46 * s, y - 8 * s, x + 66 * s, y + 28 * s, x + 84 * s, y + 64 * s), 0.22, DARK),
         line(x - 84 * s, y + 64 * s, x + 84 * s, y + 64 * s, 0.14, LIGHT)]
    return b


def house_temple(x, y, s=1.0):
    b = [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
           (x - 34 * s, y + 24 * s, x, y - 8 * s, x + 34 * s, y + 24 * s, x - 34 * s, y + 24 * s), 0.22, DARK),
         line(x - 34 * s, y + 24 * s, x - 34 * s, y + 48 * s, 0.20, DARK),
         line(x + 34 * s, y + 24 * s, x + 34 * s, y + 48 * s, 0.20, DARK),
         line(x - 34 * s, y + 48 * s, x + 34 * s, y + 48 * s, 0.20, DARK),
         line(x, y - 8 * s, x, y + 2 * s, 0.14, LIGHT),
         line(x - 8 * s, y + 30 * s, x + 8 * s, y + 30 * s, 0.10, LIGHT)]
    return b


def fig259a():
    return mfig("崧高　岳降·甫申·谢邑", "崧高维岳，骏极于天",
                [(lambda x, y: peak(x, y + 20, 0.92) + cloud(x, y - 46, 0.46) +
                  [line(x - 66, y + 64, x + 66, y + 64, 0.10, LIGHT)], "崧高维岳"),
                 (lambda x, y: cloud(x, y - 48, 0.48) +
                  [line(x - 14, y - 14, x - 30, y + 26, 0.10, LIGHT),
                   line(x, y - 12, x, y + 28, 0.10, LIGHT),
                   line(x + 14, y - 14, x + 30, y + 26, 0.10, LIGHT)] +
                  person(x - 34, y + 62, 66, 20) + person(x + 34, y + 62, 66, 20), "维岳降神"),
                 (lambda x, y: city(x - 10, y + 18, 0.66) + field(x + 62, y + 46, 0.32) +
                  house_temple(x - 8, y - 2, 0.54), "于邑于谢")],
                "图一 · 崧高　崧高维岳，骏极于天", "崧高维岳，骏极于天。", "二百五十九")


def fig259b():
    return bfig("崧高　幹·藩·粮", "维周之翰，四国于蕃",
                [("幹", "维周之翰：诸侯不是枝叶，是王室的树干；幹一断，冠就落", "幹"),
                 ("藩", "四国于蕃：篱笆在外，先护的是里面；屏不是墙，是界", "藩"),
                 ("粮", "彻土田，峙其粻：封建不是封号，是田、粮、人三样一起交", "粮")],
                "封的是土，立的是骨。", "二百五十九")


FIGS = [("sj259a-song-gao", fig259a), ("sj259b-li-gu", fig259b)]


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
