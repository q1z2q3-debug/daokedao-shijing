# -*- coding: utf-8 -*-
"""SJ301 那二图：图一鞉鼓、管声、磬声；图二奏假、绥成、执事有恪。760×540，白描不填面。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                              PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                              ZPAPER, ZINK, ZMID, drum, person, cloud)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "商 颂 · 那 之 什"
_base.BANNER = BANNER


def pipes(x, y, s=1.0):
    """管：三根排箫之管，长短有序，下端齐。y 为管底。"""
    b = []
    for kk in range(3):
        w = (10 - kk * 1.5) * s
        h = (44 + kk * 14) * s
        cx = x + (-14 + kk * 14) * s
        b += [line(cx - w, y, cx - w, y - h, 0.16, DARK),
              line(cx + w, y, cx + w, y - h, 0.16, DARK),
              p(f"M {cx-w} {y-h} Q {cx} {y-h-7*s} {cx+w} {y-h}", 0.10, DARK)]
    b += [line(x - 22 * s, y, x + 22 * s, y, 0.12, DARK),
          line(x - 18 * s, y + 8 * s, x + 18 * s, y + 8 * s, 0.06, LIGHT)]
    return b


def chime(x, y, s=1.0):
    """磬：折尺形石片、穿孔、悬绳、木架。y 为架底。"""
    top = y - 96 * s
    b = [line(x - 34 * s, y, x - 34 * s, top, 0.18, DARK),
         line(x + 34 * s, y, x + 34 * s, top, 0.18, DARK),
         line(x - 44 * s, top, x + 44 * s, top, 0.18, DARK),
         line(x - 14 * s, top, x - 12 * s, top + 30 * s, 0.08, LIGHT),
         line(x + 14 * s, top, x + 12 * s, top + 30 * s, 0.08, LIGHT),
         p(f"M {x-22*s} {top+30*s} L {x+6*s} {top+30*s} L {x+30*s} {top+54*s} "
           f"M {x-22*s} {top+40*s} L {x+4*s} {top+40*s} L {x+26*s} {top+62*s} "
           f"L {x+30*s} {top+54*s} L {x+6*s} {top+30*s} L {x-22*s} {top+30*s} "
           f"L {x-24*s} {top+40*s} L {x-22*s} {top+40*s} Z", 0.15, DARK),
         circ(x - 14 * s, top + 34 * s, 2.0 * s, 0.09, DARK),
         circ(x + 14 * s, top + 34 * s, 2.0 * s, 0.09, DARK),
         line(x - 30 * s, y - 20 * s, x + 30 * s, y - 20 * s, 0.05, LIGHT)]
    return b


def fig301a():
    return mfig("那　鞉鼓·管声·磬声", "奏鼓简简，衎我烈祖",
                [(lambda x, y: [line(x - 80, y + 46, x + 80, y + 46, 0.12, LIGHT)] +
                  drum(x, y + 6, 1.10), "置我鞉鼓"),
                 (lambda x, y: [line(x - 80, y + 46, x + 80, y + 46, 0.10, LIGHT)] +
                  pipes(x - 26, y + 46, 0.96) + pipes(x + 30, y + 46, 0.88), "嘒嘒管声"),
                 (lambda x, y: [line(x - 80, y + 46, x + 80, y + 46, 0.10, LIGHT)] +
                  chime(x, y + 46, 1.0), "依我磬声")],
                "图一 · 那　奏鼓简简，衎我烈祖", "既和且平，依我磬声。", "三百〇一")


def fig301b():
    return bfig("那　奏假·绥成·执事有恪", "温恭朝夕，执事有恪",
                [("奏假", "主祭者上达；声音要有人替它走", "假"),
                 ("绥成", "安我所想而成；成了才算祭", "成"),
                 ("有恪", "礼乐废坏，坏的是这一句；捡回来，捡的也是这一句", "恪")],
                "捡回来的不是声音，是每天早晚都恭着的那点习惯。", "三百〇一")


FIGS = [("sj301a-tao-gu", fig301a), ("sj301b-zhi-shi", fig301b)]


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
