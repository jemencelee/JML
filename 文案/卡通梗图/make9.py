"""卡通梗图 + 保养（1080x1350）：黑底大字，中间发光卡通人。用法：python3 make.py → 9号-全家抢着用.jpg"""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parent.parent / "reels/eye-cream-ad/assets/fonts").as_uri()
PINK, INK, GOLD = "#FF8FB1", "#141414", "#F5C96A"
LINES = [("吹了一整天", "冷气"), ("脸干到", "紧绷起皮"), ("老公刮完胡子", "也喊干"), ("最后全家都在", "抢我的 9 号")]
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
<!-- floor -->
<path d="M40 650 H1040" stroke="#777" stroke-width="5" stroke-linecap="round"/>
<!-- air-con -->
<rect x="70" y="40" width="250" height="78" rx="16" fill="#6a6a6a" stroke="#999" stroke-width="5"/>
<path d="M92 96 H298" stroke="#999" stroke-width="4"/>
<path d="M110 140 q10 22 0 44 M170 140 q10 22 0 44 M230 140 q10 22 0 44 M290 140 q10 22 0 44" stroke="#9fd3ff" stroke-width="6" stroke-linecap="round" fill="none"/>
<!-- mom centre, holding tube 9 -->
<path d="M510 560 L490 640 M570 560 L590 640" {L} fill="none"/>
<ellipse cx="482" cy="642" rx="28" ry="12" {W} {S}/><ellipse cx="598" cy="642" rx="28" ry="12" {W} {S}/>
<path d="M482 420 Q540 400 598 420 L622 565 Q540 585 458 565 Z" {W} {S}/>
<path d="M590 440 Q650 420 668 360" {L} fill="none"/>
<path d="M490 440 Q440 460 470 500" {L} fill="none"/>
<g transform="rotate(14 680 300)">
<rect x="650" y="190" width="64" height="170" rx="14" fill="#8a5a3c" stroke="{INK}" stroke-width="6"/>
<rect x="660" y="356" width="44" height="34" rx="6" fill="#2a2a2a" stroke="{INK}" stroke-width="5"/>
<text x="682" y="292" text-anchor="middle" font-family="N" font-weight="900" font-size="64" fill="{GOLD}">9</text></g>
<circle cx="668" cy="358" r="18" {W} {S}/>
<circle cx="540" cy="325" r="80" {W} {S}/>
<path d="M462 320 Q462 245 540 242 Q618 245 618 320 Q600 280 540 278 Q480 280 462 320 Z" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>
<circle cx="540" cy="228" r="26" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>
<path d="M500 335 q14 -14 28 0 M552 335 q14 -14 28 0" {S} fill="none"/>
<path d="M512 370 q28 26 56 0" {S} fill="none"/>
<circle cx="494" cy="362" r="11" fill="{PINK}" opacity=".7"/><circle cx="586" cy="362" r="11" fill="{PINK}" opacity=".7"/>
<path d="M720 170 l18 -20 M744 196 l26 -8 M740 226 l26 8" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
<!-- left: husband, stubble, touching chin -->
<g>
<circle cx="200" cy="350" r="60" {W} {S}/>
<path d="M148 332 Q160 284 206 288 Q250 292 256 332 Q236 312 202 312 Q168 312 148 332Z" fill="#9a9a9a" stroke="{INK}" stroke-width="6"/>
<circle cx="182" cy="350" r="7" fill="{INK}"/><circle cx="220" cy="350" r="7" fill="{INK}"/>
<path d="M168 330 l22 6 M234 330 l-22 6" {S}/>
<path d="M188 384 q12 -8 24 0" {S} fill="none"/>
<g fill="{INK}"><circle cx="176" cy="392" r="2.6"/><circle cx="186" cy="400" r="2.6"/><circle cx="200" cy="404" r="2.6"/><circle cx="214" cy="400" r="2.6"/><circle cx="224" cy="392" r="2.6"/><circle cx="194" cy="394" r="2.6"/><circle cx="208" cy="394" r="2.6"/></g>
<path d="M170 412 Q200 400 230 412 L240 540 Q200 552 160 540 Z" {W} {S}/>
<path d="M232 430 Q270 420 250 400" {L} fill="none"/>
<circle cx="246" cy="398" r="15" {W} {S}/>
<path d="M168 430 Q130 470 150 510" {L} fill="none"/>
<path d="M140 512 l22 -4 l8 26 l-22 4 z" fill="#aaa" stroke="{INK}" stroke-width="5"/>
<path d="M178 540 L162 640 M222 540 L238 640" {L} fill="none"/>
<ellipse cx="156" cy="644" rx="24" ry="10" {W} {S}/><ellipse cx="244" cy="644" rx="24" ry="10" {W} {S}/>
<text x="250" y="300" font-family="N" font-weight="900" font-size="46" fill="{PINK}">好干哦～</text>
</g>
<!-- right: daughter reaching, 我也要 -->
<g>
<circle cx="890" cy="420" r="50" {W} {S}/>
<path d="M842 410 Q846 366 890 366 Q934 366 938 410 Q920 392 890 392 Q860 392 842 410Z" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>
<circle cx="842" cy="396" r="15" fill="#2a2a2a" stroke="{INK}" stroke-width="5"/><circle cx="938" cy="396" r="15" fill="#2a2a2a" stroke="{INK}" stroke-width="5"/>
<circle cx="874" cy="424" r="6" fill="{INK}"/><circle cx="906" cy="424" r="6" fill="{INK}"/>
<ellipse cx="890" cy="448" rx="8" ry="6" fill="none" {S}/>
<path d="M862 474 Q890 464 918 474 L930 570 Q890 582 850 570 Z" {W} {S}/>
<path d="M866 486 Q820 470 790 440" {L} fill="none"/>
<circle cx="786" cy="436" r="14" {W} {S}/>
<path d="M870 570 L858 640 M910 570 L926 640" {L} fill="none"/>
<ellipse cx="852" cy="644" rx="20" ry="9" {W} {S}/><ellipse cx="932" cy="644" rx="20" ry="9" {W} {S}/>
<text x="880" y="330" text-anchor="middle" font-family="N" font-weight="900" font-size="46" fill="{PINK}">我也要！</text>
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
        pg.goto(f.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(HERE / "9号-全家抢着用.jpg"), type="jpeg", quality=92); b.close()
    f.unlink(); print("9号-全家抢着用.jpg")
