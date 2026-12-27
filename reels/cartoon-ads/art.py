"""卡通素材：会说话的龄姐姐（来自 FB 封面的卡通）、卡通产品、图标。全部 SVG 字串。"""
import re, pathlib
REPO = pathlib.Path(__file__).resolve().parents[2]
GOLD1, GOLD2, GOLD3 = "#FBE7BE", "#E8C58A", "#B9874A"

def character():
    s = (REPO / "文案/fb-cover/cartoon.svg").read_text(encoding="utf-8")
    inner = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]
    defs = inner[inner.index("<defs>"):inner.index("</defs>") + 7]
    body = inner.replace(defs, "")
    # eyes group -> id for blinking
    i = body.index("<!-- eyes -->"); j = body.index("<g>", i)
    body = body[:j] + '<g id="eyes">' + body[j + 3:]
    # smile -> animated mouth
    a = body.index("<!-- smile -->"); b = body.index("<!-- sparkle")
    body = body[:a] + '<g id="mouth"><path id="m_out" fill="#C9524B"/><path id="m_in" fill="#7A2E32"/><path id="m_teeth" fill="#fff"/></g>\n  ' + body[b:]
    defs = defs.replace('id="', 'id="c_').replace("url(#", "url(#c_")
    body = body.replace("url(#", "url(#c_")
    return f'<svg viewBox="0 0 500 600" class="char">{defs}<g id="charg">{body}</g></svg>'

def _gold(p):
    return (f'<linearGradient id="{p}g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8E6436"/><stop offset=".22" stop-color="#D9B07A"/>'
            f'<stop offset=".45" stop-color="#F3D9AC"/><stop offset=".7" stop-color="#C69A62"/><stop offset="1" stop-color="#7C5530"/></linearGradient>'
            f'<linearGradient id="{p}k" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1A1418"/><stop offset=".45" stop-color="#4A3A36"/><stop offset="1" stop-color="#141014"/></linearGradient>')

def tube(n, label, slim=False):
    p = f"t{n}"; w = 92 if slim else 110; x0 = (130 - w) / 2; b = 300 if slim else 330
    return f'''<svg viewBox="0 0 130 400" class="prod"><defs>{_gold(p)}</defs>
<ellipse cx="65" cy="392" rx="52" ry="7" fill="#000" opacity=".35"/>
<path d="M{x0} {b-260} L{x0+w} {b-260} L{x0+w-10} {b-40} L{x0+10} {b-40} Z" fill="url(#{p}g)"/>
<rect x="{x0}" y="{b-276}" width="{w}" height="18" rx="3" fill="url(#{p}g)"/>
<g stroke="#8E6436" stroke-width="1.2" opacity=".6">{''.join(f'<line x1="{x0+4}" y1="{b-273+k*4}" x2="{x0+w-4}" y2="{b-273+k*4}"/>' for k in range(4))}</g>
<rect x="{x0+12}" y="{b-40}" width="{w-24}" height="{390-b+28}" rx="6" fill="url(#{p}k)"/>
<rect x="{x0+12}" y="{b-40}" width="{w-24}" height="6" fill="{GOLD2}" opacity=".8"/>
<text x="65" y="{b-238}" text-anchor="middle" font-family="EB Garamond,serif" font-size="13" letter-spacing="3" fill="#fff" opacity=".9">JOLI</text>
<text x="65" y="{b-140}" text-anchor="middle" font-family="EB Garamond,serif" font-weight="700" font-size="{64 if len(n)<2 else 52}" fill="#fff">{n}</text>
<path d="M{x0+14} {b-250} L{x0+20} {b-60}" stroke="#fff" stroke-width="6" opacity=".25" stroke-linecap="round"/>
</svg>''', label

def bottle(n, label):
    p = f"b{n}"
    return f'''<svg viewBox="0 0 130 400" class="prod"><defs>{_gold(p)}</defs>
<ellipse cx="65" cy="392" rx="50" ry="7" fill="#000" opacity=".35"/>
<rect x="30" y="20" width="70" height="80" rx="8" fill="url(#{p}k)"/><rect x="30" y="92" width="70" height="8" fill="{GOLD2}" opacity=".8"/>
<rect x="20" y="100" width="90" height="288" rx="16" fill="url(#{p}g)"/>
<text x="65" y="140" text-anchor="middle" font-family="EB Garamond,serif" font-size="13" letter-spacing="3" fill="#fff" opacity=".9">JOLI</text>
<text x="65" y="250" text-anchor="middle" font-family="EB Garamond,serif" font-weight="700" font-size="54" fill="#fff">{n}</text>
<path d="M34 120 L34 370" stroke="#fff" stroke-width="6" opacity=".25" stroke-linecap="round"/></svg>''', label

def mask(label="雪肌面膜"):
    return '''<svg viewBox="0 0 260 400" class="prod"><defs><linearGradient id="mk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E9E3F2"/></linearGradient></defs>
<ellipse cx="130" cy="392" rx="100" ry="8" fill="#000" opacity=".35"/>
<rect x="20" y="30" width="220" height="350" rx="14" fill="url(#mk)" stroke="#E8C58A" stroke-width="3"/>
<path d="M20 60 h220 M20 350 h220" stroke="#E8C58A" stroke-width="2" stroke-dasharray="4 5"/>
<text x="130" y="150" text-anchor="middle" font-family="EB Garamond,serif" font-size="22" letter-spacing="5" fill="#B9874A">JOLI</text>
<text x="130" y="215" text-anchor="middle" font-family="EB Garamond,serif" font-weight="700" font-size="56" fill="#B9874A">BIO</text>
<text x="130" y="262" text-anchor="middle" font-family="Noto Serif CJK SC,serif" font-weight="700" font-size="26" letter-spacing="4" fill="#8E6436">雪肌面膜</text>
<path d="M50 310 C100 290 160 330 210 300" stroke="#E8C58A" stroke-width="2" fill="none"/></svg>''', label

PRODUCTS = {
    "BIO": mask(), "9": tube("9", "保湿修护霜"), "8": tube("8", "赋活菁华霜"),
    "10": bottle("10", "精纯C液"), "3": tube("3", "全效紧致眼霜", slim=True),
}

ICONS = {
 "masks": '''<svg viewBox="0 0 300 300" class="icon">
 <g transform="translate(40 40) rotate(-12 80 100)"><path d="M20 30 C20 0 140 0 140 30 L140 150 C140 200 20 200 20 150 Z" fill="#fff" opacity=".55"/></g>
 <g transform="translate(70 50) rotate(6 80 100)"><path d="M20 30 C20 0 140 0 140 30 L140 150 C140 200 20 200 20 150 Z" fill="#fff" opacity=".75"/></g>
 <g transform="translate(60 60)"><path d="M20 30 C20 0 140 0 140 30 L140 150 C140 200 20 200 20 150 Z" fill="#fff"/>
 <ellipse cx="55" cy="75" rx="16" ry="8" fill="#141a52"/><ellipse cx="105" cy="75" rx="16" ry="8" fill="#141a52"/><path d="M60 140 q20 10 40 0" stroke="#141a52" stroke-width="6" fill="none" stroke-linecap="round"/></g>
 <path transform="translate(255 70)" d="M0 -30 C14 -10 22 2 22 14 A22 22 0 0 1 -22 14 C-22 2 -14 -10 0 -30Z" fill="#9FD3FF"/></svg>''',
 "alert": '''<svg viewBox="0 0 300 300" class="icon"><circle cx="150" cy="150" r="118" fill="none" stroke="#E8C58A" stroke-width="10"/>
 <rect x="134" y="70" width="32" height="110" rx="16" fill="#FBE7BE"/><circle cx="150" cy="222" r="19" fill="#FBE7BE"/></svg>''',
 "chat": '''<svg viewBox="0 0 300 300" class="icon"><path d="M40 60 h220 a24 24 0 0 1 24 24 v110 a24 24 0 0 1 -24 24 h-120 l-50 44 v-44 h-50 a24 24 0 0 1 -24 -24 v-110 a24 24 0 0 1 24 -24z" fill="#FBE7BE"/>
 <circle cx="100" cy="140" r="16" fill="#141a52"/><circle cx="150" cy="140" r="16" fill="#141a52"/><circle cx="200" cy="140" r="16" fill="#141a52"/></svg>''',
 "scale": '''<svg viewBox="0 0 300 300" class="icon"><rect x="40" y="80" width="220" height="190" rx="36" fill="#FBE7BE"/>
 <rect x="85" y="110" width="130" height="62" rx="12" fill="#141a52"/><text x="150" y="155" text-anchor="middle" font-family="EB Garamond,serif" font-weight="700" font-size="40" fill="#9FF0C8">-3kg</text>
 <circle cx="150" cy="215" r="10" fill="#B9874A"/></svg>''',
 "cheek": '''<svg viewBox="0 0 300 300" class="icon"><path d="M90 60 C90 20 210 20 210 60 L214 150 C214 230 186 270 150 270 C114 270 86 230 86 150 Z" fill="#F7D3BC"/>
 <path d="M100 160 C112 190 116 210 120 230" stroke="#C88E70" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M200 160 C188 190 184 210 180 230" stroke="#C88E70" stroke-width="7" fill="none" stroke-linecap="round"/>
 <ellipse cx="122" cy="120" rx="10" ry="6" fill="#3A2E36"/><ellipse cx="178" cy="120" rx="10" ry="6" fill="#3A2E36"/><path d="M130 205 q20 -8 40 0" stroke="#B5584F" stroke-width="6" fill="none" stroke-linecap="round"/>
 <path d="M250 120 v80 m-18 -18 l18 18 l18 -18" stroke="#FF8F8F" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M50 120 v80 m-18 -18 l18 18 l18 -18" stroke="#FF8F8F" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>''',
 "wrinkle": '''<svg viewBox="0 0 300 300" class="icon"><circle cx="150" cy="150" r="118" fill="#F7D3BC"/>
 <g stroke="#C88E70" stroke-width="7" fill="none" stroke-linecap="round"><path d="M80 110 q20 -12 40 0 q20 12 40 0 q20 -12 40 0"/><path d="M90 140 q18 -10 36 0 q18 10 36 0 q18 -10 36 0"/></g>
 <path d="M60 60 L240 240" stroke="#FF8F8F" stroke-width="16" stroke-linecap="round"/><circle cx="150" cy="150" r="118" fill="none" stroke="#FF8F8F" stroke-width="12"/></svg>''',
}
OVERLAYS = {
 "drops": '<svg viewBox="0 0 400 420" class="ov">' + "".join(
     f'<path class="drop" style="--d:{k*0.35}s" transform="translate({x} {y}) scale({s})" d="M0 -30 C14 -10 22 2 22 14 A22 22 0 0 1 -22 14 C-22 2 -14 -10 0 -30Z" fill="#9FD3FF" opacity=".9"/>'
     for k, (x, y, s) in enumerate([(50, 90, 1.2), (350, 70, 1), (40, 300, .9), (360, 280, 1.3), (200, 30, .8)])) + '</svg>',
 "lock": '''<svg viewBox="0 0 400 420" class="ov"><g transform="translate(300 90)"><circle r="62" fill="#141a52" stroke="#E8C58A" stroke-width="5"/>
 <path d="M-20 -6 v-16 a20 20 0 0 1 40 0 v16" stroke="#FBE7BE" stroke-width="9" fill="none"/><rect x="-30" y="-8" width="60" height="44" rx="8" fill="#FBE7BE"/>
 <path d="M0 2 C6 10 9 15 9 20 A9 9 0 0 1 -9 20 C-9 15 -6 10 0 2Z" fill="#5AA9E6"/></g></svg>''',
 "sparkle": '<svg viewBox="0 0 400 420" class="ov">' + "".join(
     f'<path class="tw" style="--d:{k*0.25}s" transform="translate({x} {y}) scale({s})" d="M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7Z" fill="#FBE7BE"/>'
     for k, (x, y, s) in enumerate([(40, 60, 1.2), (360, 40, 1), (20, 250, .8), (380, 230, 1.1), (200, 10, .9), (300, 360, .7)])) + '</svg>',
 "mix": '''<svg viewBox="0 0 400 420" class="ov"><g transform="translate(200 395)"><ellipse rx="150" ry="22" fill="#F7D3BC" opacity=".95"/>
 <circle cx="-30" cy="-4" r="13" fill="#FFF6E8"/><circle cx="0" cy="-8" r="13" fill="#FFFDF5"/><circle cx="30" cy="-4" r="13" fill="#FFF3E0"/>
 <path class="spin" d="M-46 -4 a46 14 0 1 0 92 0" stroke="#E8C58A" stroke-width="3" fill="none" stroke-dasharray="6 6"/></g></svg>''',
}
