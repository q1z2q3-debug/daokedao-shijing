# -*- coding: utf-8 -*-
"""APK 用朗读瘦身：docs/audio/*/lang-du.mp3 → assets/audio/*/lang-du.mp3（16k 单声道 32kbps）。
在 dist/apk-<slug>/ 内、build_apk_assets.py 之后运行；可反复重跑。"""
import glob, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
APK = os.path.join(os.path.dirname(HERE), 'dist', 'apk-shijing')
SRC = os.path.join(os.path.dirname(HERE), 'docs', 'audio')
DST = os.path.join(APK, 'app', 'src', 'main', 'assets', 'audio')


def one(src):
    rel = os.path.relpath(src, SRC)
    out = os.path.join(DST, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-ac', '1', '-ar', '16000',
                    '-b:a', '32k', out], check=True)
    return rel


def main():
    files = sorted(glob.glob(os.path.join(SRC, '*', 'lang-du.mp3')))
    with ThreadPoolExecutor(max_workers=6) as ex:
        for i, rel in enumerate(ex.map(one, files), 1):
            if i % 60 == 0:
                print(i, '/', len(files), flush=True)
    print('done', len(files))


if __name__ == '__main__':
    main()
