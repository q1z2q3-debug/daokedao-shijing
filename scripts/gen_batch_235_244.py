# -*- coding: utf-8 -*-
"""SJ235–SJ244 大雅文王之什十篇二十图：图一名物，图二义理。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_batch_221_230 as _base
from gen_batch_231_234 import bfig4
from gen_batch_221_230 import (mfig, bfig, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, tree, bird, wine, deer, horse_head,
                               water, cart, cloud, fence, drum, person,
                               gui, pine, field, fish, vine)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 文 王 之 什"
_base.BANNER = BANNER


def stroke(d, w=0.24, c=DARK):
    return p(d, w, c)


def poly(pts, w=0.24, c=DARK):
    return stroke("M " + " L ".join("%.1f %.1f" % q for q in pts) + " Z", w, c)


def stars(x, y, s=1.0, n=3, spread=34):
    b = []
    for i in range(n):
        px = x + (i - (n - 1) / 2) * spread * s
        py = y + (8 if i % 2 else -8) * s
        b += [circ(px, py, 3.4 * s, 0.16, DARK),
              line(px - 7 * s, py, px + 7 * s, py, 0.09, LIGHT),
              line(px, py - 7 * s, px, py + 7 * s, 0.09, LIGHT)]
    b.append(line(x - 56 * s, y + 34 * s, x + 56 * s, y + 34 * s, 0.14, LIGHT))
    return b


def sunmoon(x, y, s=1.0):
    b = [circ(x - 30 * s, y - 10 * s, 18 * s, 0.24, DARK)]
    for k in range(8):
        a = k * math.pi / 4
        b.append(line(x - 30 * s + 22 * s * math.cos(a), y - 10 * s + 22 * s * math.sin(a),
                      x - 30 * s + 30 * s * math.cos(a), y - 10 * s + 30 * s * math.sin(a), 0.10, LIGHT))
    b += [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                 (x + 18 * s, y - 24 * s, x + 40 * s, y - 22 * s, x + 38 * s, y - 2 * s,
                  x + 36 * s, y + 18 * s, x + 14 * s, y + 22 * s), 0.24),
          stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                 (x + 30 * s, y - 20 * s, x + 34 * s, y - 2 * s, x + 26 * s, y + 16 * s), 0.10, LIGHT)]
    return b


def city(x, y, s=1.0, w=100, h=54):
    """城墙：城楼、垛口、门洞。"""
    left, right = x - w * s / 2, x + w * s / 2
    base = y + 38 * s
    top = base - h * s
    b = [line(left, base, right, base, 0.28, DARK),
         line(left, base, left, top, 0.24, DARK),
         line(right, base, right, top, 0.24, DARK)]
    for i in range(5):
        a = left + i * (w * s / 4)
        b.append(line(a, top, a, top - 10 * s, 0.18, DARK))
    b += [line(left, top, right, top, 0.24, DARK),
          stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                 (x - 22 * s, base, x - 22 * s, base - 26 * s, x + 22 * s, base - 26 * s,
                  x + 22 * s, base + 0 * s), 0.22),
          stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                 (x - 22 * s, base - 26 * s, x, base - 42 * s, x + 22 * s, base - 26 * s), 0.18)]
    for dx in (-8, 0, 8):
        b.append(line(x + dx * s, base - 24 * s, x + dx * s, base - 2 * s, 0.08, LIGHT))
    return b


def gate(x, y, s=1.0):
    b = [line(x - 34 * s, y + 32 * s, x - 34 * s, y - 18 * s, 0.24, DARK),
         line(x + 34 * s, y + 32 * s, x + 34 * s, y - 18 * s, 0.24, DARK),
         line(x - 44 * s, y - 18 * s, x + 44 * s, y - 18 * s, 0.24, DARK),
         line(x - 30 * s, y - 24 * s, x + 30 * s, y - 24 * s, 0.18, DARK),
         line(x - 34 * s, y + 32 * s, x + 34 * s, y + 32 * s, 0.16, LIGHT)]
    for dx in (-20, -10, 0, 10, 20):
        b.append(line(x + dx * s, y - 16 * s, x + dx * s, y + 30 * s, 0.10, LIGHT))
    return b


def altar(x, y, s=1.0):
    b = [line(x - 34 * s, y + 34 * s, x + 34 * s, y + 34 * s, 0.24, DARK),
         line(x - 26 * s, y + 34 * s, x - 26 * s, y + 10 * s, 0.20, DARK),
         line(x + 26 * s, y + 34 * s, x + 26 * s, y + 10 * s, 0.20, DARK),
         line(x - 26 * s, y + 10 * s, x + 26 * s, y + 10 * s, 0.22, DARK),
         line(x - 18 * s, y + 10 * s, x - 18 * s, y - 10 * s, 0.18, DARK),
         line(x + 18 * s, y + 10 * s, x + 18 * s, y - 10 * s, 0.18, DARK),
         line(x - 18 * s, y - 10 * s, x + 18 * s, y - 10 * s, 0.20, DARK),
         line(x - 6 * s, y - 10 * s, x - 6 * s, y - 26 * s, 0.14, DARK),
         line(x + 6 * s, y - 10 * s, x + 6 * s, y - 26 * s, 0.14, DARK),
         line(x - 12 * s, y - 26 * s, x + 12 * s, y - 26 * s, 0.14, DARK)]
    for i in range(3):
        b.append(line(x - 30 * s + i * 20 * s, y + 34 * s, x - 22 * s + i * 20 * s, y + 18 * s, 0.08, LIGHT))
    return b


def zhang(x, y, s=1.0):
    """璋：半圭，上锐下方，旁出牙。"""
    b = [poly([(x - 20 * s, y + 34 * s), (x - 20 * s, y - 8 * s),
               (x, y - 40 * s), (x + 20 * s, y - 8 * s), (x + 20 * s, y + 34 * s)], 0.26),
         line(x, y - 36 * s, x, y + 30 * s, 0.08, LIGHT),
         line(x - 20 * s, y + 12 * s, x - 34 * s, y + 4 * s, 0.16, DARK),
         line(x + 20 * s, y + 12 * s, x + 34 * s, y + 4 * s, 0.16, DARK),
         line(x - 18 * s, y + 30 * s, x + 18 * s, y + 30 * s, 0.10, LIGHT)]
    return b


def zhan(x, y, s=1.0):
    """玉瓒：圭柄 + 瓒勺，黄流在中。"""
    b = [poly([(x - 28 * s, y - 8 * s), (x - 20 * s, y + 8 * s), (x + 20 * s, y + 8 * s),
               (x + 28 * s, y - 8 * s), (x + 18 * s, y - 22 * s), (x - 18 * s, y - 22 * s)], 0.24),
         line(x - 22 * s, y - 8 * s, x + 22 * s, y - 8 * s, 0.12, LIGHT),
         line(x, y + 8 * s, x, y + 40 * s, 0.24, DARK),
         line(x - 12 * s, y + 40 * s, x + 12 * s, y + 40 * s, 0.16, DARK),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 8 * s, y - 16 * s, x - 2 * s, y - 4 * s, x + 8 * s, y - 12 * s,
                 x + 6 * s, y - 2 * s, x - 6 * s, y - 4 * s), 0.14, GOLD)]
    return b


def boat(x, y, s=1.0, sail=False):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 44 * s, y, x - 20 * s, y + 16 * s, x, y + 16 * s,
                 x + 24 * s, y + 16 * s, x + 44 * s, y), 0.24),
         line(x - 44 * s, y, x + 44 * s, y, 0.16, DARK),
         line(x - 8 * s, y - 2 * s, x - 8 * s, y - 22 * s, 0.16, DARK),
         line(x - 8 * s, y - 22 * s, x + 30 * s, y - 18 * s, 0.14, DARK)]
    if sail:
        b += [line(x + 4 * s, y - 2 * s, x + 4 * s, y - 46 * s, 0.18, DARK),
              stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
                     (x + 8 * s, y - 42 * s, x + 38 * s, y - 6 * s, x + 8 * s, y - 6 * s), 0.16)]
    for k in range(3):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x - 34 * s + k * 30 * s, y + 22 * s, x - 20 * s + k * 30 * s, y + 30 * s,
                         x - 6 * s + k * 30 * s, y + 22 * s), 0.10, LIGHT))
    return b


def bridge(x, y, s=1.0):
    b = [line(x - 64 * s, y - 8 * s, x + 64 * s, y - 8 * s, 0.24, DARK),
         line(x - 64 * s, y - 8 * s, x - 64 * s, y + 28 * s, 0.16, DARK),
         line(x + 64 * s, y - 8 * s, x + 64 * s, y + 28 * s, 0.16, DARK)]
    for k in range(4):
        bx = x - 48 * s + k * 32 * s
        b += [boat(bx, y + 14 * s, 0.34),
              line(bx, y - 8 * s, bx, y + 14 * s, 0.12, LIGHT)]
    for k in range(5):
        b.append(line(x - 56 * s + k * 28 * s, y - 8 * s, x - 56 * s + k * 28 * s, y - 22 * s, 0.12, DARK))
    b.append(line(x - 56 * s, y - 22 * s, x + 56 * s, y - 22 * s, 0.20, DARK))
    return b


def cave(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 50 * s, y + 34 * s, x - 44 * s, y - 22 * s, x, y - 44 * s,
                 x + 44 * s, y - 22 * s, x + 50 * s, y + 34 * s), 0.28),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 22 * s, y + 34 * s, x - 18 * s, y - 4 * s, x, y - 14 * s,
                 x + 18 * s, y - 4 * s, x + 22 * s, y + 34 * s), 0.14, LIGHT),
         line(x - 50 * s, y + 34 * s, x + 50 * s, y + 34 * s, 0.18, DARK),
         line(x - 36 * s, y + 4 * s, x - 20 * s, y - 10 * s, 0.08, LIGHT),
         line(x + 8 * s, y - 18 * s, x + 30 * s, y + 10 * s, 0.08, LIGHT)]
    return b


def woodpile(x, y, s=1.0):
    b = []
    for k in range(3):
        yy = y + 18 * s - k * 14 * s
        b += [line(x - 40 * s, yy, x + 40 * s, yy, 0.18, DARK),
              circ(x - 36 * s, yy - 4 * s, 6 * s, 0.12, LIGHT),
              circ(x + 36 * s, yy - 4 * s, 6 * s, 0.12, LIGHT)]
    for k in range(4):
        b.append(line(x - 30 * s + k * 20 * s, y + 18 * s, x - 20 * s + k * 20 * s, y - 20 * s, 0.10, LIGHT))
    return b


def bell(x, y, s=1.0):
    b = [stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                (x - 26 * s, y + 30 * s, x - 20 * s, y - 18 * s, x - 10 * s, y - 30 * s,
                 x + 10 * s, y - 30 * s, x + 20 * s, y - 18 * s), 0.26),
         stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                (x + 20 * s, y - 18 * s, x + 26 * s, y + 30 * s, x + 14 * s, y + 30 * s,
                 x + 18 * s, y + 10 * s), 0.24),
         line(x - 12 * s, y - 30 * s, x + 12 * s, y - 30 * s, 0.16, DARK),
         line(x, y - 42 * s, x, y - 30 * s, 0.14, DARK),
         line(x - 22 * s, y + 30 * s, x + 22 * s, y + 30 * s, 0.18, DARK)]
    for k in range(2):
        b.append(line(x - 14 * s, y - 6 * s + k * 14 * s, x + 10 * s, y - 6 * s + k * 14 * s, 0.08, LIGHT))
    return b


def turtle(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                (x - 38 * s, y + 8 * s, x - 28 * s, y - 22 * s, x, y - 28 * s,
                 x + 30 * s, y - 18 * s, x + 38 * s, y + 8 * s), 0.26),
         circ(x + 44 * s, y - 2 * s, 10 * s, 0.18, DARK),
         line(x + 54 * s, y + 2 * s, x + 58 * s, y + 2 * s, 0.08, LIGHT),
         line(x - 26 * s, y + 8 * s, x - 40 * s, y + 20 * s, 0.14, DARK),
         line(x + 26 * s, y + 8 * s, x + 40 * s, y + 20 * s, 0.14, DARK)]
    for k in range(3):
        b.append(line(x - 20 * s + k * 14 * s, y - 18 * s, x - 12 * s + k * 14 * s, y + 6 * s, 0.08, LIGHT))
    b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                    (x - 18 * s, y - 2 * s, x, y - 16 * s, x + 18 * s, y - 2 * s), 0.10, LIGHT))
    return b


def path(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 54 * s, y + 26 * s, x - 18 * s, y - 10 * s, x + 6 * s, y + 4 * s,
                 x + 30 * s, y - 24 * s, x + 54 * s, y - 12 * s), 0.24)]
    for px, py in ((-36, 18), (-14, 6), (6, 4), (24, -8), (42, -14)):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x + px * s - 5 * s, y + py * s, x + px * s, y + (py - 8) * s,
                         x + px * s + 5 * s, y + py * s), 0.12, LIGHT))
    return b


def siege(x, y, s=1.0):
    """临冲：下有轮，上有屋，前梯倚城。"""
    b = [line(x - 34 * s, y + 30 * s, x - 22 * s, y - 34 * s, 0.24, DARK),
         line(x - 2 * s, y + 30 * s, x + 12 * s, y - 34 * s, 0.24, DARK),
         line(x - 22 * s, y - 34 * s, x + 12 * s, y - 34 * s, 0.24, DARK),
         line(x - 30 * s, y + 30 * s, x + 8 * s, y + 30 * s, 0.20, DARK),
         circ(x - 22 * s, y + 38 * s, 6 * s, 0.16, DARK),
         circ(x + 2 * s, y + 38 * s, 6 * s, 0.16, DARK),
         line(x + 12 * s, y - 24 * s, x + 46 * s, y - 8 * s, 0.18, DARK)]
    for k in range(4):
        b.append(line(x + 14 * s + k * 8 * s, y - 22 * s, x + 46 * s - k * 2 * s, y - 8 * s, 0.08, LIGHT))
    return b


def fig235a():
    return mfig("文王　天·旧邦·圭瓒", "文王在上，于昭于天",
                [(lambda x, y: stars(x, y - 12, 1.05, 3, 42) + cloud(x - 30, y + 28, 0.78) + cloud(x + 34, y + 36, 0.55), "于昭于天"),
                 (lambda x, y: city(x, y + 4, 1.12, 118, 56) + tree(x - 62, y + 22, 0.44) + tree(x + 62, y + 24, 0.42), "周虽旧邦"),
                 (lambda x, y: wine(x - 4, y + 12, 1.18) + gui(x + 40, y + 22, 0.62), "圭瓒祼将")],
                "图一 · 文王　文王在上，于昭于天", "文王在上，于昭于天。", "二百三十五")


def fig235b():
    return bfig("文王　旧邦·维新·仪刑", "天命以德为质",
                [("旧邦", "周虽旧邦，其命维新；旧是地，新是命", "旧"),
                 ("殷士", "天命靡常，殷士祼将于京；亡国之孙是活证", "常"),
                 ("仪刑", "上天无声无臭，仪刑文王；法其敬、勤、不已", "法")],
                "天看不见，文王看得见。", "二百三十五")


def fig236a():
    return mfig("大明　日月·舟梁·车马", "天监在下，有命既集",
                [(lambda x, y: sunmoon(x, y - 4, 1.12) + stars(x + 10, y + 30, 0.55, 3, 30), "明明在下"),
                 (lambda x, y: bridge(x, y + 8, 1.12) + water(x, y + 32, 126, 0.52), "造舟为梁"),
                 (lambda x, y: cart(x + 12, y + 24, 0.66) + horse_head(x - 42, y + 4, 0.66) + horse_head(x - 10, y + 6, 0.62), "檀车驷騵")],
                "图一 · 大明　天监在下，有命既集", "天监在下，有命既集。", "二百三十六")


def fig236b():
    return bfig("大明　天监·命集·牧野", "从婚礼到清明",
                [("天监", "明明在下，赫赫在上；天难忱，不易维王", "监"),
                 ("命集", "文王初载，天作之合；合的是德，不是八字", "合"),
                 ("牧野", "檀车煌煌，尚父鹰扬；收在会朝清明", "明")],
                "胜而不明，仍是乱。", "二百三十六")


def fig237a():
    return mfig("绵　瓜瓞·陶穴·门社", "绵绵瓜瓞，自土沮漆",
                [(lambda x, y: vine(x - 6, y + 6, 1.05) + [circ(x - 24, y + 18, 9, 0.18, LIGHT), circ(x + 10, y + 34, 7, 0.18, LIGHT), circ(x + 34, y + 4, 6, 0.16, LIGHT)] + L(x - 56, y + 42, x + 54, y + 42, 0.18, LIGHT), "绵绵瓜瓞"),
                 (lambda x, y: cave(x, y + 6, 1.12) + cave(x + 40, y + 12, 0.55), "陶复陶穴"),
                 (lambda x, y: gate(x - 26, y + 2, 0.92) + altar(x + 36, y - 2, 0.78) + pine(x - 58, y + 14, 0.36), "皐门·冢土")],
                "图一 · 绵　绵绵瓜瓞，自土沮漆", "绵绵瓜瓞，自土沮漆。", "二百三十七")


def fig237b():
    return bfig4("绵　居·田·庙·社", "由穴居到立国",
                 [("居", "陶复陶穴，未有家室；先能住，才谈礼", "穴"),
                  ("田", "乃疆乃理，乃宣乃亩；先分地，后分人", "亩"),
                  ("庙", "缩版以载，作庙翼翼；礼先于身", "庙"),
                  ("社", "皐门、应门、冢土；门分内外，社聚众心", "社")],
                 "最后不是城墙，是疏附、先后、奔奏、御侮。", "二百三十七")


def fig238a():
    return mfig("棫朴　棫木·璋·泾舟", "芃芃棫朴，薪之槱之",
                [(lambda x, y: tree(x - 18, y + 12, 0.86) + tree(x + 34, y + 20, 0.62) + woodpile(x, y + 34, 0.78), "棫朴薪槱"),
                 (lambda x, y: zhang(x, y + 0, 1.25) + gui(x - 44, y + 22, 0.62), "奉璋峨峨"),
                 (lambda x, y: boat(x, y + 12, 1.10, True) + water(x, y + 38, 112, 0.48), "泾舟烝徒")],
                "图一 · 棫朴　芃芃棫朴，薪之槱之", "芃芃棫朴，薪之槱之。", "二百三十八")


def fig238b():
    return bfig("棫朴　取·用·成", "文王能官人",
                [("取", "棫朴为薪，小材可用；不弃小木，才有多士", "薪"),
                 ("用", "奉璋峨峨，髦士攸宜；位称其才，礼才成", "璋"),
                 ("成", "追琢其章，金玉其相；先成人，后成国", "琢")],
                "官人不是给官，是因材成器。", "二百三十八")


def fig239a():
    return mfig("旱麓　山榛·玉瓒·鸢鱼", "瞻彼旱麓，榛楛济济",
                [(lambda x, y: mountain(x - 26, y + 22, 0.78) + pine(x + 24, y + 6, 0.62) + pine(x + 54, y + 16, 0.44), "榛楛济济"),
                 (lambda x, y: zhan(x, y + 0, 1.28) + gui(x + 40, y + 26, 0.44), "玉瓒黄流"),
                 (lambda x, y: bird(x - 28, y - 36, 0.72) + fish(x + 24, y + 30, 0.92) + water(x, y + 46, 104, 0.42), "鸢飞鱼跃")],
                "图一 · 旱麓　瞻彼旱麓，榛楛济济", "瞻彼旱麓，榛楛济济。", "二百三十九")


def fig239b():
    return bfig("旱麓　岂弟·福禄·不回", "福禄自德来",
                [("岂弟", "和乐平易，是福的入口；心不平，福接不住", "乐"),
                 ("福禄", "玉瓒黄流，清酒骍牡；器不虚设，福不虚来", "福"),
                 ("不回", "葛藟施条枚，求福不走邪；走邪求来的不是福", "正")],
                "福可以求，邪不可走。", "二百三十九")


def fig240a():
    return mfig("思齐　母·妇·嗣", "思齐大任，文王之母",
                [(lambda x, y: person(x - 26, y + 54, 118, 34) + person(x + 28, y + 54, 62, 20) + L(x - 58, y + 54, x + 58, y + 54, 0.16, LIGHT), "大任之母"),
                 (lambda x, y: person(x - 30, y + 54, 120, 36) + gate(x + 34, y + 20, 0.56) + altar(x + 34, y + 40, 0.34), "周姜之妇"),
                 (lambda x, y: person(x - 28, y + 54, 118, 34) + person(x + 24, y + 54, 64, 22) + circ(x + 44, y - 30, 9, 0.16, GOLD), "大姒嗣音")],
                "图一 · 思齐　思齐大任，文王之母", "思齐大任，文王之母。", "二百四十")


def fig240b():
    return bfig("思齐　宫·庙·家邦", "圣在齐家",
                [("宫", "雝雝在宫，和；在宫和，在庙才敬", "和"),
                 ("庙", "肃肃在庙，敬；人前敬，人后也敬", "敬"),
                 ("家邦", "刑于寡妻，至于兄弟，以御于家邦", "法")],
                "先把自己做成法，妻才可法。", "二百四十")


def fig241a():
    return mfig("皇矣　岐山·密阮·崇墉", "帝省其山，柞棫斯拔",
                [(lambda x, y: mountain(x - 24, y + 22, 0.78) + pine(x + 24, y + 2, 0.62) + pine(x + 54, y + 14, 0.46), "柞棫松柏"),
                 (lambda x, y: city(x - 34, y + 12, 0.78, 76, 46) + city(x + 30, y + 14, 0.72, 70, 42) + L(x - 66, y + 52, x + 66, y + 52, 0.16, LIGHT), "密·阮·共"),
                 (lambda x, y: city(x + 24, y + 20, 1.02, 100, 56) + siege(x - 52, y - 4, 0.86), "崇墉临冲")],
                "图一 · 皇矣　帝省其山，柞棫斯拔", "帝省其山，柞棫斯拔。", "二百四十一")


def fig241b():
    return bfig("皇矣　天监·世德·伐崇", "天命通过世德落地",
                [("天监", "监视四方，求民之莫；二国不获，才西顾", "监"),
                 ("世德", "大伯王季，因心则友；德一代接一代", "德"),
                 ("伐崇", "不大声以色，不长夏以革；武之前先有不武", "武")],
                "打得四方都怕，不叫成功。", "二百四十一")


def fig242a():
    return mfig("灵台　台·鹿鸟·钟鼓", "经始灵台，经之营之",
                [(lambda x, y: gate(x, y + 4, 1.02) + L(x - 56, y + 44, x + 56, y + 44, 0.20, DARK) + L(x - 42, y + 58, x + 42, y + 58, 0.14, LIGHT), "经始灵台"),
                 (lambda x, y: deer(x - 32, y + 12, 0.86) + bird(x + 32, y - 26, 0.66) + L(x - 58, y + 42, x + 58, y + 42, 0.14, LIGHT), "麀鹿白鸟"),
                 (lambda x, y: drum(x - 30, y + 2, 0.82) + bell(x + 32, y + 2, 0.86), "贲鼓维镛")],
                "图一 · 灵台　经始灵台，经之营之", "经始灵台，经之营之。", "二百四十二")


def fig242b():
    return bfig("灵台　民攻·子来·辟廱", "民乐其有灵德",
                [("民攻", "庶民攻之，不日成之；快不是王催的", "攻"),
                 ("子来", "经始勿亟，庶民子来；王不急，民如子", "来"),
                 ("辟廱", "于论鼓钟，于乐辟廱；京城先立学", "学")],
                "只修台，不修学，台就空。", "二百四十二")


def fig243a():
    return mfig("下武　三后·镐京·祖武", "三后在天，王配于京",
                [(lambda x, y: stars(x, y - 18, 1.10, 3, 48) + altar(x, y + 30, 0.72) + L(x - 56, y + 60, x + 56, y + 60, 0.16, LIGHT), "三后在天"),
                 (lambda x, y: city(x, y + 0, 1.12, 118, 56) + person(x - 58, y + 50, 52, 16), "王配于京"),
                 (lambda x, y: path(x, y + 2, 1.16) + person(x + 26, y + 46, 54, 18), "绳其祖武")],
                "图一 · 下武　三后在天，王配于京", "三后在天，王配于京。", "二百四十三")


def fig243b():
    return bfig("下武　世德·孝思·有佐", "继文以孝",
                [("世德", "世德作求，永言配命；以德配天，不以位配", "德"),
                 ("孝思", "永言孝思，孝思维则；孝不是祭，是继迹", "孝"),
                 ("有佐", "四方来贺，不遐有佐；继德，何患无助", "佐")],
                "绳断，则祖武失。", "二百四十三")


def fig244a():
    return mfig("文王有声　丰水·丰城·辟廱", "丰水东注，维禹之绩",
                [(lambda x, y: water(x, y + 12, 138, 0.96) + water(x, y + 40, 118, 0.62), "丰水东注"),
                 (lambda x, y: city(x, y + 8, 1.08, 116, 54) + tree(x - 64, y + 30, 0.40) + tree(x + 64, y + 30, 0.40), "作邑于丰"),
                 (lambda x, y: gate(x - 26, y + 4, 0.88) + turtle(x + 38, y + 8, 0.80) + L(x - 62, y + 46, x + 62, y + 46, 0.16, LIGHT), "辟廱·考卜")],
                "图一 · 文王有声　丰水东注，维禹之绩", "丰水东注，维禹之绩。", "二百四十四")


def fig244b():
    return bfig4("文王有声　伐崇·丰·镐·诒孙", "武功之后有文教，文教之后有孙谋",
                 [("伐崇", "既伐于崇，作邑于丰；伐不是扩张，是作", "崇"),
                  ("丰", "筑城伊淢，匪棘其欲，遹追来孝", "丰"),
                  ("镐", "考卜维王，宅是镐京；龟正，武王成之", "镐"),
                  ("诒孙", "诒厥孙谋，以燕翼子；留谋，不留财", "诒")],
                 "财尽，谋不尽。", "二百四十四")


FIGS = [
    ("sj235a-wen-wang", fig235a), ("sj235b-wei-xin", fig235b),
    ("sj236a-da-ming", fig236a), ("sj236b-mu-ye", fig236b),
    ("sj237a-mian", fig237a), ("sj237b-li-guo", fig237b),
    ("sj238a-yu-pu", fig238a), ("sj238b-guan-ren", fig238b),
    ("sj239a-han-lu", fig239a), ("sj239b-qiu-fu", fig239b),
    ("sj240a-si-qi", fig240a), ("sj240b-qi-jia", fig240b),
    ("sj241a-huang-yi", fig241a), ("sj241b-fa-chong", fig241b),
    ("sj242a-ling-tai", fig242a), ("sj242b-bi-yong", fig242b),
    ("sj243a-san-hou", fig243a), ("sj243b-ji-wu", fig243b),
    ("sj244a-feng-hao", fig244a), ("sj244b-yi-sun", fig244b),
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
