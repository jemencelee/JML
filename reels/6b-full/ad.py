#!/usr/bin/env python3
"""Branded product-ad cut of the 6B 厚敷 talk, same look as the 3号 ad: ivory/rose page, the speaker in a rounded card
below and, above it inside the shared safe area (y 288-1248, x 120-888), one illustrated point per spoken step with a
big serif headline, plus a caption line -> summary end card. Writes index.html. The source's burned-in captions sit
below source row 1400 and are clipped out of the card."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
VID = 24.55          # talk.mp4: clip 1 (0-14.0) + clip 2 "2 小时后" (pause at 1.05-1.58 cut)
B = 14.0             # clip 2 starts here
EC = VID             # end card
COV = 1.8            # the cover closes the film (pick it as the Reel cover)
TOTAL = round(VID + 3.2 + COV, 3)

INK, ROSE, GOLD, MUTED = "#2B1E1A", "#D2457A", "#B8894D", "#7A625B"
CUT_TOP, CUT_BOT = 0, 180            # source rows hidden above / below (1920 scale)
BAR0, BAR1 = 1396, 1500              # the source's burned-in captions (rows 1410-1482) sit under a brand strip
SC = 0.62                            # the speaker shown smaller, whole frame width
TY = 704                             # card top
CARD_TOP = round(TY + CUT_TOP * SC)
CARD_H = round((1920 - CUT_TOP - CUT_BOT) * SC)            # 868
CARD_W = round(1080 * SC)                                  # 670
CARD_L = round((1080 - CARD_W) / 2)                        # 205


# ---------------- illustrations (viewBox 0 0 280 280) ----------------
def disc(p):
    return f'''<defs><radialGradient id="{p}-bg" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#FFF5F7"/><stop offset="1" stop-color="#F5D3DC"/></radialGradient>
    <linearGradient id="{p}-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1DDB4"/><stop offset=".55" stop-color="#C9A36A"/><stop offset="1" stop-color="#9C7440"/></linearGradient></defs>
    <circle cx="140" cy="140" r="128" fill="url(#{p}-bg)"/>
    <circle cx="140" cy="140" r="134" fill="none" stroke="{GOLD}" stroke-width="1.6" opacity=".55"/>'''


def star(p, i, x, y, s=1.0, fill=GOLD):
    return (f'<path id="{p}-s{i}" transform="translate({x} {y}) scale({s})" '
            f'd="M0 -18 L5 -5 L18 0 L5 5 L0 18 L-5 5 L-18 0 L-5 -5 Z" fill="{fill}"/>')


ILL = {
    # 保养品: a serum bottle, a drop falls from the dropper
    "p0": lambda p: disc(p) + f'''
    <g id="{p}-bottle"><ellipse cx="140" cy="62" rx="20" ry="22" fill="#E58FA8"/>
      <rect x="124" y="78" width="32" height="30" rx="6" fill="#8C6A3C"/>
      <rect x="92" y="106" width="96" height="132" rx="24" fill="url(#{p}-gold)"/>
      <rect x="110" y="146" width="60" height="52" rx="8" fill="#fff" opacity=".9"/>
      <path d="M124 164 h32 M124 178 h22" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/></g>
    <path id="{p}-drop" d="M214 120 C214 120 200 140 200 150 A14 14 0 0 0 228 150 C228 140 214 120 214 120 Z" fill="#fff" stroke="#F2B8C8" stroke-width="3"/>''' + star(p, 0, 64, 96, .9) + star(p, 1, 222, 214, .7),
    # 6B 厚敷: a jar opens and a thick mound of cream rises
    "p1": lambda p: disc(p) + f'''
    <rect x="66" y="150" width="148" height="92" rx="22" fill="url(#{p}-gold)"/>
    <text x="140" y="214" text-anchor="middle" font-size="46" font-weight="900" fill="#fff" font-family="Noto Sans SC">6B</text>
    <path id="{p}-cream" d="M78 152 C82 112 110 98 128 112 C134 84 170 86 172 112 C190 100 204 124 202 152 Z" fill="#fff" stroke="#F2B8C8" stroke-width="4"/>
    <g id="{p}-lid"><rect x="58" y="128" width="164" height="30" rx="12" fill="#8C6A3C"/><rect x="74" y="134" width="132" height="6" rx="3" fill="#F1DDB4" opacity=".6"/></g>''',
    # 散开: a dab of cream spreads out in rings, four arrows push outward
    "p2": lambda p: disc(p) + f'''
    <circle id="{p}-ring" cx="140" cy="140" r="92" fill="none" stroke="#F2B8C8" stroke-width="5" stroke-dasharray="10 12"/>
    <circle id="{p}-film" cx="140" cy="140" r="70" fill="#fff" opacity=".85"/>
    <circle id="{p}-dab" cx="140" cy="140" r="30" fill="#fff" stroke="#F2B8C8" stroke-width="4"/>''' + "".join(
        f'<path id="{p}-a{i}" pathLength="1" transform="rotate({a} 140 140)" d="M140 98 L140 44 M126 58 L140 44 L154 58" '
        f'fill="none" stroke="{ROSE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
        for i, a in enumerate((45, 135, 225, 315))),
    # 2 小时: a clock, the hand sweeps and a rose arc fills
    "p3": lambda p: disc(p) + f'''
    <circle cx="140" cy="140" r="92" fill="#fff" stroke="{GOLD}" stroke-width="5"/>
    ''' + "".join(f'<path d="M140 58 v12" transform="rotate({a} 140 140)" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for a in range(0, 360, 30)) + f'''
    <path id="{p}-arc" pathLength="1" d="M140 66 A74 74 0 0 1 204 103" fill="none" stroke="{ROSE}" stroke-width="14" stroke-linecap="round" opacity=".85"/>
    <path id="{p}-hr" d="M140 140 L140 96" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
    <path id="{p}-mn" d="M140 140 L140 74" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="140" cy="140" r="9" fill="{INK}"/>''',
    # 好透亮: a glowing face with light rays and sparkles
    "p4": lambda p: disc(p) + f'''
    <g id="{p}-rays">''' + "".join(f'<path d="M140 28 v24" transform="rotate({a} 140 140)" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>' for a in range(0, 360, 30)) + f'''</g>
    <circle id="{p}-glow" cx="140" cy="140" r="78" fill="#fff" opacity=".9"/>
    <circle cx="140" cy="140" r="64" fill="#FBE3D6" stroke="#F2B8C8" stroke-width="3"/>
    <path d="M112 132 q8 -8 16 0 M152 132 q8 -8 16 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
    <path d="M118 158 q22 20 44 0" fill="none" stroke="{ROSE}" stroke-width="6" stroke-linecap="round"/>
    <ellipse cx="112" cy="152" rx="10" ry="6" fill="#F5B5C4" opacity=".7"/><ellipse cx="168" cy="152" rx="10" ry="6" fill="#F5B5C4" opacity=".7"/>''' + star(p, 0, 196, 92, 1.0) + star(p, 1, 86, 198, .8) + star(p, 2, 204, 196, .6),
    # 白透亮: a cut gem with a shine sweep
    "p5": lambda p: disc(p) + f'''
    <g id="{p}-gem"><path d="M84 112 L112 76 H168 L196 112 L140 214 Z" fill="#fff" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M84 112 H196 M112 76 L126 112 L140 214 L154 112 L168 76 M126 112 L140 76 L154 112" fill="none" stroke="#E9C9A0" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M126 112 L140 214 L154 112 Z" fill="#FCE8EE"/></g>
    <clipPath id="{p}-clip"><path d="M84 112 L112 76 H168 L196 112 L140 214 Z"/></clipPath>
    <g clip-path="url(#{p}-clip)"><rect id="{p}-shine" x="40" y="60" width="26" height="170" fill="#fff" opacity=".9" transform="rotate(20 53 145)"/></g>''' + star(p, 0, 210, 74, 1.0) + star(p, 1, 70, 82, .7) + star(p, 2, 214, 196, .7, ROSE),
    # 2 小时后: the clock ring completes and a check pops
    "q0": lambda p: disc(p) + f'''
    <circle cx="140" cy="140" r="92" fill="#fff" stroke="{GOLD}" stroke-width="5"/>
    <circle id="{p}-ring" pathLength="1" cx="140" cy="140" r="74" fill="none" stroke="{ROSE}" stroke-width="12" opacity=".85" transform="rotate(-90 140 140)"/>
    <path d="M140 140 L140 100" stroke="{INK}" stroke-width="9" stroke-linecap="round" transform="rotate(60 140 140)"/>
    <path d="M140 140 L140 80" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="140" cy="140" r="9" fill="{INK}"/>
    <g id="{p}-ok"><circle cx="216" cy="70" r="30" fill="{GOLD}"/><path d="M202 70 l10 10 l18 -20" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>''',
    # 推开: a face, two circling arrows on the cheeks
    "q1": lambda p: disc(p) + f'''
    <circle cx="140" cy="140" r="66" fill="#FBE3D6" stroke="#F2B8C8" stroke-width="3"/>
    <path d="M114 132 q8 -8 16 0 M150 132 q8 -8 16 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
    <path d="M122 162 q18 14 36 0" fill="none" stroke="{ROSE}" stroke-width="5" stroke-linecap="round"/>
    <g id="{p}-l"><path d="M70 148 A30 30 0 1 1 92 180" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/><path d="M80 186 L93 181 L90 167" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>
    <g id="{p}-r"><path d="M210 148 A30 30 0 1 0 188 180" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/><path d="M200 186 L187 181 L190 167" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>''',
    # 好细致: a magnifier over smooth skin
    "q2": lambda p: disc(p) + f'''
    <g id="{p}-lens"><path d="M168 168 L222 222" stroke="#8C6A3C" stroke-width="18" stroke-linecap="round"/>
      <circle cx="124" cy="124" r="64" fill="#FBE3D6" stroke="{GOLD}" stroke-width="9"/>
      <path d="M80 110 Q124 96 168 110 M78 134 Q124 120 170 134 M84 158 Q124 146 164 158" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".9"/></g>''' + star(p, 0, 196, 70, 1.0) + star(p, 1, 62, 206, .7),
    # 很不一样: before / after halves
    "q3": lambda p: disc(p) + f'''
    <clipPath id="{p}-cl"><circle cx="140" cy="140" r="92"/></clipPath>
    <g clip-path="url(#{p}-cl)"><rect x="40" y="40" width="100" height="200" fill="#D8C4B8"/>
      <circle cx="84" cy="110" r="5" fill="#B49C8E"/><circle cx="104" cy="150" r="4" fill="#B49C8E"/><circle cx="76" cy="176" r="5" fill="#B49C8E"/><circle cx="116" cy="96" r="3.5" fill="#B49C8E"/>
      <rect id="{p}-after" x="140" y="40" width="100" height="200" fill="#FFF6F2"/></g>
    <circle cx="140" cy="140" r="92" fill="none" stroke="{GOLD}" stroke-width="5"/>
    <path id="{p}-div" pathLength="1" d="M140 44 V236" stroke="{GOLD}" stroke-width="5"/>
    <text x="92" y="270" text-anchor="middle" font-size="34" font-weight="800" fill="{MUTED}" font-family="Noto Sans SC">前</text>
    <text x="188" y="270" text-anchor="middle" font-size="34" font-weight="800" fill="{ROSE}" font-family="Noto Sans SC">后</text>''' + star(p, 0, 190, 104, .9) + star(p, 1, 206, 170, .6) + star(p, 2, 170, 74, .5, ROSE),
}

# ---------------- points ----------------
# id, start, end, tag, headline lines [(text, color)], size
P = [
    ("p0", 0.0, 2.0, "01 打底", [("保养品", INK)], 140),
    ("p1", 2.0, 4.1, "02 厚敷", [("6B", ROSE), ("厚敷", INK)], 128),
    ("p2", 4.1, 5.95, "03 散开", [("轻轻", INK), ("散开", ROSE)], 128),
    ("p3", 5.95, 9.0, "等待", [("2 小时", ROSE)], 146),
    ("p4", 9.0, 12.25, "你会发现", [("好透亮", ROSE)], 140),
    ("p5", 12.25, B, "你会发现", [("白透亮", ROSE)], 146),
    ("q0", B, 18.65, "实测", [("2 小时", ROSE), ("之后", INK)], 120),
    ("q1", 18.65, 20.9, "04 推开", [("轻轻", INK), ("推开", ROSE)], 128),
    ("q2", 20.9, 22.85, "效果", [("好细致", ROSE)], 140),
    ("q3", 22.85, EC, "效果", [("很不一样", ROSE)], 118),
]
CAPS = [(0.0, 1.95, "保养品上了之后"), (2.0, 4.05, "涂上 6B 厚敷"), (4.1, 5.9, "我再给它散开"),
        (5.95, 7.52, "待会 2 个小时之后呢"), (7.55, 10.18, "你就会发现我的皮肤"), (10.2, 12.3, "哇，好透亮"),
        (12.35, B, "白透亮"), (B, 15.05, "大家看看"), (15.1, 18.6, "刚刚我两个小时前涂抹的"),
        (18.69, 20.85, "现在我把它推开"), (21.0, 22.8, "你看皮肤是不是很细致"), (22.9, 23.92, "很不一样！"), (23.95, EC, "叮！")]

tl = []
based = set()


def ft(sel, frm, to, at):
    base = "" if sel in based else f'gsap.set("{sel}", {json.dumps(frm)}); '
    based.add(sel)
    tl.append(f'{base}tl.fromTo("{sel}", {json.dumps(frm)}, {json.dumps({**to, "immediateRender": False})}, {round(max(0, at), 3)});')


def draw(sel, at, dur=0.5, ease="power2.inOut"):
    ft(sel, {"attr": {"stroke-dasharray": 1, "stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}, "duration": dur, "ease": ease}, at)


def pop(sel, at, dur=0.45, frm=0.0, origin="50% 50%"):
    ft(sel, {"scale": frm, "opacity": 0, "transformOrigin": origin}, {"scale": 1, "opacity": 1, "duration": dur, "ease": "back.out(2)"}, at)


points_html = []
for pid, s, e, tag, lines, size in P:
    chars, ci, lines_html = [], 0, []
    for text, col in lines:
        spans = []
        for ch in text:
            spans.append(f'<span id="{pid}-ch{ci}" class="ch" style="color:{col}">{"&nbsp;" if ch == " " else ch}</span>')
            chars.append(f"#{pid}-ch{ci}")
            ci += 1
        lines_html.append(f'<div class="ln">{"".join(spans)}</div>')
    points_html.append(f'''<div id="{pid}" class="clip pt" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="3">
    <div id="{pid}-in" class="pt-in">
      <svg id="{pid}-ill" class="ill" viewBox="0 0 280 280">{ILL[pid](pid)}</svg>
      <div class="txt"><div id="{pid}-tag" class="tag"><b></b>{tag}</div><div class="big" style="font-size:{size}px">{"".join(lines_html)}</div></div>
    </div></div>''')
    if pid != "p0":       # p0 is already built on frame 0 (the thumbnail)
        ft(f"#{pid}-in", {"opacity": 0}, {"opacity": 1, "duration": 0.25, "ease": "power1.out"}, s)
        pop(f"#{pid}-ill", s, 0.55, 0.6)
        ft(f"#{pid}-tag", {"x": -24, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.4, "ease": "power3.out"}, s + 0.05)
        for k, c in enumerate(chars):
            ft(c, {"y": 46, "opacity": 0, "filter": "blur(10px)"}, {"y": 0, "opacity": 1, "filter": "blur(0px)", "duration": 0.5, "ease": "power3.out"}, s + 0.08 + k * 0.05)
    ft(f"#{pid}-in", {"y": 0, "opacity": 1}, {"y": -26, "opacity": 0, "duration": 0.24, "ease": "power2.in"}, e - 0.26)

# per-illustration motion, keyed to the words
ft("#p0-drop", {"y": -30, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "bounce.out"}, 0.5)
for i, t in enumerate((0.9, 1.2)):
    ft(f"#p0-s{i}", {"scale": 0, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": 0.4, "ease": "back.out(2.4)"}, t)
ft("#p1-lid", {"y": 0, "rotation": 0, "svgOrigin": "222 140"}, {"y": -46, "rotation": 24, "duration": 0.45, "ease": "power2.out"}, 2.3)
ft("#p1-cream", {"scaleY": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1, "duration": 0.55, "ease": "back.out(1.8)"}, 2.98)   # 厚
ft("#p2-dab", {"scale": 1.4, "transformOrigin": "50% 50%"}, {"scale": 0.8, "duration": 0.8, "ease": "power2.out"}, 4.4)
ft("#p2-film", {"scale": 0.2, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 0.85, "duration": 0.9, "ease": "power2.out"}, 4.5)
ft("#p2-ring", {"scale": 0.4, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": 0.9, "ease": "power2.out"}, 5.0)
for i in range(4):
    draw(f"#p2-a{i}", 5.1 + i * 0.08, 0.35)          # 散
ft("#p3-mn", {"rotation": 0, "svgOrigin": "140 140"}, {"rotation": 720, "duration": 2.4, "ease": "power1.inOut"}, 6.3)
ft("#p3-hr", {"rotation": 0, "svgOrigin": "140 140"}, {"rotation": 60, "duration": 2.4, "ease": "power1.inOut"}, 6.3)
draw("#p3-arc", 6.3, 2.4, "power1.inOut")
ft("#p4-rays", {"rotation": 0, "scale": 0.7, "opacity": 0, "svgOrigin": "140 140"}, {"rotation": 30, "scale": 1, "opacity": 1, "duration": 1.6, "ease": "power2.out"}, 10.3)
ft("#p4-glow", {"scale": 0.8, "opacity": 0.3, "transformOrigin": "50% 50%"}, {"scale": 1.12, "opacity": 0.95, "duration": 0.9, "ease": "sine.out"}, 10.86)   # 好
for i, t in enumerate((10.9, 11.14, 11.52)):
    ft(f"#p4-s{i}", {"scale": 0, "rotation": -40, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "opacity": 1, "duration": 0.4, "ease": "back.out(2.4)"}, t)
ft("#p5-shine", {"x": 0}, {"x": 170, "duration": 0.7, "ease": "power2.inOut"}, 12.7)
for i, t in enumerate((12.5, 12.7, 13.3)):
    ft(f"#p5-s{i}", {"scale": 0, "rotation": -40, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "opacity": 1, "duration": 0.4, "ease": "back.out(2.4)"}, t)

draw("#q0-ring", B + 0.4, 1.4, "power1.inOut")
pop("#q0-ok", 15.9, 0.4)
ft("#q1-l", {"rotation": 0, "svgOrigin": "92 150"}, {"rotation": -360, "duration": 1.6, "ease": "power1.inOut"}, 19.4)
ft("#q1-r", {"rotation": 0, "svgOrigin": "188 150"}, {"rotation": 360, "duration": 1.6, "ease": "power1.inOut"}, 19.4)
ft("#q2-lens", {"x": -50, "y": -30, "opacity": 0}, {"x": 0, "y": 0, "opacity": 1, "duration": 0.6, "ease": "power3.out"}, 21.0)
for i, t in enumerate((22.33, 22.5)):
    ft(f"#q2-s{i}", {"scale": 0, "rotation": -40, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "opacity": 1, "duration": 0.4, "ease": "back.out(2.4)"}, t)
draw("#q3-div", 22.95, 0.35)
ft("#q3-after", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1, "duration": 0.5, "ease": "power2.out"}, 23.1)
for i, t in enumerate((23.4, 23.97, 24.1)):
    ft(f"#q3-s{i}", {"scale": 0, "rotation": -40, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "opacity": 1, "duration": 0.4, "ease": "back.out(2.4)"}, t)
ft("#flash-in", {"opacity": 0}, {"opacity": 0.9, "duration": 0.12, "ease": "power1.in"}, B - 0.12)
ft("#flash-in", {"opacity": 0.9}, {"opacity": 0, "duration": 0.45, "ease": "power2.out"}, B + 0.02)

# ---------------- captions ----------------
caps = []
for i, (s, e, text) in enumerate(CAPS):
    cid = f"cp{i}"
    caps.append(f'<div id="{cid}" class="clip cap-b-host" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="6"><div id="{cid}-in" class="cap-b">{text}</div></div>')
    if i:
        ft(f"#{cid}-in", {"opacity": 0}, {"opacity": 1, "duration": 0.2, "ease": "power1.out"}, s)
    ft(f"#{cid}-in", {"opacity": 1}, {"opacity": 0, "duration": 0.15}, e - 0.17)

# ---------------- camera ----------------
ft("#push", {"scale": 1.0, "transformOrigin": "50% 32%"}, {"scale": 1.02, "duration": TOTAL, "ease": "none"}, 0)
CS = round(TOTAL - COV, 3)   # the cover comes in here
ft("#cover-img", {"scale": 1.1, "opacity": 0, "filter": "blur(8px)", "transformOrigin": "50% 45%"}, {"scale": 1.0, "opacity": 1, "filter": "blur(0px)", "duration": 0.5, "ease": "power3.out"}, CS)
ft("#cover-img", {"scale": 1.0, "opacity": 1, "filter": "blur(0px)"}, {"scale": 1.035, "duration": COV - 0.52, "ease": "none"}, CS + 0.52)
for i, (dx, dy) in enumerate([(60, -40), (-50, 30), (40, 50), (-30, -60)]):
    ft(f"#bk{i}", {"x": 0, "y": 0}, {"x": dx, "y": dy, "duration": TOTAL, "ease": "sine.inOut"}, 0)
for i in range(3):
    ft(f"#sp{i}", {"scale": 0.4, "rotation": 0, "opacity": 0.3, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 90, "opacity": 1, "duration": 2.2, "ease": "sine.inOut", "yoyo": True, "repeat": 2}, 0.6 + i * 0.7)

# ---------------- end card ----------------
chips = [("6B 厚敷", "ec-a"), ("等 2 小时", "ec-c"), ("细致透亮", "ec-d")]
mini = {
    "ec-a": f'<rect x="28" y="62" width="64" height="34" rx="10" fill="{GOLD}"/><path d="M32 64 C34 46 48 40 56 46 C60 34 76 36 78 46 C86 42 92 52 90 64 Z" fill="#fff" stroke="#F2B8C8" stroke-width="3"/>',
    "ec-b": f'<circle cx="60" cy="60" r="16" fill="#fff" stroke="#F2B8C8" stroke-width="3"/>' + "".join(
        f'<path d="M60 38 V20 M53 27 L60 20 L67 27" transform="rotate({a} 60 60)" fill="none" stroke="{ROSE}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>' for a in (45, 135, 225, 315)),
    "ec-d": f'<circle cx="60" cy="62" r="30" fill="#FBE3D6" stroke="#F2B8C8" stroke-width="3"/><path d="M48 58 q5 -5 10 0 M62 58 q5 -5 10 0" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/><path d="M50 74 q10 8 20 0" fill="none" stroke="{ROSE}" stroke-width="3.5" stroke-linecap="round"/><path d="M94 28 l3 -9 l3 9 l9 3 l-9 3 l-3 9 l-3 -9 l-9 -3 z" fill="{GOLD}"/><path d="M22 92 l2 -6 l2 6 l6 2 l-6 2 l-2 6 l-2 -6 l-6 -2 z" fill="{GOLD}"/>',
    "ec-c": f'<circle cx="60" cy="60" r="30" fill="#fff" stroke="{GOLD}" stroke-width="4"/><path d="M60 60 V38 M60 60 L74 68" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/><path d="M96 26 l3 -9 l3 9 l9 3 l-9 3 l-3 9 l-3 -9 l-9 -3 z" fill="{GOLD}"/>',
}
chips_html = "".join(f'<div id="{cid}" class="chip"><svg viewBox="0 0 120 120" class="chip-ic">{mini[cid]}</svg><div class="chip-n">0{i + 1}</div><div class="chip-l">{t}</div></div>' for i, (t, cid) in enumerate(chips))
end_html = f'''<div id="end" class="clip pt" data-start="{EC}" data-duration="{round(TOTAL - EC, 3)}" data-track-index="3">
    <div id="end-in" class="end-in"><div class="chips">{chips_html}</div>
    <div id="end-line" class="end-line">厚敷<span class="r">6B</span><span class="dot"></span>两小时后<span class="r">细致透亮</span></div></div></div>'''
for i, (t, cid) in enumerate(chips):
    ft(f"#{cid}", {"y": 40, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "back.out(1.6)"}, EC + 0.1 + i * 0.14)
ft("#end-line", {"y": 20, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "power3.out"}, EC + 0.6)

# ---------------- audio ----------------
sfx = [("pop-1", 2.98, 0.16), ("whoosh-1", 5.0, 0.12), ("pop-1", 10.86, 0.16), ("pop-1", 12.5, 0.14),
       ("whoosh-cine", B - 0.15, 0.2), ("pop-1", 15.9, 0.16), ("whoosh-1", 19.4, 0.1), ("pop-1", 22.33, 0.14),
       ("ding-1", 23.97, 0.1), ("ding-1", EC + 0.1, 0.12), ("whoosh-1", CS - 0.08, 0.18)]
dur = {"whoosh-1": 0.9, "pop-1": 0.219, "ding-1": 0.885, "whoosh-cine": 0.313}
sfx_html = "\n  ".join(f'<audio id="sfx{i}" src="assets/sfx/{n}.wav" data-start="{round(t, 3)}" data-duration="{dur[n]}" data-track-index="{14 + i % 3}" data-volume="{v}"></audio>' for i, (n, t, v) in enumerate(sfx))
bed_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.2}, {"t": EC - 0.15, "v": 0.2}, {"t": EC + 0.4, "v": 0.85}, {"t": TOTAL - 0.7, "v": 0.85}, {"t": TOTAL, "v": 0}]}]}
voice_auto = {"version": 1, "lanes": [{"target": "volume", "points": [{"t": 0, "v": 0}, {"t": 0.04, "v": 1}, {"t": VID - 0.1, "v": 1}, {"t": VID, "v": 0}]}]}

css = f'''
  @font-face {{ font-family: "Noto Sans SC"; src: url(assets/fonts/NotoSansSC-VF.ttf) format("truetype"); font-weight: 100 900; }}
  @font-face {{ font-family: "Noto Serif SC"; src: url(assets/fonts/NotoSerifSC-VF.ttf) format("truetype"); font-weight: 200 900; }}
  body {{ margin: 0; background: #FBF6F1; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Noto Sans SC", sans-serif;
    background: linear-gradient(180deg, #FBF5F0 0%, #FBEFEF 55%, #F7E4E6 100%); }}
  .bk {{ position: absolute; border-radius: 50%; pointer-events: none; }}
  #cardwrap {{ position: absolute; inset: 0; z-index: 1; }}
  #cam {{ position: absolute; inset: 0; overflow: hidden; transform-origin: 50% 0; transform: translateY({TY}px) scale({SC});
    clip-path: inset({CUT_TOP}px 0px {CUT_BOT}px 0px round {round(36 / SC)}px); }}
  #push {{ position: absolute; inset: 0; }}
  #cover {{ position: absolute; inset: 0; z-index: 9; }}
  #cover-img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
  #push video, #push img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
  #card-shadow {{ position: absolute; left: {CARD_L}px; top: {CARD_TOP}px; width: {CARD_W}px; height: {CARD_H}px; border-radius: 36px;
    box-shadow: 0 34px 80px rgba(140, 70, 85, .28), 0 6px 18px rgba(140, 70, 85, .12); background: #fff; }}
  #card-rim {{ position: absolute; left: {CARD_L}px; top: {CARD_TOP}px; width: {CARD_W}px; height: {CARD_H}px; border-radius: 36px; box-sizing: border-box;
    border: 2px solid rgba(201, 163, 106, .75); pointer-events: none; }}
  #bar {{ position: absolute; left: {CARD_L}px; width: {CARD_W}px; top: {round(TY + BAR0 * SC)}px; height: {round((BAR1 - BAR0) * SC)}px;
    background: linear-gradient(90deg, #7E5C30, #9C7440 50%, #7E5C30); display: flex; align-items: center; justify-content: center;
    gap: 18px; color: #fff; font-family: "Noto Serif SC", serif; font-weight: 800; font-size: 30px; letter-spacing: 4px;
    text-shadow: 0 1px 2px rgba(120, 80, 30, .35); }}
  #bar i {{ width: 8px; height: 8px; border-radius: 50%; background: #fff; display: inline-block; }}
  #flash {{ position: absolute; inset: 0; pointer-events: none; }}
  #flash-in {{ position: absolute; left: {CARD_L}px; top: {CARD_TOP}px; width: {CARD_W}px; height: {CARD_H}px; border-radius: 36px; background: #FFF8F4; opacity: 0; }}
  #rule {{ position: absolute; left: 120px; top: 276px; width: 768px; height: 2px; z-index: 1;
    background: linear-gradient(90deg, rgba(201,163,106,0), rgba(201,163,106,.9) 20%, rgba(201,163,106,.9) 80%, rgba(201,163,106,0)); }}
  .pt {{ position: absolute; inset: 0; z-index: 3; pointer-events: none; }}
  .pt-in {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
  .ill {{ position: absolute; left: 112px; top: 334px; width: 260px; height: 260px; overflow: visible; }}
  .txt {{ position: absolute; left: 400px; top: 296px; width: 488px; height: 336px; display: flex; flex-direction: column; justify-content: center; }}
  .tag {{ color: #94672E; font-weight: 700; font-size: 30px; letter-spacing: 6px; margin-bottom: 6px; display: flex; align-items: center; gap: 14px; }}
  .tag b {{ display: inline-block; width: 44px; height: 3px; background: {GOLD}; }}
  .big {{ font-family: "Noto Serif SC", serif; font-weight: 900; line-height: 1.06; letter-spacing: 2px; }}
  .ln {{ white-space: nowrap; position: relative; display: inline-block; }}
  .ch {{ display: inline-block; }}
  .cap-b-host {{ position: absolute; inset: 0; z-index: 4; pointer-events: none; }}
  .cap-b {{ position: absolute; left: 120px; width: 768px; top: 638px; text-align: center; font-size: 42px; font-weight: 600; color: #5A4640;
    letter-spacing: 3px; white-space: nowrap; }}
  .end-in {{ position: absolute; left: 120px; top: 318px; width: 768px; }}
  .chips {{ display: flex; justify-content: space-between; }}
  .chip {{ width: 250px; display: flex; flex-direction: column; align-items: center; }}
  .chip-ic {{ width: 132px; height: 132px; border-radius: 50%; background: radial-gradient(circle at 40% 35%, #FFF5F7, #F5D3DC); box-shadow: 0 0 0 2px rgba(201,163,106,.6); }}
  .chip-n {{ color: #94672E; font-weight: 700; font-size: 28px; letter-spacing: 4px; margin-top: 12px; }}
  .chip-l {{ font-family: "Noto Serif SC", serif; font-weight: 900; font-size: 42px; color: {INK}; white-space: nowrap; }}
  .end-line {{ text-align: center; margin-top: 30px; font-family: "Noto Serif SC", serif; font-weight: 700; font-size: 46px; color: {INK}; letter-spacing: 3px; white-space: nowrap; }}
  .end-line .r {{ color: {ROSE}; font-weight: 900; margin-left: 8px; }}
  .end-line .dot {{ display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: {GOLD}; margin: 0 18px; vertical-align: middle; }}
'''
bokeh = "".join(f'<div id="bk{i}" class="bk" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;background:radial-gradient(circle, {c} 0%, rgba(255,255,255,0) 70%)"></div>'
                for i, (x, y, d, c) in enumerate([(-160, 980, 620, "rgba(242,184,200,.55)"), (640, 1300, 560, "rgba(241,221,180,.55)"),
                                                  (300, 1650, 520, "rgba(242,184,200,.4)"), (760, -120, 420, "rgba(241,221,180,.35)")]))
DECO = '''  <svg id="deco" viewBox="0 0 1080 280" style="position:absolute;left:0;top:0;width:1080px;height:280px;z-index:0;overflow:visible">
    <path d="M760 150 C800 70 930 40 1010 90 C1060 122 1040 190 980 200 C920 210 900 160 850 175 C810 188 740 205 760 150 Z" fill="#F6C9D6" opacity=".55"/>
    <path d="M790 140 C830 95 920 80 975 110" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>
    <circle cx="120" cy="170" r="46" fill="#F6C9D6" opacity=".45"/><circle cx="190" cy="120" r="20" fill="#F1DDB4" opacity=".7"/>
    <path id="sp0" d="M300 150 l6 -18 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6 z" fill="#C9A36A"/><path id="sp1" d="M700 90 l6 -18 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6 z" fill="#C9A36A"/><path id="sp2" d="M560 200 l6 -18 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6 z" fill="#C9A36A"/>
  </svg>
'''
html = f'''<!doctype html>
<html lang="zh">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>6B 厚敷 · 2 小时实测</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{css}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{TOTAL}" data-fps="30">
  {bokeh}
  {DECO}
  <div id="rule"></div>
  <div id="cardwrap"><div id="card-shadow"></div>
    <div id="cam"><div id="push">
      <video id="talk" class="clip" src="assets/talk.mp4" data-start="0" data-duration="{VID}" data-media-start="0" data-track-index="0" muted playsinline></video>
      <img id="hold" class="clip" src="assets/outro.jpg" data-start="{EC}" data-duration="{round(TOTAL - EC, 3)}" data-track-index="1" />
    </div></div>
    <div id="flash" class="clip" data-start="{round(B - 0.2, 3)}" data-duration="0.8" data-track-index="2"><div id="flash-in"></div></div>
    <div id="bar">青春逆龄<i></i>6B 厚敷</div>
    <div id="card-rim"></div></div>
  {"".join(points_html)}
  {end_html}
  {"".join(caps)}
  <audio id="voice" src="assets/talk.mp4" data-start="0" data-duration="{VID}" data-media-start="0" data-track-index="10" data-automation='{json.dumps(voice_auto)}'></audio>
  <div id="cover" class="clip" data-start="{CS}" data-duration="{COV}" data-track-index="8"><img id="cover-img" src="assets/cover.jpg" /></div>
  <audio id="bed" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="11" data-automation='{json.dumps(bed_auto)}'></audio>
  {sfx_html}
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  {chr(10).join("  " + l for l in tl)}
  window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(html)
print(f"index.html: {TOTAL}s, {len(tl)} tweens, {len(P)} points")
