# -*- coding: utf-8 -*-
"""SJ294 桓二图：图一绥邦、丰年、定家；图二绥邦、保士、定家。760×540，白描不填面。"""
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
BANNER = "周 颂 · 闵 予 小 子 之 什"
_base.BANNER = BANNER


def city(x, y, s=1.0, w=42, h=44):
    """城：版筑城墙、垛口、门洞。y 为墙脚。"""
    b = [p(f"M {x-w*s} {y} L {x-w*s} {y-h*s} L {x+w*s} {y-h*s} L {x+w*s} {y} Z", 0.12, DARK),
         p(f"M {x-12*s} {y} L {x-12*s} {y-22*s} Q {x} {y-30*s} {x+12*s} {y-22*s} L {x+12*s} {y} Z", 0.08, DARK)]
    for k in range(-2, 3):
        xx = x + k * 16 * s
        b.append(p(f"M {xx-6*s} {y-h*s} L {xx-6*s} {y-h*s-10*s} L {xx+6*s} {y-h*s-10*s} L {xx+6*s} {y-h*s}", 0.07, DARK))
    return b


def stem(x, y, s=1.0, h=1.0):
    b = [line(x, y, x + 2 * s, y - 56 * s * h, 0.09, DARK)]
    for k in range(2):
        b.append(p(f"M {x+2*s} {y-(30+k*10)*s*h} Q {x-14*s} {y-(38+k*10)*s*h} {x-22*s} {y-(50+k*10)*s*h}", 0.05, LIGHT))
    b.append(p(f"M {x+2*s} {y-56*s*h} Q {x-7*s} {y-74*s*h} {x+2*s} {y-94*s*h} "
               f"Q {x+10*s} {y-74*s*h} {x+2*s} {y-56*s*h} Z", 0.10, DARK))
    for k in range(5):
        b.append(line(x - 2 * s, y - (60 + k * 7) * s * h, x + 7 * s, y - (60 + k * 7) * s * h, 0.04, LIGHT))
    for k in (-2, -1, 0, 1, 2):
        b.append(line(x + 2 * s + k * 3 * s, y - 94 * s * h, x + 2 * s + k * 7 * s, y - 108 * s * h, 0.04, LIGHT))
    return b


def house(x, y, s=1.0):
    """家：人字顶、门框、户。y 为地面。"""
    return [p(f"M {x-46*s} {y-52*s} L {x} {y-86*s} L {x+46*s} {y-52*s}", 0.13, DARK),
            p(f"M {x-40*s} {y-52*s} L {x-40*s} {y} L {x+40*s} {y} L {x+40*s} {y-52*s}", 0.10, DARK),
            p(f"M {x-13*s} {y} L {x-13*s} {y-34*s} L {x+13*s} {y-34*s} L {x+13*s} {y} Z", 0.09, DARK),
            line(x, y - 34 * s, x, y, 0.05, LIGHT),
            line(x - 40 * s, y - 20 * s, x - 16 * s, y - 20 * s, 0.04, LIGHT)]


def fig294a():
    return mfig("桓　绥邦·丰年·定家", "绥万邦，娄丰年",
                [(lambda x, y: [line(x - 78, y + 40, x + 78, y + 40, 0.12, DARK)] +
                  city(x - 34, y + 36, 0.86, 34, 40) + city(x + 36, y + 36, 0.74, 28, 34), "绥万邦"),
                 (lambda x, y: [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)] +
                  stem(x - 26, y + 40, 1.0, 0.94) + stem(x + 18, y + 40, 1.0, 1.0), "娄丰年"),
                 (lambda x, y: [line(x - 70, y + 40, x + 70, y + 40, 0.10, LIGHT)] +
                  house(x, y + 40, 1.05), "克定厥家")],
                "图一 · 桓　绥万邦，娄丰年", "绥万邦，娄丰年。", "二百九十四")


def fig294b():
    return bfig("桓　绥邦·保士·定家", "桓桓武王，保有厥士",
                [("绥邦", "安得广才叫武；万邦不是打服的，是安下来的", "邦"),
                 ("保士", "地可以再打，人打没了就没了；威不是凶", "士"),
                 ("定家", "家定天下才定；代不是抢，是承", "家")],
                "武不是打天下，是把天下安定下来。", "二百九十四")


FIGS = [("sj294a-huan-wu", fig294a), ("sj294b-ding-jia", fig294b)]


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
