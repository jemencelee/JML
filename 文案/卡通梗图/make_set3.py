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

SETS = [
 ([("我们都叫 3 号", "小熨斗"), ("细纹、法令纹", "熨一熨"), ("不只眼周，", "全脸都能擦"), ("朋友都说我", "越来越年轻")], art3, "3号-全效紧致眼霜.jpg"),
]
PARTS = {"3": (C3, L3, R3)}
if __name__ == "__main__":
    for lines, art, out in SETS: render(lines, art, out)
