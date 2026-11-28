# -*- coding: utf-8 -*-
"""SJ231–SJ234 小雅鱼藻之什末四篇八图：图一名物，图二义理。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_batch_221_230 import (mfig, bfig, head, leaf, t, p, line, circ, L, L2, P, P2, C, R,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID,
                               mountain, water, cart, wine, cloud, bird, net, fence)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "小 雅 · 鱼 藻 之 什"



def bfig4(title, sub, rows, conclusion, zh_no):
    s = head(title, sub, zh_no, True)
    ys = (172, 230, 288, 346)
    for i, row in enumerate(rows):
        y = ys[i]
        s.append(line(44, y + 22, 716, y + 22, 0.3, ZMID))
        s.append(t(62, y, row[0], 10.4, ZINK, "start", "bold"))
        s.append(t(210, y, row[1], 10.0, ZINK, "start"))
        s.append(t(590, y, row[2], 9.2, ZMID, "start"))
    s.append(line(190, 160, 190, 372, 0.55, RED))
    s.append(line(50, 392, 710, 392, 0.35, GOLD))
    s.append(t(380, 418, conclusion, 11.2, RED, "middle", "bold", 0.6))
    s.append(t(380, 486, "图二 · 义理", 8.6, ZMID, "middle"))
    s.append('<rect x="676" y="492" width="22" height="22" fill="%s" opacity="0.13"/>' % SEAL)
    s.append(t(687, 507, "润", 8.8, SEAL, "middle"))
    return "".join(s)

def stroke(d, w=0.22, c=DARK):
    return p(d, w, c)


def poly(pts, w=0.26, c=DARK):
    return stroke("M " + " L ".join("%.1f %.1f" % q for q in pts) + " Z", w, c)


def leaf_lobe(x, y, s=1.0, ang=0):
    """一片三裂瓠叶：基部圆、两肩圆、中央浅裂、叶尖收，只描不填。"""
    ca, sa = math.cos(ang), math.sin(ang)
    def T(px, py):
        return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    p0, p1, p2, p3, p4, p5, p6, p7, p8 = (T(0, 34), T(-34, 8), T(-32, -8),
        T(-18, -14), T(-2, -2), T(12, -14), T(28, -8), T(32, 10), T(0, 34))
    d = ("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f "
         "Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z") % (
        p0 + p1 + p2 + p3 + p4 + p5 + p6 + p7 + p8)
    b = [stroke(d, 0.28)]
    b += [line(*T(0, 32), *T(0, 2), 0.12, LIGHT)]
    for px, py in ((-22, 4), (-12, 12), (14, 10), (24, 2)):
        b.append(line(*T(0, 10), *T(px, py), 0.08, LIGHT))
    b += [line(*T(0, 34), *T(-6, 50), 0.18, DARK),
          stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                 (*T(8, 46), *T(24, 34), *T(16, 20), *T(2, 24), *T(8, 34)), 0.12, LIGHT)]
    return b


def rabbit_head(x, y, s=1.0):
    """兔首侧影：圆头、长耳、尖吻、一眼、颈断线。"""
    b = [circ(x - 4 * s, y, 21 * s, 0.26, DARK),
         poly([(x + px * s, y + py * s) for px, py in
               [(-16, -14), (-22, -48), (-14, -62), (-4, -56), (-6, -18)]], 0.22),
         poly([(x + px * s, y + py * s) for px, py in
               [(4, -16), (2, -48), (12, -58), (22, -52), (18, -18)]], 0.22),
         poly([(x + px * s, y + py * s) for px, py in
               [(12, -8), (38, 0), (34, 10), (12, 14)]], 0.22),
         line(x + 34 * s, y + 4 * s, x + 42 * s, y + 5 * s, 0.14, DARK),
         line(x + 30 * s, y + 9 * s, x + 46 * s, y + 2 * s, 0.08, LIGHT),
         line(x + 30 * s, y + 12 * s, x + 45 * s, y + 17 * s, 0.08, LIGHT),
         line(x - 24 * s, y + 20 * s, x + 16 * s, y + 24 * s, 0.12, LIGHT),
         circ(x + 6 * s, y - 6 * s, 2.4 * s, 0.12, DARK)]
    return b


def rock(x, y, s=1.0):
    b = []
    for dx, h, w in ((-34, 78, 38), (-2, 116, 46), (38, 62, 32)):
        bx, by = x + dx * s, y + 34 * s
        b += [stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" %
                    (bx - w * s, by, bx - (w - 6) * s, by - h * s * 0.55,
                     bx - 4 * s, by - h * s, bx + (w - 2) * s, by - h * s * 0.66,
                     bx + w * s, by), 0.28),
              line(bx - (w - 8) * s, by - h * s * 0.4, bx + 2 * s, by - h * s * 0.45, 0.1, LIGHT),
              line(bx - 2 * s, by - h * s * 0.2, bx + (w - 8) * s, by - h * s * 0.18, 0.1, LIGHT)]
    b.append(line(x - 62 * s, y + 34 * s, x + 66 * s, y + 34 * s, 0.22, DARK))
    return b


def pig_white(x, y, s=1.0):
    """白蹢豕：椭圆身、厚头、长吻、尖耳、卷尾、四足白蹄。"""
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f L %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                (x - 38 * s, y - 4 * s, x - 26 * s, y - 24 * s, x + 12 * s, y - 22 * s,
                 x + 34 * s, y - 4 * s, x + 20 * s, y + 14 * s, x - 28 * s, y + 16 * s), 0.28),
         circ(x + 38 * s, y - 2 * s, 15 * s, 0.24, DARK),
         poly([(x + px * s, y + py * s) for px, py in
               [(46, -14), (58, -2), (56, 8), (42, 8)]], 0.20),
         poly([(x + px * s, y + py * s) for px, py in
               [(34, -14), (30, -28), (42, -20)]], 0.16),
         line(x + 54 * s, y + 2 * s, x + 60 * s, y + 3 * s, 0.10, LIGHT),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 38 * s, y - 2 * s, x - 52 * s, y - 10 * s, x - 48 * s, y - 24 * s,
                 x - 38 * s, y - 20 * s, x - 40 * s, y - 12 * s), 0.14, LIGHT)]
    for dx in (-26, -8, 10, 24):
        b += [line(x + dx * s, y + 14 * s, x + dx * s, y + 38 * s, 0.20, DARK),
              line(x + dx * s, y + 38 * s, x + (dx + 9) * s, y + 38 * s, 0.14, LIGHT)]
    for i in range(2):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x - 60 * s + i * 6 * s, y + 50 * s, x - 30 * s, y + 42 * s,
                         x, y + 50 * s), 0.12, LIGHT))
    return b


def moon_bi(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 14 * s, y - 20 * s, x + 8 * s, y - 24 * s, x + 16 * s, y,
                 x + 10 * s, y + 18 * s, x - 12 * s, y + 22 * s), 0.24),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x + 6 * s, y - 18 * s, x + 12 * s, y, x + 4 * s, y + 16 * s), 0.12, LIGHT)]
    # 毕宿：六星成叉
    pts = [(-46, 12), (-26, 4), (-6, 0), (14, 0), (34, 8), (50, 20)]
    for i, (px, py) in enumerate(pts):
        b.append(circ(x + px * s, y + py * s, 2.4 * s, 0.16, DARK))
        if i:
            b.append(line(x + pts[i - 1][0] * s, y + pts[i - 1][1] * s,
                          x + px * s, y + py * s, 0.1, LIGHT))
    b.append(line(x - 26 * s, y + 4 * s, x - 20 * s, y + 26 * s, 0.1, LIGHT))
    b.append(line(x + 14 * s, y, x + 8 * s, y + 24 * s, 0.1, LIGHT))
    return b


def tiao_branch(x, y, s=1.0, leaves=False):
    """陵苕：枝上三簇五瓣花；叶枝则一柄一叶，叶作长卵形。"""
    b = [line(x - 46 * s, y + 42 * s, x - 12 * s, y - 18 * s, 0.28, DARK),
         line(x - 12 * s, y - 18 * s, x + 28 * s, y - 42 * s, 0.22, DARK),
         line(x - 22 * s, y + 4 * s, x + 20 * s, y + 18 * s, 0.18, DARK)]
    if leaves:
        for dx, dy, ang in ((-28, 24, 2.7), (-10, 26, 3.1), (8, 18, 3.4), (22, 8, 0.3),
                            (-18, 4, 2.4), (2, -2, 0.1), (18, -14, 0.2), (-4, -16, 2.6)):
            b.append(leaf(x + dx * s, y + dy * s, ang, 22 * s, 7 * s, 0.18, DARK))
            b.append(line(x + dx * s, y + dy * s,
                          x + (dx + 20 * math.cos(ang)) * s, y + (dy + 20 * math.sin(ang)) * s, 0.08, LIGHT))
    else:
        for cx0, cy0 in ((-16, -26), (4, -34), (20, -24), (-28, -4), (0, -8), (24, 2)):
            for k in range(5):
                a1 = k * 2 * math.pi / 5 - 0.3
                b.append(circ(x + (cx0 + 6 * math.cos(a1)) * s,
                              y + (cy0 + 6 * math.sin(a1)) * s, 5.4 * s, 0.12, GOLD))
            b.append(circ(x + cx0 * s, y + cy0 * s, 3.0 * s, 0.14, RED))
    return b


def sheep_big_head(x, y, s=1.0):
    """牂羊：母羊无角，头大身瘦，长耳垂、尖吻、细颈。"""
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                (x - 20 * s, y + 20 * s, x - 34 * s, y - 2 * s, x - 28 * s, y - 26 * s,
                 x + 8 * s, y - 28 * s, x + 22 * s, y - 4 * s), 0.26),
         poly([(x + px * s, y + py * s) for px, py in
               [(20, -4), (40, 2), (36, 12), (18, 12)]], 0.22),
         poly([(x + px * s, y + py * s) for px, py in
               [(-26, -18), (-42, -22), (-38, -4)]], 0.18),
         circ(x + 2 * s, y - 8 * s, 2.4 * s, 0.12, DARK),
         line(x + 34 * s, y + 6 * s, x + 40 * s, y + 7 * s, 0.10, LIGHT),
         line(x - 8 * s, y + 19 * s, x - 8 * s, y + 40 * s, 0.18, DARK),
         line(x + 6 * s, y + 19 * s, x + 8 * s, y + 40 * s, 0.18, DARK),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 10 * s, y + 40 * s, x + 2 * s, y + 43 * s, x + 12 * s, y + 40 * s), 0.12, LIGHT),
         line(x - 48 * s, y - 6 * s, x - 60 * s, y - 2 * s, 0.10, LIGHT)]
    # 瘦身：背后一条细腹线
    b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                    (x - 42 * s, y + 2 * s, x - 52 * s, y + 14 * s, x - 42 * s, y + 24 * s), 0.12, LIGHT))
    return b


def trap_stars(x, y, s=1.0):
    """鱼罶：竹编开口、菱形网格、三星在空器中。"""
    b = [stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                (x - 38 * s, y - 26 * s, x + 38 * s, y - 26 * s, x + 30 * s, y + 26 * s,
                 x - 30 * s, y + 26 * s, x - 38 * s, y - 26 * s), 0.24),
         stroke("M %.1f %.1f L %.1f %.1f" % (x - 28 * s, y - 18 * s, x + 28 * s, y + 18 * s), 0.12, LIGHT),
         stroke("M %.1f %.1f L %.1f %.1f" % (x + 28 * s, y - 18 * s, x - 28 * s, y + 18 * s), 0.12, LIGHT)]
    for i in range(3):
        b.append(line(x - 30 * s + i * 10 * s, y - 26 * s, x - 22 * s + i * 10 * s, y + 26 * s, 0.08, LIGHT))
        b.append(line(x + 30 * s - i * 10 * s, y - 26 * s, x + 22 * s - i * 10 * s, y + 26 * s, 0.08, LIGHT))
    for dx, dy in ((-16, 2), (0, -10), (15, 5)):
        b += [circ(x + dx * s, y + dy * s, 3.2 * s, 0.12, DARK),
              line(x + dx * s - 5 * s, y + dy * s, x + dx * s + 5 * s, y + dy * s, 0.08, LIGHT),
              line(x + dx * s, y + dy * s - 5 * s, x + dx * s, y + dy * s + 5 * s, 0.08, LIGHT)]
    return b


def grass_tuft(x, y, s=1.0, color=DARK, droop=False):
    b = [line(x - 20 * s, y + 38 * s, x + 22 * s, y + 38 * s, 0.12, LIGHT)]
    for i in range(7):
        bx = x - 24 * s + i * 8 * s
        tipx = bx + (-10 + i * 3) * s
        tipy = y - (44 if not droop else 26) * s
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (bx, y + 36 * s, bx + (tipx - bx) * 0.4, y - 2 * s, tipx, tipy), 0.18, color))
    if droop:
        for i in range(3):
            b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                            (x - 12 * s + i * 12 * s, y - 16 * s,
                             x - 4 * s + i * 12 * s, y - 32 * s,
                             x + 14 * s + i * 12 * s, y - 24 * s), 0.12, LIGHT))
    return b


def rhino(x, y, s=1.0):
    """兕：厚身、短腿、大头、长吻、额前独角。"""
    b = [poly([(x + px * s, y + py * s) for px, py in
               [(-44, -6), (-34, -30), (10, -34), (38, -20), (46, 0),
                (26, 16), (-30, 18)]], 0.30),
         poly([(x + px * s, y + py * s) for px, py in
               [(32, -24), (54, -26), (62, -10), (58, 4), (36, 4)]], 0.26),
         poly([(x + px * s, y + py * s) for px, py in
               [(50, -24), (54, -50), (58, -24)]], 0.22),
         poly([(x + px * s, y + py * s) for px, py in
               [(38, -26), (34, -40), (44, -32)]], 0.16),
         line(x + 58 * s, y - 8 * s, x + 64 * s, y - 7 * s, 0.10, LIGHT),
         circ(x + 48 * s, y - 12 * s, 2.2 * s, 0.10, DARK),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 44 * s, y - 4 * s, x - 56 * s, y - 16 * s, x - 48 * s, y - 26 * s), 0.12, LIGHT)]
    for dx in (-30, -12, 12, 30):
        b += [line(x + dx * s, y + 16 * s, x + dx * s, y + 42 * s, 0.22, DARK),
              line(x + dx * s, y + 42 * s, x + (dx + 9) * s, y + 42 * s, 0.12, LIGHT)]
    return b


def tiger(x, y, s=1.0):
    """虎：圆头小耳、长身、五道斑纹、长尾。"""
    b = [poly([(x + px * s, y + py * s) for px, py in
               [(-42, -8), (-30, -28), (8, -30), (32, -14), (30, 10),
                (0, 18), (-32, 14)]], 0.30),
         circ(x + 34 * s, y - 10 * s, 15 * s, 0.24, DARK),
         poly([(x + px * s, y + py * s) for px, py in
               [(24, -20), (22, -32), (30, -24)]], 0.14),
         poly([(x + px * s, y + py * s) for px, py in
               [(40, -22), (44, -34), (48, -22)]], 0.14),
         poly([(x + px * s, y + py * s) for px, py in
               [(46, -8), (58, -4), (56, 2), (44, 2)]], 0.18),
         circ(x + 40 * s, y - 14 * s, 2.0 * s, 0.10, DARK),
         line(x + 54 * s, y - 2 * s, x + 60 * s, y - 3 * s, 0.08, LIGHT),
         line(x + 54 * s, y + 1 * s, x + 60 * s, y + 3 * s, 0.08, LIGHT)]
    for dx in (-30, -16, -2, 12):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x + dx * s, y - 24 * s, x + (dx + 4) * s, y - 4 * s,
                         x + (dx + 1) * s, y + 12 * s), 0.14, DARK))
    for dx in (-30, -12, 10, 26):
        b += [line(x + dx * s, y + 16 * s, x + dx * s, y + 42 * s, 0.20, DARK),
              line(x + dx * s, y + 42 * s, x + (dx + 8) * s, y + 42 * s, 0.10, LIGHT)]
    b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                    (x - 40 * s, y - 10 * s, x - 58 * s, y - 26 * s, x - 64 * s, y - 14 * s,
                     x - 58 * s, y - 2 * s, x - 44 * s, y - 4 * s), 0.18, DARK))
    return b


def fox(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                (x - 44 * s, y, x - 22 * s, y - 24 * s, x + 18 * s, y - 24 * s,
                 x + 40 * s, y - 4 * s, x + 34 * s, y + 14 * s, x - 8 * s, y + 16 * s,
                 x - 36 * s, y + 12 * s), 0.28),
         stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x + 38 * s, y - 4 * s, x + 58 * s, y - 10 * s, x + 64 * s, y - 2 * s,
                 x + 56 * s, y + 4 * s, x + 40 * s, y + 6 * s), 0.22),
         stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                (x + 40 * s, y - 18 * s, x + 38 * s, y - 32 * s, x + 46 * s, y - 24 * s), 0.16),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 38 * s, y + 4 * s, x - 62 * s, y - 10 * s, x - 72 * s, y + 12 * s,
                 x - 60 * s, y + 26 * s, x - 40 * s, y + 16 * s), 0.22)]
    for dx in (-28, -8, 14, 28):
        b += [line(x + dx * s, y + 16 * s, x + dx * s, y + 42 * s, 0.18, DARK),
              line(x + dx * s, y + 42 * s, x + (dx + 7) * s, y + 42 * s, 0.10, LIGHT)]
    return b


def f231a():
    return mfig("瓠叶　瓠叶·兔首·酒", "幡幡瓠叶，采之亨之",
                [(lambda x, y: leaf_lobe(x - 14, y - 10, 0.9, 0.2) + leaf_lobe(x + 28, y + 12, 0.75, -0.2), "幡幡瓠叶"),
                 (lambda x, y: rabbit_head(x - 6, y + 4, 0.95), "有兔斯首"),
                 (lambda x, y: wine(x, y + 6, 0.72), "君子有酒")],
                "图一 · 瓠叶　幡幡瓠叶，采之亨之", "幡幡瓠叶，采之亨之。", "二百三十一")


def f231b():
    return bfig4("瓠叶　尝·献·酢·酬", "礼不因物薄而废",
                [("尝", "酌言尝之；主人先入口，礼从敬起", "尝"),
                 ("献", "酌言献之；双手授宾，礼从授起", "献"),
                 ("酢", "酌言酢之；宾不空受，礼从报起", "酢"),
                 ("酬", "酌言酬之；主人再劝，礼从厚起", "酬")],
                "物薄而四节不省，薄物就成了礼。", "二百三十一")


def f232a():
    return mfig("渐渐之石　高石·山川·豕月", "渐渐之石，维其高矣",
                [(lambda x, y: rock(x, y + 6, 0.92), "维其高矣"),
                 (lambda x, y: mountain(x - 38, y + 26, 0.58) + mountain(x + 24, y + 30, 0.5) +
                  water(x + 6, y + 44, 86, 0.22), "山川悠远"),
                 (lambda x, y: pig_white(x - 20, y + 2, 0.72) + moon_bi(x + 38, y - 34, 0.62), "白蹢涉波")],
                "图一 · 渐渐之石　渐渐之石，维其高矣", "渐渐之石，维其高矣。", "二百三十二")


def f232b():
    return bfig("渐渐之石　高·尽·雨", "三无暇：朝、出、他",
                [("高", "石高川远，尚是背景；不皇朝，是不得见君", "朝"),
                 ("尽", "石尽路长，何时到头；不皇出，是不得脱身", "出"),
                 ("雨", "豕涉波、月离毕，雨将至；不皇他，是不得顾别", "他")],
                "一层收一层，收到只剩脚下。", "二百三十二")


def f233a():
    return mfig("苕之华　花·叶·羊罶", "苕之华，芸其黄矣",
                [(lambda x, y: tiao_branch(x, y + 4, 0.9, False), "芸其黄矣"),
                 (lambda x, y: tiao_branch(x, y + 2, 0.9, True), "其叶青青"),
                 (lambda x, y: sheep_big_head(x - 32, y + 2, 0.62) + trap_stars(x + 30, y + 10, 0.62), "三星在罶")],
                "图一 · 苕之华　苕之华，芸其黄矣", "苕之华，芸其黄矣。", "二百三十三")


def f233b():
    return bfig("苕之华　盛·青·空", "花越盛，人越无生",
                [("华黄", "苕花芸黄，是时物之盛；心之忧矣，是人事实败", "盛"),
                 ("叶青", "其叶青青，生机未绝；知我如此，不如无生", "青"),
                 ("罶空", "三星在罶，是空器见星；人可以食，鲜可以饱", "空")],
                "盛的是花，空的是人。", "二百三十三")


def f234a():
    return mfig("何草不黄　草·兕虎·狐车", "何草不黄？何日不行？",
                [(lambda x, y: grass_tuft(x - 30, y + 2, 0.72, DARK, False) +
                  grass_tuft(x + 28, y + 6, 0.72, LIGHT, True), "草黄草玄"),
                 (lambda x, y: rhino(x - 32, y + 2, 0.62) + tiger(x + 34, y + 4, 0.58) +
                  L(x - 64, y + 46, x + 64, y + 46, 0.14, LIGHT), "匪兕匪虎"),
                 (lambda x, y: fox(x - 22, y + 2, 0.52) + cart(x + 30, y + 18, 0.42) +
                  L(x - 64, y + 44, x + 64, y + 44, 0.14, LIGHT), "狐·栈车")],
                "图一 · 何草不黄　何草不黄，何日不行", "何草不黄？何日不行？", "二百三十四")


def f234b():
    return bfig("何草不黄　迫·独·冷", "草犹再青，人无归期",
                [("黄·玄", "草黄草玄，岁晚日迫；何日不行，何人不将", "迫"),
                 ("匪民", "非兕非虎，率彼旷野；征夫独不得如民", "独"),
                 ("狐·车", "狐行幽草，车行周道；兽有所，人无归", "冷")],
                "此篇收小雅之怨，也收《鱼藻之什》。", "二百三十四")


FIGS = [
    ("sj231a-hu-ye", f231a), ("sj231b-chang-xian", f231b),
    ("sj232a-jian-shi", f232a), ("sj232b-dong-zheng", f232b),
    ("sj233a-tiao-hua", f233a), ("sj233b-wu-sheng", f233b),
    ("sj234a-he-cao", f234a), ("sj234b-fei-min", f234b),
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
