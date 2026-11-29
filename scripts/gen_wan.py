# -*- coding: utf-8 -*-
"""生成 docs/wan.html —— 《诗》三百五篇全书完收尾页（含二维码、六卷索引）。"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from build_site import CSS, SHELL

VOLS = [(1, 11, "卷一　周南"), (12, 25, "卷二　召南"), (26, 44, "卷三　邶风"),
        (45, 54, "卷四　鄘风"), (55, 64, "卷五　卫风"), (65, 74, "卷六　王风"),
        (75, 95, "卷七　郑风"), (96, 106, "卷八　齐风"),
        (107, 113, "卷九　魏风"), (114, 125, "卷十　唐风"),
        (126, 135, "卷十一　秦风"), (136, 145, "卷十二　陈风"),
        (146, 149, "卷十三　桧风"), (150, 153, "卷十四　曹风"),
        (154, 160, "卷十五　豳风"),
        (161, 170, "卷十六　小雅·鹿鸣之什"), (171, 180, "卷十七　小雅·南有嘉鱼之什"),
        (181, 190, "卷十八　小雅·鸿雁之什"), (191, 200, "卷十九　小雅·节南山之什"),
        (201, 210, "卷二十　小雅·谷风之什"), (211, 220, "卷二十一　小雅·甫田之什"),
        (221, 234, "卷二十二　小雅·鱼藻之什"),
        (235, 244, "卷二十三　大雅·文王之什"), (245, 254, "卷二十四　大雅·生民之什"),
        (255, 265, "卷二十五　大雅·荡之什"),
        (266, 275, "卷二十六　周颂·清庙之什"), (276, 285, "卷二十七　周颂·臣工之什"),
        (286, 296, "卷二十八　周颂·闵予小子之什"),
        (297, 300, "卷二十九　鲁颂·駉之什"), (301, 305, "卷三十　商颂")]

DOCS = os.path.join(ROOT, "docs")
chs = json.load(open(os.path.join(ROOT, "book", "chapters.json"), encoding="utf-8"))["chapters"]
ver = open(os.path.join(ROOT, "VERSION")).read().strip()

QRS = [("assets/qr/shijing.png", "诗经站首页", "逐篇通释 · 三百五篇全文可听"),
       ("assets/qr/sj305.png", "最后一篇　殷武", "全书收在「寝成孔安」四字"),
       ("assets/qr/zongzhan.png", "道可道总站", "各经典分卷、进度与更新"),
       ("assets/qr/repo.png", "GitHub 源库", "book/ 母本 · scripts/ 构建 · 可自建")]

body = []
body.append('<h1>三百五篇　全书完</h1>')
body.append('<div class="sub">润泽说　·　道可道之诗经　·　SJ001–SJ305　·　%s</div>' % ver)
body.append('<blockquote><p>自「关雎」至「殷武」，三百五篇，一篇一页，一篇二图，一篇一段朗读。<br>'
            '起于「乐」，终于「安」。</p></blockquote>')

body.append('<h2>收尾　一条线</h2>')
body.append('<p>三百五篇不是三百零五篇独立的文章，是一条线。这条线起于「关雎」的「乐」，'
            '中间经过十五国风的怨与刺、小雅的劳与忧、大雅的诰与戒、周颂的敬、鲁颂的颂，'
            '收在《殷武》最后三字——<strong>「寝成孔安」</strong>。</p>')
body.append('<p>讲《诗》的人常把重点放在「赋比兴」与名物上。名物要讲，那是骨肉。但三百五篇的落点不在名物，'
            '在一个字上：<strong>安</strong>。打完了，建完了，人才安；不僭不滥、不敢怠遑，然后安；'
            '商邑翼翼、四方之极，然后安。反过来说：一部《诗》里所有的不安——征役、流亡、谗言、'
            '饥馑、失位、乱政——都被这最后一个韵脚收住了。</p>')
body.append('<p>这也是本库读《诗》的立场：<strong>解读经典以企及大道为归，不以文本同频为足。</strong>'
            '所以每篇都设「分寸与边界」一节，每篇都留「存疑」一节：凡毛、郑、朱三说不合处，不强行缝合，'
            '并置而注明；凡今天不宜照搬处，直说其界。三百五篇是经，不是教条。</p>')
body.append('<p>工程上，这一部书是逐篇即时落盘的：正文（十一节）→ 二图（手写 SVG，图一名物、图二义理）→ '
            '朗读（只读经文原文，不读章次，配古琴底乐）→ 构建 → 升版 → 推送。三百零五次，没有一次攒批。'
            '全部产物在公开仓里可查、可复建。</p>')

body.append('<h2>成书　数目</h2>')
body.append('<table><tr><th>项</th><th>数</th><th>说明</th></tr>'
            '<tr><td style="white-space:nowrap">正文</td><td>305 / 305（100%）</td><td>每篇十一节：解题、经文、韵读、字义与名物、今译、章旨、诗教、分寸与边界、存疑、跨典、双图</td></tr>'
            '<tr><td>国风</td><td>160</td><td>周南至豳，十五国</td></tr>'
            '<tr><td>小雅</td><td>74</td><td>鹿鸣、南有嘉鱼、鸿雁、节南山、谷风、甫田、鱼藻之什</td></tr>'
            '<tr><td>大雅</td><td>31</td><td>文王之什、生民之什、荡之什</td></tr>'
            '<tr><td>周颂</td><td>31</td><td>清庙、臣工、闵予小子之什</td></tr>'
            '<tr><td>鲁颂</td><td>4</td><td>駉之什</td></tr>'
            '<tr><td>商颂</td><td>5</td><td>那之什（那、烈祖、玄鸟、长发、殷武）</td></tr>'
            '<tr><td style="white-space:nowrap">手写图</td><td>610</td><td>每篇二图，760×540，白描不填面，纸墨五色</td></tr>'
            '<tr><td>朗读</td><td>305 段</td><td>只读原文；同一音色、同一底乐，章次不读出</td></tr>'
            '<tr><td>离线全本</td><td>39.7 MB</td><td>安卓 APK v0.3.171：零权限、断网可读、字体内置，305 篇 610 图 305 段朗读全在包内；<a href="dl/daokedao-shijing-v0.3.171.apk">下载</a> 或扫码（首页下载块）</td></tr>'
            '</table>')

body.append('<h2>带走　二维码</h2>')
body.append('<p>四枚码：站首页、最后一篇、总站、源库。纸面上印一枚就够，'
            '扫码即入；四枚并列，是留给以后做书签与扉页用。</p>')
body.append('<div style="display:flex;flex-wrap:wrap;gap:18px;justify-content:space-between;margin:20px 0 8px">')
for src, name, note in QRS:
    body.append('<div style="flex:1 1 150px;min-width:150px;text-align:center">'
                '<img src="%s" alt="%s" style="width:100%%;max-width:170px;border:1px solid var(--line);background:#F7F4EE">'
                '<div style="font-size:13px;color:var(--ink);letter-spacing:1px;margin-top:8px">%s</div>'
                '<div style="font-size:11.5px;color:var(--brown);line-height:1.7">%s</div></div>'
                % (src, name, name, note))
body.append('</div>')

body.append('<h2>全书　目录</h2>')
for lo, hi, name in VOLS:
    vol = [c for c in chs if lo <= c["no"] <= hi]
    if not vol:
        continue
    body.append('<h3 style="margin:22px 0 8px">%s（%d–%d）　%d 篇</h3><div class="toc">' % (name, lo, hi, len(vol)))
    for c in vol:
        body.append('<p><a href="ch/%s.html">第%03d篇　%s</a></p>' % (c["key"], c["no"], c["title"]))
    body.append('</div>')

html = SHELL.format(title="三百五篇全书完 · 道可道之诗经",
                    desc="《诗经》三百五篇通释工程收尾页：成书数目、六卷目录、站点与总站二维码。",
                    canonical="https://q1z2q3-debug.github.io/daokedao-shijing/wan.html",
                    css=CSS, body="\n".join(body),
                    foot_head="润泽说　道可道之诗经　·　三百五篇全书完",
                    foot_extra='<a href="index.html">全书目录</a>　·　<a href="intro.html">前言</a>')
open(os.path.join(DOCS, "wan.html"), "w", encoding="utf-8").write(html)
print("wrote docs/wan.html", len(html))
