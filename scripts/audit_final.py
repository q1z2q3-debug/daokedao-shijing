# -*- coding: utf-8 -*-
"""全书终校：体例十一节、双图引用与文件、朗读源纯净、音频与单章页齐备。"""
import os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, 'book'); FIG = os.path.join(ROOT, 'assets', 'fig')
DOCS = os.path.join(ROOT, 'docs')
SECTIONS = ['解题', '经文', '韵读', '字义与名物', '今译', '章旨', '诗教', '分寸与边界', '存疑', '跨典', '双卡与图']
bad_chap = re.compile(r'第[一二三四五六七八九十百]+章|其[一二三四五六七八九十]+章|上章|下章')
issues = []
files = sorted(glob.glob(os.path.join(BOOK, 'SJ[0-9][0-9][0-9]-*.md')))
for f in files:
    name = os.path.basename(f); no = name[2:5]; key = name[3:].split('-')[0]
    txt = open(f, encoding='utf-8').read()
    heads = re.findall(r'^#{2,3}\s*([一二三四五六七八九十十一]+、)?\s*(.+)$', txt, re.M)
    missing = [s for s in SECTIONS if not any(s in h[1] for h in heads)]
    if missing: issues.append((name, '缺节', ','.join(missing)))
    figs = re.findall(r'{{fig:([a-z0-9\-]+)', txt)
    if len(figs) != 2: issues.append((name, '图数', str(len(figs))))
    for g in figs:
        if not os.path.exists(os.path.join(FIG, g + '.svg')): issues.append((name, '缺图', g))
        if not os.path.exists(os.path.join(DOCS, 'assets', 'fig', g + '.svg')): issues.append((name, '缺图副本', g))
    src = glob.glob(os.path.join(ROOT, 'audio_src', 'SJ' + no + '-*.md'))
    if not src: issues.append((name, '缺朗读源', ''))
    else:
        st = open(src[0], encoding='utf-8').read()
        m = bad_chap.search(st)
        if m: issues.append((name, '朗读源带章次', m.group(0)))
        if '【' in st or '注' in st[:4]: issues.append((name, '朗读源含注', ''))
    if not os.path.exists(os.path.join(DOCS, 'audio', 'sj' + no, 'lang-du.mp3')): issues.append((name, '缺音频', ''))
    if not os.path.exists(os.path.join(DOCS, 'ch', 'sj' + no + '.html')): issues.append((name, '缺单章页', ''))
print('篇数 %d' % len(files))
print('问题 %d' % len(issues))
for i in issues[:60]: print(' | '.join(i))
