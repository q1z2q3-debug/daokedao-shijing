# -*- coding: utf-8 -*-
"""SJ302 烈祖二图：图一清酤、和羹、八鸾；图二无言、丰年、溥将。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID, millet, sheaf)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "商 颂 · 那 之 什"
_base.BANNER = BANNER


def zun(x, y, s=1.0):
    """尊：喇叭口双沿、鼓腹、圈足、两扉。y 为足底。"""
    b = [p(f"M {x-28*s} {y-8*s} Q {x-36*s} {y-40*s} {x-16*s} {y-58*s} "
           f"L {x-28*s} {y-82*s} L {x+28*s} {y-82*s} L {x+16*s} {y-58*s} "
           f"Q {x+36*s} {y-40*s} {x+28*s} {y-8*s} Q {x} {y-2*s} {x-28*s} {y-8*s} Z", 0.17, DARK),
         p(f"M {x-20*s} {y-8*s} Q {x} {y-14*s} {x+20*s} {y-8*s}", 0.07, LIGHT),
         p(f"M {x-26*s} {y-74*s} L {x-30*s} {y-88*s} L {x+30*s} {y-88*s} L {x+26*s} {y-74*s}", 0.10, DARK),
         p(f"M {x-16*s} {y-58*s} Q {x} {y-64*s} {x+16*s} {y-58*s}", 0.07, LIGHT),
         line(x - 22 * s, y - 34 * s, x + 22 * s, y - 34 * s, 0.05, LIGHT),
         line(x - 24 * s, y - 12 * s, x - 24 * s, y - 2 * s, 0.08, DARK),
         line(x + 24 * s, y - 12 * s, x + 24 * s, y - 2 * s, 0.08, DARK)]
    return b


def ding(x, y, s=1.0):
    """鼎：扁腹、小耳贴腹顶、三长足。y 为足底。"""
    b = [p(f"M {x-40*s} {y-66*s} L {x-40*s} {y-40*s} Q {x-36*s} {y-26*s} {x} {y-24*s} "
           f"Q {x+36*s} {y-26*s} {x+40*s} {y-40*s} L {x+40*s} {y-66*s} "
           f"Q {x} {y-74*s} {x-40*s} {y-66*s} Z", 0.18, DARK),
         line(x - 36 * s, y - 60 * s, x + 36 * s, y - 60 * s, 0.06, LIGHT),
         p(f"M {x-26*s} {y-72*s} Q {x-26*s} {y-88*s} {x-14*s} {y-88*s} Q {x-12*s} {y-74*s} {x-14*s} {y-72*s}", 0.10, DARK),
         p(f"M {x+26*s} {y-72*s} Q {x+26*s} {y-88*s} {x+14*s} {y-88*s} Q {x+12*s} {y-74*s} {x+14*s} {y-72*s}", 0.10, DARK),
         line(x - 28 * s, y - 30 * s, x - 36 * s, y - 1 * s, 0.12, DARK),
         line(x + 28 * s, y - 30 * s, x + 36 * s, y - 1 * s, 0.12, DARK),
         line(x, y - 24 * s, x, y - 1 * s, 0.12, DARK)]
    return b


def carriage(x, y, s=1.0):
    """车：双轮、舆、辕、衡、四铃。y 为轮底。"""
    b = [circ(x - 38 * s, y - 24 * s, 21 * s, 0.18, DARK),
         circ(x + 38 * s, y - 24 * s, 21 * s, 0.18, DARK),
         p(f"M {x-50*s} {y-58*s} L {x-50*s} {y-76*s} L {x+50*s} {y-76*s} L {x+50*s} {y-58*s}", 0.16, DARK),
         line(x - 38 * s, y - 24 * s, x + 38 * s, y - 24 * s, 0.10, LIGHT),
         p(f"M {x+50*s} {y-66*s} L {x+94*s} {y-72*s}", 0.12, DARK),
         line(x + 90 * s, y - 76 * s, x + 106 * s, y - 68 * s, 0.10, DARK)]
    for kk in range(4):
        b.append(circ(x - 33 * s + kk * 22 * s, y - 86 * s, 3.2 * s, 0.10, DARK))
    return b


def fig302a():
    return mfig("烈祖　清酤·和羹·八鸾", "既载清酤，赉我思成",
                [(lambda x, y: [line(x - 78, y + 44, x + 78, y + 44, 0.12, LIGHT)] +
                  zun(x - 26, y + 44, 0.94) + zun(x + 28, y + 44, 0.82), "既载清酤"),
                 (lambda x, y: [line(x - 78, y + 40, x + 78, y + 40, 0.10, LIGHT)] +
                  ding(x, y + 40, 1.0), "亦有和羹"),
                 (lambda x, y: [line(x - 84, y + 42, x + 84, y + 42, 0.12, DARK)] +
                  carriage(x - 10, y + 42, 0.86), "八鸾鸧鸧")],
                "图一 · 烈祖　既载清酤，赉我思成", "亦有和羹，既戒既平。", "三百〇二")


def fig302b():
    return bfig("烈祖　无言·丰年·溥将", "鬷假无言，时靡有争",
                [("无言", "祭到最重处，是不说话；静不下来，东西摆得再齐也空", "言"),
                 ("丰年", "福要落地；落到年成上的福，才看得见", "年"),
                 ("溥将", "受与奉是一件事；大而奉之，才叫将", "将")],
                "全篇都在给东西，给到最盛处，忽然一句「无言」。", "三百〇二")


FIGS = [("sj302a-qing-gu", fig302a), ("sj302b-wu-yan", fig302b)]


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
