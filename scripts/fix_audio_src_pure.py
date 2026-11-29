# -*- coding: utf-8 -*-
"""朗读源纯净：剥去标题行与「第N章」「其N章」，只留经文原文。"""
import os, re, glob, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAD = re.compile(r'^\s*(#{1,6}\s*|第[一二三四五六七八九十百]+章\s*$|其[一二三四五六七八九十]+章\s*$|第[一二三四五六七八九十百]+篇.*$)')
changed = []
for f in sorted(glob.glob(os.path.join(ROOT, 'audio_src', 'SJ*.md'))):
    lines = open(f, encoding='utf-8').read().split('\n')
    keep = [l for l in lines if not BAD.match(l) and l.strip()]
    new = '\n'.join(keep) + '\n'
    old = open(f, encoding='utf-8').read()
    if new.strip() != old.strip():
        changed.append(os.path.basename(f))
        open(f, 'w', encoding='utf-8').write(new)
print('changed %d' % len(changed))
if changed: print(changed[0], changed[-1])
