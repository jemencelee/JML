"""3、4、8 号卡通图。用法：python3 make_set3.py"""
from base import *
from make_set2 import body

# ---- 3 号：全效紧致眼霜，大家叫它「小熨斗」，全脸都能擦
def iron(x, y, rot=0):
    return (f'<g transform="rotate({rot} {x} {y})">'
            f'<path d="M{x-70} {y+30} Q{x-70} {y-30} {x+10} {y-40} L{x+70} {y-40} L{x+70} {y+30} Z" fill="#d8d8d8" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-20} {y-40} Q{x-10} {y-90} {x+40} {y-90} L{x+60} {y-90} L{x+60} {y-40}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x-20} {y-40} Q{x-10} {y-90} {x+40} {y-90} L{x+60} {y-90} L{x+60} {y-40}" fill="none" stroke="#8a5a3c" stroke-width="5" stroke-linecap="round"/>'
            f'<text x="{x+22}" y="{y+16}" text-anchor="middle" font-family="N" font-weight="900" font-size="44" fill="#8a5a3c">3</text></g>')
C3 = body() + f'''
<path d="M480 440 Q440 480 470 520" {L} fill="none"/><path d="M600 440 Q690 430 700 360" {L} fill="none"/>
{head(540, 320)}
{iron(680, 330, -18)}<circle cx="700" cy="362" r="17" {W} {S}/>
<path d="M620 250 q-14 -22 0 -44 M650 240 q-14 -22 0 -44" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>'''
L3 = f'''{tube(160, 300, "3", w=70, h=190)}
{label(196, 620, "全脸都能擦", 42)}'''
R3 = f'''<g><path d="M800 360 q20 -24 40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M880 400 v50 m-22 -22 l22 22 l22 -22" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M800 490 H960" stroke="{PINK}" stroke-width="8" stroke-linecap="round"/>
{label(880, 600, "看起来更平顺", 40)}</g>'''
art3 = C3 + L3 + R3

# ---- 4 号：焕白晶华霜，擦完 12 号再擦 4 号，气色亮亮的
def dropper(x, y, num, w=80, h=170, rot=0):
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#8a5a3c" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x+w/2-16}" y="{y-34}" width="32" height="38" rx="6" fill="#c9a27a" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{x+w/2}" cy="{y-48}" rx="20" ry="18" fill="#2a2a2a" stroke="{INK}" stroke-width="5"/>'
            f'<text x="{x+w/2}" y="{y+h*0.64}" text-anchor="middle" font-family="N" font-weight="900" font-size="{int(w*0.85)}" fill="{GOLD}">{num}</text></g>')
def spark(x, y, r=22, c=GOLD):
    return f'<path d="M{x} {y-r} Q{x+4} {y-4} {x+r} {y} Q{x+4} {y+4} {x} {y+r} Q{x-4} {y+4} {x-r} {y} Q{x-4} {y-4} {x} {y-r} Z" fill="{c}"/>'
C4 = body() + f'''
<path d="M480 440 Q440 480 470 520" {L} fill="none"/><path d="M600 440 Q690 430 690 360" {L} fill="none"/>
{head(540, 320)}
{tube(655, 205, "4", w=64, h=150, rot=12)}<circle cx="690" cy="362" r="17" {W} {S}/>
{spark(440, 230)}{spark(640, 180, 16)}{spark(420, 380, 14, "#fff")}{spark(660, 430, 12, "#fff")}'''
L4 = f'''<g>{label(200, 330, "12 号", 52, "#fff")}<path d="M200 360 v60 m-22 -22 l22 22 l22 -22" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
{label(200, 490, "4 号", 52, "#fff")}{label(200, 600, "先后顺序", 42)}</g>'''
R4 = f'''<g><circle cx="880" cy="420" r="62" fill="{GOLD}" opacity=".9"/>
<path d="M880 320 v-30 M880 520 v30 M780 420 h-30 M980 420 h30 M810 350 l-20 -20 M950 350 l20 -20 M810 490 l-20 20 M950 490 l20 20" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>
{label(880, 438, "亮", 56, INK)}{label(880, 620, "气色亮亮的", 42)}</g>'''
art4 = C4 + L4 + R4

# ---- 8 号：赋活菁华霜，哪里想要饱满一点就擦哪里
def jar(x, y, num, w=150, h=100):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#8a5a3c" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x-8}" y="{y-40}" width="{w+16}" height="44" rx="12" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>'
            f'<text x="{x+w/2}" y="{y+h*0.78}" text-anchor="middle" font-family="N" font-weight="900" font-size="{int(h*0.8)}" fill="{GOLD}">{num}</text>')
C8 = body() + f'''
<path d="M480 440 Q440 480 470 520" {L} fill="none"/><path d="M600 440 Q650 420 630 370" {L} fill="none"/>
{head(540, 320)}
<circle cx="586" cy="350" r="26" fill="{GOLD}" opacity=".85"/><circle cx="630" cy="370" r="17" {W} {S}/>
<path d="M620 300 q14 -10 28 0 M626 286 q10 -8 20 0" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/>'''
L8 = f'''{jar(122, 400, "8")}
<path d="M150 330 l10 -24 M197 320 v-28 M244 330 l-10 -24" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>
{label(197, 600, "赋活菁华霜", 42)}'''
R8 = f'''<g><ellipse cx="830" cy="430" rx="44" ry="20" fill="#777" stroke="#aaa" stroke-width="5"/>
<path d="M890 430 h40 m-16 -16 l16 16 l-16 16" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="980" cy="430" r="48" fill="{PINK}" stroke="#fff" stroke-width="5"/><path d="M962 412 q10 -10 22 -6" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>
{label(900, 600, "饱满一点", 42)}</g>'''
art8 = C8 + L8 + R8

SETS = [
 ([("想要脸上", "亮一点"), ("擦完 12 号，", "再擦 4 号"), ("传明酸加上", "熊果素"), ("气色看起来", "亮亮的")], art4, "4号-焕白晶华霜.jpg"),
 ([("8 号叫做", "赋活菁华霜"), ("哪里想要", "饱满一点"), ("就在那里", "擦上 8 号"), ("里面有", "海茴香")], art8, "8号-赋活菁华霜.jpg"),
 ([("我们都叫 3 号", "小熨斗"), ("细纹、法令纹", "熨一熨"), ("不只眼周，", "全脸都能擦"), ("朋友都说我", "越来越年轻")], art3, "3号-全效紧致眼霜.jpg"),
]
PARTS = {"3": (C3, L3, R3), "4": (C4, L4, R4), "8": (C8, L8, R8)}
if __name__ == "__main__":
    for lines, art, out in SETS: render(lines, art, out)
