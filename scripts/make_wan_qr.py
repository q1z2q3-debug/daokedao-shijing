# -*- coding: utf-8 -*-
"""收尾页 wan.html 四枚二维码（PNG，确定性重生成，改版后重跑即可）。"""
import qrcode, os
S = "https://q1z2q3-debug.github.io/daokedao-shijing"
URLS = {
    "shijing": S + "/",
    "sj305": S + "/ch/sj305.html",
    "zongzhan": "https://q1z2q3-debug.github.io/runze-daokedao/",
    "repo": "https://github.com/q1z2q3-debug/daokedao-shijing",
    "apk": S + "/dl/daokedao-shijing-v0.3.173.apk",
}
out = "docs/assets/qr"
os.makedirs(out, exist_ok=True)
for k, u in URLS.items():
    qrcode.make(u, box_size=10, border=4).save(os.path.join(out, k + ".png"))
    print(k, u)
