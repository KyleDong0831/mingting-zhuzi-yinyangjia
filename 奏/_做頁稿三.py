# -*- coding: utf-8 -*-
"""陰陽家第三輪：把 奏/三.md 的兩張頁稿畫成水墨頁。色只寫名，值從翰林/色.json 取；
標題與「頁上的字」從 三.md 讀出，斷言逐字出現在 html 裡。
  py -3 -X utf8 _做頁稿三.py  → 同資料夾 三_頁稿.html"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
COURT = Path(r"C:/Users/User/Documents/給claude fable 5.1 搞得唐朝中書省辦公室文檔")
INK = {k: v["hex"] for k, v in json.loads((COURT / "翰林" / "色.json").read_text(encoding="utf-8"))["inks"].items()}
LIGHT = {"paper": "澄心堂", "silk": "月白二", "wash": "影青", "ink": "墨", "head": "冊首", "faint": "天水碧",
         "rule": "烏絲", "good": "石綠", "warn": "赭石", "neg": "礬紅", "tea": "碧螺春", "mist": "秘色"}
DARK = {"paper": "霽青", "silk": "冊首", "wash": "天水碧", "ink": "澄心堂", "head": "月白點", "faint": "影青",
        "rule": "天水碧", "good": "碧螺春", "warn": "倒暈檀", "neg": "朱絲", "tea": "包種", "mist": "天青"}
css = lambda p: ";".join(f"--{k}:{INK[v]}" for k, v in p.items())

# ---- 從奏本讀字 ----
md = (HERE / "三.md").read_text(encoding="utf-8")
def field(block, key):
    sec = md.split(block)[1].split("\n## ")[0]
    return re.search(rf"^{key}：(.+)$", sec, re.M).group(1).strip()
P1 = dict(title=field("## 頁稿一", "標題"), say=field("## 頁稿一", "頁上的字"), src=field("## 頁稿一", "依據"))
P2 = dict(title=field("## 頁稿二", "標題"), say=field("## 頁稿二", "頁上的字"), src=field("## 頁稿二", "依據"))

# ---- 算式（頁上的數都從這裡來）----
JIA, JIN, PRICE, COST = 12, 5, 1500, 900
REV = JIA * JIN * PRICE                  # 90,000
GROSS = JIA * JIN * (PRICE - COST)       # 36,000
WAGE3 = 29500 * 3                        # 88,500
BATCH = JIA * JIN * 4 * COST             # 216,000
assert (REV, GROSS, WAGE3, BATCH) == (90000, 36000, 88500, 216000)
BUY = {0, 4, 8}                          # 11、3、7 月（橫軸從 11 月起）
net, cum, c = [], [], 0
for i in range(12):
    n = REV - (BATCH if i in BUY else 0)
    c += n; net.append(n); cum.append(c)
assert (min(cum), cum[-1]) == (-126000, 432000)
n0 = f"{-min(cum):,}"; n1 = f"{cum[-1]:,}"
assert f"−{n0}" in P2["say"] and n1 in P2["say"]

# ---- 圖一：三團墨相乘、一斤橫尺、毛利對工資 ----
def svg1():
    k = 800 / 2400
    x0 = 60
    a, b = x0 + COST * k, x0 + PRICE * k
    gw = 900 / WAGE3
    return f'''<svg viewBox="0 0 1200 520" role="img" aria-label="12 家乘 5 斤乘 1,500 元等於 90,000；一斤進 900 賺 600；月毛利 36,000 對三人基本工資 88,500">
<defs>
<filter id="bleed" x="-20%" y="-30%" width="140%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="3" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="26"/><feGaussianBlur stdDeviation="3.2"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="10"/></filter>
</defs>
<g filter="url(#bleed)"><ellipse cx="112" cy="150" rx="104" ry="78" fill="var(--good)" opacity=".78"/><ellipse cx="130" cy="170" rx="60" ry="40" fill="var(--head)" opacity=".35"/>
<ellipse cx="338" cy="150" rx="104" ry="78" fill="var(--faint)" opacity=".74"/><ellipse cx="320" cy="166" rx="56" ry="36" fill="var(--mist)" opacity=".5"/>
<ellipse cx="650" cy="150" rx="128" ry="78" fill="var(--warn)" opacity=".62"/><ellipse cx="620" cy="170" rx="66" ry="38" fill="var(--neg)" opacity=".22"/></g>
<g font-family="inherit" text-anchor="middle" fill="var(--ink)">
<text x="112" y="172" font-size="84" font-weight="900">12</text><text x="112" y="224" font-size="22">家【估】</text>
<text x="338" y="172" font-size="84" font-weight="900">5</text><text x="338" y="224" font-size="22">台斤／月【估】</text>
<text x="650" y="172" font-size="84" font-weight="900">1,500</text><text x="650" y="224" font-size="22">元／斤【估】</text>
<text x="226" y="166" font-size="46">×</text><text x="470" y="166" font-size="46">×</text><text x="822" y="166" font-size="46">＝</text></g>
<g fill="var(--ink)"><text x="868" y="172" font-size="72" font-weight="900">{REV:,}</text><text x="868" y="214" font-size="22" fill="var(--faint)">元／月　年 {REV*12:,}（滿載）</text></g>
<g font-size="20" fill="var(--faint)"><text x="{x0}" y="286">一斤</text></g>
<rect x="{x0}" y="298" width="800" height="46" rx="3" fill="none" stroke="var(--rule)" stroke-width="2.5" stroke-dasharray="7 6"/>
<g filter="url(#bleed)"><rect x="{x0}" y="298" width="{COST*k:.1f}" height="46" fill="var(--faint)" opacity=".8"/><rect x="{a:.1f}" y="298" width="{(PRICE-COST)*k:.1f}" height="46" fill="var(--good)" opacity=".85"/></g>
<g font-size="22" fill="var(--ink)"><text x="{x0+14}" y="329">進 {COST}【估】</text><text x="{a+14:.1f}" y="329">賺 {PRICE-COST}【算】</text><text x="{b+16:.1f}" y="329" fill="var(--faint)">　農會零售 2,400【核】</text></g>
<g filter="url(#bleed)"><rect x="{x0}" y="404" width="{GROSS*gw:.1f}" height="40" fill="var(--good)" opacity=".85"/><rect x="{x0}" y="454" width="900" height="40" fill="var(--neg)" opacity=".5"/></g>
<g font-size="22" fill="var(--ink)"><text x="{x0+GROSS*gw+16:.1f}" y="432">月毛利 {GROSS:,}</text><text x="{x0+14}" y="482">三人基本工資 {WAGE3:,}【核】（29,500 × 3）</text></g>
</svg>'''

# ---- 圖二：兩窗、三批貨、現金曲線 ----
def svg2():
    L, W, zero, s = 120, (1160 - 120) / 12, 380, 0.42
    mid = lambda i: L + W * i + W / 2
    months = [11, 12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    idx = lambda m: (m - 11) % 12
    band = lambda m0, m1, row, col, op: (
        f'<rect x="{L+W*idx(m0)+3:.1f}" y="{52+row*58}" width="{W*(idx(m1)-idx(m0)+1)-6:.1f}" height="46" rx="4" fill="var(--{col})" opacity="{op}"/>')
    bands = (band(10, 10, 0, "head", .75) + band(11, 12, 0, "head", .75) +
             band(3, 5, 0, "good", .8) + band(5, 8, 1, "warn", .72))
    bars = "".join(
        f'<rect x="{mid(i)-20:.1f}" y="{zero - max(n,0)*s/1000:.1f}" width="40" height="{abs(n)*s/1000:.1f}" fill="var(--{"neg" if n<0 else "good"})" opacity=".78"/>'
        for i, n in enumerate(net))
    pts = " ".join(f"{mid(i):.1f},{zero - v*s/1000:.1f}" for i, v in enumerate(cum))
    dots = "".join(f'<circle cx="{mid(i):.1f}" cy="{zero - v*s/1000:.1f}" r="5" fill="var(--ink)"/>' for i, v in enumerate(cum))
    mlab = "".join(f'<text x="{mid(i):.1f}" y="512" text-anchor="middle">{m} 月</text>' for i, m in enumerate(months))
    buys = "".join(f'<text x="{mid(i):.1f}" y="{zero + abs(net[i])*s/1000 + 24:.1f}" text-anchor="middle" fill="var(--neg)">進 240 斤</text>' for i in BUY)
    return f'''<svg viewBox="0 0 1200 530" role="img" aria-label="碧螺春春冬兩個窗、蜜香紅茶夏窗；11、3、7 月各進一批，累計現金谷底負 126,000，年底正 432,000">
<defs><filter id="bleed2" x="-10%" y="-40%" width="120%" height="180%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="3" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="14"/><feGaussianBlur stdDeviation="2.2"/></filter></defs>
<g filter="url(#bleed2)">{bands}</g>
<g font-size="21" fill="var(--ink)"><text x="8" y="82">碧螺春</text><text x="8" y="140">蜜香紅茶</text></g>
<g font-size="18" fill="var(--paper)" text-anchor="middle" font-weight="600"><text x="{L+W*1:.1f}" y="81">冬茶 10–12 月</text><text x="{mid(11):.1f}" y="81">冬</text><text x="{L+W*5.5:.1f}" y="81">春茶 3–5 月</text><text x="{L+W*8:.1f}" y="139">夏季 5–8 月</text></g>
<line x1="{L}" y1="{zero}" x2="1160" y2="{zero}" stroke="var(--rule)" stroke-width="2"/>
<g filter="url(#bleed2)">{bars}</g>
<polyline points="{pts}" fill="none" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round"/>{dots}
<g font-size="20" fill="var(--ink)">{buys}
<text x="{mid(1)+22:.1f}" y="{zero + 60:.1f}" fill="var(--neg)" font-weight="700">谷底 −{n0}</text>
<text x="{mid(11):.1f}" y="{zero - cum[-1]*s/1000 - 14:.1f}" text-anchor="end" font-weight="700">年底 +{n1}</text></g>
<g font-size="18" fill="var(--faint)">{mlab}</g>
</svg>'''

SHEET = '''<section class="sheet" id="{id}" aria-labelledby="{id}h">
<div class="wash" aria-hidden="true"></div>
<div class="body"><p class="tag">{tag}</p><h2 id="{id}h">{title}</h2>
<div class="fig">{svg}</div>
<p class="say">{say}</p><p class="src">依據：{src}</p></div></section>'''

PAGE = '''<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>陰陽家兩頁稿</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@400;600;900&display=swap">
<style>
:root{%LIGHT%;--serif:"Noto Serif TC","Songti TC","PMingLiU",serif}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){%DARK%;color-scheme:dark}}
:root[data-theme="dark"]{%DARK%;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--serif);line-height:1.6}
.stack{max-width:1280px;margin:0 auto;padding:32px max(16px,env(safe-area-inset-left,0px)) 64px;display:grid;gap:40px}
.sheet{position:relative;overflow:hidden;border:1px solid var(--rule);border-radius:4px;background:var(--paper)}
/* 濕紙：墨與石色落紙，濃處聚、邊上暈、兩色相滲，不鋪純色 */
.wash{position:absolute;inset:0;pointer-events:none;
 background:
  radial-gradient(46% 38% at 9% 12%,color-mix(in srgb,var(--good) 34%,transparent),transparent 72%),
  radial-gradient(40% 34% at 94% 8%,color-mix(in srgb,var(--faint) 30%,transparent),transparent 70%),
  radial-gradient(52% 40% at 88% 96%,color-mix(in srgb,var(--warn) 22%,transparent),transparent 72%),
  radial-gradient(30% 24% at 18% 92%,color-mix(in srgb,var(--mist) 40%,transparent),transparent 70%)}
.body{position:relative;padding:clamp(20px,4vw,48px);display:grid;gap:clamp(10px,1.6vw,18px)}
.tag{margin:0;letter-spacing:.3em;color:var(--faint);font-size:clamp(13px,1.6vw,18px)}
h2{margin:0;font-weight:900;font-size:clamp(22px,3.6vw,44px);line-height:1.25;color:var(--head);text-wrap:balance}
.fig svg{width:100%;height:auto;display:block}
.say{margin:0;font-weight:600;font-size:clamp(16px,2.1vw,24px);text-wrap:balance}
.src{margin:0;font-size:clamp(12px,1.4vw,15px);color:var(--faint)}
</style></head><body>
<main class="stack">
%SHEETS%
</main></body></html>'''

html = PAGE.replace("%LIGHT%", css(LIGHT)).replace("%DARK%", css(DARK)).replace(
    "%SHEETS%",
    SHEET.format(id="p1", tag="錢", svg=svg1(), **P1) + "\n" + SHEET.format(id="p2", tag="時", svg=svg2(), **P2))

# 斷言：奏本的標題、頁上的字逐字在頁上；不許有 hex 手寫
vis = re.sub(r"<[^>]+>", "", html)
for P in (P1, P2):
    for key in ("title", "say"):
        assert P[key] in vis, (key, P[key])
body_only = html.split("<style>")[1].split("</style>")[1]
assert not re.search(r"#[0-9a-fA-F]{6}\b", body_only), "頁內不准手寫 hex"
for w in ("願景", "熱情", "賦能", "生態", "宏觀", "未來可期"):
    assert w not in html, w
(HERE / "三_頁稿.html").write_text(html, encoding="utf-8")
print("ok", len(html), "bytes")
