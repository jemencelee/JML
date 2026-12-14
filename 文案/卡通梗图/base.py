"""卡通图共用底稿（1080x1350）：黑底四行大字 + 发光卡通画。render(lines, art, 输出文件名)"""
import pathlib, random
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parent.parent / "reels/eye-cream-ad/assets/fonts").as_uri()
PINK, INK, GOLD, BLUE = "#FF8FB1", "#141414", "#F5C96A", "#9fd3ff"
S = f'stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
W = 'fill="#fff"'
L = 'stroke="#fff" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"'

def dots():
    random.seed(3); out = []
    for _ in range(46):
        x, y = random.randint(20, 1060), random.randint(20, 560)
        out.append(f'<circle cx="{x}" cy="{y}" r="{random.choice([2,3,3,4])}" fill="#fff" opacity="{random.choice([.35,.55,.8])}"/>')
    return "".join(out)

def head(cx, cy, eyes="happy", mouth="smile", blush=True):
    e = (f'<path d="M{cx-40} {cy+5} q14 -14 28 0 M{cx+12} {cy+5} q14 -14 28 0" {S} fill="none"/>' if eyes == "happy" else
         f'<circle cx="{cx-26}" cy="{cy}" r="9" fill="{INK}"/><circle cx="{cx+26}" cy="{cy}" r="9" fill="{INK}"/>'
         f'<circle cx="{cx-23}" cy="{cy-3}" r="3" fill="#fff"/><circle cx="{cx+29}" cy="{cy-3}" r="3" fill="#fff"/>')
    m = (f'<path d="M{cx-25} {cy+40} q25 24 50 0" {S} fill="none"/>' if mouth == "smile" else
         f'<ellipse cx="{cx}" cy="{cy+44}" rx="10" ry="8" fill="none" {S}/>')
    b = (f'<circle cx="{cx-46}" cy="{cy+28}" r="11" fill="{PINK}" opacity=".7"/><circle cx="{cx+46}" cy="{cy+28}" r="11" fill="{PINK}" opacity=".7"/>' if blush else "")
    return (f'<circle cx="{cx}" cy="{cy}" r="80" {W} {S}/>'
            f'<path d="M{cx-78} {cy-5} Q{cx-78} {cy-80} {cx} {cy-83} Q{cx+78} {cy-80} {cx+78} {cy-5} Q{cx+60} {cy-45} {cx} {cy-47} Q{cx-60} {cy-45} {cx-78} {cy-5} Z" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="{cx}" cy="{cy-97}" r="26" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>' + e + m + b)

def tube(x, y, num, w=64, h=170, rot=0):
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#8a5a3c" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x+10}" y="{y+h-4}" width="{w-20}" height="34" rx="6" fill="#2a2a2a" stroke="{INK}" stroke-width="5"/>'
            f'<text x="{x+w/2}" y="{y+h*0.62}" text-anchor="middle" font-family="N" font-weight="900" font-size="{int(w*0.85)}" fill="{GOLD}">{num}</text></g>')

def bottle(x, y, num, w=96, h=250):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#8a5a3c" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x+22}" y="{y-50}" width="{w-44}" height="56" rx="8" fill="#c9a27a" stroke="{INK}" stroke-width="6"/>'
            f'<text x="{x+w/2}" y="{y+h*0.62}" text-anchor="middle" font-family="N" font-weight="900" font-size="{int(w*0.9)}" fill="{GOLD}">{num}</text>')

def label(x, y, txt, size=48, color=PINK, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="N" font-weight="900" font-size="{size}" fill="{color}">{txt}</text>'

def render(lines, art, out, size=84):
    svg = f'''<svg viewBox="0 0 1080 700" width="1080" height="700">
<defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{PINK}" stop-opacity=".75"/>
<stop offset=".55" stop-color="{GOLD}" stop-opacity=".18"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>
{dots()}<ellipse cx="540" cy="380" rx="420" ry="330" fill="url(#g)"/>
<path d="M40 650 H1040" stroke="#777" stroke-width="5" stroke-linecap="round"/>{art}</svg>'''
    txt = "".join(f'<div>{a}<b>{b}</b></div>' for a, b in lines)
    html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:N;src:url('{FONTS}/NotoSansSC-VF.ttf');font-weight:100 900}}
*{{margin:0;padding:0}} body{{width:1080px;height:1350px;background:#0d0d0d;overflow:hidden;font-family:N}}
.t{{position:absolute;top:120px;left:40px;right:40px;text-align:center;color:#fff;font-weight:900;font-size:{size}px;line-height:1.28;letter-spacing:2px}}
.t b{{color:{PINK}}} .art{{position:absolute;left:0;top:560px}}
.sig{{position:absolute;right:48px;bottom:36px;color:#999;font-size:26px;font-weight:600}}
</style><body><div class="t">{txt}</div><div class="art">{svg}</div><div class="sig">青春逆龄～龄姐姐</div></body>"""
    f = HERE / "_tmp.html"; f.write_text(html, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto(f.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(HERE / out), type="jpeg", quality=92); b.close()
    f.unlink(); print(out)
