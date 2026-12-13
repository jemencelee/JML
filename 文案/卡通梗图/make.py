"""卡通梗图 + 保养（1080x1350）：黑底大字，中间发光卡通人。用法：python3 make.py → 6B-躺着保养.jpg"""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parent.parent / "reels/eye-cream-ad/assets/fonts").as_uri()
PINK, INK, GOLD = "#FF8FB1", "#141414", "#F5C96A"
LINES = [("只要脸上", "厚敷 6B"), ("窝在沙发", "滑手机"), ("就算两小时", "什么都没做"), ("全家都以为你", "在保养")]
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
<ellipse cx="540" cy="390" rx="420" ry="330" fill="url(#g)"/>
<!-- floor -->
<path d="M40 650 H1040" stroke="#777" stroke-width="5" stroke-linecap="round"/>
<!-- sofa -->
<rect x="300" y="360" width="480" height="230" rx="46" fill="#5b5b5b" stroke="#888" stroke-width="5"/>
<rect x="260" y="470" width="90" height="150" rx="36" fill="#6a6a6a" stroke="#888" stroke-width="5"/>
<rect x="730" y="470" width="90" height="150" rx="36" fill="#6a6a6a" stroke="#888" stroke-width="5"/>
<rect x="330" y="540" width="420" height="70" rx="24" fill="#707070" stroke="#888" stroke-width="5"/>
<path d="M330 620 v28 M750 620 v28" stroke="#888" stroke-width="9" stroke-linecap="round"/>
<!-- woman: legs crossed -->
<path d="M500 560 C470 600 470 620 455 640" {L} fill="none"/>
<path d="M560 560 C620 575 640 600 650 632" {L} fill="none"/>
<ellipse cx="445" cy="642" rx="30" ry="14" {W} {S}/>
<ellipse cx="664" cy="634" rx="30" ry="14" {W} {S}/>
<!-- body -->
<path d="M482 430 Q540 410 598 430 L628 565 Q540 585 452 565 Z" {W} {S}/>
<!-- arm holding phone -->
<path d="M590 450 Q640 500 600 520" {W} {S} fill="none"/>
<rect x="590" y="462" width="46" height="74" rx="9" fill="{INK}" stroke="{INK}" stroke-width="4" transform="rotate(-12 613 499)"/>
<rect x="596" y="470" width="34" height="56" rx="5" fill="{PINK}" opacity=".9" transform="rotate(-12 613 499)"/>
<path d="M482 455 Q455 500 520 520 L590 512" {S} fill="none"/>
<!-- head -->
<circle cx="540" cy="335" r="80" {W} {S}/>
<path d="M462 330 Q462 255 540 252 Q618 255 618 330 Q600 290 540 288 Q480 290 462 330 Z" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>
<circle cx="540" cy="238" r="26" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>
<!-- cream stripes -->
<path d="M505 300 H575 M510 318 H570" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>
<path d="M480 372 l26 4 M482 390 l24 3 M600 372 l-26 4 M598 390 l-24 3" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>
<path d="M540 345 v18" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>
<!-- happy closed eyes + smile -->
<path d="M500 345 q14 -14 28 0 M552 345 q14 -14 28 0" {S} fill="none"/>
<path d="M515 385 q25 24 50 0" {S} fill="none"/>
<!-- zzz / relax marks -->
<path d="M640 250 l16 -22 M666 268 l24 -14 M676 298 l26 -2" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
<!-- left: husband tiptoeing, shh -->
<g>
<circle cx="180" cy="330" r="60" {W} {S}/>
<path d="M128 312 Q140 262 190 268 Q232 272 236 312 Q215 292 180 292 Q148 292 128 312Z" fill="#9a9a9a" stroke="{INK}" stroke-width="6"/>
<circle cx="160" cy="330" r="7" fill="{INK}"/><circle cx="200" cy="330" r="7" fill="{INK}"/>
<path d="M148 312 q12 -8 24 0 M188 312 q12 -8 24 0" {S} fill="none"/>
<ellipse cx="180" cy="364" rx="9" ry="7" fill="none" {S}/>
<path d="M150 392 Q182 380 212 392 L222 520 Q182 532 142 520 Z" {W} {S}/>
<path d="M150 410 Q130 440 165 398 L180 388" {L} fill="none"/>
<path d="M188 384 V350" stroke="#fff" stroke-width="16" stroke-linecap="round"/><path d="M188 384 V350" stroke="{INK}" stroke-width="4" stroke-linecap="round" opacity="0"/>
<rect x="180" y="342" width="16" height="44" rx="8" {W} {S}/>
<circle cx="188" cy="396" r="16" {W} {S}/>
<path d="M158 520 Q140 580 122 630 M205 520 Q225 580 260 610" {L} fill="none"/>
<ellipse cx="116" cy="636" rx="22" ry="10" {W} {S}/><ellipse cx="266" cy="612" rx="22" ry="10" {W} {S}/>
<path d="M236 330 l26 -20 M244 352 l30 -4 M240 374 l24 14" stroke="{PINK}" stroke-width="7" stroke-linecap="round"/>
</g>
<!-- right: kid with tea -->
<g>
<circle cx="900" cy="420" r="50" {W} {S}/>
<path d="M852 410 Q856 366 900 366 Q944 366 948 410 Q930 392 900 392 Q870 392 852 410Z" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>
<circle cx="852" cy="396" r="15" fill="#2a2a2a" stroke="{INK}" stroke-width="5"/><circle cx="948" cy="396" r="15" fill="#2a2a2a" stroke="{INK}" stroke-width="5"/>
<path d="M882 425 q8 -8 16 0 M908 425 q8 -8 16 0" {S} fill="none"/>
<path d="M892 448 h16" {S}/>
<path d="M872 474 Q900 464 928 474 L940 570 Q900 582 860 570 Z" {W} {S}/>
<path d="M870 490 Q840 520 852 540 L838 540" {L} fill="none"/>
<path d="M800 520 h44 l-6 34 h-32 Z" {W} {S}/>
<path d="M812 506 q-6 -10 2 -18 M828 506 q-6 -10 2 -18" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M880 570 Q868 610 850 640 M922 570 Q936 610 960 630" {L} fill="none"/>
<ellipse cx="846" cy="644" rx="20" ry="9" {W} {S}/><ellipse cx="966" cy="633" rx="20" ry="9" {W} {S}/>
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
        pg.goto(f.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(HERE / "6B-躺着保养.jpg"), type="jpeg", quality=92); b.close()
    f.unlink(); print("6B-躺着保养.jpg")
