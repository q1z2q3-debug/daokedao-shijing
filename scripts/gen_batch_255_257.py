# -*- coding: utf-8 -*-
"""SJ255–SJ257 大雅荡之什前三篇六图：图一名物，图二义理。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, wine, deer, horse_head,
                               water, cart, cloud, fence, drum, person,
                               gui, pine, field, fish, vine, duck, food_bowl)
from gen_batch_235_244 import altar, city, gate, zhang, cave
from gen_batch_245_254 import granary2, basket, grain, wind, house

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 荡 之 什"
_base.BANNER = BANNER


def stroke(d, w=0.24, c=DARK):
    return p(d, w, c)


def poly(pts, w=0.24, c=DARK):
    return stroke("M " + " L ".join("%.1f %.1f" % q for q in pts) + " Z", w, c)


def flag(x, y, s=1.0):
    b = [line(x, y, x, y - 88 * s, 0.32, DARK), line(x - 7 * s, y, x + 7 * s, y, 0.22, DARK)]
    b.append(p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
               (x, y - 86 * s, x - 26 * s, y - 78 * s, x - 30 * s, y - 58 * s, x, y - 64 * s), 0.30, INK))
    return b


def cicada(x, y, s=1.0):
    b = [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
           (x - 9 * s, y - 2 * s, x - 12 * s, y + 18 * s, x, y + 26 * s,
            x + 12 * s, y + 18 * s, x + 9 * s, y - 2 * s), 0.22),
         circ(x, y - 9 * s, 7 * s, 0.18),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 9 * s, y - 2 * s, x - 30 * s, y - 16 * s, x - 34 * s, y + 8 * s), 0.16, LIGHT),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x + 9 * s, y - 2 * s, x + 30 * s, y - 16 * s, x + 34 * s, y + 8 * s), 0.16, LIGHT),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 8 * s, y + 8 * s, x - 26 * s, y + 4 * s, x - 27 * s, y + 20 * s), 0.12, LIGHT),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x + 8 * s, y + 8 * s, x + 26 * s, y + 4 * s, x + 27 * s, y + 20 * s), 0.12, LIGHT)]
    for i in range(3):
        b.append(line(x - 5 * s + i * 5 * s, y + 20 * s, x - 8 * s + i * 6 * s, y + 34 * s, 0.10, LIGHT))
    return b


def ding(x, y, s=1.0):
    b = [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 34 * s, y - 8 * s, x - 30 * s, y + 32 * s, x, y + 36 * s,
            x + 30 * s, y + 32 * s, x + 34 * s, y - 8 * s), 0.26),
         line(x - 34 * s, y - 8 * s, x + 34 * s, y - 8 * s, 0.20),
         line(x - 16 * s, y + 36 * s, x - 16 * s, y + 54 * s, 0.20),
         line(x + 16 * s, y + 36 * s, x + 16 * s, y + 54 * s, 0.20),
         line(x, y + 38 * s, x, y + 56 * s, 0.20),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 34 * s, y - 8 * s, x - 40 * s, y + 2 * s, x - 32 * s, y + 8 * s), 0.16),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x + 34 * s, y - 8 * s, x + 40 * s, y + 2 * s, x + 32 * s, y + 8 * s), 0.16)]
    for i in range(3):
        b.append(p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                   (x - 16 * s + i * 16 * s, y - 14 * s, x - 24 * s + i * 16 * s, y - 34 * s,
                    x - 14 * s + i * 16 * s, y - 48 * s), 0.10, LIGHT))
    return b


def stripped_mulberry(x, y, s=1.0):
    b = [line(x, y + 58 * s, x, y - 44 * s, 0.30, DARK),
         line(x, y - 20 * s, x - 38 * s, y - 52 * s, 0.22),
         line(x, y - 32 * s, x + 36 * s, y - 62 * s, 0.22),
         line(x, y - 8 * s, x + 44 * s, y - 28 * s, 0.20),
         line(x, y + 6 * s, x - 46 * s, y - 12 * s, 0.20),
         line(x - 38 * s, y - 52 * s, x - 50 * s, y - 66 * s, 0.12, LIGHT),
         line(x + 36 * s, y - 62 * s, x + 46 * s, y - 74 * s, 0.12, LIGHT)]
    for i in range(3):
        b.append(p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                   (x - 44 * s + i * 30 * s, y + 44 * s, x - 38 * s + i * 30 * s, y + 34 * s,
                    x - 30 * s + i * 30 * s, y + 42 * s, x - 30 * s + i * 30 * s, y + 50 * s,
                    x - 44 * s + i * 30 * s, y + 44 * s), 0.12, LIGHT))
    b.append(line(x - 54 * s, y + 58 * s, x + 54 * s, y + 58 * s, 0.12, LIGHT))
    return b


def valley(x, y, s=1.0):
    b = [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 70 * s, y + 40 * s, x - 34 * s, y - 10 * s, x - 4 * s, y + 34 * s), 0.24),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
           (x - 4 * s, y + 34 * s, x + 28 * s, y - 8 * s, x + 68 * s, y + 40 * s), 0.24),
         line(x - 58 * s, y + 44 * s, x + 58 * s, y + 44 * s, 0.14, LIGHT)]
    return b


def fig255a():
    return mfig("荡　荡荡·掊克·蜩螗", "荡荡上帝，下民之辟",
                [(lambda x, y: cloud(x - 30, y - 56, 0.54) + cloud(x + 24, y - 44, 0.42) +
                  person(x, y + 50, 96, 28) + L(x - 60, y + 58, x + 60, y + 58, 0.12, LIGHT), "荡荡上帝"),
                 (lambda x, y: granary2(x - 24, y + 6, 0.58) + basket(x + 48, y + 34, 0.46) +
                  basket(x + 50, y + 54, 0.40) + grain(x + 54, y - 8, 0.38), "曾是掊克"),
                 (lambda x, y: cicada(x - 34, y + 2, 0.92) + ding(x + 34, y + 16, 0.68) +
                  food_bowl(x + 54, y + 46, 0.34), "如蜩如螗")],
                "图一 · 荡　荡荡上帝，下民之辟", "荡荡上帝，下民之辟。", "二百五十五")


def fig255b():
    return bfig("荡　荡荡·匪谌·殷鉴", "本实先拨，枝叶未有害",
                [("荡荡", "法度废坏，君不像君；威令越暴，命令越邪", "废"),
                 ("匪谌", "天生烝民，其命无常；靡不有初，鲜克有终", "终"),
                 ("殷鉴", "殷鉴不远，在夏后之世；镜子先照自己", "鉴")],
                "根断在前，倒仆在后。", "二百五十五")


def fig256a():
    return mfig("抑　威仪·白圭·屋漏", "抑抑威仪，维德之隅",
                [(lambda x, y: person(x - 2, y + 54, 92, 28) +
                  [line(x + 42, y - 52, x + 42, y + 48, 0.22), line(x + 42, y + 48, x + 84, y + 48, 0.22)], "抑抑威仪"),
                 (lambda x, y: zhang(x, y + 10, 0.92) + [circ(x + 2, y - 2, 3.2, 0.20, INK), line(x - 22, y + 26, x + 22, y + 26, 0.08, LIGHT)], "白圭之玷"),
                 (lambda x, y: house(x - 6, y + 12, 0.78) + L(x - 56, y + 44, x + 52, y + 44, 0.12, LIGHT) +
                  [line(x - 10, y - 4, x - 10, y + 16, 0.10, LIGHT), line(x + 4, y - 4, x + 4, y + 22, 0.10, LIGHT), line(x + 18, y - 4, x + 18, y + 12, 0.10, LIGHT)], "尚不愧于屋漏")],
                "图一 · 抑　抑抑威仪，维德之隅", "抑抑威仪，维德之隅。", "二百五十六")


def fig256b():
    return bfig("抑　威仪·言玷·屋漏", "白圭可磨，话玷不可为",
                [("威仪", "威仪是德的廉角；角一歪，德就露馅", "隅"),
                 ("言玷", "玉缺可磨，话缺不可磨；话比玉硬", "言"),
                 ("屋漏", "人前易，独处难；屋漏不愧，才算真", "独")],
                "话一出口，就追不回。", "二百五十六")


def fig257a():
    return mfig("桑柔　桑尽·四牡·大风", "捋采其刘，瘼此下民",
                [(lambda x, y: stripped_mulberry(x - 6, y + 4, 0.86) + basket(x + 52, y + 38, 0.42), "捋采其刘"),
                 (lambda x, y: [horse_head(x - 58 + i * 31, y + 10, 0.40) for i in range(4)] +
                  flag(x - 66, y + 40, 0.38) + flag(x + 64, y + 38, 0.36), "四牡骙骙"),
                 (lambda x, y: valley(x, y + 12, 0.92) + wind(x + 4, y - 6, 0.68), "大风有隧")],
                "图一 · 桑柔　捋采其刘，瘼此下民", "捋采其刘，瘼此下民。", "二百五十七")


def fig257b():
    return bfig("桑柔　厉阶·执热·贪人", "谁生厉阶，至今为梗",
                [("厉阶", "祸有阶，病有根；不问天，问谁开的头", "阶"),
                 ("执热", "握着热物，必洗手；国已烫手，洗是唯一的路", "濯"),
                 ("贪人", "风有隧，贪有路；败的不是一人，是一类", "类")],
                "进退维谷，是两条路都通向谷。", "二百五十七")


FIGS = [
    ("sj255a-dang", fig255a), ("sj255b-yin-jian", fig255b),
    ("sj256a-yi-wei", fig256a), ("sj256b-yan-dian", fig256b),
    ("sj257a-sang-rou", fig257a), ("sj257b-li-jie", fig257b),
]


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
