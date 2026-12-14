"""2、5、9、12 号卡通图。用法：python3 make_set2.py"""
from base import *

def body(cx=540, top=420):
    return f'<path d="M{cx-58} {top} Q{cx} {top-20} {cx+58} {top} L{cx+82} {top+140} L{cx-82} {top+140} Z" {W} {S}/>' \
           f'<path d="M{cx-30} {top+140} L{cx-40} 640 M{cx+30} {top+140} L{cx+40} 640" {L} fill="none"/>' \
           f'<ellipse cx="{cx-48}" cy="642" rx="28" ry="12" {W} {S}/><ellipse cx="{cx+48}" cy="642" rx="28" ry="12" {W} {S}/>'

# ---- 2 号：化妆棉、顺纹理、冰箱湿敷
C2 = body() + f'''
<path d="M600 440 Q650 400 620 340" {L} fill="none"/><path d="M480 440 Q440 480 460 520" {L} fill="none"/>
{head(540, 320)}
<ellipse cx="612" cy="330" rx="34" ry="26" fill="#fff" stroke="{BLUE}" stroke-width="5"/>
<path d="M600 318 q12 10 24 0 M598 334 q14 10 28 0" stroke="{BLUE}" stroke-width="3" fill="none"/>
<path d="M650 300 q20 -30 50 -20" stroke="#fff" stroke-width="5" stroke-dasharray="10 10" fill="none"/>
'''
L2 = f'''{bottle(150, 330, "2")}
{label(198, 640, "薄薄一片", 44)}'''
R2 = f'''<g><rect x="790" y="260" width="180" height="300" rx="20" fill="#6a6a6a" stroke="#999" stroke-width="5"/>
<path d="M790 370 H970 M950 300 v40 M950 400 v60" stroke="#999" stroke-width="6" stroke-linecap="round"/>
<path d="M820 230 l10 -20 M880 220 v-24 M940 230 l-10 -20" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/>
{label(880, 330, "❄", 60, BLUE)}{label(880, 620, "冰一冰湿敷", 44)}</g>'''
art2 = C2 + L2 + R2

# ---- 5 号：扫地机器人、珍珠大小、点点勾起
C5 = body() + f'''
<path d="M480 440 Q440 480 470 520" {L} fill="none"/><path d="M600 440 Q660 420 640 360" {L} fill="none"/>
<circle cx="636" cy="352" r="15" {W} {S}/>
{head(540, 320)}
<g fill="{GOLD}"><circle cx="500" cy="262" r="7"/><circle cx="525" cy="254" r="7"/><circle cx="555" cy="254" r="7"/><circle cx="580" cy="262" r="7"/>
<circle cx="540" cy="340" r="7"/><circle cx="486" cy="346" r="6"/><circle cx="594" cy="346" r="6"/></g>
<g transform="translate(520 205)"><ellipse cx="22" cy="10" rx="40" ry="14" fill="#ddd" stroke="{INK}" stroke-width="5"/>
<circle cx="22" cy="4" r="6" fill="{PINK}"/><path d="M-26 16 l-14 6 M70 16 l14 6" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>
<path d="M600 190 l14 -18 M626 206 l22 -8" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'''
L5 = f'''<g><circle cx="170" cy="420" r="34" fill="#fff" stroke="{GOLD}" stroke-width="6"/><circle cx="250" cy="420" r="34" fill="#fff" stroke="{GOLD}" stroke-width="6"/>
<circle cx="160" cy="408" r="9" fill="#fff" opacity=".9"/>{label(210, 520, "两颗珍珠大小", 42)}</g>'''
R5 = f'''<g><ellipse cx="880" cy="440" rx="110" ry="40" fill="#ddd" stroke="{INK}" stroke-width="6"/>
<ellipse cx="880" cy="424" rx="90" ry="26" fill="#eee" stroke="{INK}" stroke-width="4"/><circle cx="880" cy="420" r="12" fill="{PINK}"/>
<path d="M770 460 l-30 10 M990 460 l30 10" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
{label(880, 540, "扫地机器人", 44)}{label(880, 590, "帮你推走老角质", 34, "#fff")}</g>'''
art5 = C5 + L5 + R5

# ---- 9 号：万用霜，眼皮、脸颊、嘴唇
C9 = body() + f'''
<path d="M480 440 Q440 480 470 520" {L} fill="none"/><path d="M600 440 Q650 430 650 380" {L} fill="none"/>
{tube(625, 215, "9", rot=12)}<circle cx="650" cy="380" r="17" {W} {S}/>
{head(540, 320, eyes="open")}'''
L9 = f'''<path d="M420 250 L470 300" stroke="{PINK}" stroke-width="5" stroke-dasharray="8 8"/>{label(400, 240, "眼皮", 44, anchor="end")}
<path d="M420 360 L478 352" stroke="{PINK}" stroke-width="5" stroke-dasharray="8 8"/>{label(400, 372, "脸颊", 44, anchor="end")}
<path d="M430 450 L515 368" stroke="{PINK}" stroke-width="5" stroke-dasharray="8 8"/>{label(410, 470, "嘴唇", 44, anchor="end")}'''
R9 = f'''<g>{label(870, 420, "哪里干", 54, "#fff")}{label(870, 490, "就擦哪里", 54)}
<path d="M800 520 q70 30 140 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></g>'''
art9 = C9 + L9 + R9

# ---- 12 号：量要够，倒在手心推开，嘴唇也能擦
C12 = body() + f'''
<path d="M480 440 Q430 470 470 500" {L} fill="none"/><path d="M600 440 Q640 470 610 500" {L} fill="none"/>
<path d="M470 500 Q540 540 610 500 Q600 470 540 478 Q480 470 470 500 Z" {W} {S}/>
<ellipse cx="540" cy="500" rx="46" ry="12" fill="{GOLD}" opacity=".9"/>
{head(540, 320)}
<g transform="rotate(-140 690 300)">{bottle(650, 240, "12", w=80, h=170)}</g>
<path d="M626 392 q-40 40 -66 100" stroke="{GOLD}" stroke-width="10" stroke-linecap="round" fill="none"/>'''
L12 = f'''<g>{label(190, 360, "只沾指尖", 46, "#fff")}<path d="M140 400 l100 100 M240 400 l-100 100" stroke="{PINK}" stroke-width="14" stroke-linecap="round"/>{label(190, 580, "量不够 ✗", 40)}</g>'''
R12 = f'''<g>{label(890, 360, "倒满手心", 46, "#fff")}<path d="M840 450 l34 34 l70 -80" stroke="{GOLD}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/>{label(890, 580, "推一推 ✓", 40)}</g>'''
art12 = C12 + L12 + R12

SETS = [
 ([("化妆棉倒上", "2 号"), ("顺着纹理", "擦一擦"), ("晒完太阳，", "冰一冰湿敷"), ("肌肤回到", "平衡清爽")], art2, "2号-平衡柔肤露.jpg"),
 ([("一开始只要", "两颗珍珠"), ("点点点，", "往上勾"), ("不用推干净，", "像敷面膜"), ("让它", "自然渗透")], art5, "5号-均衡调理霜.jpg"),
 ([("眼皮、脸颊、", "嘴唇"), ("哪里干", "就擦哪里"), ("清爽得像", "擦精华液"), ("一支", "万用保湿霜")], art9, "9号-万用霜.jpg"),
 ([("别只沾指尖，", "量要够"), ("倒在手心", "推一推"), ("嘴唇干裂", "也能擦"), ("后面的保养", "吸收更快")], art12, "12号-焕采青春露.jpg"),
]
PARTS = {"2": (C2, L2, R2), "5": (C5, L5, R5), "9": (C9, L9, R9), "12": (C12, L12, R12)}
if __name__ == "__main__":
    for lines, art, out in SETS: render(lines, art, out)
