# -*- coding: utf-8 -*-
"""SJ245–SJ254 大雅生民之什十篇二十图：图一名物，图二义理。760×540，白描不填面。"""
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
                               gui, pine, field, fish, vine, duck, food_bowl)
from gen_batch_211_220 import granary, dou
from gen_batch_235_244 import altar, city, gate, zhang, cave

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "大 雅 · 生 民 之 什"
_base.BANNER = BANNER


def stroke(d, w=0.24, c=DARK):
    return p(d, w, c)


def poly(pts, w=0.24, c=DARK):
    return stroke("M " + " L ".join("%.1f %.1f" % q for q in pts) + " Z", w, c)


def footprints(x, y, s=1.0, n=4, dx=30, dy=-8):
    b = []
    for i in range(n):
        px = x + i * dx * s
        py = y + i * dy * s
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (px - 7 * s, py, px - 8 * s, py - 10 * s, px, py - 12 * s,
                         px + 8 * s, py - 10 * s, px + 7 * s, py,
                         px + 7 * s, py + 12 * s, px, py + 14 * s,
                         px - 7 * s, py + 12 * s, px - 7 * s, py), 0.18))
        for k, ox in enumerate((-6, -3, 0, 3, 6)):
            b.append(circ(px + ox * s, py - 14 * s - (1 if k in (0, 4) else 0) * s, 2.2 * s, 0.12, LIGHT))
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (px - 5 * s, py + 2 * s, px, py + 7 * s, px + 5 * s, py + 2 * s), 0.08, LIGHT))
    return b


def grass(x, y, s=1.0, n=5, h=44):
    b = [line(x - 46 * s, y + 26 * s, x + 46 * s, y + 26 * s, 0.16, LIGHT)]
    for i in range(n):
        px = x + (i - (n - 1) / 2) * 16 * s
        b += [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                     (px, y + 24 * s, px - 6 * s, y + 4 * s, px - 14 * s, y - h * 0.5 * s), 0.18),
              stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                     (px, y + 24 * s, px + 8 * s, y + 2 * s, px + 16 * s, y - h * 0.42 * s), 0.18)]
    return b


def sheep(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 34 * s, y, x - 28 * s, y - 22 * s, x - 4 * s, y - 24 * s,
                 x + 24 * s, y - 20 * s, x + 30 * s, y), 0.24),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x + 30 * s, y, x + 22 * s, y + 18 * s, x - 4 * s, y + 20 * s,
                 x - 30 * s, y + 16 * s, x - 34 * s, y), 0.24),
         circ(x + 40 * s, y - 12 * s, 11 * s, 0.22, DARK),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x + 46 * s, y - 20 * s, x + 52 * s, y - 28 * s, x + 44 * s, y - 30 * s), 0.14),
         line(x - 22 * s, y + 18 * s, x - 24 * s, y + 34 * s, 0.16),
         line(x + 18 * s, y + 18 * s, x + 20 * s, y + 34 * s, 0.16)]
    return b


def mat(x, y, s=1.0, w=128, h=44):
    b = [poly([(x - w * s / 2, y - h * s / 2), (x + w * s / 2, y - h * s / 2),
               (x + w * s / 2, y + h * s / 2), (x - w * s / 2, y + h * s / 2)], 0.24),
         line(x - w * s / 2, y - h * s / 2, x + w * s / 2, y - h * s / 2, 0.14, LIGHT)]
    for k in range(5):
        px = x - w * s / 2 + k * w * s / 5
        b.append(line(px, y - h * s / 2, px, y + h * s / 2, 0.08, LIGHT))
    for k in range(2):
        b.append(line(x - w * s / 2, y + (k - 0.5) * h * s / 2, x + w * s / 2, y + (k - 0.5) * h * s / 2, 0.08, LIGHT))
    return b


def low_table(x, y, s=1.0):
    b = [line(x - 34 * s, y - 6 * s, x + 34 * s, y - 6 * s, 0.24),
         line(x - 30 * s, y - 6 * s, x - 30 * s, y + 24 * s, 0.18),
         line(x + 30 * s, y - 6 * s, x + 30 * s, y + 24 * s, 0.18),
         line(x - 34 * s, y - 6 * s, x - 28 * s, y - 14 * s, 0.14),
         line(x + 34 * s, y - 6 * s, x + 28 * s, y - 14 * s, 0.14)]
    return b


def bow(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 40 * s, y - 30 * s, x - 20 * s, y, x - 40 * s, y + 30 * s,
                 x - 6 * s, y + 36 * s, x + 22 * s, y + 34 * s), 0.22),
         line(x - 40 * s, y - 30 * s, x + 22 * s, y + 34 * s, 0.10, LIGHT),
         line(x - 34 * s, y - 20 * s, x - 22 * s, y - 2 * s, 0.12, DARK),
         line(x - 34 * s, y + 20 * s, x - 22 * s, y + 2 * s, 0.12, DARK)]
    return b


def arrow(x, y, s=1.0, dx=0, dy=0):
    b = [line(x - 30 * s + dx, y + dy, x + 30 * s + dx, y + dy, 0.18),
         poly([(x + 30 * s + dx, y + dy), (x + 20 * s + dx, y - 5 * s + dy), (x + 20 * s + dx, y + 5 * s + dy)], 0.14),
         line(x - 30 * s + dx, y - 5 * s + dy, x - 22 * s + dx, y + dy, 0.10, LIGHT),
         line(x - 30 * s + dx, y + 5 * s + dy, x - 22 * s + dx, y + dy, 0.10, LIGHT)]
    return b


def steamer(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                (x - 34 * s, y - 8 * s, x - 36 * s, y + 18 * s, x, y + 30 * s,
                 x + 36 * s, y + 18 * s, x + 34 * s, y - 8 * s), 0.24),
         line(x - 38 * s, y - 8 * s, x + 38 * s, y - 8 * s, 0.20),
         line(x - 32 * s, y + 10 * s, x + 32 * s, y + 10 * s, 0.10, LIGHT)]
    for k in range(3):
        b.append(line(x - 20 * s + k * 20 * s, y - 8 * s, x - 6 * s + k * 20 * s, y + 28 * s, 0.08, LIGHT))
    for k in range(3):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x - 16 * s + k * 16 * s, y - 14 * s, x - 8 * s + k * 16 * s, y - 26 * s,
                         x - 2 * s + k * 16 * s, y - 36 * s), 0.10, LIGHT))
    return b


def bucket(x, y, s=1.0):
    b = [poly([(x - 20 * s, y - 10 * s), (x - 14 * s, y + 22 * s), (x + 14 * s, y + 22 * s),
               (x + 20 * s, y - 10 * s)], 0.24),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 20 * s, y - 10 * s, x, y - 38 * s, x + 20 * s, y - 10 * s), 0.18),
         line(x - 18 * s, y - 2 * s, x + 18 * s, y - 2 * s, 0.10, LIGHT),
         line(x - 16 * s, y + 8 * s, x + 16 * s, y + 8 * s, 0.08, LIGHT)]
    return b


def phoenix(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 22 * s, y - 6 * s, x - 10 * s, y - 22 * s, x + 8 * s, y - 18 * s,
                 x + 22 * s, y - 10 * s, x + 20 * s, y + 2 * s), 0.24),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x + 20 * s, y + 2 * s, x + 8 * s, y + 14 * s, x - 12 * s, y + 12 * s,
                 x - 24 * s, y + 2 * s, x - 22 * s, y - 6 * s), 0.24),
         circ(x + 26 * s, y - 24 * s, 8 * s, 0.20, DARK),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x + 30 * s, y - 32 * s, x + 34 * s, y - 42 * s, x + 28 * s, y - 44 * s), 0.14),
         line(x + 34 * s, y - 24 * s, x + 44 * s, y - 22 * s, 0.12),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 24 * s, y + 4 * s, x - 40 * s, y + 30 * s, x - 50 * s, y + 46 * s,
                 x - 40 * s, y + 44 * s, x - 22 * s, y + 30 * s), 0.18),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 12 * s, y + 12 * s, x - 28 * s, y + 34 * s, x - 36 * s, y + 48 * s,
                 x - 26 * s, y + 44 * s, x - 8 * s, y + 26 * s), 0.16)]
    for k in range(3):
        b.append(line(x - 16 * s + k * 12 * s, y + 4 * s, x - 8 * s + k * 12 * s, y + 20 * s, 0.08, LIGHT))
    return b


def board(x, y, s=1.0):
    b = [poly([(x - 44 * s, y - 30 * s), (x + 46 * s, y - 34 * s),
               (x + 40 * s, y + 34 * s), (x - 40 * s, y + 30 * s)], 0.26),
         line(x - 38 * s, y - 20 * s, x + 38 * s, y - 24 * s, 0.10, LIGHT),
         line(x - 38 * s, y - 4 * s, x + 38 * s, y - 8 * s, 0.10, LIGHT),
         line(x - 38 * s, y + 12 * s, x + 38 * s, y + 8 * s, 0.10, LIGHT),
         line(x - 38 * s, y + 28 * s, x + 38 * s, y + 24 * s, 0.10, LIGHT),
         line(x + 30 * s, y - 32 * s, x + 44 * s, y - 52 * s, 0.14, LIGHT)]
    return b


def xun(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                (x - 24 * s, y + 24 * s, x - 30 * s, y - 6 * s, x, y - 28 * s,
                 x + 30 * s, y - 6 * s, x + 24 * s, y + 24 * s), 0.26),
         line(x - 22 * s, y + 24 * s, x + 22 * s, y + 24 * s, 0.16),
         circ(x, y - 2 * s, 5 * s, 0.14, DARK),
         circ(x - 10 * s, y + 12 * s, 4.5 * s, 0.14, DARK),
         circ(x + 10 * s, y + 12 * s, 4.5 * s, 0.14, DARK)]
    return b


def chi(x, y, s=1.0):
    b = [line(x - 50 * s, y + 6 * s, x + 54 * s, y - 6 * s, 0.24),
         line(x - 50 * s, y + 18 * s, x + 54 * s, y + 6 * s, 0.20),
         line(x - 50 * s, y + 6 * s, x - 50 * s, y + 18 * s, 0.16),
         line(x + 54 * s, y - 6 * s, x + 54 * s, y + 6 * s, 0.16),
         circ(x - 34 * s, y + 8 * s, 3.5 * s, 0.12, DARK),
         circ(x - 14 * s, y + 5 * s, 3.5 * s, 0.12, DARK),
         circ(x + 8 * s, y + 2 * s, 3.5 * s, 0.12, DARK)]
    return b


def scroll(x, y, s=1.0):
    b = [poly([(x - 44 * s, y - 30 * s), (x + 44 * s, y - 30 * s),
               (x + 44 * s, y + 30 * s), (x - 44 * s, y + 30 * s)], 0.24),
         circ(x - 44 * s, y - 30 * s, 7 * s, 0.18, DARK),
         circ(x - 44 * s, y + 30 * s, 7 * s, 0.18, DARK),
         line(x - 34 * s, y - 18 * s, x + 34 * s, y - 18 * s, 0.10, LIGHT),
         line(x - 34 * s, y - 4 * s, x + 34 * s, y - 4 * s, 0.10, LIGHT),
         line(x - 34 * s, y + 10 * s, x + 30 * s, y + 10 * s, 0.10, LIGHT)]
    return b


def house(x, y, s=1.0):
    b = [line(x - 34 * s, y + 20 * s, x + 34 * s, y + 20 * s, 0.22),
         line(x - 30 * s, y + 20 * s, x - 30 * s, y - 10 * s, 0.18),
         line(x + 30 * s, y + 20 * s, x + 30 * s, y - 10 * s, 0.18),
         stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                (x - 38 * s, y - 10 * s, x, y - 34 * s, x + 38 * s, y - 10 * s), 0.24),
         line(x - 8 * s, y + 20 * s, x - 8 * s, y + 2 * s, 0.14),
         line(x + 8 * s, y + 20 * s, x + 8 * s, y + 2 * s, 0.14),
         line(x - 8 * s, y + 2 * s, x + 8 * s, y + 2 * s, 0.12)]
    return b


def wall(x, y, s=1.0):
    b = [line(x - 54 * s, y + 26 * s, x + 54 * s, y + 26 * s, 0.26),
         line(x - 54 * s, y + 26 * s, x - 54 * s, y - 18 * s, 0.20),
         line(x + 54 * s, y + 26 * s, x + 54 * s, y - 18 * s, 0.20),
         line(x - 54 * s, y - 18 * s, x + 54 * s, y - 18 * s, 0.22)]
    for k in range(5):
        px = x - 54 * s + k * 27 * s
        b.append(line(px, y - 18 * s, px, y - 26 * s, 0.16, DARK))
    for k in range(3):
        b.append(line(x - 54 * s, y - 6 * s + k * 12 * s, x + 54 * s, y - 6 * s + k * 12 * s, 0.08, LIGHT))
    return b


def wind(x, y, s=1.0):
    b = []
    for k in range(3):
        yy = y - 16 * s + k * 18 * s
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x - 50 * s, yy, x - 20 * s, yy - 10 * s, x + 10 * s, yy,
                         x + 24 * s, yy + 8 * s, x + 44 * s, yy - 4 * s), 0.14, LIGHT))
    return b


def grass2(x, y, s=1.0, n=5, h=54):
    b = [L(x - 48 * s, y + 28 * s, x + 48 * s, y + 28 * s, 0.14, LIGHT)]
    for i in range(n):
        bx = x + (i - (n - 1) / 2) * 18 * s
        dx = (i - (n - 1) / 2) * 7 * s
        tipy = y + 24 * s - (h + (i % 2) * 8) * s
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (bx, y + 24 * s, bx - 9 * s, y - 6 * s, bx + dx, tipy,
                         bx + 7 * s, y - 4 * s, bx, y + 24 * s), 0.16))
    return b


def grain(x, y, s=1.0):
    b = [line(x, y + 30 * s, x, y - 48 * s, 0.20, DARK)]
    for k in range(4):
        yy = y - 18 * s - k * 10 * s
        b += [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                     (x, yy, x - 8 * s, yy - 6 * s, x - 12 * s, yy - 2 * s,
                      x - 8 * s, yy + 2 * s, x, yy), 0.14),
              stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                     (x, yy, x + 8 * s, yy - 6 * s, x + 12 * s, yy - 2 * s,
                      x + 8 * s, yy + 2 * s, x, yy), 0.14)]
    for k in range(4):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x - 4 * s + k * 2 * s, y - 26 * s - k * 8 * s,
                         x - 14 * s + k * 4 * s, y - 44 * s - k * 10 * s,
                         x - 22 * s + k * 6 * s, y - 58 * s - k * 10 * s), 0.08, LIGHT))
    return b


def sheep2(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 38 * s, y - 2 * s, x - 36 * s, y - 24 * s, x - 16 * s, y - 30 * s,
                 x + 4 * s, y - 32 * s, x + 22 * s, y - 24 * s, x + 30 * s, y - 6 * s, x + 28 * s, y - 2 * s), 0.24),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x + 30 * s, y - 6 * s, x + 32 * s, y + 14 * s, x + 10 * s, y + 20 * s,
                 x - 14 * s, y + 22 * s, x - 32 * s, y + 16 * s, x - 40 * s, y + 6 * s, x - 38 * s, y - 2 * s), 0.24)]
    for k in range(3):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x - 28 * s + k * 18 * s, y - 22 * s, x - 22 * s + k * 18 * s, y - 32 * s,
                         x - 14 * s + k * 18 * s, y - 24 * s), 0.10, LIGHT))
    b += [circ(x + 38 * s, y - 20 * s, 12 * s, 0.20, DARK),
          stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                 (x + 30 * s, y - 28 * s, x + 24 * s, y - 34 * s, x + 18 * s, y - 28 * s), 0.14),
          line(x + 46 * s, y - 24 * s, x + 54 * s, y - 22 * s, 0.12),
          line(x - 26 * s, y + 18 * s, x - 28 * s, y + 38 * s, 0.18),
          line(x - 6 * s, y + 20 * s, x - 6 * s, y + 40 * s, 0.18),
          line(x + 16 * s, y + 18 * s, x + 18 * s, y + 38 * s, 0.18),
          stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                 (x - 38 * s, y - 2 * s, x - 48 * s, y - 10 * s, x - 44 * s, y - 18 * s), 0.14)]
    return b


def bow2(x, y, s=1.0):
    b = [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 4 * s, y - 44 * s, x - 28 * s, y - 22 * s, x - 26 * s, y - 8 * s,
                 x - 18 * s, y - 2 * s, x - 20 * s, y + 2 * s), 0.20),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 20 * s, y + 2 * s, x - 18 * s, y + 8 * s, x - 26 * s, y + 12 * s,
                 x - 28 * s, y + 26 * s, x - 4 * s, y + 44 * s), 0.20),
         line(x - 4 * s, y - 44 * s, x - 4 * s, y + 44 * s, 0.10, LIGHT),
         line(x - 18 * s, y - 4 * s, x - 18 * s, y + 4 * s, 0.12, DARK),
         line(x - 26 * s, y - 10 * s, x - 20 * s, y - 2 * s, 0.08, LIGHT),
         line(x - 26 * s, y + 10 * s, x - 20 * s, y + 2 * s, 0.08, LIGHT)]
    return b


def basket(x, y, s=1.0):
    b = [stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                (x - 18 * s, y - 10 * s, x - 14 * s, y + 20 * s, x + 14 * s, y + 20 * s,
                 x + 18 * s, y - 10 * s), 0.22),
         line(x - 18 * s, y - 10 * s, x + 18 * s, y - 10 * s, 0.16),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x - 18 * s, y - 10 * s, x, y - 34 * s, x + 18 * s, y - 10 * s), 0.16)]
    for k in range(3):
        b.append(line(x - 18 * s + k * 2 * s, y - 4 * s + k * 6 * s, x + 18 * s - k * 2 * s, y - 4 * s + k * 6 * s, 0.08, LIGHT))
    return b


def carry(x, y, s=1.0):
    b = [person(x - 2, y + 52, 104 * s, 28 * s),
         line(x - 62 * s, y - 40 * s, x + 62 * s, y - 10 * s, 0.18, DARK),
         line(x - 14 * s, y - 28 * s, x - 26 * s, y - 40 * s, 0.10, LIGHT),
         line(x + 8 * s, y - 28 * s, x + 20 * s, y - 20 * s, 0.10, LIGHT)]
    b += basket(x - 56, y + 20, 0.62) + basket(x + 58, y + 28, 0.62)
    b += [line(x - 62 * s, y - 40 * s, x - 58 * s, y + 2 * s, 0.10, LIGHT),
          line(x + 62 * s, y - 10 * s, x + 60 * s, y + 10 * s, 0.10, LIGHT)]
    return b


def bowed(x, y, s=1.0):
    b = [circ(x, y - 42 * s, 8 * s, 0.18, DARK),
         stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                (x, y - 34 * s, x + 8 * s, y - 12 * s, x + 24 * s, y - 2 * s,
                 x + 26 * s, y + 18 * s, x + 16 * s, y + 34 * s), 0.20),
         line(x + 4 * s, y - 10 * s, x - 16 * s, y + 8 * s, 0.14),
         line(x + 12 * s, y + 4 * s, x + 4 * s, y + 34 * s, 0.16),
         line(x + 22 * s, y + 14 * s, x + 34 * s, y + 34 * s, 0.14)]
    return b


def phoenix2(x, y, s=1.0):
    b = bird(x + 6 * s, y + 2 * s, 1.06 * s)
    # 冠
    for k in range(3):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x + 22 * s, y - 17 * s, x + 26 * s + k * 3 * s, y - 30 * s - k * 2 * s,
                         x + 20 * s + k * 5 * s, y - 34 * s - k * 2 * s), 0.10, LIGHT))
    # 长尾三缕
    for k in range(3):
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                        (x - 10 * s, y + 2 * s, x - 34 * s, y + 4 * s + k * 6 * s,
                         x - 50 * s, y + 24 * s + k * 8 * s, x - 44 * s, y + 36 * s + k * 8 * s,
                         x - 36 * s, y + 26 * s + k * 8 * s), 0.12))
    return b


def bean(x, y, s=1.0):
    b = [line(x, y + 30 * s, x, y - 44 * s, 0.20, DARK)]
    for k in range(3):
        yy = y - 8 * s - k * 14 * s
        side = -1 if k % 2 == 0 else 1
        b += [line(x, yy, x + side * 26 * s, yy - 8 * s, 0.16),
              stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                     (x, yy, x + side * 10 * s, yy - 16 * s, x + side * 26 * s, yy - 8 * s,
                      x + side * 14 * s, yy + 2 * s, x, yy), 0.14),
              stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                     (x + side * 26 * s, yy - 8 * s, x + side * 26 * s, yy - 20 * s,
                      x + side * 16 * s, yy - 18 * s, x + side * 16 * s, yy - 8 * s, x + side * 26 * s, yy - 8 * s), 0.12)]
    for k in range(3):
        px = x + (k - 1) * 10 * s
        b.append(stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z" %
                        (px, y + 2 * s, px - 6 * s, y + 16 * s, px - 2 * s, y + 30 * s,
                         px + 4 * s, y + 16 * s, px, y + 2 * s), 0.12))
    return b


def granary2(x, y, s=1.0):
    b = [stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                (x - 58 * s, y - 8 * s, x, y - 48 * s, x + 58 * s, y - 8 * s, x - 58 * s, y - 8 * s), 0.24),
         line(x - 48 * s, y - 8 * s, x - 48 * s, y + 36 * s, 0.20),
         line(x + 48 * s, y - 8 * s, x + 48 * s, y + 36 * s, 0.20),
         line(x - 48 * s, y + 36 * s, x + 48 * s, y + 36 * s, 0.22),
         line(x - 48 * s, y - 8 * s, x + 48 * s, y - 8 * s, 0.18)]
    for k in range(4):
        b.append(line(x - 44 * s + k * 24 * s, y - 8 * s, x - 40 * s + k * 24 * s, y + 34 * s, 0.08, LIGHT))
    for k in range(2):
        b.append(line(x - 44 * s, y + 10 * s + k * 12 * s, x + 44 * s, y + 10 * s + k * 12 * s, 0.08, LIGHT))
    b += [stroke("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" %
                 (x - 12 * s, y + 36 * s, x - 12 * s, y + 10 * s, x + 12 * s, y + 10 * s, x + 12 * s, y + 36 * s), 0.16),
          line(x - 12 * s, y + 24 * s, x + 12 * s, y + 24 * s, 0.08, LIGHT)]
    return b


def fig245a():
    return mfig("生民　履迹·三弃·农事", "厥初生民，时维姜嫄",
                [(lambda x, y: footprints(x - 40, y + 20, 1.25, 3, 34, -14) + altar(x + 46, y + 26, 0.46) + person(x - 68, y + 58, 54, 15), "履帝武敏歆"),
                 (lambda x, y: cave(x - 30, y + 8, 0.78) + tree(x + 34, y + 10, 0.56) + bird(x + 24, y - 30, 0.54) + L(x - 70, y + 48, x + 70, y + 48, 0.14, LIGHT), "三弃三收"),
                 ((lambda x, y: bean(x - 34, y + 6, 0.90) + bean(x - 2, y + 12, 0.80) + vine(x + 38, y + 22, 0.56) + circ(x + 48, y + 40, 9, 0.14, LIGHT)), "蓺之荏菽")],
                "图一 · 生民　厥初生民，时维姜嫄", "厥初生民，时维姜嫄。", "二百四十五")

def fig245b():
    return bfig("生民　生·弃·祀", "生—弃—穑—祀",
                [("生", "履帝武敏歆，载震载夙；生不是私生，是祭而后生", "生"),
                 ("弃", "三弃三收；弃而不死，是生命本身有不可弃的重量", "弃"),
                 ("祀", "以归肇祀，上帝居歆；粮先归，祀才始", "祀")],
                "香气上去，罪悔下来。", "二百四十五")


def fig246a():
    return mfig("行苇　行苇·筵几·弓矢", "敦彼行苇，牛羊勿践履",
                [(lambda x, y: grass2(x - 20, y + 12, 0.92, 5, 50) + sheep2(x + 42, y + 8, 0.62) + footprints(x - 54, y + 44, 0.54, 2, 24, 0), "牛羊勿践履"),
                 (lambda x, y: mat(x, y + 20, 0.96) + low_table(x, y + 2, 0.92), "肆筵授几"),
                 (lambda x, y: bow2(x - 30, y + 4, 0.94) + arrow(x + 24, y - 24, 0.78) + arrow(x + 30, y + 2, 0.78) + arrow(x + 36, y + 28, 0.78), "敦弓四鍭")],
                "图一 · 行苇　敦彼行苇，牛羊勿践履", "敦彼行苇，牛羊勿践履。", "二百四十六")

def fig246b():
    return bfig("行苇　忠厚·射礼·养老", "仁及草木，不侮一宾",
                [("忠厚", "行苇勿践—兄弟莫远；仁从最小处起", "厚"),
                 ("射礼", "四鍭如树，序宾以不侮；胜者不骄，负者不辱", "礼"),
                 ("养老", "黄耇台背，以引以翼；扶老，是忠厚的最后一寸", "老")],
                "一侮，礼射就变斗殴。", "二百四十六")


def fig247a():
    return mfig("既醉　酒德·公尸·祚胤", "既醉以酒，既饱以德",
                [(lambda x, y: wine(x - 26, y + 0, 0.92) + dou(x + 28, y + 8, 0.78), "酒德对举"),
                 (lambda x, y: altar(x - 28, y + 14, 0.70) + person(x + 24, y + 54, 84, 24) + wine(x + 50, y + 2, 0.52), "公尸嘉告"),
                 (lambda x, y: person(x - 28, y + 54, 108, 30) + person(x + 12, y + 54, 58, 18) + person(x + 44, y + 54, 40, 13), "永锡祚胤")],
                "图一 · 既醉　既醉以酒，既饱以德", "既醉以酒，既饱以德。", "二百四十七")


def fig247b():
    return bfig("既醉　醉·德·胤", "醉是饱德，不是醉酒",
                [("醉", "既醉以酒，酒是礼的媒介；只醉于酒，是醉", "酒"),
                 ("德", "既饱以德，德是礼的内容；饱于德，才是既醉", "德"),
                 ("胤", "孝子不匮，永锡祚胤；孝不断，善类才不断", "胤")],
                "赐的是有士行之女，不是美人。", "二百四十七")


def fig248a():
    return mfig("凫鹥　水鸟·水态·酒殽", "凫鹥在泾，公尸来燕来宁",
                [(lambda x, y: duck(x - 26, y + 0, 0.78) + bird(x + 28, y - 20, 0.60) + water(x, y + 34, 108, 0.50), "凫鹥在泾"),
                 (lambda x, y: water(x, y + 28, 124, 0.62) + L(x - 58, y + 8, x + 58, y + 8, 0.16, LIGHT) + circ(x + 30, y + 2, 7, 0.14, LIGHT), "沙·渚·潀"),
                 (lambda x, y: wine(x - 26, y + 2, 0.92) + food_bowl(x + 26, y + 8, 0.78) + fish(x + 10, y + 34, 0.58), "酒清殽馨")],
                "图一 · 凫鹥　凫鹥在泾，公尸来燕来宁", "凫鹥在泾，公尸来燕来宁。", "二百四十八")


def fig248b():
    return bfig("凫鹥　泾·渚·亹", "守成是收，不是放",
                [("泾", "水大流缓，公尸来宁；先安，才谈福", "宁"),
                 ("渚", "水中小洲，酒湑殽脯；简约才长久", "处"),
                 ("亹", "水峡收窄，无有后艰；不求多，只求无患", "艰")],
                "后患一来，前功尽弃。", "二百四十八")


def fig249a():
    return mfig("假乐　圭璋·子孙·旧章", "显显令德，受禄于天",
                [(lambda x, y: zhang(x - 30, y + 0, 0.86) + gui(x + 30, y + 10, 0.80), "圭璋令德"),
                 (lambda x, y: [person(x - 50 + i * 26, y + 54, 58, 16) for i in range(5)] + [person(x - 38 + i * 26, y + 28, 44, 12) for i in range(4)], "子孙千亿"),
                 (lambda x, y: scroll(x, y + 4, 0.96) + circ(x + 40, y + 30, 8, 0.16, RED), "率由旧章")],
                "图一 · 假乐　显显令德，受禄于天", "显显令德，受禄于天。", "二百四十九")


def fig249b():
    return bfig("假乐　德·民·纲", "守成有章程",
                [("德", "令德受禄，德为禄本；无德，天禄是空", "德"),
                 ("民", "宜民宜人，四方之纲；纲不是压人，是安人", "民"),
                 ("纲", "不解于位，民之攸塈；每个人不松，纲才不断", "纲")],
                "旧章不是旧，是验过。", "二百四十九")


def fig250a():
    return mfig("公刘　积仓·京师·豳馆", "乃积乃仓，爰方启行",
                [((lambda x, y: granary2(x - 26, y + 8, 0.74) + grain(x + 34, y + 10, 0.64) + basket(x + 54, y + 40, 0.52)), "积仓糇粮"),
                 (lambda x, y: city(x, y + 22, 0.92, 104, 50) + gate(x - 44, y + 46, 0.48) + house(x + 44, y + 46, 0.42), "京师庐旅"),
                 (lambda x, y: house(x - 22, y + 18, 0.64) + water(x + 20, y + 36, 80, 0.50) + stone(x + 36, y + 0, 0.52), "于豳斯馆")],
                "图一 · 公刘　乃积乃仓，爰方启行", "乃积乃仓，爰方启行。", "二百五十")


def stone(x, y, s=1.0):
    b = [poly([(x - 26 * s, y + 18 * s), (x - 18 * s, y - 14 * s), (x + 8 * s, y - 22 * s),
               (x + 26 * s, y - 2 * s), (x + 18 * s, y + 20 * s)], 0.24),
         line(x - 12 * s, y - 4 * s, x + 10 * s, y - 8 * s, 0.10, LIGHT),
         line(x - 6 * s, y + 8 * s, x + 16 * s, y + 4 * s, 0.08, LIGHT)]
    return b


def fig250b():
    return bfig4("公刘　迁·相·京·彻", "迁国不是搬家",
                 [("迁", "积仓、裹粮、张弓；没有粮走不了，没有弓走不远", "迁"),
                  ("相", "陟巘降原，看水看原看冈；不看地，建城是赌", "相"),
                  ("京", "筵几、执豕、酌匏、君宗；不是分地盘，是分宗", "京"),
                  ("彻", "景冈、阴阳、流泉、三单、彻田；田兵税一起定", "彻")],
                 "有石有铁，有涧有水，国才立住。", "二百五十")


def fig251a():
    return mfig("泂酌　行潦·挹注·餴饎", "泂酌彼行潦，挹彼注兹",
                [(lambda x, y: water(x, y + 28, 118, 0.72) + grass(x - 30, y + 6, 0.54, 3, 22), "行潦"),
                 (lambda x, y: bucket(x - 18, y + 4, 0.88) + water(x + 30, y + 34, 62, 0.46) + L(x - 46, y - 4, x + 46, y - 4, 0.10, LIGHT), "挹彼注兹"),
                 (lambda x, y: steamer(x - 10, y + 14, 0.90) + food_bowl(x + 38, y + 30, 0.50), "可以餴饎")],
                "图一 · 泂酌　泂酌彼行潦，挹彼注兹", "泂酌彼行潦，挹彼注兹。", "二百五十一")


def fig251b():
    return bfig("泂酌　潦·挹·归", "薄物可以厚用",
                [("潦", "道旁积水，最不值钱的水；君子不嫌其薄", "潦"),
                 ("挹", "舀来注去，是转；资源不在多，在会不会转", "挹"),
                 ("归", "民之父母—攸归—攸塈；从生，到归，到安", "归")],
                "心不平，水也浊。", "二百五十一")


def fig252a():
    return mfig("卷阿　卷阿·凤皇·梧桐", "有卷者阿，飘风自南",
                [(lambda x, y: [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                     (x - 64, y + 36, x - 50, y - 32, x - 4, y - 38,
                                      x + 44, y - 26, x + 62, y + 36), 0.26)] + wind(x + 10, y - 2, 0.90) + L(x - 70, y + 42, x + 70, y + 42, 0.14, LIGHT), "有卷者阿"),
                 ((lambda x, y: phoenix2(x - 6, y + 8, 0.92) + bird(x + 58, y - 36, 0.34)), "凤皇于飞"),
                 (lambda x, y: tree(x - 10, y + 18, 0.92, fruit=True) + mountain(x + 40, y + 34, 0.34), "梧桐朝阳")],
                "图一 · 卷阿　有卷者阿，飘风自南", "有卷者阿，飘风自南。", "二百五十二")

def fig252b():
    return bfig("卷阿　游·贤·凤", "游宴是表，求贤是里",
                [("游", "来游来歌，以矢其音；游不是玩，是请", "游"),
                 ("贤", "冯翼孝德，如圭如璋；只才无德，不是贤", "贤"),
                 ("凤", "凤鸣高冈，梧桐朝阳；主不明，贤不集", "凤")],
                "车马不备，礼贤是空话。", "二百五十二")


def fig253a():
    return mfig("民劳　民劳·京师·诡随", "民亦劳止，汔可小康",
                [(lambda x, y: carry(x, y + 6, 0.80), "民亦劳止"),
                 (lambda x, y: city(x, y + 20, 0.92, 104, 50) + tree(x - 50, y + 34, 0.34) + tree(x + 52, y + 36, 0.32), "惠此京师"),
                 (lambda x, y: [stroke("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
                                     (x - 50 * 1, y + 40, x - 24, y + 4, x, y + 12,
                                      x + 22, y - 14, x + 44, y - 30), 0.20)] + footprints(x - 46, y + 34, 0.62, 4, 22, -6) + wall(x + 40, y + 8, 0.40), "无纵诡随")],
                "图一 · 民劳　民亦劳止，汔可小康", "民亦劳止，汔可小康。", "二百五十三")


def fig253b():
    return bfig("民劳　劳·休·谏", "先安民，再遏虐",
                [("劳", "民亦劳止，是基线；不认，就是瞎", "劳"),
                 ("休", "汔可小休—小息—小愒—小安；民要的不多", "休"),
                 ("谏", "王欲玉女，是用大谏；谏不是骂，是成全", "谏")],
                "明枪易躲，顺风难防。", "二百五十三")


def fig254a():
    return mfig("板　板板·牖民·藩垣", "上帝板板，下民卒瘅",
                [(lambda x, y: board(x + 6, y - 22, 1.02) + cloud(x - 40, y - 62, 0.44) + bowed(x - 26, y + 54, 0.98), "上帝板板"),
                 ((lambda x, y: xun(x - 44, y + 4, 0.78) + chi(x + 34, y - 12, 0.80) + gui(x - 50, y + 44, 0.76) + zhang(x + 52, y + 44, 0.68)), "天之牖民"),
                 (lambda x, y: fence(x - 28, y + 22, 0.72) + wall(x + 38, y + 22, 0.60) + L(x - 64, y + 44, x + 64, y + 44, 0.12, LIGHT), "藩垣屏翰")],
                "图一 · 板　上帝板板，下民卒瘅", "上帝板板，下民卒瘅。", "二百五十四")


def fig254b():
    return bfig("板　天怒·善人·城", "敬天，不是怕天",
                [("天怒", "敬天之怒，无敢戏豫；不戏豫，不驰驱", "敬"),
                 ("善人", "善人载尸，则国空；让善人说话，比建城重要", "善"),
                 ("城", "宗子维城，无俾城坏；城不只在土，在宗", "城")],
                "宗散，城也散。", "二百五十四")


FIGS = [
    ("sj245a-sheng-min", fig245a), ("sj245b-ji-si", fig245b),
    ("sj246a-xing-wei", fig246a), ("sj246b-zhong-hou", fig246b),
    ("sj247a-ji-zui", fig247a), ("sj247b-zuo-yin", fig247b),
    ("sj248a-fu-yi", fig248a), ("sj248b-shou-cheng", fig248b),
    ("sj249a-jia-le", fig249a), ("sj249b-jiu-zhang", fig249b),
    ("sj250a-gong-liu", fig250a), ("sj250b-qian-bin", fig250b),
    ("sj251a-jiong-zhuo", fig251a), ("sj251b-min-mu", fig251b),
    ("sj252a-juan-a", fig252a), ("sj252b-feng-huang", fig252b),
    ("sj253a-min-lao", fig253a), ("sj253b-da-jian", fig253b),
    ("sj254a-ban", fig254a), ("sj254b-jing-tian", fig254b),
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
