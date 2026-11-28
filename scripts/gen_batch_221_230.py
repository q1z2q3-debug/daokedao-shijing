# -*- coding: utf-8 -*-
"""SJ221–SJ230 小雅鱼藻之什十篇二十图：图一名物，图二义理。760×540，白描不填面。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_batch_171_180 import (t, p, line, circ, rect, person, foot,
                               PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD,
                               ZPAPER, ZINK, ZMID, LINE_L,
                               mountain, tree, bird, flag, wine, deer, horse_head)
from gen_batch_211_220 import (field, granary, millet, water, cart, gui, dou, zu,
                               horse_profile, cloud, snowgrains, snow, road, bottle,
                               artemisia, flower_branch, mulberry_branch, pine, vine,
                               net, fence, cap, sheaf, plow, knee_guard, horncup,
                               target, drum, flute, duck, hay, pheasant, axle,
                               six_flags, worm, grasshopper, fly, panel, L as _L, C as _C, R as _R, P, circ as _circ, line as _line,
                               mfig as _old_mfig, bfig as _old_bfig, head as _old_head)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
BANNER = "小 雅 · 鱼 藻 之 什"


def L(*a, **k): return [_L(*a, **k)]
def L2(*a, **k): return [_line(*a, **k)]
def P2(*a, **k): return [p(*a, **k)]
def C(*a, **k): return [_C(*a, **k)]
def R(*a, **k): return [_R(*a, **k)]
def circ(*a, **k): return [_circ(*a, **k)]


def head(title, sub, zh_no, zhuo=False):
    paper = ZPAPER if zhuo else PAPER
    ink = ZINK if zhuo else INK
    mid = ZMID if zhuo else DARK
    border = ZMID if zhuo else LINE_L
    return ['<rect width="760" height="540" fill="%s"/>' % paper,
            '<rect x="10" y="10" width="740" height="520" fill="none" stroke="%s" stroke-width="0.6"/>' % border,
            '<rect x="22" y="28" width="716" height="470" fill="none" stroke="%s" stroke-width="0.8"/>' % border,
            t(38, 62, BANNER, 9.0, RED, ls=1.0),
            t(380, 72, title, 24.5, ink, "middle", "bold", 1.4),
            t(722, 62, "诗三百五篇 · 之%s" % zh_no, 8.6, mid, "end", ls=1),
            line(38, 100, 722, 100, 0.35, GOLD),
            t(380, 122, sub, 10.2, mid, "middle", ls=1)]


def bfig(title, sub, rows, conclusion, zh_no):
    s = head(title, sub, zh_no, True)
    ys = (190, 260, 330)
    for i, row in enumerate(rows):
        y = ys[i]
        s.append(line(44, y + 22, 716, y + 22, 0.3, ZMID))
        s.append(t(62, y, row[0], 10.4, ZINK, "start", "bold"))
        s.append(t(226, y, row[1], 10.8, ZINK, "start"))
        s.append(t(566, y, row[2], 9.4, ZMID, "start"))
    s.append(line(204, 168, 204, 352, 0.55, RED))
    s.append(line(50, 392, 710, 392, 0.35, GOLD))
    s.append(t(380, 418, conclusion, 11.2, RED, "middle", "bold", 0.6))
    s.append(t(380, 486, "图二 · 义理", 8.6, ZMID, "middle"))
    s.append('<rect x="676" y="492" width="22" height="22" fill="%s" opacity="0.13"/>' % SEAL)
    s.append(t(687, 507, "润", 8.8, SEAL, "middle"))
    return "".join(s)


def mfig(title, sub, items, foot_text, quote, zh_no):
    s = head(title, sub, zh_no)
    xs = (54, 274, 496)
    for i, (fn, cap) in enumerate(items):
        x = xs[i]
        s += panel(x, 150, 210, 260)
        cx = x + 105
        s.append('<g transform="translate(%.1f,305) scale(1.22) translate(-%.1f,-305)">' % (cx, cx))
        s += _flat(fn(cx, 305))
        s.append('</g>')
        s.append(t(cx, 426, cap, 7.8, DARK, "middle"))
    s += _foot(foot_text, quote)
    return "".join(s)


def _flat(r):
    if isinstance(r, str):
        return [r]
    out = []
    for x in r:
        out += _flat(x)
    return out


def _foot(foot_text, quote):
    return [line(54, 462, 706, 462, 0.3, GOLD),
            t(54, 482, foot_text, 9.6, DARK, "start"),
            t(706, 482, quote, 9.6, LIGHT, "end"),
            t(706, 508, "图一 · 名物", 8.4, LIGHT, "end")]


def fish(x, y, s=1.0, head_big=False, long_tail=False, flip=False):
    body = 40*s if head_big else 32*s
    b = [p(f"M {x-body} {y} Q {x-6*s} {y-20*s} {x+24*s} {y-8*s} Q {x+36*s} {y-2*s} {x+24*s} {y+10*s} Q {x-4*s} {y+22*s} {x-body} {y} Z", 0.26, DARK),
         p(f"M {x-body} {y} L {x-52*s} {y-14*s} L {x-46*s} {y} L {x-52*s} {y+14*s} Z", 0.2, DARK)]
    if long_tail:
        b.append(p(f"M {x-46*s} {y} L {x-64*s} {y-10*s} L {x-58*s} {y} L {x-64*s} {y+10*s}", 0.16, LIGHT))
    b += [p(f"M {x+4*s} {y-12*s} Q {x+8*s} {y-22*s} {x+18*s} {y-18*s}", 0.14, LIGHT),
          p(f"M {x+2*s} {y+12*s} Q {x+8*s} {y+20*s} {x+16*s} {y+16*s}", 0.12, LIGHT),
          circ(x+28*s, y-2*s, 2.0*s, 0.12, DARK)]
    for i in range(3):
        b.append(p(f"M {x-8*s+i*8*s} {y-10*s} Q {x-2*s+i*8*s} {y} {x-10*s+i*8*s} {y+10*s}", 0.1, LIGHT))
    return b


def cattail(x, y, s=1.0):
    b = []
    for dx in (-18, 0, 18):
        b += [line(x+dx*s, y+34*s, x+dx*s, y-30*s, 0.16, DARK),
              p(f"M {x+dx*s} {y-30*s} Q {x+dx*s+4*s} {y-22*s} {x+dx*s} {y-6*s} Q {x+dx*s-4*s} {y-22*s} {x+dx*s} {y-30*s} Z", 0.18, DARK),
              p(f"M {x+dx*s} {y+20*s} Q {x+dx*s-14*s} {y+8*s} {x+dx*s-18*s} {y-8*s}", 0.1, LIGHT)]
    return b


def willow(x, y, s=1.0):
    b = [line(x, y+36*s, x, y-28*s, 0.24, DARK)]
    for i in range(5):
        yy = y-18*s-i*4*s
        b.append(p(f"M {x} {yy} Q {x-24*s} {yy-14*s} {x-40*s} {yy+20*s}", 0.15, DARK))
        b.append(p(f"M {x} {yy} Q {x+24*s} {yy-14*s} {x+40*s} {yy+20*s}", 0.15, DARK))
        for j in range(4):
            b.append(line(x-34*s+j*8*s, yy-2*s+j*2*s, x-36*s+j*8*s, yy+10*s+j*2*s, 0.09, LIGHT))
    return b


def bird_fly(x, y, s=1.0):
    return [p(f"M {x-26*s} {y} Q {x-10*s} {y-16*s} {x} {y-2*s} Q {x+10*s} {y-16*s} {x+26*s} {y}", 0.2, DARK),
            p(f"M {x} {y-2*s} Q {x-4*s} {y+10*s} {x} {y+22*s} Q {x+4*s} {y+10*s} {x} {y-2*s} Z", 0.14, LIGHT)]


def bow_reverse(x, y, s=1.0):
    b = [p(f"M {x-42*s} {y+18*s} Q {x-56*s} {y-20*s} {x-22*s} {y-34*s} Q {x} {y-24*s} {x+30*s} {y-34*s} Q {x+58*s} {y-16*s} {x+38*s} {y+18*s}", 0.26, DARK),
         p(f"M {x-42*s} {y+18*s} Q {x} {y-8*s} {x+38*s} {y+18*s}", 0.18, RED),
         line(x-42*s, y+18*s, x+38*s, y+18*s, 0.16, DARK)]
    for i in range(3):
        b.append(line(x-30*s+i*24*s, y-10*s, x-26*s+i*24*s, y+16*s, 0.1, LIGHT))
    return b


def old_horse(x, y, s=1.0):
    return horse_profile(x, y, s) + [p(f"M {x+30*s} {y+8*s} Q {x+42*s} {y+18*s} {x+30*s} {y+26*s}", 0.1, LIGHT)]


def foal(x, y, s=1.0):
    return horse_profile(x, y+12*s, s*0.55)


def fox_fur(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-18*s} Q {x-38*s} {y+16*s} {x-22*s} {y+34*s} L {x+22*s} {y+34*s} Q {x+38*s} {y+16*s} {x+30*s} {y-18*s} Q {x} {y-30*s} {x-30*s} {y-18*s} Z", 0.28, DARK),
         p(f"M {x-30*s} {y-18*s} Q {x} {y-36*s} {x+30*s} {y-18*s}", 0.16, DARK),
         line(x, y-28*s, x, y+34*s, 0.14, LIGHT),
         p(f"M {x-28*s} {y+2*s} Q {x-42*s} {y+8*s} {x-44*s} {y+22*s}", 0.14, LIGHT),
         p(f"M {x+28*s} {y+2*s} Q {x+42*s} {y+8*s} {x+44*s} {y+22*s}", 0.14, LIGHT)]
    for i in range(5):
        b.append(line(x-24*s+i*12*s, y-16*s, x-22*s+i*12*s, y-6*s, 0.08, LIGHT))
    return b


def straw_hat(x, y, s=1.0):
    b = [p(f"M {x-40*s} {y+8*s} Q {x} {y-32*s} {x+40*s} {y+8*s} Q {x} {y+16*s} {x-40*s} {y+8*s} Z", 0.24, DARK)]
    for i in range(7):
        b.append(line(x-34*s+i*11*s, y+4*s, x-30*s+i*11*s, y-10*s, 0.1, LIGHT))
    return b


def cloth_cap(x, y, s=1.0):
    return [p(f"M {x-24*s} {y+8*s} Q {x-22*s} {y-18*s} {x} {y-22*s} Q {x+22*s} {y-18*s} {x+24*s} {y+8*s} Q {x} {y+14*s} {x-24*s} {y+8*s} Z", 0.24, DARK),
            line(x-24*s, y+4*s, x+24*s, y+4*s, 0.12, DARK)]


def ear_plug(x, y, s=1.0):
    return [circ(x, y, 8*s, 0.18, DARK), circ(x, y, 3*s, 0.12, LIGHT),
            line(x, y+8*s, x, y+20*s, 0.12, DARK), circ(x, y+22*s, 2*s, 0.1, DARK)]


def hair_curl(x, y, s=1.0):
    b = [p(f"M {x-14*s} {y+24*s} Q {x-26*s} {y} {x-10*s} {y-16*s} Q {x+6*s} {y-28*s} {x+14*s} {y-6*s} Q {x+18*s} {y+10*s} {x+4*s} {y+18*s}", 0.2, DARK)]
    for i in range(3):
        b.append(p(f"M {x-6*s+i*5*s} {y+8*s} Q {x+2*s+i*4*s} {y-4*s} {x+8*s+i*3*s} {y+4*s}", 0.1, LIGHT))
    return b


def lowland(x, y, s=1.0):
    return [line(x-56*s, y+28*s, x+56*s, y+28*s, 0.14, LIGHT),
            line(x-44*s, y+22*s, x+44*s, y+22*s, 0.1, LIGHT)] + water(x, y+16*s, 100*s, 0.7)


def white_flower(x, y, s=1.0):
    b = []
    for dx in (-16, 0, 16):
        b += [line(x+dx*s, y+34*s, x+dx*s, y-24*s, 0.14, DARK),
              p(f"M {x+dx*s} {y-24*s} Q {x+dx*s+6*s} {y-30*s} {x+dx*s} {y-36*s} Q {x+dx*s-6*s} {y-30*s} {x+dx*s} {y-24*s} Z", 0.16, LIGHT)]
    return b


def heron(x, y, s=1.0):
    return [p(f"M {x-18*s} {y+10*s} Q {x-22*s} {y-14*s} {x-2*s} {y-22*s} Q {x+14*s} {y-24*s} {x+18*s} {y-8*s} Q {x+22*s} {y+8*s} {x+8*s} {y+16*s} L {x-14*s} {y+16*s} Z", 0.26, DARK),
            line(x+2*s, y+16*s, x-2*s, y+34*s, 0.12, LIGHT),
            line(x+10*s, y+16*s, x+14*s, y+34*s, 0.12, LIGHT),
            p(f"M {x+18*s} {y-8*s} Q {x+30*s} {y-18*s} {x+38*s} {y-14*s} Q {x+30*s} {y-8*s} {x+24*s} {y-6*s}", 0.14, DARK)]


def wall_city(x, y, s=1.0):
    b = [p(f"M {x-44*s} {y+34*s} L {x-44*s} {y-10*s} L {x-36*s} {y-10*s} L {x-36*s} {y-18*s} L {x-28*s} {y-18*s} L {x-28*s} {y-10*s} L {x-20*s} {y-10*s} L {x-20*s} {y-18*s} L {x-12*s} {y-18*s} L {x-12*s} {y-10*s} L {x+2*s} {y-10*s} L {x+2*s} {y+34*s}", 0.26, DARK),
         line(x-30*s, y+34*s, x-30*s, y-2*s, 0.1, LIGHT),
         line(x-12*s, y+34*s, x-12*s, y-2*s, 0.1, LIGHT)]
    return b


def food_bowl(x, y, s=1.0):
    return dou(x, y, s*0.8)


def f221a():
    return mfig("鱼藻　鱼首·鱼尾·依蒲", "鱼在在藻，有颁其首",
                [(lambda x, y: fish(x, y+6, 1.1, head_big=True) + water(x, y+28, 130, 0.6), "有颁其首"),
                 (lambda x, y: fish(x, y+6, 1.0, long_tail=True) + water(x, y+28, 130, 0.6), "有莘其尾"),
                 (lambda x, y: fish(x+10, y+14, 0.85) + cattail(x-34, y+6, 0.8), "依于其蒲")],
                "图一 · 鱼藻　鱼在在藻，有颁其首", "鱼在在藻，有颁其首。", "二百二十一")


def f221b():
    return bfig("鱼藻　鱼·水·居", "鱼得水，王得居",
                [("鱼", "鱼在藻、依蒲；有可藏可依，才安", "鱼"),
                 ("水", "藻与蒲是水之所有；水不空，鱼不孤", "水"),
                 ("居", "王在镐、那其居；居安，酒才乐", "居")],
                "鱼可泳，王不可失居；酒不是乐，安才是乐。", "二百二十一")


def f222a():
    return mfig("采菽　筐筥·路车·赤芾", "采菽采菽，筐之筥之",
                [(lambda x, y: sheaf(x-16, y+10, 1.0) + R(x+18, y-8, 34, 28) + R(x+54, y-2, 30, 22), "筐之筥之"),
                 (lambda x, y: cart(x-24, y+10, 0.7) + horse_profile(x+46, y+10, 0.55), "路车乘马"),
                 (lambda x, y: knee_guard(x, y+10, 0.8) + flag(x+44, y-6, 0.55), "赤芾邪幅")],
                "图一 · 采菽　采菽采菽，筐之筥之", "采菽采菽，筐之筥之。", "二百二十二")


def f222b():
    return bfig("采菽　锡·藩·福", "朝礼有物，赐命有典",
                [("锡", "路车乘马、玄衮及黼；赐不是空言", "锡"),
                 ("藩", "殿天子之邦；受赐也受任", "藩"),
                 ("福", "天子葵之、福禄膍之；福有系有厚", "福")],
                "菽可采，礼不可空；诸侯来朝，天子有以予之。", "二百二十二")


def f223a():
    return mfig("角弓　角弓·老马·雪日", "骍骍角弓，翩其反矣",
                [(lambda x, y: bow_reverse(x, y+8, 1.0), "翩其反矣"),
                 (lambda x, y: old_horse(x-34, y+8, 0.7) + foal(x+30, y+18, 0.5), "老马为驹"),
                 (lambda x, y: cloud(x, y-14, 0.65) + snowgrains(x, y+18, 0.9) + circ(x+42, y-22, 8, 0.16, RED), "见晛曰消")],
                "图一 · 角弓　骍骍角弓，翩其反矣", "骍骍角弓，翩其反矣。", "二百二十三")


def f223b():
    return bfig("角弓　亲·教·怨", "亲亲之教自上起",
                [("亲", "兄弟昬姻，无胥远；亲远则族散", "亲"),
                 ("教", "尔之教矣，民胥效矣；上做下学", "教"),
                 ("怨", "莫肯下遗，式居娄骄；骄则如蛮", "怨")],
                "弓不可反，亲不可远；上疏一尺，下疏一丈。", "二百二十三")


def f224a():
    return mfig("菀柳　柳·鸟·天", "有菀者柳，不尚息焉",
                [(lambda x, y: willow(x, y+10, 0.9), "有菀者柳"),
                 (lambda x, y: bird_fly(x, y-2, 0.8) + L(x-54, y+34, x+54, y+34, 0.12, LIGHT), "有鸟高飞"),
                 (lambda x, y: mountain(x, y+34, 0.5) + L(x-54, y-30, x+54, y-34, 0.14, LIGHT) + C(x+38, y-30, 2, 0.1, LIGHT), "亦傅于天")],
                "图一 · 菀柳　有菀者柳，不尚息焉", "有菀者柳，不尚息焉。", "二百二十四")


def f224b():
    return bfig("菀柳　柳·天·心", "王不可近，信不可恃",
                [("柳", "柳可荫而不尚息；荫在信不在", "柳"),
                 ("天", "鸟高飞亦傅天；鸟有至，人有涯", "天"),
                 ("心", "彼人之心，于何其臻；心无至，故凶", "心")],
                "柳可荫，王不可昵；鸟有至，人心无至。", "二百二十四")


def f225a():
    return mfig("都人士　狐裘·台笠·充耳", "狐裘黄黄，其容不改",
                [(lambda x, y: fox_fur(x, y+8, 0.9), "狐裘黄黄"),
                 (lambda x, y: straw_hat(x, y-2, 0.9) + cloth_cap(x, y+18, 0.7), "台笠缁撮"),
                 (lambda x, y: ear_plug(x-18, y-8, 0.7) + hair_curl(x+24, y+8, 0.7), "充耳琇实")],
                "图一 · 都人士　狐裘黄黄，其容不改", "彼都人士，狐裘黄黄。", "二百二十五")


def f225b():
    return bfig("都人士　衣·容·望", "衣服有常，民德归壹",
                [("衣", "狐裘、台笠、缁撮；野处也有服", "衣"),
                 ("容", "容不改、言有章；有常才可望", "容"),
                 ("望", "行归于周，万民所望；望在常不在位", "望")],
                "衣冠有常，则民德归一；我不见兮，是不见常。", "二百二十五")


def f226a():
    return mfig("采绿　绿·蓝·钓", "终朝采绿，不盈一匊",
                [(lambda x, y: artemisia(x-18, y+8, 0.7) + sheaf(x+18, y+14, 0.5), "采绿"),
                 (lambda x, y: artemisia(x-12, y+8, 0.7) + L(x-40, y+28, x+40, y+28, 0.12, LIGHT), "采蓝"),
                 (lambda x, y: fish(x-24, y+8, 0.55) + fish(x+22, y+14, 0.5) + L(x-52, y-4, x+52, y-18, 0.1, LIGHT), "鲂及鱮")],
                "图一 · 采绿　终朝采绿，不盈一匊", "终朝采绿，不盈一匊。", "二百二十六")


def f226b():
    return bfig("采绿　采·期·观", "心不在采，期不在日",
                [("采", "终朝不盈一匊；心不在，手也不在", "采"),
                 ("期", "五日为期，六日不詹；期过则怨", "期"),
                 ("观", "鲂鱮之多，薄言观者；鱼多更见人少", "观")],
                "采得少，不是手慢，是等人；鱼得多，更见其不在。", "二百二十六")


def f227a():
    return mfig("黍苗　黍苗·任辇·谢功", "芃芃黍苗，阴雨膏之",
                [(lambda x, y: millet(x-26, y+16, 0.8) + millet(x+18, y+16, 0.8) + cloud(x, y-18, 0.55) + L(x-34, y-6, x-26, y+18, 0.1, LIGHT), "阴雨膏之"),
                 (lambda x, y: cart(x-26, y+10, 0.65) + horse_profile(x+44, y+12, 0.5) + L(x-52, y+34, x+52, y+34, 0.12, LIGHT), "我车我牛"),
                 (lambda x, y: wall_city(x, y+2, 0.8) + water(x+34, y+26, 70, 0.5), "肃肃谢功")],
                "图一 · 黍苗　芃芃黍苗，阴雨膏之", "芃芃黍苗，阴雨膏之。", "二百二十七")


def f227b():
    return bfig("黍苗　膏·营·宁", "功成而人归",
                [("膏", "阴雨膏苗；上不膏润，则苗不长", "膏"),
                 ("营", "召伯营谢；营为安民，不为夸地", "营"),
                 ("宁", "原隰平、泉流清，王心则宁；役者归，王才宁", "宁")],
                "苗得雨，役得劳；功成先归，王心才平。", "二百二十七")


def f228a():
    return mfig("隰桑　隰桑·三叶·心藏", "隰桑有阿，其叶有难",
                [(lambda x, y: mulberry_branch(x, y+16, 0.9) + lowland(x, y+30, 0.7), "隰桑有阿"),
                 (lambda x, y: mulberry_branch(x, y+16, 1.0) + L(x-52, y+30, x+52, y+30, 0.1, LIGHT), "其叶有难"),
                 (lambda x, y: person(x, y+12, 42, 15) + L(x-16, y+4, x, y-2, 0.12, DARK) + L(x, y-2, x+16, y+4, 0.12, DARK), "中心藏之")],
                "图一 · 隰桑　隰桑有阿，其叶有难", "隰桑有阿，其叶有难。", "二百二十八")


def f228b():
    return bfig("隰桑　见·德·藏", "爱而能藏",
                [("见", "既见君子，其乐如何；见其德便乐", "见"),
                 ("德", "德音孔胶；言可固，才可久", "德"),
                 ("藏", "中心藏之，何日忘之；藏得深，忘不得", "藏")],
                "爱不是占有，是藏；藏不是不说，是不轻说。", "二百二十八")


def f229a():
    return mfig("白华　菅茅·池稻·鹙鹤", "白华菅兮，白茅束兮",
                [(lambda x, y: white_flower(x-14, y+8, 0.8) + sheaf(x+24, y+12, 0.6), "白华菅兮"),
                 (lambda x, y: water(x, y+18, 130, 0.6) + field(x, y+30, 0.55) + L(x-40, y-2, x+40, y+14, 0.1, LIGHT), "滮池北流"),
                 (lambda x, y: heron(x-26, y+10, 0.65) + duck(x+26, y+16, 0.55), "有鹙在梁")],
                "图一 · 白华　白华菅兮，白茅束兮", "白华菅兮，白茅束兮。", "二百二十九")


def f229b():
    return bfig("白华　华·远·独", "名分倒置",
                [("华", "白华以白茅束；物各有耦", "华"),
                 ("远", "之子之远，耦断；耦断则独", "远"),
                 ("独", "俾我独兮；不是无人，是无耦", "独")],
                "白华失束，则白也失其白；名分一倒，独者不独。", "二百二十九")


def f230a():
    return mfig("绵蛮　黄鸟·后车·饮食", "绵蛮黄鸟，止于丘阿",
                [(lambda x, y: bird(x, y+6, 0.75) + mountain(x-10, y+34, 0.55), "止于丘阿"),
                 (lambda x, y: cart(x, y+8, 0.7) + L(x-52, y+34, x+52, y+34, 0.12, LIGHT), "命彼后车"),
                 (lambda x, y: food_bowl(x-26, y+10, 0.8) + sheaf(x+22, y+6, 0.55), "饮之食之")],
                "图一 · 绵蛮　绵蛮黄鸟，止于丘阿", "绵蛮黄鸟，止于丘阿。", "二百三十")


def f230b():
    return bfig("绵蛮　劳·饮·载", "仁要落成四事",
                [("劳", "道之云远，我劳如何；不是诉苦，是求通", "劳"),
                 ("饮", "饮之食之，教之诲之；仁先从口腹起", "饮"),
                 ("载", "命彼后车，谓之载之；特意，才叫不遗忘", "载")],
                "微臣不求高位，只求不被遗忘在路边。", "二百三十")


FIGS = [
    ("sj221a-yu-zao", f221a), ("sj221b-yu-de", f221b),
    ("sj222a-cai-shu", f222a), ("sj222b-xi-yu", f222b),
    ("sj223a-jiao-gong", f223a), ("sj223b-qin-qin", f223b),
    ("sj224a-wan-liu", f224a), ("sj224b-shang-tian", f224b),
    ("sj225a-du-ren-shi", f225a), ("sj225b-yi-fu", f225b),
    ("sj226a-cai-lu", f226a), ("sj226b-yuan-kuang", f226b),
    ("sj227a-shu-miao", f227a), ("sj227b-xie-gong", f227b),
    ("sj228a-xi-sang", f228a), ("sj228b-de-yin", f228b),
    ("sj229a-bai-hua", f229a), ("sj229b-du-ju", f229b),
    ("sj230a-mian-man", f230a), ("sj230b-hou-che", f230b),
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


# ============ 返工：名物图强化 ============
def leaf(cx, cy, ang, ln_, wid, w=0.22, color=DARK):
    import math
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    tip = (cx + dx * ln_, cy + dy * ln_)
    base = (cx - dx * ln_ * 0.25, cy - dy * ln_ * 0.25)
    c1 = (cx + dx * ln_ * 0.35 + nx * wid, cy + dy * ln_ * 0.35 + ny * wid)
    c2 = (cx + dx * ln_ * 0.65 + nx * wid * 0.6, cy + dy * ln_ * 0.65 + ny * wid * 0.6)
    c3 = (cx + dx * ln_ * 0.65 - nx * wid * 0.6, cy + dy * ln_ * 0.65 - ny * wid * 0.6)
    c4 = (cx + dx * ln_ * 0.35 - nx * wid, cy + dy * ln_ * 0.35 - ny * wid)
    return p("M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f" %
             (base[0], base[1], c1[0], c1[1], tip[0], tip[1], c2[0], c2[1], tip[0], tip[1], c3[0], c3[1], tip[0], tip[1], c4[0], c4[1], base[0], base[1]), w, color)


def soy(x, y, s=1.0):
    b = [line(x, y+42*s, x, y-26*s, 0.32, DARK),
         p(f"M {x} {y+28*s} Q {x-12*s} {y+16*s} {x-18*s} {y+4*s}", 0.2, DARK),
         p(f"M {x} {y+28*s} Q {x+12*s} {y+16*s} {x+18*s} {y+4*s}", 0.2, DARK)]
    for i, yy in enumerate((y-18, y-8, y+2)):
        b += [leaf(x-24*s, yy, 3.4, 14*s, 6*s), leaf(x+24*s, yy, -0.3, 14*s, 6*s),
              line(x, yy, x-24*s, yy, 0.12, LIGHT), line(x, yy, x+24*s, yy, 0.12, LIGHT)]
    for i in range(3):
        px = x + (-16 + i*16)*s
        b += [p(f"M {px} {y+10*s} Q {px-10*s} {y+2*s} {px-8*s} {y-12*s} Q {px+2*s} {y-4*s} {px+8*s} {y-12*s} Q {px+10*s} {y+2*s} {px} {y+10*s} Z", 0.18, DARK)]
        for j in range(3):
            b.append(circ(px-3*s+j*3*s, y+2*s-j*2*s, 1.3*s, 0.1, LIGHT))
    return b


def basket(x, y, w=36, h=30, handle=True):
    b = [p(f"M {x-w} {y-h} L {x+w} {y-h} L {x+w*0.78} {y+h} L {x-w*0.78} {y+h} Z", 0.3, DARK),
         p(f"M {x-w} {y-h} Q {x} {y-h-8} {x+w} {y-h} Q {x} {y-h+4} {x-w} {y-h}", 0.22, DARK)]
    for i in range(4):
        yy = y-h+8+i*7
        b += [line(x-w*0.94, yy, x+w*0.94, yy, 0.12, LIGHT)]
    for i in range(3):
        xx = x-w*0.6+i*w*0.6
        b += [line(xx, y-h, xx-w*0.08, y+h*0.9, 0.1, LIGHT)]
    if handle:
        b.append(p(f"M {x-w*0.8} {y-h} Q {x} {y-h-26} {x+w*0.8} {y-h}", 0.24, DARK))
    return b


def bow2(x, y, s=1.0):
    # 角弓：双弧弓臂，弓梢外翻，弦反张
    b = [p(f"M {x} {y} Q {x-12*s} {y-22*s} {x-24*s} {y-40*s} Q {x-34*s} {y-52*s} {x-44*s} {y-44*s} Q {x-36*s} {y-36*s} {x-30*s} {y-34*s}", 0.4, DARK),
         p(f"M {x} {y} Q {x-12*s} {y+22*s} {x-24*s} {y+40*s} Q {x-34*s} {y+52*s} {x-44*s} {y+44*s} Q {x-36*s} {y+36*s} {x-30*s} {y+34*s}", 0.4, DARK),
         line(x-30*s, y-34*s, x-30*s, y+34*s, 0.16, LIGHT),
         p(f"M {x-44*s} {y-44*s} Q {x+8*s} {y-8*s} {x+10*s} {y+4*s} Q {x+2*s} {y+10*s} {x-44*s} {y+44*s}", 0.3, RED),
         line(x-44*s, y-44*s, x-30*s, y-34*s, 0.16, DARK),
         line(x-44*s, y+44*s, x-30*s, y+34*s, 0.16, DARK)]
    for i in range(4):
        b += [line(x-4*s, y-8*s+i*5*s, x-18*s, y-6*s+i*5*s, 0.12, LIGHT)]
        b += [line(x-4*s, y-8*s+i*5*s, x-18*s, y-10*s+i*5*s, 0.1, LIGHT)]
    # 弓梢角饰
    for yy in (-44, 44):
        b.append(p(f"M {x-44*s} {y+yy*s} L {x-50*s} {y+(yy-4)*s} L {x-48*s} {y+(yy+6)*s} Z", 0.2, DARK))
    return b


def willow2(x, y, s=1.0):
    b = [p(f"M {x} {y+40*s} Q {x-4*s} {y+10*s} {x-2*s} {y-24*s}", 0.4, DARK),
         p(f"M {x-2*s} {y-12*s} Q {x-22*s} {y-26*s} {x-34*s} {y-38*s}", 0.3, DARK),
         p(f"M {x-2*s} {y-18*s} Q {x+22*s} {y-30*s} {x+34*s} {y-40*s}", 0.3, DARK),
         p(f"M {x-2*s} {y-24*s} Q {x-10*s} {y-44*s} {x-18*s} {y-48*s}", 0.24, DARK)]
    for i in range(7):
        sx = x-34*s + i*10*s
        sy = y-32*s + abs(i-3)*2.5*s
        b += [p(f"M {sx} {sy} Q {sx-2*s} {sy+26*s} {sx-8*s} {sy+54*s}", 0.14, DARK)]
        for j in range(5):
            yy = sy+10*s+j*9*s
            b.append(line(sx-1*s-j*0.6*s, yy, sx-6*s-j*0.6*s, yy+5*s, 0.1, LIGHT))
    b += [line(x-30*s, y+8*s, x-26*s, y-2*s, 0.16, DARK),
          line(x+30*s, y+8*s, x+26*s, y-2*s, 0.16, DARK)]
    return b


def fur2(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-24*s} Q {x-40*s} {y-8*s} {x-48*s} {y+14*s} L {x-36*s} {y+22*s} Q {x-28*s} {y+12*s} {x-26*s} {y+30*s} L {x+26*s} {y+30*s} Q {x+28*s} {y+12*s} {x+36*s} {y+22*s} L {x+48*s} {y+14*s} Q {x+40*s} {y-8*s} {x+30*s} {y-24*s} Z", 0.38, DARK),
         p(f"M {x-30*s} {y-24*s} Q {x} {y-34*s} {x+30*s} {y-24*s}", 0.24, DARK),
         p(f"M {x} {y-28*s} L {x} {y+30*s}", 0.18, LIGHT),
         p(f"M {x-30*s} {y-24*s} L {x-4*s} {y-12*s} L {x-2*s} {y+30*s}", 0.16, LIGHT),
         p(f"M {x+30*s} {y-24*s} L {x+4*s} {y-12*s} L {x+2*s} {y+30*s}", 0.16, LIGHT)]
    # 毛领
    for i in range(7):
        px = x-26*s+i*9*s
        b += [p(f"M {px} {y-26*s} Q {px+2*s} {y-36*s} {px+6*s} {y-28*s}", 0.13, DARK),
              line(px+2*s, y-30*s, px+1*s, y-20*s, 0.08, LIGHT)]
    # 皮毛短笔
    for i in range(6):
        px = x-24*s+i*8*s
        b.append(line(px, y-2*s, px+3*s, y+8*s, 0.08, LIGHT))
    return b


def straw_hat2(x, y, s=1.0):
    b = [p(f"M {x-42*s} {y+6*s} Q {x-36*s} {y-2*s} {x-10*s} {y-6*s} Q {x} {y-44*s} {x+10*s} {y-6*s} Q {x+36*s} {y-2*s} {x+42*s} {y+6*s} Q {x} {y+16*s} {x-42*s} {y+6*s} Z", 0.32, DARK),
         p(f"M {x-42*s} {y+6*s} Q {x} {y+18*s} {x+42*s} {y+6*s}", 0.2, DARK)]
    for i in range(9):
        b.append(line(x-30*s+i*7.5*s, y+4*s, x-4*s+i*1*s, y-34*s, 0.1, LIGHT))
    return b


def cloth_cap2(x, y, s=1.0):
    b = [p(f"M {x-24*s} {y+8*s} Q {x-26*s} {y-16*s} {x} {y-30*s} Q {x+26*s} {y-16*s} {x+24*s} {y+8*s} Q {x} {y+14*s} {x-24*s} {y+8*s} Z", 0.32, DARK),
         line(x-24*s, y+6*s, x+24*s, y+6*s, 0.16, DARK),
         p(f"M {x+18*s} {y+2*s} Q {x+30*s} {y+6*s} {x+28*s} {y+16*s}", 0.14, LIGHT)]
    return b


def ear2(x, y, s=1.0):
    b = [p(f"M {x-8*s} {y-26*s} Q {x+18*s} {y-28*s} {x+20*s} {y-2*s} Q {x+22*s} {y+18*s} {x+8*s} {y+26*s} Q {x-6*s} {y+30*s} {x-12*s} {y+12*s} Q {x-16*s} {y-2*s} {x-8*s} {y-26*s}", 0.34, DARK),
         p(f"M {x-2*s} {y-18*s} Q {x+10*s} {y-16*s} {x+10*s} {y+2*s} Q {x+10*s} {y+16*s} {x-2*s} {y+18*s}", 0.18, LIGHT),
         circ(x-8*s, y+22*s, 2.2*s, 0.14, DARK),
         line(x-8*s, y+24*s, x-8*s, y+38*s, 0.14, DARK),
         circ(x-8*s, y+42*s, 3.2*s, 0.16, DARK)]
    return b


def hair2(x, y, s=1.0):
    b = []
    for i in range(5):
        cx = x + (-20 + i*10)*s
        b.append(p(f"M {cx} {y+26*s} Q {cx-10*s} {y} {cx+2*s} {y-18*s} Q {cx+14*s} {y-6*s} {cx+8*s} {y+16*s}", 0.16, DARK))
    return b


def green2(x, y, s=1.0):
    b = []
    for i in range(3):
        sx = x + (-18 + i*18)*s
        b += [line(sx, y+38*s, sx+2*s, y-32*s, 0.22, DARK)]
        for j in range(4):
            yy = y-18*s + j*10*s
            b += [leaf(sx+2*s, yy, 0.5, 15*s, 3.5*s, 0.16),
                  leaf(sx+2*s, yy, 2.7, 15*s, 3.5*s, 0.16)]
        b.append(p(f"M {sx+2*s} {y-32*s} Q {sx+8*s} {y-40*s} {sx+14*s} {y-36*s}", 0.14, LIGHT))
        for j in range(4):
            b.append(line(sx+3*s+j*3*s, y-38*s, sx+5*s+j*3*s, y-30*s, 0.08, LIGHT))
    return b


def blue2(x, y, s=1.0):
    b = [line(x, y+38*s, x, y-26*s, 0.3, DARK)]
    for i in range(4):
        yy = y-18*s+i*12*s
        b += [leaf(x, yy, 3.5, 18*s, 8*s, 0.2), leaf(x, yy+4*s, -0.2, 18*s, 8*s, 0.2),
              line(x, yy, x-18*s, yy+2*s, 0.1, LIGHT)]
        b.append(circ(x, yy+1*s, 1.2*s, 0.1, RED))
    b.append(p(f"M {x} {y-26*s} Q {x-6*s} {y-38*s} {x-12*s} {y-40*s} Q {x-2*s} {y-32*s} {x+6*s} {y-30*s}", 0.14, DARK))
    return b


def millet2(x, y, s=1.0):
    b = [line(x, y+42*s, x, y-24*s, 0.3, DARK)]
    for i in range(4):
        side = -1 if i % 2 == 0 else 1
        yy = y-20*s + i*6*s
        ex = x + side*20*s
        ey = yy - 12*s
        b += [p(f"M {x} {yy} Q {x+side*12*s} {yy-12*s} {ex} {ey}", 0.18, DARK)]
        for j in range(4):
            px = x + side*(8+j*4)*s
            py = yy - (4+j*4)*s
            b.append(circ(px, py, 1.6*s, 0.1, DARK))
        b.append(p(f"M {ex} {ey} Q {ex+side*2*s} {ey+10*s} {ex-side*2*s} {ey+14*s}", 0.12, LIGHT))
    b.append(p(f"M {x} {y-24*s} Q {x-2*s} {y-38*s} {x} {y-44*s} Q {x+2*s} {y-38*s} {x+2*s} {y-24*s}", 0.18, DARK))
    return b


def ox(x, y, s=1.0):
    b = [p(f"M {x-32*s} {y-6*s} Q {x-34*s} {y-24*s} {x-10*s} {y-26*s} L {x+16*s} {y-24*s} Q {x+34*s} {y-22*s} {x+36*s} {y-6*s} L {x+34*s} {y+18*s} L {x+20*s} {y+20*s} L {x+18*s} {y-6*s} L {x-16*s} {y-6*s} L {x-18*s} {y+20*s} L {x-32*s} {y+18*s} Z", 0.32, DARK),
         p(f"M {x+30*s} {y-18*s} L {x+46*s} {y-30*s} L {x+48*s} {y-22*s} L {x+40*s} {y-16*s}", 0.26, DARK),
         p(f"M {x+40*s} {y-26*s} Q {x+44*s} {y-34*s} {x+48*s} {y-30*s}", 0.18, DARK),
         p(f"M {x+46*s} {y-22*s} Q {x+52*s} {y-12*s} {x+50*s} {y-4*s}", 0.16, DARK),
         p(f"M {x-32*s} {y-6*s} Q {x-42*s} {y+8*s} {x-42*s} {y+22*s}", 0.16, LIGHT)]
    for i in range(3):
        b.append(line(x-22*s+i*26*s, y+18*s, x-20*s+i*26*s, y+40*s, 0.22, DARK))
    return b


def wall2(x, y, s=1.0):
    b = [p(f"M {x-56*s} {y+34*s} L {x-56*s} {y-10*s} L {x-48*s} {y-10*s} L {x-48*s} {y-18*s} L {x-40*s} {y-18*s} L {x-40*s} {y-10*s} L {x-28*s} {y-10*s} L {x-28*s} {y-18*s} L {x-20*s} {y-18*s} L {x-20*s} {y-10*s} L {x-8*s} {y-10*s} L {x-8*s} {y+34*s}", 0.32, DARK),
         p(f"M {x+2*s} {y+34*s} L {x+2*s} {y-8*s} L {x+24*s} {y-12*s} L {x+46*s} {y-6*s} L {x+48*s} {y+34*s}", 0.3, DARK),
         p(f"M {x-4*s} {y+34*s} L {x-4*s} {y+10*s} Q {x+8*s} {y-4*s} {x+20*s} {y+10*s} L {x+20*s} {y+34*s}", 0.28, DARK)]
    for i in range(3):
        b.append(line(x-52*s, y+4*s+i*8*s, x-10*s, y+4*s+i*8*s, 0.1, LIGHT))
    for i in range(2):
        b.append(line(x+6*s, y+6*s+i*8*s, x+44*s, y+6*s+i*8*s, 0.1, LIGHT))
    return b


def mulberry2(x, y, s=1.0):
    b = [p(f"M {x} {y+42*s} Q {x-4*s} {y+10*s} {x-2*s} {y-18*s}", 0.36, DARK),
         p(f"M {x-2*s} {y-8*s} Q {x-22*s} {y-26*s} {x-34*s} {y-34*s}", 0.28, DARK),
         p(f"M {x-2*s} {y-14*s} Q {x+22*s} {y-28*s} {x+34*s} {y-36*s}", 0.28, DARK),
         p(f"M {x-2*s} {y-18*s} Q {x-6*s} {y-38*s} {x-8*s} {y-46*s}", 0.22, DARK)]
    nodes = [(-34,-34),(-22,-26),(-8,-44),(-2,-18),(22,-28),(34,-36),(8,-34),(-14,-38)]
    for nx, ny in nodes:
        for j in range(3):
            ang = -0.6 + j*1.0 + (0.3 if nx > 0 else -0.2)
            b.append(leaf(x+nx*s, y+ny*s, ang, 12*s, 5*s, 0.18))
        if nx in (-22, 8, 34):
            b.append(circ(x+nx*s, y+(ny+8)*s, 2.4*s, 0.16, DARK))
    return b


def leaf3(x, y, s=1.0, dense=False):
    b = [line(x, y+34*s, x, y-28*s, 0.28, DARK)]
    for i in range(5):
        yy = y-20*s+i*11*s
        b += [leaf(x, yy, 3.4, 18*s, 7*s, 0.2), leaf(x, yy+3*s, -0.2, 18*s, 7*s, 0.2)]
        if dense:
            b.append(line(x-14*s, yy+2*s, x+14*s, yy+2*s, 0.1, LIGHT))
    return b


def seated(x, y, s=1.0):
    b = [p(f"M {x-24*s} {y+34*s} Q {x-20*s} {y+8*s} {x-12*s} {y-6*s} Q {x-8*s} {y-20*s} {x} {y-24*s} Q {x+10*s} {y-20*s} {x+14*s} {y-6*s} Q {x+26*s} {y+6*s} {x+30*s} {y+34*s}", 0.32, DARK),
         p(f"M {x-12*s} {y+2*s} Q {x-2*s} {y+14*s} {x+10*s} {y+4*s}", 0.16, LIGHT),
         p(f"M {x-2*s} {y+10*s} Q {x+8*s} {y+14*s} {x+16*s} {y+6*s}", 0.18, DARK),
         p(f"M {x-6*s} {y+28*s} Q {x+6*s} {y+34*s} {x+18*s} {y+30*s}", 0.12, LIGHT)]
    return b


def white2(x, y, s=1.0):
    b = []
    for i in range(3):
        sx = x + (-18 + i*18)*s
        b += [p(f"M {sx} {y+38*s} Q {sx-2*s} {y+4*s} {sx} {y-26*s}", 0.24, DARK)]
        for j in range(3):
            yy = y+8*s + j*9*s
            b += [p(f"M {sx} {yy} Q {sx-16*s} {yy+2*s} {sx-24*s} {yy+18*s}", 0.14, LIGHT),
                  p(f"M {sx} {yy+3*s} Q {sx+16*s} {yy+1*s} {sx+24*s} {yy+16*s}", 0.14, LIGHT)]
        for j in range(5):
            b.append(line(sx-8*s+j*4*s, y-28*s, sx-10*s+j*4*s, y-38*s, 0.08, LIGHT))
        b.append(p(f"M {sx-8*s} {y-28*s} Q {sx} {y-40*s} {sx+8*s} {y-28*s}", 0.14, DARK))
    b += [line(x-30*s, y+34*s, x-32*s, y+2*s, 0.16, LIGHT),
          line(x+30*s, y+34*s, x+32*s, y+4*s, 0.16, LIGHT),
          line(x-14*s, y+16*s, x+14*s, y+16*s, 0.2, RED)]
    return b


def pond_rice(x, y, s=1.0):
    b = [p(f"M {x-56*s} {y+18*s} Q {x-20*s} {y+8*s} {x+56*s} {y+18*s}", 0.24, DARK),
         p(f"M {x-56*s} {y+26*s} Q {x-20*s} {y+16*s} {x+56*s} {y+26*s}", 0.18, LIGHT)]
    for i in range(3):
        px = x + (-32 + i*28)*s
        py = y + 24*s
        for j in range(4):
            b.append(p(f"M {px} {py} Q {px-10*s+j*4*s} {py-18*s} {px-14*s+j*5*s} {py-34*s}", 0.14, DARK))
        for j in range(3):
            b.append(circ(px-8*s+j*5*s, py-34*s, 1.8*s, 0.12, DARK))
    return b


def heron2(x, y, s=1.0):
    b = [p(f"M {x-20*s} {y+8*s} Q {x-24*s} {y-10*s} {x-6*s} {y-18*s} Q {x+14*s} {y-20*s} {x+20*s} {y-4*s} Q {x+22*s} {y+12*s} {x+8*s} {y+18*s} L {x-16*s} {y+18*s} Z", 0.34, DARK),
         p(f"M {x+14*s} {y-16*s} Q {x+6*s} {y-34*s} {x+10*s} {y-56*s} L {x+18*s} {y-56*s} Q {x+16*s} {y-34*s} {x+22*s} {y-18*s}", 0.28, DARK),
         p(f"M {x+18*s} {y-56*s} L {x+34*s} {y-58*s} L {x+30*s} {y-54*s}", 0.22, DARK),
         p(f"M {x+20*s} {y-58*s} Q {x+26*s} {y-64*s} {x+32*s} {y-58*s}", 0.14, LIGHT),
         line(x+2*s, y+18*s, x-2*s, y+38*s, 0.18, DARK),
         line(x+10*s, y+18*s, x+14*s, y+38*s, 0.18, DARK),
         line(x-2*s, y+38*s, x-10*s, y+40*s, 0.14, LIGHT),
         line(x+14*s, y+38*s, x+22*s, y+40*s, 0.14, LIGHT)]
    return b


def duck2(x, y, s=1.0):
    b = [p(f"M {x-24*s} {y+4*s} Q {x-28*s} {y-10*s} {x-10*s} {y-16*s} Q {x+10*s} {y-18*s} {x+16*s} {y-6*s} Q {x+22*s} {y+2*s} {x+12*s} {y+10*s} L {x-16*s} {y+12*s} Z", 0.34, DARK),
         p(f"M {x+14*s} {y-10*s} Q {x+24*s} {y-22*s} {x+30*s} {y-20*s} L {x+34*s} {y-16*s} L {x+26*s} {y-14*s}", 0.24, DARK),
         p(f"M {x-24*s} {y+2*s} Q {x-34*s} {y-6*s} {x-36*s} {y-14*s}", 0.18, LIGHT),
         line(x-6*s, y+12*s, x-8*s, y+26*s, 0.16, DARK),
         line(x+4*s, y+12*s, x+6*s, y+26*s, 0.16, DARK)]
    return b


def bird_hill(x, y, s=1.0):
    # 先丘，后鸟，鸟栖丘脊
    b = [p(f"M {x-56*s} {y+40*s} Q {x-30*s} {y+4*s} {x-10*s} {y-8*s} Q {x+8*s} {y-18*s} {x+30*s} {y+2*s} Q {x+44*s} {y+16*s} {x+54*s} {y+40*s}", 0.28, LIGHT),
         p(f"M {x-30*s} {y+38*s} Q {x-16*s} {y+18*s} {x-2*s} {y+14*s}", 0.14, LIGHT)]
    b += [p(f"M {x-14*s} {y-32*s} Q {x-4*s} {y-48*s} {x+8*s} {y-46*s} Q {x+18*s} {y-44*s} {x+22*s} {y-32*s} Q {x+24*s} {y-20*s} {x+10*s} {y-18*s} Q {x-4*s} {y-18*s} {x-12*s} {y-24*s} Z", 0.34, DARK),
          p(f"M {x+20*s} {y-38*s} L {x+36*s} {y-40*s} L {x+32*s} {y-34*s} L {x+20*s} {y-32*s}", 0.22, DARK),
          p(f"M {x-12*s} {y-30*s} Q {x+2*s} {y-34*s} {x+14*s} {y-28*s}", 0.14, LIGHT),
          p(f"M {x-8*s} {y-18*s} Q {x-16*s} {y-6*s} {x-22*s} {y+2*s}", 0.16, LIGHT),
          line(x+2*s, y-18*s, x+2*s, y-4*s, 0.12, DARK),
          line(x+10*s, y-18*s, x+10*s, y-4*s, 0.12, DARK)]
    return b


def jug2(x, y, s=1.0):
    b = [p(f"M {x-18*s} {y+34*s} Q {x-20*s} {y+10*s} {x-12*s} {y-6*s} L {x-6*s} {y-12*s} L {x+6*s} {y-12*s} L {x+12*s} {y-6*s} Q {x+20*s} {y+10*s} {x+18*s} {y+34*s} Z", 0.32, DARK),
         p(f"M {x-6*s} {y-12*s} Q {x} {y-20*s} {x+6*s} {y-12*s}", 0.16, LIGHT),
         p(f"M {x+16*s} {y+10*s} Q {x+28*s} {y+4*s} {x+30*s} {y-4*s}", 0.22, DARK),
         line(x-18*s, y-2*s, x+18*s, y-2*s, 0.14, RED)]
    return b


def bowl2(x, y, s=1.0):
    b = [p(f"M {x-24*s} {y-6*s} Q {x} {y+2*s} {x+24*s} {y-6*s} Q {x+22*s} {y+16*s} {x} {y+24*s} Q {x-22*s} {y+16*s} {x-24*s} {y-6*s} Z", 0.3, DARK),
         p(f"M {x-24*s} {y-6*s} Q {x} {y-18*s} {x+24*s} {y-6*s}", 0.18, LIGHT),
         p(f"M {x-14*s} {y+2*s} Q {x} {y-8*s} {x+14*s} {y+2*s}", 0.14, LIGHT),
         line(x, y+24*s, x, y+34*s, 0.12, LIGHT),
         p(f"M {x-8*s} {y+34*s} Q {x} {y+40*s} {x+8*s} {y+34*s}", 0.12, LIGHT)]
    for i in range(3):
        b.append(p(f"M {x-8*s+i*8*s} {y-10*s} Q {x-6*s+i*8*s} {y-18*s} {x-8*s+i*8*s} {y-22*s}", 0.08, LIGHT))
    return b


# ---------- 重定义十张名物图 ----------
def f221a():
    return mfig("鱼藻　鱼首·鱼尾·依蒲", "鱼在在藻，有颁其首",
                [(lambda x, y: fish(x, y+8, 1.18, head_big=True) + water(x, y+30, 130, 0.7), "有颁其首"),
                 (lambda x, y: fish(x, y+8, 1.0, long_tail=True) + water(x, y+30, 130, 0.7), "有莘其尾"),
                 (lambda x, y: fish(x+18, y+16, 0.9) + cattail(x-40, y+8, 0.9), "依于其蒲")],
                "图一 · 鱼藻　鱼在在藻，有颁其首", "鱼在在藻，有颁其首。", "二百二十一")


def f222a():
    return mfig("采菽　菽·筐筥·路车", "采菽采菽，筐之筥之",
                [(lambda x, y: soy(x-28, y+6, 0.85) + basket(x+28, y+8, 26, 22), "筐之筥之"),
                 (lambda x, y: cart(x+16, y+12, 0.6) + ox(x-34, y+18, 0.55), "路车乘牛"),
                 (lambda x, y: knee_guard(x-18, y+8, 0.8) + flag(x+34, y-2, 0.6), "赤芾邪幅")],
                "图一 · 采菽　采菽采菽，筐之筥之", "采菽采菽，筐之筥之。", "二百二十二")


def f223a():
    return mfig("角弓　角弓·老马·雪日", "骍骍角弓，翩其反矣",
                [(lambda x, y: bow2(x+8, y+6, 0.9), "翩其反矣"),
                 (lambda x, y: horse_profile(x-34, y+12, 0.72) + foal(x+30, y+24, 0.5), "老马为驹"),
                 (lambda x, y: cloud(x-8, y-18, 0.7) + snowgrains(x+6, y+20, 1.0) + circ(x+44, y-26, 9, 0.18, RED), "见晛曰消")],
                "图一 · 角弓　骍骍角弓，翩其反矣", "骍骍角弓，翩其反矣。", "二百二十三")


def f224a():
    return mfig("菀柳　柳·鸟·天", "有菀者柳，不尚息焉",
                [(lambda x, y: willow2(x, y+10, 0.95), "有菀者柳"),
                 (lambda x, y: bird_fly(x, y-6, 0.95) + L2(x-54, y+32, x+54, y+32, 0.12, LIGHT), "有鸟高飞"),
                 (lambda x, y: mountain(x, y+36, 0.55) + L2(x-54, y-32, x+54, y-34, 0.14, LIGHT) + circ(x+40, y-32, 3, 0.1, LIGHT), "亦傅于天")],
                "图一 · 菀柳　有菀者柳，不尚息焉", "有菀者柳，不尚息焉。", "二百二十四")


def f225a():
    return mfig("都人士　狐裘·台笠·充耳", "狐裘黄黄，其容不改",
                [(lambda x, y: fur2(x, y+8, 1.0), "狐裘黄黄"),
                 (lambda x, y: straw_hat2(x-22, y-2, 0.75) + cloth_cap2(x+26, y+8, 0.72), "台笠缁撮"),
                 (lambda x, y: ear2(x-24, y+4, 0.75) + hair2(x+22, y+2, 0.8), "充耳琇实")],
                "图一 · 都人士　狐裘黄黄，其容不改", "彼都人士，狐裘黄黄。", "二百二十五")


def f226a():
    return mfig("采绿　绿·蓝·钓", "终朝采绿，不盈一匊",
                [(lambda x, y: green2(x-16, y+8, 0.85) + basket(x+30, y+18, 18, 14, handle=False), "采绿"),
                 (lambda x, y: blue2(x-14, y+8, 0.9) + basket(x+30, y+18, 18, 14, handle=False), "采蓝"),
                 (lambda x, y: fish(x-20, y+10, 0.55) + fish(x+22, y+20, 0.5) + P2(f"M {x-48} {y-18} Q {x+20} {y-34} {x+50} {y+6}", 0.12, LIGHT), "鲂及鱮")],
                "图一 · 采绿　终朝采绿，不盈一匊", "终朝采绿，不盈一匊。", "二百二十六")


def f227a():
    return mfig("黍苗　黍穗·车牛·谢邑", "芃芃黍苗，阴雨膏之",
                [(lambda x, y: millet2(x-26, y+12, 0.9) + millet2(x+20, y+14, 0.8) + cloud(x-4, y-14, 0.6) + L2(x-30, y-2, x-22, y+16, 0.08, LIGHT), "阴雨膏之"),
                 (lambda x, y: cart(x+18, y+14, 0.6) + ox(x-28, y+20, 0.55), "我车我牛"),
                 (lambda x, y: wall2(x, y+4, 0.9) + water(x+30, y+30, 74, 0.5), "肃肃谢功")],
                "图一 · 黍苗　芃芃黍苗，阴雨膏之", "芃芃黍苗，阴雨膏之。", "二百二十七")


def f228a():
    return mfig("隰桑　隰桑·三叶·心藏", "隰桑有阿，其叶有难",
                [(lambda x, y: mulberry2(x, y+14, 0.9) + lowland(x, y+32, 0.6), "隰桑有阿"),
                 (lambda x, y: leaf3(x, y+8, 1.0), "其叶有难"),
                 (lambda x, y: seated(x, y+10, 0.9), "中心藏之")],
                "图一 · 隰桑　隰桑有阿，其叶有难", "隰桑有阿，其叶有难。", "二百二十八")


def f229a():
    return mfig("白华　菅茅·池稻·鹙鹤", "白华菅兮，白茅束兮",
                [(lambda x, y: white2(x-10, y+8, 0.9) + basket(x+34, y+18, 16, 12, handle=False), "白华菅兮"),
                 (lambda x, y: pond_rice(x, y+6, 0.9), "滮池北流"),
                 (lambda x, y: heron2(x-24, y+12, 0.62) + duck2(x+30, y+18, 0.6), "有鹙在梁")],
                "图一 · 白华　白华菅兮，白茅束兮", "白华菅兮，白茅束兮。", "二百二十九")


def f230a():
    return mfig("绵蛮　黄鸟·后车·饮食", "绵蛮黄鸟，止于丘阿",
                [(lambda x, y: bird_hill(x, y+6, 0.9), "止于丘阿"),
                 (lambda x, y: cart(x-4, y+10, 0.7) + L2(x-52, y+34, x+52, y+34, 0.12, LIGHT), "命彼后车"),
                 (lambda x, y: jug2(x-24, y+8, 0.75) + bowl2(x+24, y+10, 0.8), "饮之食之")],
                "图一 · 绵蛮　绵蛮黄鸟，止于丘阿", "绵蛮黄鸟，止于丘阿。", "二百三十")

FIGS = [
    ("sj221a-yu-zao", f221a), ("sj221b-yu-de", f221b),
    ("sj222a-cai-shu", f222a), ("sj222b-xi-yu", f222b),
    ("sj223a-jiao-gong", f223a), ("sj223b-qin-qin", f223b),
    ("sj224a-wan-liu", f224a), ("sj224b-shang-tian", f224b),
    ("sj225a-du-ren-shi", f225a), ("sj225b-yi-fu", f225b),
    ("sj226a-cai-lu", f226a), ("sj226b-yuan-kuang", f226b),
    ("sj227a-shu-miao", f227a), ("sj227b-xie-gong", f227b),
    ("sj228a-xi-sang", f228a), ("sj228b-de-yin", f228b),
    ("sj229a-bai-hua", f229a), ("sj229b-du-ju", f229b),
    ("sj230a-mian-man", f230a), ("sj230b-hou-che", f230b),
]
if __name__ == "__main__":
    main()


# ============ 第三次返工：可辨识度 ============
def soy2(x, y, s=1.0):
    b = [line(x, y+44*s, x, y-28*s, 0.36, DARK)]
    for i in range(3):
        yy = y-8*s+i*12*s
        side = -1 if i % 2 == 0 else 1
        b += [p(f"M {x} {yy} Q {x+side*12*s} {yy-6*s} {x+side*22*s} {yy-2*s}", 0.24, DARK)]
        for j in range(3):
            b.append(leaf(x+side*(18+j*2)*s, yy+(-4+j*4)*s, (2.9 if side<0 else 0.2), 10*s, 4.5*s, 0.18))
    # 豆荚：长而弯，三粒可数
    for i in range(4):
        px = x + (-18 + i*12)*s
        b += [p(f"M {px} {y+8*s} Q {px-6*s} {y-2*s} {px-4*s} {y-22*s} Q {px+2*s} {y-10*s} {px+4*s} {y+8*s} Q {px} {y+12*s} {px} {y+8*s} Z", 0.22, DARK)]
        for j in range(3):
            b.append(circ(px-1*s, y-2*s-j*6*s, 1.4*s, 0.1, LIGHT))
    return b


def basket2(x, y, w=26, h=22):
    b = [p(f"M {x-w} {y-h} L {x+w} {y-h} L {x+w*0.76} {y+h} L {x-w*0.76} {y+h} Z", 0.32, DARK),
         p(f"M {x-w} {y-h} Q {x} {y-h-8} {x+w} {y-h} Q {x} {y-h+4} {x-w} {y-h}", 0.22, DARK)]
    for i in range(4):
        b.append(line(x-w*0.96, y-h+7+i*7, x+w*0.96, y-h+7+i*7, 0.1, LIGHT))
    for i in range(3):
        b.append(line(x-w*0.6+i*w*0.6, y-h, x-w*0.68+i*w*0.6, y+h*0.9, 0.1, LIGHT))
    b += [p(f"M {x-w*0.8} {y-h} Q {x} {y-h-24} {x+w*0.8} {y-h}", 0.24, DARK)]
    for i in range(4):
        b.append(circ(x-w*0.6+i*w*0.4, y+2, 1.5, 0.1, DARK))
    return b


def ox2(x, y, s=1.0):
    b = [p(f"M {x-36*s} {y-8*s} Q {x-38*s} {y-28*s} {x-12*s} {y-30*s} L {x+14*s} {y-28*s} Q {x+32*s} {y-26*s} {x+34*s} {y-8*s} L {x+32*s} {y+18*s} L {x+18*s} {y+20*s} L {x+16*s} {y-8*s} L {x-16*s} {y-8*s} L {x-18*s} {y+20*s} L {x-32*s} {y+18*s} Z", 0.36, DARK),
         p(f"M {x+28*s} {y-20*s} L {x+44*s} {y-32*s} L {x+48*s} {y-24*s} L {x+38*s} {y-18*s}", 0.3, DARK),
         p(f"M {x+42*s} {y-28*s} Q {x+46*s} {y-40*s} {x+52*s} {y-36*s} Q {x+52*s} {y-28*s} {x+48*s} {y-22*s}", 0.2, DARK),
         p(f"M {x+36*s} {y-20*s} Q {x+50*s} {y-10*s} {x+48*s} {y+2*s}", 0.2, DARK),
         p(f"M {x-36*s} {y-10*s} Q {x-46*s} {y+6*s} {x-44*s} {y+20*s}", 0.18, LIGHT),
         p(f"M {x-4*s} {y-30*s} Q {x} {y-40*s} {x+6*s} {y-30*s}", 0.14, LIGHT)]
    for i in range(4):
        b.append(line(x-24*s+i*16*s, y+18*s, x-22*s+i*16*s, y+42*s, 0.24, DARK))
    return b


def bow3(x, y, s=1.0):
    b = bow2(x, y, s)
    # 箭：搭在弦上，箭头向右
    b += [line(x+2*s, y+2*s, x+48*s, y-10*s, 0.2, DARK),
          p(f"M {x+48*s} {y-10*s} L {x+38*s} {y-16*s} L {x+40*s} {y-6*s} Z", 0.16, DARK),
          p(f"M {x+2*s} {y+2*s} L {x-2*s} {y-2*s} L {x+4*s} {y-4*s} L {x+8*s} {y+2*s} Z", 0.14, DARK),
          line(x+4*s, y-2*s, x+8*s, y-6*s, 0.1, LIGHT)]
    return b


def willow3(x, y, s=1.0):
    b = [p(f"M {x} {y+42*s} Q {x-4*s} {y+14*s} {x-2*s} {y-24*s}", 0.42, DARK)]
    branches = [(-30,-34),(-18,-44),(16,-46),(32,-34),(-4,-50)]
    for bx, by in branches:
        b += [p(f"M {x-2*s} {y-6*s} Q {x+bx*0.6*s} {y+by*0.7*s} {x+bx*s} {y+by*s}", 0.28, DARK)]
    for i in range(9):
        sx = x-34*s+i*8.5*s
        sy = y-34*s + abs(i-4)*2.2*s
        b += [p(f"M {sx} {sy} Q {sx-3*s} {sy+28*s} {sx-9*s} {sy+58*s}", 0.15, DARK)]
        for j in range(6):
            yy = sy+10*s+j*8*s
            b += [line(sx-1*s-j*0.6*s, yy, sx-6*s-j*0.6*s, yy+5*s, 0.08, LIGHT),
                  line(sx-1*s-j*0.6*s, yy, sx+2*s-j*0.4*s, yy+5*s, 0.08, LIGHT)]
    return b


def bird_big(x, y, s=1.0):
    b = [p(f"M {x-20*s} {y-4*s} Q {x-18*s} {y-22*s} {x} {y-24*s} Q {x+16*s} {y-24*s} {x+18*s} {y-8*s} Q {x+18*s} {y+8*s} {x} {y+10*s} Q {x-18*s} {y+8*s} {x-20*s} {y-4*s} Z", 0.36, DARK),
         circ(x+10*s, y-28*s, 7*s, 0.3, DARK),
         p(f"M {x+16*s} {y-30*s} L {x+28*s} {y-32*s} L {x+24*s} {y-26*s} Z", 0.2, DARK),
         circ(x+12*s, y-30*s, 1.2*s, 0.12, DARK),
         p(f"M {x-18*s} {y-6*s} L {x-38*s} {y-12*s} L {x-36*s} {y-2*s} L {x-18*s} {y+4*s}", 0.24, DARK),
         p(f"M {x-2*s} {y-20*s} Q {x+8*s} {y-12*s} {x+14*s} {y-2*s}", 0.16, LIGHT),
         line(x-6*s, y+10*s, x-8*s, y+24*s, 0.16, DARK),
         line(x+4*s, y+10*s, x+6*s, y+24*s, 0.16, DARK)]
    for i in range(3):
        b.append(line(x-14*s+i*14*s, y-16*s, x-10*s+i*14*s, y-6*s, 0.08, LIGHT))
    return b


def fur3(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-20*s} L {x-52*s} {y+6*s} L {x-42*s} {y+18*s} L {x-26*s} {y+4*s} L {x-22*s} {y+30*s} L {x+22*s} {y+30*s} L {x+26*s} {y+4*s} L {x+42*s} {y+18*s} L {x+52*s} {y+6*s} L {x+30*s} {y-20*s} Z", 0.38, DARK),
         p(f"M {x-30*s} {y-20*s} Q {x} {y-32*s} {x+30*s} {y-20*s}", 0.26, DARK),
         line(x, y-20*s, x, y+30*s, 0.18, LIGHT),
         line(x-44*s, y+4*s, x-36*s, y+12*s, 0.14, LIGHT),
         line(x+44*s, y+4*s, x+36*s, y+12*s, 0.14, LIGHT)]
    # 毛领与毛袖口
    for i in range(9):
        px = x-28*s+i*7*s
        b += [p(f"M {px} {y-22*s} Q {px+2*s} {y-32*s} {px+6*s} {y-24*s}", 0.12, DARK)]
    for side in (-1, 1):
        for i in range(3):
            b.append(line(x+side*(34+i*4)*s, y+6*s, x+side*(32+i*4)*s, y+16*s, 0.1, LIGHT))
    return b


def hat3(x, y, s=1.0):
    b = [p(f"M {x-44*s} {y+8*s} Q {x-30*s} {y-2*s} {x-10*s} {y-6*s} L {x} {y-48*s} L {x+10*s} {y-6*s} Q {x+30*s} {y-2*s} {x+44*s} {y+8*s} Q {x} {y+18*s} {x-44*s} {y+8*s} Z", 0.34, DARK)]
    for i in range(9):
        b.append(line(x-32*s+i*8*s, y+5*s, x-2*s+i*1*s, y-38*s, 0.09, LIGHT))
    return b


def cap3(x, y, s=1.0):
    b = [p(f"M {x-22*s} {y+8*s} Q {x-26*s} {y-18*s} {x} {y-32*s} Q {x+26*s} {y-18*s} {x+22*s} {y+8*s} Q {x} {y+14*s} {x-22*s} {y+8*s} Z", 0.34, DARK),
         line(x-22*s, y+5*s, x+22*s, y+5*s, 0.16, DARK),
         p(f"M {x+16*s} {y-2*s} Q {x+30*s} {y+2*s} {x+28*s} {y+14*s}", 0.14, LIGHT)]
    return b


def crown_plugs(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-18*s} Q {x} {y-34*s} {x+30*s} {y-18*s} L {x+26*s} {y+4*s} Q {x} {y+10*s} {x-26*s} {y+4*s} Z", 0.32, DARK),
         line(x-30*s, y-16*s, x-42*s, y+10*s, 0.18, DARK),
         line(x+30*s, y-16*s, x+42*s, y+10*s, 0.18, DARK),
         circ(x-42*s, y+18*s, 5*s, 0.18, RED),
         circ(x+42*s, y+18*s, 5*s, 0.18, RED),
         line(x-42*s, y+23*s, x-42*s, y+34*s, 0.12, LIGHT),
         line(x+42*s, y+23*s, x+42*s, y+34*s, 0.12, LIGHT),
         circ(x-42*s, y+36*s, 2*s, 0.1, LIGHT),
         circ(x+42*s, y+36*s, 2*s, 0.1, LIGHT)]
    return b


def green3(x, y, s=1.0):
    b = []
    for i in range(3):
        sx = x + (-20 + i*20)*s
        b += [line(sx, y+40*s, sx+2*s, y-30*s, 0.24, DARK)]
        for j in range(4):
            yy = y+10*s - j*12*s
            b += [leaf(sx+2*s, yy, 2.6, 12*s, 5*s, 0.18),
                  leaf(sx+2*s, yy, 0.5, 12*s, 5*s, 0.18)]
        for j in range(4):
            b.append(circ(sx+2*s+j*2.5*s, y-32*s-j*3*s, 1.2*s, 0.1, DARK))
        b.append(line(sx+2*s, y-38*s, sx+2*s, y-30*s, 0.1, LIGHT))
    return b


def blue3(x, y, s=1.0):
    b = [line(x, y+42*s, x, y-26*s, 0.34, DARK)]
    for i in range(4):
        yy = y+8*s-i*12*s
        b += [leaf(x, yy, 3.6, 18*s, 8*s, 0.22), leaf(x, yy+4*s, -0.2, 18*s, 8*s, 0.22),
              circ(x, yy, 1.4*s, 0.1, RED)]
    b += [p(f"M {x} {y-26*s} L {x} {y-44*s}", 0.2, DARK)]
    for i in range(7):
        px = x-9*s+i*3*s
        b += [circ(px, y-44*s-abs(i-3)*2*s, 2*s, 0.1, RED)]
    return b


def millet3(x, y, s=1.0):
    b = [line(x, y+44*s, x, y-24*s, 0.32, DARK)]
    for i in range(4):
        side = -1 if i % 2 == 0 else 1
        yy = y-20*s + i*8*s
        ex = x + side*22*s
        ey = yy + 6*s
        b += [p(f"M {x} {yy} Q {x+side*14*s} {yy-8*s} {ex} {ey}", 0.22, DARK)]
        # 下垂穗：从穗轴垂小粒
        b.append(p(f"M {ex} {ey} Q {ex+side*4*s} {ey+14*s} {ex-side*2*s} {ey+24*s}", 0.14, DARK))
        for j in range(4):
            b.append(circ(ex+side*(2-j*2)*s, ey+4*s+j*5*s, 1.5*s, 0.1, DARK))
    b.append(p(f"M {x} {y-24*s} Q {x-2*s} {y-40*s} {x} {y-46*s} Q {x+2*s} {y-40*s} {x+2*s} {y-24*s}", 0.18, DARK))
    return b


def wall3(x, y, s=1.0):
    b = [p(f"M {x-60*s} {y+34*s} L {x-60*s} {y-12*s} L {x-52*s} {y-12*s} L {x-52*s} {y-20*s} L {x-44*s} {y-20*s} L {x-44*s} {y-12*s} L {x-32*s} {y-12*s} L {x-32*s} {y-20*s} L {x-24*s} {y-20*s} L {x-24*s} {y-12*s} L {x-12*s} {y-12*s} L {x-12*s} {y-20*s} L {x-4*s} {y-20*s} L {x-4*s} {y-12*s} L {x+8*s} {y-12*s} L {x+8*s} {y+34*s}", 0.34, DARK),
         p(f"M {x+14*s} {y+34*s} L {x+14*s} {y-10*s} L {x+34*s} {y-14*s} L {x+54*s} {y-8*s} L {x+56*s} {y+34*s}", 0.3, DARK),
         p(f"M {x+4*s} {y+34*s} L {x+4*s} {y+10*s} Q {x+16*s} {y-4*s} {x+28*s} {y+10*s} L {x+28*s} {y+34*s}", 0.28, DARK)]
    for i in range(3):
        b.append(line(x-56*s, y+2*s+i*9*s, x-8*s, y+2*s+i*9*s, 0.1, LIGHT))
    return b


def mulberry3(x, y, s=1.0):
    b = [p(f"M {x} {y+44*s} Q {x-4*s} {y+12*s} {x-2*s} {y-20*s}", 0.38, DARK)]
    nodes = [(-34,-36),(-22,-28),(-10,-44),(0,-34),(22,-44),(34,-36),(14,-28)]
    for nx, ny in nodes:
        b += [p(f"M {x-2*s} {y-10*s} Q {x+nx*0.6*s} {y+ny*0.8*s} {x+nx*s} {y+ny*s}", 0.24, DARK)]
        for j in range(4):
            ang = (3.4, -0.2, 2.2, 0.8)[j]
            b.append(leaf(x+nx*s, y+ny*s, ang, 11*s, 5*s, 0.16))
        if nx in (-22, 14, 34):
            b.append(circ(x+nx*s, y+(ny+7)*s, 2.2*s, 0.14, DARK))
    return b


def leaf_branch(x, y, s=1.0):
    b = [p(f"M {x-34*s} {y+22*s} Q {x-10*s} {y+8*s} {x+34*s} {y-6*s}", 0.3, DARK)]
    for i in range(5):
        px = x-26*s+i*14*s
        py = y+16*s-i*5*s
        b += [line(px, py, px+4*s, py-14*s, 0.14, LIGHT),
              leaf(px+5*s, py-16*s, -0.5, 14*s, 7*s, 0.2)]
        for j in range(3):
            b.append(line(px+1*s+j*3*s, py-16*s-j*2*s, px-2*s+j*3*s, py-22*s-j*2*s, 0.08, LIGHT))
    return b


def seated2(x, y, s=1.0):
    b = [circ(x, y-38*s, 10*s, 0.28, DARK),
         p(f"M {x-14*s} {y-28*s} Q {x-24*s} {y+2*s} {x-22*s} {y+26*s} L {x+22*s} {y+26*s} Q {x+24*s} {y+2*s} {x+14*s} {y-28*s}", 0.34, DARK),
         p(f"M {x-22*s} {y+22*s} Q {x-34*s} {y+28*s} {x-28*s} {y+36*s} L {x+28*s} {y+36*s} Q {x+34*s} {y+28*s} {x+22*s} {y+22*s}", 0.26, DARK),
         p(f"M {x-12*s} {y-20*s} Q {x-2*s} {y-6*s} {x+10*s} {y-10*s}", 0.18, DARK),
         circ(x+10*s, y-10*s, 3.2*s, 0.14, DARK),
         p(f"M {x-20*s} {y+24*s} Q {x-12*s} {y+32*s} {x-2*s} {y+28*s}", 0.12, LIGHT)]
    return b


def white3(x, y, s=1.0):
    b = []
    for i in range(3):
        sx = x + (-20 + i*20)*s
        b += [p(f"M {sx} {y+42*s} Q {sx-2*s} {y+4*s} {sx} {y-28*s}", 0.26, DARK)]
        for j in range(3):
            yy = y+12*s + j*10*s
            b += [p(f"M {sx} {yy} Q {sx-18*s} {yy+2*s} {sx-26*s} {yy+16*s}", 0.14, LIGHT),
                  p(f"M {sx} {yy+3*s} Q {sx+18*s} {yy+1*s} {sx+26*s} {yy+14*s}", 0.14, LIGHT)]
        # 白华：绒穗
        for j in range(7):
            ang = -1.2 + j*0.4
            b.append(line(sx, y-28*s, sx+math.cos(ang)*16*s, y-28*s+math.sin(ang)*12*s, 0.08, LIGHT))
        b.append(circ(sx, y-28*s, 2.5*s, 0.12, LIGHT))
    b += [line(x-30*s, y+34*s, x-32*s, y+6*s, 0.14, LIGHT),
          line(x+30*s, y+34*s, x+32*s, y+8*s, 0.14, LIGHT),
          line(x-14*s, y+18*s, x+14*s, y+18*s, 0.2, RED)]
    return b


def pond3(x, y, s=1.0):
    b = [p(f"M {x-58*s} {y+16*s} Q {x-20*s} {y+6*s} {x+58*s} {y+16*s}", 0.24, DARK),
         p(f"M {x-58*s} {y+26*s} Q {x-20*s} {y+16*s} {x+58*s} {y+26*s}", 0.18, LIGHT)]
    for i in range(3):
        px = x + (-32 + i*26)*s
        py = y + 22*s
        for j in range(5):
            b.append(p(f"M {px} {py} Q {px-8*s+j*4*s} {py-18*s} {px-14*s+j*5*s} {py-36*s}", 0.14, DARK))
        for j in range(3):
            b.append(p(f"M {px-8*s+j*5*s} {py-36*s} Q {px-6*s+j*5*s} {py-30*s} {px-10*s+j*5*s} {py-24*s}", 0.1, LIGHT))
            for k in range(2):
                b.append(circ(px-9*s+j*5*s, py-30*s-k*3*s, 1.2*s, 0.1, DARK))
    return b


def heron3(x, y, s=1.0):
    b = [p(f"M {x-22*s} {y+6*s} Q {x-26*s} {y-12*s} {x-8*s} {y-20*s} Q {x+12*s} {y-22*s} {x+18*s} {y-4*s} Q {x+20*s} {y+12*s} {x+6*s} {y+18*s} L {x-18*s} {y+18*s} Z", 0.36, DARK),
         p(f"M {x+12*s} {y-18*s} Q {x+2*s} {y-36*s} {x+6*s} {y-60*s} L {x+14*s} {y-60*s} Q {x+12*s} {y-36*s} {x+20*s} {y-18*s}", 0.3, DARK),
         p(f"M {x+14*s} {y-60*s} L {x+32*s} {y-62*s} L {x+28*s} {y-57*s} L {x+14*s} {y-55*s}", 0.24, DARK),
         p(f"M {x-2*s} {y-16*s} Q {x+6*s} {y-8*s} {x+10*s} {y+4*s}", 0.14, LIGHT),
         line(x, y+18*s, x-4*s, y+38*s, 0.2, DARK),
         line(x+8*s, y+18*s, x+12*s, y+38*s, 0.2, DARK),
         line(x-4*s, y+38*s, x-12*s, y+40*s, 0.14, LIGHT),
         line(x+12*s, y+38*s, x+20*s, y+40*s, 0.14, LIGHT)]
    return b


def duck3(x, y, s=1.0):
    b = [p(f"M {x-24*s} {y+2*s} Q {x-28*s} {y-12*s} {x-10*s} {y-18*s} Q {x+10*s} {y-20*s} {x+16*s} {y-8*s} Q {x+22*s} {y+0*s} {x+12*s} {y+8*s} L {x-16*s} {y+10*s} Z", 0.36, DARK),
         p(f"M {x+14*s} {y-12*s} Q {x+22*s} {y-24*s} {x+30*s} {y-22*s} L {x+36*s} {y-17*s} L {x+28*s} {y-16*s} L {x+22*s} {y-12*s}", 0.26, DARK),
         p(f"M {x-24*s} {y+0*s} Q {x-34*s} {y-8*s} {x-36*s} {y-16*s}", 0.18, LIGHT),
         line(x-4*s, y+10*s, x-6*s, y+26*s, 0.16, DARK),
         line(x+6*s, y+10*s, x+8*s, y+26*s, 0.16, DARK)]
    return b


def bird_hill3(x, y, s=1.0):
    b = [p(f"M {x-56*s} {y+42*s} Q {x-30*s} {y+8*s} {x-6*s} {y+2*s} Q {x+18*s} {y-4*s} {x+38*s} {y+16*s} Q {x+50*s} {y+28*s} {x+56*s} {y+42*s}", 0.24, LIGHT),
         p(f"M {x-30*s} {y+38*s} Q {x-14*s} {y+18*s} {x+2*s} {y+14*s}", 0.14, LIGHT)]
    b += [p(f"M {x-24*s} {y-18*s} Q {x-22*s} {y-40*s} {x} {y-44*s} Q {x+20*s} {y-44*s} {x+22*s} {y-24*s} Q {x+22*s} {y-6*s} {x} {y-4*s} Q {x-22*s} {y-6*s} {x-24*s} {y-18*s} Z", 0.38, DARK),
          circ(x+14*s, y-48*s, 8*s, 0.32, DARK),
          p(f"M {x+20*s} {y-50*s} L {x+34*s} {y-52*s} L {x+30*s} {y-45*s} Z", 0.22, DARK),
          circ(x+16*s, y-50*s, 1.2*s, 0.12, DARK),
          p(f"M {x-22*s} {y-20*s} L {x-44*s} {y-26*s} L {x-40*s} {y-14*s} L {x-22*s} {y-8*s}", 0.26, DARK),
          p(f"M {x-2*s} {y-38*s} Q {x+10*s} {y-30*s} {x+16*s} {y-18*s}", 0.16, LIGHT),
          line(x-8*s, y-4*s, x-10*s, y+10*s, 0.16, DARK),
          line(x+2*s, y-4*s, x+4*s, y+10*s, 0.16, DARK)]
    return b


def f221a2():
    return mfig("鱼藻　鱼首·鱼尾·依蒲", "鱼在在藻，有颁其首",
                [(lambda x, y: fish(x, y+8, 1.25, head_big=True) + water(x, y+32, 132, 0.7), "有颁其首"),
                 (lambda x, y: fish(x, y+8, 1.0, long_tail=True) + water(x, y+32, 132, 0.7), "有莘其尾"),
                 (lambda x, y: fish(x+18, y+16, 0.95) + cattail(x-40, y+10, 1.0), "依于其蒲")],
                "图一 · 鱼藻　鱼在在藻，有颁其首", "鱼在在藻，有颁其首。", "二百二十一")


def f222a2():
    return mfig("采菽　菽·筐筥·路车", "采菽采菽，筐之筥之",
                [(lambda x, y: soy2(x-24, y+4, 0.9) + basket2(x+34, y+10, 24, 20), "筐之筥之"),
                 (lambda x, y: cart(x+22, y+12, 0.58) + ox2(x-30, y+18, 0.58), "路车乘牛"),
                 (lambda x, y: knee_guard(x-18, y+8, 0.8) + flag(x+34, y-2, 0.6), "赤芾邪幅")],
                "图一 · 采菽　采菽采菽，筐之筥之", "采菽采菽，筐之筥之。", "二百二十二")


def f223a2():
    return mfig("角弓　角弓·老马·雪日", "骍骍角弓，翩其反矣",
                [(lambda x, y: bow3(x+6, y+6, 0.9), "翩其反矣"),
                 (lambda x, y: horse_profile(x-34, y+12, 0.78) + foal(x+30, y+26, 0.5), "老马为驹"),
                 (lambda x, y: cloud(x-12, y-20, 0.7) + snowgrains(x+6, y+20, 1.0) + circ(x+44, y-28, 9, 0.18, RED), "见晛曰消")],
                "图一 · 角弓　骍骍角弓，翩其反矣", "骍骍角弓，翩其反矣。", "二百二十三")


def f224a2():
    return mfig("菀柳　柳·鸟·天", "有菀者柳，不尚息焉",
                [(lambda x, y: willow3(x, y+10, 0.95), "有菀者柳"),
                 (lambda x, y: bird_big(x, y+4, 0.9) + L2(x-54, y+34, x+54, y+34, 0.12, LIGHT), "有鸟高飞"),
                 (lambda x, y: mountain(x, y+38, 0.5) + L2(x-54, y-34, x+54, y-36, 0.14, LIGHT) + bird_big(x+30, y-20, 0.42), "亦傅于天")],
                "图一 · 菀柳　有菀者柳，不尚息焉", "有菀者柳，不尚息焉。", "二百二十四")


def f225a2():
    return mfig("都人士　狐裘·台笠·充耳", "狐裘黄黄，其容不改",
                [(lambda x, y: fur3(x, y+8, 0.95), "狐裘黄黄"),
                 (lambda x, y: hat3(x-26, y-2, 0.7) + cap3(x+30, y+8, 0.65), "台笠缁撮"),
                 (lambda x, y: crown_plugs(x, y+4, 0.9), "充耳琇实")],
                "图一 · 都人士　狐裘黄黄，其容不改", "彼都人士，狐裘黄黄。", "二百二十五")


def f226a2():
    return mfig("采绿　绿·蓝·钓", "终朝采绿，不盈一匊",
                [(lambda x, y: green3(x-18, y+8, 0.9) + basket2(x+32, y+20, 16, 13), "采绿"),
                 (lambda x, y: blue3(x-16, y+8, 0.9) + basket2(x+32, y+20, 16, 13), "采蓝"),
                 (lambda x, y: fish(x-20, y+10, 0.55) + fish(x+22, y+22, 0.5) + P2(f"M {x-48} {y-18} Q {x+20} {y-36} {x+50} {y+4}", 0.12, LIGHT), "鲂及鱮")],
                "图一 · 采绿　终朝采绿，不盈一匊", "终朝采绿，不盈一匊。", "二百二十六")


def f227a2():
    return mfig("黍苗　黍穗·车牛·谢邑", "芃芃黍苗，阴雨膏之",
                [(lambda x, y: millet3(x-26, y+14, 0.95) + millet3(x+22, y+16, 0.85) + cloud(x+34, y-30, 0.5), "阴雨膏之"),
                 (lambda x, y: cart(x+22, y+14, 0.6) + ox2(x-28, y+20, 0.6), "我车我牛"),
                 (lambda x, y: wall3(x, y+4, 0.95) + water(x+34, y+32, 70, 0.5), "肃肃谢功")],
                "图一 · 黍苗　芃芃黍苗，阴雨膏之", "芃芃黍苗，阴雨膏之。", "二百二十七")


def f228a2():
    return mfig("隰桑　隰桑·桑叶·心藏", "隰桑有阿，其叶有难",
                [(lambda x, y: mulberry3(x, y+12, 0.95) + lowland(x, y+34, 0.6), "隰桑有阿"),
                 (lambda x, y: leaf_branch(x, y+8, 0.95), "其叶有难"),
                 (lambda x, y: seated2(x, y+10, 0.95), "中心藏之")],
                "图一 · 隰桑　隰桑有阿，其叶有难", "隰桑有阿，其叶有难。", "二百二十八")


def f229a2():
    return mfig("白华　菅茅·池稻·鹙鹤", "白华菅兮，白茅束兮",
                [(lambda x, y: white3(x-12, y+8, 0.9) + basket2(x+36, y+18, 15, 12), "白华菅兮"),
                 (lambda x, y: pond3(x, y+4, 0.95), "滮池北流"),
                 (lambda x, y: L2(x-54, y+26, x+54, y+26, 0.14, LIGHT) + heron3(x-24, y+10, 0.62) + duck3(x+32, y+18, 0.6), "有鹙在梁")],
                "图一 · 白华　白华菅兮，白茅束兮", "白华菅兮，白茅束兮。", "二百二十九")


def f230a2():
    return mfig("绵蛮　黄鸟·后车·饮食", "绵蛮黄鸟，止于丘阿",
                [(lambda x, y: bird_hill3(x, y+6, 0.95), "止于丘阿"),
                 (lambda x, y: cart(x-4, y+10, 0.7) + L2(x-52, y+34, x+52, y+34, 0.12, LIGHT), "命彼后车"),
                 (lambda x, y: jug2(x-24, y+8, 0.75) + bowl2(x+24, y+10, 0.8), "饮之食之")],
                "图一 · 绵蛮　绵蛮黄鸟，止于丘阿", "绵蛮黄鸟，止于丘阿。", "二百三十")


FIGS = [
    ("sj221a-yu-zao", f221a2), ("sj221b-yu-de", f221b),
    ("sj222a-cai-shu", f222a2), ("sj222b-xi-yu", f222b),
    ("sj223a-jiao-gong", f223a2), ("sj223b-qin-qin", f223b),
    ("sj224a-wan-liu", f224a2), ("sj224b-shang-tian", f224b),
    ("sj225a-du-ren-shi", f225a2), ("sj225b-yi-fu", f225b),
    ("sj226a-cai-lu", f226a2), ("sj226b-yuan-kuang", f226b),
    ("sj227a-shu-miao", f227a2), ("sj227b-xie-gong", f227b),
    ("sj228a-xi-sang", f228a2), ("sj228b-de-yin", f228b),
    ("sj229a-bai-hua", f229a2), ("sj229b-du-ju", f229b),
    ("sj230a-mian-man", f230a2), ("sj230b-hou-che", f230b),
]
if __name__ == "__main__":
    main()


# ============ 第四次收口 ============
def fur4(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-24*s} L {x-54*s} {y+10*s} L {x-44*s} {y+24*s} L {x-28*s} {y+6*s} L {x-24*s} {y+42*s} L {x+24*s} {y+42*s} L {x+28*s} {y+6*s} L {x+44*s} {y+24*s} L {x+54*s} {y+10*s} L {x+30*s} {y-24*s} Z", 0.4, DARK),
         p(f"M {x-30*s} {y-24*s} Q {x} {y-36*s} {x+30*s} {y-24*s}", 0.28, DARK),
         line(x, y-24*s, x, y+42*s, 0.18, LIGHT),
         line(x-44*s, y+10*s, x-36*s, y+18*s, 0.14, LIGHT),
         line(x+44*s, y+10*s, x+36*s, y+18*s, 0.14, LIGHT),
         line(x-12*s, y+42*s, x-12*s, y+30*s, 0.12, LIGHT),
         line(x+12*s, y+42*s, x+12*s, y+30*s, 0.12, LIGHT)]
    # 厚毛领
    for i in range(11):
        px = x-30*s+i*6*s
        b += [p(f"M {px} {y-25*s} Q {px+1*s} {y-38*s} {px+6*s} {y-27*s}", 0.14, DARK),
              line(px+2*s, y-32*s, px+1*s, y-20*s, 0.09, LIGHT)]
    # 毛袖口
    for side in (-1, 1):
        for i in range(4):
            b += [p(f"M {x+side*(32+i*5)*s} {y+8*s} Q {x+side*(34+i*5)*s} {y+18*s} {x+side*(38+i*5)*s} {y+12*s}", 0.12, DARK)]
    # 皮毛短笔
    for i in range(8):
        px = x-22*s+i*6*s
        b.append(line(px, y+2*s, px+2*s, y+12*s, 0.07, LIGHT))
    return b


def hat4(x, y, s=1.0):
    b = [p(f"M {x-46*s} {y+10*s} Q {x-30*s} {y+2*s} {x-12*s} {y-4*s} L {x} {y-46*s} L {x+12*s} {y-4*s} Q {x+30*s} {y+2*s} {x+46*s} {y+10*s} Q {x} {y+22*s} {x-46*s} {y+10*s} Z", 0.36, DARK),
         p(f"M {x-46*s} {y+10*s} Q {x} {y+24*s} {x+46*s} {y+10*s}", 0.24, DARK)]
    for i in range(10):
        b.append(line(x-34*s+i*7*s, y+8*s, x-2*s+i*0.8*s, y-36*s, 0.09, LIGHT))
    return b


def ox3(x, y, s=1.0):
    b = [p(f"M {x-36*s} {y-8*s} Q {x-40*s} {y-30*s} {x-12*s} {y-32*s} L {x+14*s} {y-30*s} Q {x+32*s} {y-28*s} {x+34*s} {y-8*s} L {x+32*s} {y+18*s} L {x+18*s} {y+20*s} L {x+16*s} {y-8*s} L {x-16*s} {y-8*s} L {x-18*s} {y+20*s} L {x-32*s} {y+18*s} Z", 0.4, DARK),
         # 头
         p(f"M {x+30*s} {y-18*s} L {x+44*s} {y-30*s} Q {x+50*s} {y-34*s} {x+52*s} {y-28*s} L {x+44*s} {y-18*s} L {x+40*s} {y-8*s} Q {x+36*s} {y-2*s} {x+30*s} {y-6*s}", 0.34, DARK),
         # 角：外弧上扬
         p(f"M {x+42*s} {y-30*s} Q {x+46*s} {y-46*s} {x+56*s} {y-44*s} Q {x+54*s} {y-34*s} {x+46*s} {y-28*s}", 0.26, DARK),
         p(f"M {x+46*s} {y-30*s} Q {x+56*s} {y-40*s} {x+64*s} {y-32*s} Q {x+58*s} {y-26*s} {x+49*s} {y-24*s}", 0.24, DARK),
         # 耳、鼻、尾
         p(f"M {x+32*s} {y-20*s} Q {x+24*s} {y-26*s} {x+22*s} {y-18*s}", 0.16, DARK),
         line(x+44*s, y-16*s, x+48*s, y-12*s, 0.1, LIGHT),
         p(f"M {x-38*s} {y-10*s} Q {x-48*s} {y+6*s} {x-46*s} {y+24*s}", 0.18, LIGHT)]
    for i in range(4):
        b.append(line(x-26*s+i*18*s, y+18*s, x-24*s+i*18*s, y+44*s, 0.26, DARK))
    return b


def millet4(x, y, s=1.0):
    b = [line(x, y+46*s, x, y-22*s, 0.34, DARK)]
    for i in range(5):
        side = -1 if i % 2 == 0 else 1
        yy = y-20*s + i*6*s
        ex = x + side*(20 + (i%3)*4)*s
        ey = yy - 4*s
        b += [p(f"M {x} {yy} Q {x+side*12*s} {yy-10*s} {ex} {ey}", 0.18, DARK)]
        # 穗轴下垂，粒可数
        for j in range(6):
            px = ex + side*(j*2)*s
            py = ey + j*4*s
            b.append(p(f"M {px} {py} Q {px+side*2*s} {py+3*s} {px} {py+6*s}", 0.1, LIGHT))
            b.append(circ(px+side*1*s, py+3*s, 1.4*s, 0.1, DARK))
    b.append(p(f"M {x} {y-22*s} Q {x-2*s} {y-38*s} {x} {y-46*s} Q {x+2*s} {y-38*s} {x+2*s} {y-22*s}", 0.18, DARK))
    return b


def seated3(x, y, s=1.0):
    # 侧坐：头、背、屈膝、一手按胸，不画脸
    b = [circ(x+8*s, y-34*s, 10*s, 0.3, DARK),
         p(f"M {x+2*s} {y-24*s} Q {x-12*s} {y-6*s} {x-14*s} {y+14*s} Q {x-16*s} {y+26*s} {x-4*s} {y+30*s} L {x+16*s} {y+30*s} Q {x+24*s} {y+18*s} {x+18*s} {y+2*s} L {x+14*s} {y-22*s}", 0.36, DARK),
         p(f"M {x-14*s} {y+18*s} Q {x-28*s} {y+24*s} {x-20*s} {y+36*s} L {x+22*s} {y+36*s} Q {x+30*s} {y+30*s} {x+24*s} {y+22*s}", 0.28, DARK),
         p(f"M {x+14*s} {y-18*s} Q {x+2*s} {y-6*s} {x+6*s} {y+8*s}", 0.18, DARK),
         circ(x+6*s, y+8*s, 3.2*s, 0.14, DARK),
         p(f"M {x-16*s} {y+28*s} Q {x-6*s} {y+34*s} {x+6*s} {y+30*s}", 0.12, LIGHT)]
    return b


def white4(x, y, s=1.0):
    b = []
    for i in range(3):
        sx = x + (-20 + i*20)*s
        b += [p(f"M {sx} {y+42*s} Q {sx-2*s} {y+4*s} {sx} {y-26*s}", 0.26, DARK)]
        for j in range(4):
            yy = y+14*s + j*8*s
            b += [p(f"M {sx} {yy} Q {sx-20*s} {yy+2*s} {sx-28*s} {yy+18*s}", 0.14, LIGHT),
                  p(f"M {sx} {yy+3*s} Q {sx+20*s} {yy+1*s} {sx+28*s} {yy+16*s}", 0.14, LIGHT)]
        # 绒穗：主轴 + 八支 + 小粒
        b.append(line(sx, y-26*s, sx, y-46*s, 0.16, DARK))
        for j in range(8):
            ang = -1.4 + j*0.4
            ex = sx + math.cos(ang)*18*s
            ey = y-46*s + math.sin(ang)*12*s
            b += [line(sx, y-42*s, ex, ey, 0.1, LIGHT),
                  circ(ex, ey, 1.4*s, 0.1, LIGHT)]
    b += [line(x-30*s, y+34*s, x-32*s, y+6*s, 0.14, LIGHT),
          line(x+30*s, y+34*s, x+32*s, y+8*s, 0.14, LIGHT),
          line(x-14*s, y+18*s, x+14*s, y+18*s, 0.2, RED)]
    return b


def pond4(x, y, s=1.0):
    b = [p(f"M {x-60*s} {y+12*s} Q {x-20*s} {y+4*s} {x+60*s} {y+12*s}", 0.26, DARK),
         p(f"M {x-60*s} {y+24*s} Q {x-20*s} {y+14*s} {x+60*s} {y+24*s}", 0.18, LIGHT),
         p(f"M {x-60*s} {y+34*s} Q {x-20*s} {y+24*s} {x+60*s} {y+34*s}", 0.14, LIGHT)]
    for i in range(3):
        px = x + (-34 + i*28)*s
        py = y + 10*s
        for j in range(5):
            b.append(p(f"M {px} {py} Q {px-10*s+j*5*s} {py-16*s} {px-16*s+j*6*s} {py-34*s}", 0.14, DARK))
        for j in range(3):
            # 稻穗下垂
            b += [p(f"M {px-10*s+j*6*s} {py-34*s} Q {px-8*s+j*6*s} {py-28*s} {px-14*s+j*6*s} {py-20*s}", 0.1, LIGHT)]
            for k in range(3):
                b.append(circ(px-12*s+j*6*s, py-24*s-k*3*s, 1.2*s, 0.1, DARK))
    return b


def bird_hill4(x, y, s=1.0):
    b = [p(f"M {x-56*s} {y+42*s} Q {x-30*s} {y+10*s} {x-4*s} {y+4*s} Q {x+18*s} {y-2*s} {x+38*s} {y+16*s} Q {x+50*s} {y+28*s} {x+56*s} {y+42*s}", 0.26, LIGHT),
         p(f"M {x-30*s} {y+38*s} Q {x-12*s} {y+18*s} {x+2*s} {y+14*s}", 0.14, LIGHT)]
    # 鸟：身、头、喙、翅、尾、双足
    b += [p(f"M {x-24*s} {y-14*s} Q {x-22*s} {y-38*s} {x} {y-42*s} Q {x+20*s} {y-42*s} {x+22*s} {y-20*s} Q {x+22*s} {y-2*s} {x} {y+0*s} Q {x-22*s} {y-2*s} {x-24*s} {y-14*s} Z", 0.4, DARK),
          circ(x+14*s, y-46*s, 8*s, 0.34, DARK),
          p(f"M {x+20*s} {y-48*s} L {x+34*s} {y-50*s} L {x+30*s} {y-43*s} Z", 0.24, DARK),
          circ(x+16*s, y-48*s, 1.2*s, 0.12, DARK),
          p(f"M {x-22*s} {y-16*s} L {x-46*s} {y-22*s} L {x-42*s} {y-10*s} L {x-24*s} {y-4*s}", 0.28, DARK),
          p(f"M {x-4*s} {y-34*s} Q {x+8*s} {y-24*s} {x+14*s} {y-10*s} Q {x+2*s} {y-16*s} {x-6*s} {y-22*s}", 0.18, LIGHT),
          line(x-8*s, y+0*s, x-10*s, y+14*s, 0.18, DARK),
          line(x+2*s, y+0*s, x+4*s, y+14*s, 0.18, DARK),
          line(x-10*s, y+14*s, x-18*s, y+16*s, 0.14, LIGHT),
          line(x+4*s, y+14*s, x+12*s, y+16*s, 0.14, LIGHT)]
    for i in range(3):
        b.append(line(x-12*s+i*10*s, y-30*s, x-6*s+i*10*s, y-22*s, 0.08, LIGHT))
    return b


def f222a3():
    return mfig("采菽　菽·筐筥·路车", "采菽采菽，筐之筥之",
                [(lambda x, y: soy2(x-24, y+4, 0.9) + basket2(x+34, y+10, 24, 20), "筐之筥之"),
                 (lambda x, y: cart(x+38, y+14, 0.55) + ox3(x-38, y+20, 0.66), "路车乘牛"),
                 (lambda x, y: knee_guard(x-18, y+8, 0.8) + flag(x+34, y-2, 0.6), "赤芾邪幅")],
                "图一 · 采菽　采菽采菽，筐之筥之", "采菽采菽，筐之筥之。", "二百二十二")


def f225a3():
    return mfig("都人士　狐裘·台笠·充耳", "狐裘黄黄，其容不改",
                [(lambda x, y: fur4(x, y+2, 0.95), "狐裘黄黄"),
                 (lambda x, y: hat4(x-26, y+4, 0.7) + cap3(x+30, y+12, 0.62), "台笠缁撮"),
                 (lambda x, y: crown_plugs(x, y+4, 0.92), "充耳琇实")],
                "图一 · 都人士　狐裘黄黄，其容不改", "彼都人士，狐裘黄黄。", "二百二十五")


def f227a3():
    return mfig("黍苗　黍穗·车牛·谢邑", "芃芃黍苗，阴雨膏之",
                [(lambda x, y: millet4(x-28, y+10, 0.9) + millet4(x+22, y+14, 0.8) + cloud(x+40, y-32, 0.45), "阴雨膏之"),
                 (lambda x, y: cart(x+38, y+16, 0.58) + ox3(x-38, y+22, 0.62), "我车我牛"),
                 (lambda x, y: wall3(x, y+4, 0.95) + water(x+34, y+32, 70, 0.5), "肃肃谢功")],
                "图一 · 黍苗　芃芃黍苗，阴雨膏之", "芃芃黍苗，阴雨膏之。", "二百二十七")


def f228a3():
    return mfig("隰桑　隰桑·桑叶·心藏", "隰桑有阿，其叶有难",
                [(lambda x, y: mulberry3(x, y+12, 0.95) + lowland(x, y+34, 0.6), "隰桑有阿"),
                 (lambda x, y: leaf_branch(x, y+8, 1.05), "其叶有难"),
                 (lambda x, y: seated3(x, y+6, 0.95), "中心藏之")],
                "图一 · 隰桑　隰桑有阿，其叶有难", "隰桑有阿，其叶有难。", "二百二十八")


def f229a3():
    return mfig("白华　菅茅·池稻·鹙鹤", "白华菅兮，白茅束兮",
                [(lambda x, y: white4(x-12, y+8, 0.9) + basket2(x+36, y+18, 15, 12), "白华菅兮"),
                 (lambda x, y: pond4(x, y+2, 0.95), "滮池北流"),
                 (lambda x, y: L2(x-54, y+26, x+54, y+26, 0.14, LIGHT) + heron3(x-24, y+10, 0.62) + duck3(x+32, y+18, 0.6), "有鹙在梁")],
                "图一 · 白华　白华菅兮，白茅束兮", "白华菅兮，白茅束兮。", "二百二十九")


def f230a3():
    return mfig("绵蛮　黄鸟·后车·饮食", "绵蛮黄鸟，止于丘阿",
                [(lambda x, y: bird_hill4(x, y+4, 0.95), "止于丘阿"),
                 (lambda x, y: cart(x-4, y+10, 0.7) + L2(x-52, y+34, x+52, y+34, 0.12, LIGHT), "命彼后车"),
                 (lambda x, y: jug2(x-24, y+8, 0.75) + bowl2(x+24, y+10, 0.8), "饮之食之")],
                "图一 · 绵蛮　绵蛮黄鸟，止于丘阿", "绵蛮黄鸟，止于丘阿。", "二百三十")


FIGS = [
    ("sj221a-yu-zao", f221a2), ("sj221b-yu-de", f221b),
    ("sj222a-cai-shu", f222a3), ("sj222b-xi-yu", f222b),
    ("sj223a-jiao-gong", f223a2), ("sj223b-qin-qin", f223b),
    ("sj224a-wan-liu", f224a2), ("sj224b-shang-tian", f224b),
    ("sj225a-du-ren-shi", f225a3), ("sj225b-yi-fu", f225b),
    ("sj226a-cai-lu", f226a2), ("sj226b-yuan-kuang", f226b),
    ("sj227a-shu-miao", f227a3), ("sj227b-xie-gong", f227b),
    ("sj228a-xi-sang", f228a3), ("sj228b-de-yin", f228b),
    ("sj229a-bai-hua", f229a3), ("sj229b-du-ju", f229b),
    ("sj230a-mian-man", f230a3), ("sj230b-hou-che", f230b),
]
if __name__ == "__main__":
    main()


# ============ 第五版：语义补全 ============
def fish_bighead(x, y, s=1.0):
    hx, hy = x+26*s, y-2*s
    b = [p(f"M {x-36*s} {y} Q {x-12*s} {y-16*s} {hx-14*s} {hy-10*s} Q {hx+4*s} {hy-18*s} {hx+14*s} {hy} Q {hx+4*s} {hy+16*s} {hx-14*s} {hy+10*s} Q {x-12*s} {y+16*s} {x-36*s} {y} Z", 0.3, DARK),
         p(f"M {x-36*s} {y} L {x-54*s} {y-14*s} L {x-48*s} {y} L {x-54*s} {y+14*s} Z", 0.22, DARK),
         circ(hx+2*s, hy-5*s, 2.2*s, 0.14, DARK),
         p(f"M {hx+10*s} {hy+2*s} Q {hx+16*s} {hy} {hx+18*s} {hy-4*s}", 0.14, DARK),
         p(f"M {hx-8*s} {hy-11*s} Q {hx-4*s} {hy} {hx-8*s} {hy+11*s}", 0.12, LIGHT),
         p(f"M {x+2*s} {y-12*s} Q {x+8*s} {y-22*s} {x+16*s} {y-18*s}", 0.14, LIGHT),
         p(f"M {x-2*s} {y+12*s} Q {x+4*s} {y+20*s} {x+12*s} {y+16*s}", 0.12, LIGHT)]
    for i in range(3):
        b.append(p(f"M {x-18*s+i*8*s} {y-10*s} Q {x-12*s+i*8*s} {y} {x-20*s+i*8*s} {y+10*s}", 0.1, LIGHT))
    return b


def bird_fly2(x, y, s=1.0):
    b = [p(f"M {x-18*s} {y} Q {x-14*s} {y-16*s} {x+2*s} {y-18*s} Q {x+16*s} {y-18*s} {x+18*s} {y-4*s} Q {x+16*s} {y+8*s} {x} {y+10*s} Q {x-14*s} {y+8*s} {x-18*s} {y} Z", 0.34, DARK),
         circ(x+12*s, y-24*s, 6.5*s, 0.26, DARK),
         p(f"M {x+17*s} {y-26*s} L {x+28*s} {y-28*s} L {x+24*s} {y-22*s} Z", 0.18, DARK),
         p(f"M {x-18*s} {y-2*s} L {x-38*s} {y-6*s} L {x-34*s} {y+4*s} L {x-18*s} {y+6*s}", 0.22, DARK),
         p(f"M {x-4*s} {y-14*s} Q {x-22*s} {y-40*s} {x-40*s} {y-44*s} Q {x-24*s} {y-26*s} {x-10*s} {y-6*s}", 0.26, DARK),
         p(f"M {x+2*s} {y+8*s} Q {x-8*s} {y+26*s} {x-22*s} {y+30*s} Q {x-6*s} {y+18*s} {x+8*s} {y+2*s}", 0.2, DARK)]
    return b


def millet5(x, y, s=1.0):
    b = [line(x, y+46*s, x, y-24*s, 0.34, DARK)]
    for i in range(5):
        side = -1 if i % 2 == 0 else 1
        yy = y-22*s + i*6*s
        ex = x + side*(24+(i%2)*6)*s
        ey = yy + 8*s
        b += [p(f"M {x} {yy} Q {x+side*12*s} {yy-8*s} {ex} {ey}", 0.2, DARK)]
        # 穗：一侧密芒
        for j in range(10):
            px = ex + side*(-4+j*1.2)*s
            py = ey + j*2.6*s
            b += [line(px, py, px+side*6*s, py+1.5*s, 0.07, LIGHT),
                  line(px, py, px+side*4*s, py+5*s, 0.07, LIGHT)]
        for j in range(6):
            b.append(circ(ex+side*1*s, ey+4*s+j*4*s, 1.5*s, 0.1, DARK))
    b.append(p(f"M {x} {y-24*s} Q {x-2*s} {y-40*s} {x} {y-48*s} Q {x+2*s} {y-40*s} {x+2*s} {y-24*s}", 0.18, DARK))
    return b


def pond5(x, y, s=1.0):
    b = pond4(x, y, s)
    for i in range(3):
        px = x + (-34 + i*28)*s
        py = y - 22*s
        for j in range(3):
            b += [p(f"M {px-10*s+j*6*s} {py} Q {px-6*s+j*6*s} {py+8*s} {px-12*s+j*6*s} {py+16*s}", 0.1, LIGHT)]
            for k in range(3):
                b.append(circ(px-9*s+j*6*s, py+8*s+k*3*s, 1.2*s, 0.1, DARK))
    return b


def fur5(x, y, s=1.0):
    b = [p(f"M {x-30*s} {y-24*s} L {x-56*s} {y+24*s} L {x-48*s} {y+40*s} L {x-30*s} {y+18*s} L {x-26*s} {y+46*s} L {x+26*s} {y+46*s} L {x+30*s} {y+18*s} L {x+48*s} {y+40*s} L {x+56*s} {y+24*s} L {x+30*s} {y-24*s} Z", 0.42, DARK),
         p(f"M {x-30*s} {y-24*s} Q {x} {y-38*s} {x+30*s} {y-24*s}", 0.3, DARK),
         line(x, y-24*s, x, y+46*s, 0.18, LIGHT),
         line(x-56*s, y+24*s, x-46*s, y+32*s, 0.12, LIGHT),
         line(x+56*s, y+24*s, x+46*s, y+32*s, 0.12, LIGHT)]
    # 毛领
    for i in range(11):
        px = x-30*s+i*6*s
        b += [p(f"M {px} {y-25*s} Q {px+1*s} {y-40*s} {px+6*s} {y-27*s}", 0.14, DARK),
              line(px+2*s, y-33*s, px+1*s, y-19*s, 0.09, LIGHT)]
    # 毛袖口：长袖至腕
    for side in (-1, 1):
        for i in range(5):
            b.append(line(x+side*(42+i*3)*s, y+26*s, x+side*(46+i*3)*s, y+36*s, 0.1, LIGHT))
    # 皮毛短笔
    for i in range(9):
        px = x-24*s+i*6*s
        b.append(line(px, y+2*s, px+2*s, y+12*s, 0.07, LIGHT))
    return b


def soy3(x, y, s=1.0):
    b = soy2(x, y, s)
    # 三枚大荚，豆粒可数
    for i in range(3):
        px = x-8*s+i*8*s
        b += [p(f"M {px} {y+30*s} Q {px-10*s} {y+18*s} {px-6*s} {y+2*s} Q {px+8*s} {y+10*s} {px+8*s} {y+28*s} Q {px} {y+34*s} {px} {y+30*s} Z", 0.22, DARK)]
        for j in range(3):
            b.append(circ(px, y+10*s+j*6*s, 1.6*s, 0.1, LIGHT))
    return b


def f221a4():
    return mfig("鱼藻　鱼首·鱼尾·依蒲", "鱼在在藻，有颁其首",
                [(lambda x, y: fish_bighead(x, y+8, 1.0) + water(x, y+32, 132, 0.7), "有颁其首"),
                 (lambda x, y: fish(x, y+8, 1.0, long_tail=True) + water(x, y+32, 132, 0.7), "有莘其尾"),
                 (lambda x, y: fish(x+18, y+16, 0.95) + cattail(x-40, y+10, 1.0), "依于其蒲")],
                "图一 · 鱼藻　鱼在在藻，有颁其首", "鱼在在藻，有颁其首。", "二百二十一")


def f222a4():
    return mfig("采菽　菽·筐筥·路车", "采菽采菽，筐之筥之",
                [(lambda x, y: soy3(x-24, y+2, 0.9) + basket2(x+34, y+10, 24, 20), "筐之筥之"),
                 (lambda x, y: cart(x+38, y+14, 0.55) + ox3(x-38, y+20, 0.68), "路车乘牛"),
                 (lambda x, y: knee_guard(x-18, y+8, 0.8) + flag(x+34, y-2, 0.6), "赤芾邪幅")],
                "图一 · 采菽　采菽采菽，筐之筥之", "采菽采菽，筐之筥之。", "二百二十二")


def f224a3():
    return mfig("菀柳　柳·鸟·天", "有菀者柳，不尚息焉",
                [(lambda x, y: willow3(x, y+10, 0.95), "有菀者柳"),
                 (lambda x, y: bird_fly2(x, y-12, 1.0) + L2(x-54, y+30, x+54, y+30, 0.12, LIGHT), "有鸟高飞"),
                 (lambda x, y: mountain(x, y+38, 0.5) + L2(x-54, y-34, x+54, y-36, 0.14, LIGHT) + bird_fly2(x+28, y-22, 0.5), "亦傅于天")],
                "图一 · 菀柳　有菀者柳，不尚息焉", "有菀者柳，不尚息焉。", "二百二十四")


def f225a4():
    return mfig("都人士　狐裘·台笠·充耳", "狐裘黄黄，其容不改",
                [(lambda x, y: fur5(x, y-2, 0.92), "狐裘黄黄"),
                 (lambda x, y: hat4(x-26, y+4, 0.7) + cap3(x+30, y+12, 0.62), "台笠缁撮"),
                 (lambda x, y: crown_plugs(x, y+4, 0.92), "充耳琇实")],
                "图一 · 都人士　狐裘黄黄，其容不改", "彼都人士，狐裘黄黄。", "二百二十五")


def f227a4():
    return mfig("黍苗　黍穗·车牛·谢邑", "芃芃黍苗，阴雨膏之",
                [(lambda x, y: millet5(x-28, y+8, 0.9) + millet5(x+22, y+12, 0.8) + cloud(x+40, y-34, 0.45), "阴雨膏之"),
                 (lambda x, y: cart(x+38, y+16, 0.58) + ox3(x-38, y+22, 0.62), "我车我牛"),
                 (lambda x, y: wall3(x, y+4, 0.95) + water(x+34, y+32, 70, 0.5), "肃肃谢功")],
                "图一 · 黍苗　芃芃黍苗，阴雨膏之", "芃芃黍苗，阴雨膏之。", "二百二十七")


def f229a4():
    return mfig("白华　菅茅·池稻·鹙鹤", "白华菅兮，白茅束兮",
                [(lambda x, y: white4(x-12, y+8, 0.9) + basket2(x+36, y+18, 15, 12), "白华菅兮"),
                 (lambda x, y: pond5(x, y+2, 0.95), "滮池北流"),
                 (lambda x, y: L2(x-54, y+26, x+54, y+26, 0.14, LIGHT) + heron3(x-24, y+10, 0.62) + duck3(x+32, y+18, 0.6), "有鹙在梁")],
                "图一 · 白华　白华菅兮，白茅束兮", "白华菅兮，白茅束兮。", "二百二十九")


FIGS = [
    ("sj221a-yu-zao", f221a4), ("sj221b-yu-de", f221b),
    ("sj222a-cai-shu", f222a4), ("sj222b-xi-yu", f222b),
    ("sj223a-jiao-gong", f223a2), ("sj223b-qin-qin", f223b),
    ("sj224a-wan-liu", f224a3), ("sj224b-shang-tian", f224b),
    ("sj225a-du-ren-shi", f225a4), ("sj225b-yi-fu", f225b),
    ("sj226a-cai-lu", f226a2), ("sj226b-yuan-kuang", f226b),
    ("sj227a-shu-miao", f227a4), ("sj227b-xie-gong", f227b),
    ("sj228a-xi-sang", f228a3), ("sj228b-de-yin", f228b),
    ("sj229a-bai-hua", f229a4), ("sj229b-du-ju", f229b),
    ("sj230a-mian-man", f230a3), ("sj230b-hou-che", f230b),
]
if __name__ == "__main__":
    main()
