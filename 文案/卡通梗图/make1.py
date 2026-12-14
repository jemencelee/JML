"""卡通梗图 + 保养（1080x1350）：黑底大字，中间发光卡通人。用法：python3 make.py → 1号-洁颜露.jpg"""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parent.parent / "reels/eye-cream-ad/assets/fonts").as_uri()
PINK, INK, GOLD = "#FF8FB1", "#141414", "#F5C96A"
LINES = [("手要干净，", "挤三下"), ("加水搓出", "满满泡泡"), ("按摩 1 分钟，", "脖子也洗洗"), ("洗完", "干净清爽好舒服")]
S = f'stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
W = 'fill="#fff"'
L = 'stroke="#fff" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"'
def dots():
    import random; random.seed(3); out = []
    for _ in range(46):
        x, y = random.randint(20, 1060), random.randint(20, 560); r = random.choice([2, 3, 3, 4])
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="{random.choice([.35,.55,.8])}"/>')
    return "".join(out)
SVG = f'''<svg viewBox="0 0 1080 700" width="1080" height="700">
<defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{PINK}" stop-opacity=".75"/>
<stop offset=".55" stop-color="{GOLD}" stop-opacity=".18"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>
{dots()}
<ellipse cx="540" cy="380" rx="420" ry="330" fill="url(#g)"/>
<!-- floor / sink -->
<path d="M40 650 H1040" stroke="#777" stroke-width="5" stroke-linecap="round"/>
<path d="M330 560 H750 Q740 650 540 650 Q340 650 330 560 Z" fill="#6a6a6a" stroke="#999" stroke-width="5"/>
<path d="M520 560 v-40 h60" stroke="#999" stroke-width="10" stroke-linecap="round" fill="none"/>
<path d="M590 530 q6 14 0 24 M604 534 q6 14 0 24" stroke="#9fd3ff" stroke-width="5" stroke-linecap="round" fill="none"/>
<!-- woman washing, eyes open, foam -->
<path d="M480 450 Q540 430 600 450 L620 560 L460 560 Z" {W} {S}/>
<path d="M480 470 Q440 420 470 360" {L} fill="none"/>
<path d="M600 470 Q640 420 610 360" {L} fill="none"/>
<circle cx="540" cy="330" r="80" {W} {S}/>
<path d="M462 325 Q462 250 540 247 Q618 250 618 325 Q600 285 540 283 Q480 285 462 325 Z" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>
<path d="M470 268 Q540 236 610 268" stroke="{PINK}" stroke-width="16" stroke-linecap="round" fill="none"/>
<circle cx="610" cy="262" r="16" fill="{PINK}" stroke="{INK}" stroke-width="4"/><circle cx="636" cy="252" r="14" fill="{PINK}" stroke="{INK}" stroke-width="4"/>
<circle cx="514" cy="330" r="9" fill="{INK}"/><circle cx="566" cy="330" r="9" fill="{INK}"/>
<circle cx="517" cy="327" r="3" fill="#fff"/><circle cx="569" cy="327" r="3" fill="#fff"/>
<path d="M515 370 q25 22 50 0" {S} fill="none"/>
<circle cx="472" cy="356" r="16" {W} {S}/><circle cx="608" cy="356" r="16" {W} {S}/>
<g fill="#fff" stroke="#cfe9ff" stroke-width="3">
<circle cx="470" cy="300" r="16"/><circle cx="488" cy="282" r="12"/><circle cx="606" cy="300" r="15"/><circle cx="592" cy="282" r="11"/>
<circle cx="484" cy="394" r="14"/><circle cx="500" cy="408" r="10"/><circle cx="596" cy="394" r="14"/><circle cx="580" cy="410" r="10"/>
<circle cx="540" cy="420" r="13"/><circle cx="560" cy="428" r="8"/><circle cx="522" cy="428" r="8"/></g>
<g fill="none" stroke="#fff" stroke-width="4" opacity=".85">
<circle cx="420" cy="250" r="20"/><circle cx="660" cy="220" r="24"/><circle cx="690" cy="300" r="14"/><circle cx="395" cy="320" r="12"/><circle cx="640" cy="160" r="10"/></g>
<!-- left: bottle 1 with x3 -->
<g>
<rect x="150" y="300" width="96" height="250" rx="22" fill="#8a5a3c" stroke="{INK}" stroke-width="6"/>
<rect x="172" y="250" width="52" height="56" rx="8" fill="#c9a27a" stroke="{INK}" stroke-width="6"/>
<path d="M198 250 v-26 h46" stroke="#c9a27a" stroke-width="14" stroke-linecap="round" fill="none"/>
<text x="198" y="455" text-anchor="middle" font-family="N" font-weight="900" font-size="96" fill="{GOLD}">1</text>
<text x="198" y="610" text-anchor="middle" font-family="N" font-weight="900" font-size="52" fill="{PINK}">× 3 下</text>
</g>
<!-- right: one-minute timer -->
<g>
<circle cx="880" cy="420" r="92" fill="none" stroke="#fff" stroke-width="10"/>
<path d="M880 420 V350 M880 420 L930 450" stroke="{PINK}" stroke-width="10" stroke-linecap="round"/>
<circle cx="880" cy="420" r="10" fill="{PINK}"/>
<rect x="862" y="306" width="36" height="20" rx="6" fill="#fff"/>
<text x="880" y="580" text-anchor="middle" font-family="N" font-weight="900" font-size="52" fill="{PINK}">1 分钟</text>
</g>
</svg>'''
TXT = "".join(f'<div>{a}<b>{b}</b></div>' for a, b in LINES)
HTML = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:N;src:url('{FONTS}/NotoSansSC-VF.ttf');font-weight:100 900}}
*{{margin:0;padding:0}} body{{width:1080px;height:1350px;background:#0d0d0d;overflow:hidden;font-family:N}}
.t{{position:absolute;top:120px;left:0;right:0;text-align:center;color:#fff;font-weight:900;font-size:84px;line-height:1.28;letter-spacing:2px}}
.t b{{color:{PINK}}}
.art{{position:absolute;left:0;top:560px}}
.sig{{position:absolute;right:48px;bottom:36px;color:#999;font-size:26px;font-weight:600}}
</style><body><div class="t">{TXT}</div><div class="art">{SVG}</div><div class="sig">青春逆龄～龄姐姐</div></body>"""
if __name__ == "__main__":
    f = HERE / "_tmp.html"; f.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto(f.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(HERE / "1号-洁颜露.jpg"), type="jpeg", quality=92); b.close()
    f.unlink(); print("1号-洁颜露.jpg")
