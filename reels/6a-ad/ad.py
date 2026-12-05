#!/usr/bin/env python3
"""Branded product ad of the 6A + 4号 + 5号 talk (Jimeng clip), same look as reels/6b-full: ivory/rose page, the speaker
in a rounded card below and, above it, one illustrated point per spoken idea with a big serif headline, a bilingual
caption line, then an end card asking to comment + follow. The talk is slowed to 0.9x (assets/talk.mp4).
Writes index.html."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
VID = 11.2           # talk.mp4 (src 10.08 s at 0.9x)
EC = VID             # end card
TOTAL = 14.8
HOOK = 1.45         # full-screen hook, then the speaker shrinks into the card
SHRINK = 1.05       # shrink starts here (0.5 s)

INK, ROSE, GOLD, MUTED = "#2B1E1A", "#D2457A", "#B8894D", "#7A625B"
CUT_BOT = 260                        # source rows hidden at the bottom (1920 scale)
SC = 0.6                             # speaker card scale
TY = 770                             # card top
CARD_H = round((1920 - CUT_BOT) * SC)                      # 996
CARD_W = round(1080 * SC)                                  # 648
CARD_L = round((1080 - CARD_W) / 2)                        # 216
BAR_H = 64


# ---------------- illustrations (viewBox 0 0 280 280) ----------------
def disc(p):
    return f'''<defs><radialGradient id="{p}-bg" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#FFF5F7"/><stop offset="1" stop-color="#F5D3DC"/></radialGradient>
    <linearGradient id="{p}-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1DDB4"/><stop offset=".55" stop-color="#C9A36A"/><stop offset="1" stop-color="#9C7440"/></linearGradient></defs>
    <circle cx="140" cy="140" r="128" fill="url(#{p}-bg)"/>
    <circle cx="140" cy="140" r="134" fill="none" stroke="{GOLD}" stroke-width="1.6" opacity=".55"/>'''


def star(p, i, x, y, s=1.0, fill=GOLD):
    return (f'<path id="{p}-s{i}" transform="translate({x} {y}) scale({s})" '
            f'd="M0 -18 L5 -5 L18 0 L5 5 L0 18 L-5 5 L-18 0 L-5 -5 Z" fill="{fill}"/>')


def tube(p, tid, x, y, label, w=56, h=124, fs=30):
    return f'''<g id="{p}-{tid}"><rect x="{x + 10}" y="{y - 22}" width="{w - 20}" height="26" rx="6" fill="#8C6A3C"/>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="url(#{p}-gold)"/>
      <rect x="{x - 3}" y="{y + h - 10}" width="{w + 6}" height="12" rx="4" fill="#9C7440"/>
      <rect x="{x + 8}" y="{y + 12}" width="6" height="{h - 34}" rx="3" fill="#fff" opacity=".35"/>
      <text x="{x + w / 2}" y="{y + h / 2 + fs / 3}" text-anchor="middle" font-size="{fs}" font-weight="900" fill="#fff" font-family="Noto Sans SC">{label}</text></g>'''


def face(p, skin="#FBE3D6", mouth="smile"):
    m = (f'<path d="M118 158 q22 20 44 0" fill="none" stroke="{ROSE}" stroke-width="6" stroke-linecap="round"/>' if mouth == "smile"
         else f'<path d="M122 166 q18 -8 36 0" fill="none" stroke="{MUTED}" stroke-width="5" stroke-linecap="round"/>')
    return f'''<circle cx="140" cy="140" r="64" fill="{skin}" stroke="#F2B8C8" stroke-width="3"/>
    <path d="M112 132 q8 -8 16 0 M152 132 q8 -8 16 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>{m}'''


ILL = {
    # 6A + 4 + 5: three tubes pop in, one per name
    "p0": lambda p: disc(p) + tube(p, "t0", 52, 96, "6A") + tube(p, "t1", 112, 96, "4") + tube(p, "t2", 172, 96, "5")
          + star(p, 0, 62, 64, .8) + star(p, 1, 226, 70, .9) + star(p, 2, 140, 248, .6, ROSE),
    # 暗沉泛黄: a dull face, grey spots, a grey cloud drifts over
    "p1": lambda p: disc(p) + face(p, "#E9D5C6", "flat") + f'''
    <g id="{p}-spots"><circle cx="110" cy="154" r="7" fill="#B49C8E" opacity=".75"/><circle cx="170" cy="150" r="6" fill="#B49C8E" opacity=".75"/>
      <circle cx="160" cy="108" r="5" fill="#B49C8E" opacity=".6"/><circle cx="118" cy="104" r="4" fill="#B49C8E" opacity=".6"/><circle cx="180" cy="170" r="4" fill="#B49C8E" opacity=".6"/></g>
    <path id="{p}-cloud" d="M170 76 C170 58 194 50 206 62 C214 48 240 52 240 72 C254 74 256 96 238 98 H176 C160 98 158 78 170 76 Z" fill="#C9BDB6" opacity=".9"/>''',
    # 只做一半: a sun-shield fills only to its middle
    "p2": lambda p: disc(p) + f'''
    <clipPath id="{p}-cl"><path d="M140 56 L206 82 V138 C206 186 176 216 140 232 C104 216 74 186 74 138 V82 Z"/></clipPath>
    <path d="M140 56 L206 82 V138 C206 186 176 216 140 232 C104 216 74 186 74 138 V82 Z" fill="#fff"/>
    <g clip-path="url(#{p}-cl)"><rect id="{p}-fill" x="74" y="50" width="132" height="190" fill="#F6C9D6"/></g>
    <path d="M140 56 L206 82 V138 C206 186 176 216 140 232 C104 216 74 186 74 138 V82 Z" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linejoin="round"/>
    <path id="{p}-mid" pathLength="1" d="M140 60 V228" stroke="{ROSE}" stroke-width="4" stroke-dasharray="8 8"/>
    <g id="{p}-sun"><circle cx="106" cy="128" r="18" fill="{GOLD}"/>''' + "".join(
        f'<path d="M106 100 v-8" transform="rotate({a} 106 128)" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>' for a in range(0, 360, 45)) + f'''</g>
    <text id="{p}-half" x="174" y="150" text-anchor="middle" font-size="34" font-weight="900" fill="{MUTED}" font-family="Noto Sans SC">?</text>''',
    # 少了 6A 白擦 5号: the 6A tube slides in beside 5号, a check pops
    "p3": lambda p: disc(p) + tube(p, "a", 66, 96, "6A") + tube(p, "b", 158, 96, "5") + f'''
    <path id="{p}-plus" d="M140 140 m-12 0 h24 m-12 -12 v24" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/>
    <g id="{p}-ok"><circle cx="218" cy="72" r="28" fill="{ROSE}"/><path d="M205 72 l9 9 l17 -18" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>''',
    # 小分子 吸收快: small drops sink into the skin layers
    "p4": lambda p: disc(p) + f'''
    <clipPath id="{p}-cl"><rect x="56" y="122" width="168" height="104" rx="22"/></clipPath>
    <g clip-path="url(#{p}-cl)"><rect x="56" y="122" width="168" height="36" fill="#FBE3D6"/><rect x="56" y="158" width="168" height="34" fill="#F5D3DC"/><rect x="56" y="192" width="168" height="34" fill="#F1DDB4"/>
      <path d="M56 158 q21 -6 42 0 t42 0 t42 0 t42 0 M56 192 q21 -6 42 0 t42 0 t42 0 t42 0" fill="none" stroke="#fff" stroke-width="3" opacity=".8"/></g>
    <rect x="56" y="122" width="168" height="104" rx="22" fill="none" stroke="{GOLD}" stroke-width="4"/>''' + "".join(
        f'<circle id="{p}-d{i}" cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{ROSE}" stroke-width="3"/>'
        for i, (x, y, r) in enumerate([(92, 70, 9), (124, 52, 7), (156, 74, 10), (188, 56, 7), (110, 96, 6), (172, 98, 6)])),
    # 推开 4号: a face, two circling arrows on the cheeks, a 4号 tube
    "p5": lambda p: disc(p) + face(p) + f'''
    <g id="{p}-l"><path d="M70 148 A30 30 0 1 1 92 180" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/><path d="M80 186 L93 181 L90 167" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>
    <g id="{p}-r"><path d="M210 148 A30 30 0 1 0 188 180" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/><path d="M200 186 L187 181 L190 167" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>
    ''' + tube(p, "t", 206, 30, "4", w=40, h=80, fs=24),
    # 自然吸收: a glowing face, rays turn, sparkles pop
    "p6": lambda p: disc(p) + f'''
    <g id="{p}-rays">''' + "".join(f'<path d="M140 28 v24" transform="rotate({a} 140 140)" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>' for a in range(0, 360, 30)) + f'''</g>
    <circle id="{p}-glow" cx="140" cy="140" r="78" fill="#fff" opacity=".9"/>''' + face(p) + '''
    <ellipse cx="112" cy="152" rx="10" ry="6" fill="#F5B5C4" opacity=".7"/><ellipse cx="168" cy="152" rx="10" ry="6" fill="#F5B5C4" opacity=".7"/>''' + star(p, 0, 196, 92, 1.0) + star(p, 1, 86, 198, .8) + star(p, 2, 204, 196, .6),
}

# ---------------- points ----------------
# id, start, end, tag, headline lines [(text, color)], size
P = [
    ("p1", HOOK, 3.38, "你是不是", [("暗沉", ROSE), ("泛黄？", INK)], 124),
    ("p2", 3.38, 4.91, "原因", [("美白防晒", INK), ("只做一半", ROSE)], 100),
    ("p3", 4.91, 6.36, "关键", [("少了 6A", ROSE), ("白擦 5号", INK)], 100),
    ("p4", 6.36, 7.80, "01 先擦", [("小分子", ROSE), ("吸收快", INK)], 124),
    ("p5", 7.80, 9.20, "02 再推开", [("推开", INK), ("4号", ROSE)], 128),
    ("p6", 9.20, EC, "03 最后", [("自然", INK), ("吸收", ROSE)], 128),
]
CAPS = [(HOOK, 2.05, "防晒 6A，配 4号、5号才有感", "Sunscreen 6A works best with No. 4 and No. 5"),
        (2.07, 3.36, "暗沉、泛黄一直好不了", "Dull, sallow skin that never seems to clear?"),
        (3.38, 4.89, "美白防晒只做了一半", "Your brightening and sun care are only half done"),
        (4.91, 6.34, "没补 6A，白白擦 5号", "Without 6A, No. 5 goes to waste"),
        (6.36, 7.78, "先擦小分子，吸收快", "Small molecules first, they absorb fast"),
        (7.80, 9.18, "吸收后再推开 4号", "Once absorbed, smooth on No. 4"),
        (9.20, EC, "防晒交给它，让它自然吸收", "Let it protect you and absorb naturally")]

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


def sparkle(sel, at):
    ft(sel, {"scale": 0, "rotation": -40, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "opacity": 1, "duration": 0.4, "ease": "back.out(2.4)"}, at)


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
    if True:
        ft(f"#{pid}-in", {"opacity": 0}, {"opacity": 1, "duration": 0.22, "ease": "power1.out"}, s)
        pop(f"#{pid}-ill", s, 0.5, 0.6)
        ft(f"#{pid}-tag", {"x": -24, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.35, "ease": "power3.out"}, s + 0.04)
        for k, c in enumerate(chars):
            ft(c, {"y": 46, "opacity": 0, "filter": "blur(10px)"}, {"y": 0, "opacity": 1, "filter": "blur(0px)", "duration": 0.45, "ease": "power3.out"}, s + 0.06 + k * 0.04)
    if e < EC:
        ft(f"#{pid}-in", {"y": 0, "opacity": 1}, {"y": -26, "opacity": 0, "duration": 0.22, "ease": "power2.in"}, e - 0.24)
    else:
        ft(f"#{pid}-in", {"y": 0, "opacity": 1}, {"y": -26, "opacity": 0, "duration": 0.3, "ease": "power2.in"}, e - 0.32)

# per-illustration motion, keyed to the words (slowed timeline)
pop("#p1-spots", 2.24, 0.4)                                     # 暗
ft("#p1-cloud", {"x": 40, "opacity": 0}, {"x": 0, "opacity": 0.9, "duration": 0.8, "ease": "power2.out"}, 2.4)
ft("#p2-fill", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 0.5, "duration": 0.8, "ease": "power2.out"}, 3.6)
draw("#p2-mid", 4.4, 0.3)
pop("#p2-half", 4.56, 0.35)                                     # 一半
ft("#p3-a", {"x": -80, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.45, "ease": "back.out(1.6)"}, 5.04)   # 6A
pop("#p3-plus", 5.3, 0.3)
pop("#p3-ok", 5.62, 0.4)                                        # 白白
for i, t in enumerate((6.6, 6.7, 6.8, 6.9, 7.0, 7.1)):
    ft(f"#p4-d{i}", {"y": 0, "opacity": 1}, {"y": 100, "opacity": 0, "duration": 0.7, "ease": "power2.in"}, t + 0.2)   # 吸收
ft("#p5-l", {"rotation": 0, "svgOrigin": "92 150"}, {"rotation": -360, "duration": 1.2, "ease": "power1.inOut"}, 8.3)   # 推
ft("#p5-r", {"rotation": 0, "svgOrigin": "188 150"}, {"rotation": 360, "duration": 1.2, "ease": "power1.inOut"}, 8.3)
pop("#p5-t", 8.0, 0.4)                                          # 4号
ft("#p6-rays", {"rotation": 0, "scale": 0.7, "opacity": 0, "svgOrigin": "140 140"}, {"rotation": 30, "scale": 1, "opacity": 1, "duration": 1.6, "ease": "power2.out"}, 9.4)
ft("#p6-glow", {"scale": 0.8, "opacity": 0.3, "transformOrigin": "50% 50%"}, {"scale": 1.12, "opacity": 0.95, "duration": 0.9, "ease": "sine.out"}, 10.6)   # 自然
for i, t in enumerate((10.6, 10.8, 10.95)):
    sparkle(f"#p6-s{i}", t)

# ---------------- captions (zh + en) ----------------
caps = []
for i, (s, e, zh, en) in enumerate(CAPS):
    cid = f"cp{i}"
    caps.append(f'<div id="{cid}" class="clip cap-host" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="6"><div id="{cid}-in" class="cap"><div class="zh">{zh}</div><div class="en">{en}</div></div></div>')
    if i:
        ft(f"#{cid}-in", {"opacity": 0}, {"opacity": 1, "duration": 0.18, "ease": "power1.out"}, s)
    ft(f"#{cid}-in", {"opacity": 1}, {"opacity": 0, "duration": 0.14}, e - 0.16)

# ---------------- hook: full screen, then into the card ----------------
ft("#cam", {"y": 0, "scale": 1, "transformOrigin": "50% 0%", "clipPath": "inset(0px 0px 0px 0px round 0px)"},
   {"y": TY, "scale": SC, "clipPath": f"inset(0px 0px {CUT_BOT}px 0px round {round(36 / SC)}px)", "duration": 0.5, "ease": "power3.inOut"}, SHRINK)
for sel in ("#card-shadow", "#card-rim", "#bar"):
    ft(sel, {"opacity": 0}, {"opacity": 1, "duration": 0.25, "ease": "power1.out"}, SHRINK + 0.35)
ft("#hook-in", {"y": 0, "opacity": 1}, {"y": -40, "opacity": 0, "duration": 0.3, "ease": "power2.in"}, SHRINK - 0.05)
ft("#hcap-in", {"opacity": 1}, {"opacity": 0, "duration": 0.2}, SHRINK - 0.05)
ft("#hook-l1", {"scale": 1}, {"scale": 1.06, "duration": 0.9, "ease": "sine.inOut", "transformOrigin": "50% 50%"}, 0.1)
ft("#hook-s0", {"scale": 0, "rotation": -40, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "duration": 0.4, "ease": "back.out(2.4)"}, 0.25)
ft("#hook-s1", {"scale": 0, "rotation": -40, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "duration": 0.4, "ease": "back.out(2.4)"}, 0.45)

# ---------------- camera ----------------
ft("#push", {"scale": 1.0, "transformOrigin": "50% 32%"}, {"scale": 1.025, "duration": TOTAL, "ease": "none"}, 0)
for i, (dx, dy) in enumerate([(60, -40), (-50, 30), (40, 50), (-30, -60)]):
    ft(f"#bk{i}", {"x": 0, "y": 0}, {"x": dx, "y": dy, "duration": TOTAL, "ease": "sine.inOut"}, 0)
for i in range(3):
    ft(f"#sp{i}", {"scale": 0.4, "rotation": 0, "opacity": 0.3, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 90, "opacity": 1, "duration": 2.2, "ease": "sine.inOut", "yoyo": True, "repeat": 2}, 0.6 + i * 0.7)

# ---------------- end card: 6A + 4号 + 5号, comment + follow ----------------
BUBBLE = f'<svg viewBox="0 0 48 48" class="ic"><path d="M8 10 h32 a6 6 0 0 1 6 6 v14 a6 6 0 0 1 -6 6 h-18 l-9 8 v-8 h-5 a6 6 0 0 1 -6 -6 v-14 a6 6 0 0 1 6 -6 z" fill="none" stroke="{ROSE}" stroke-width="4" stroke-linejoin="round"/><circle cx="16" cy="23" r="2.6" fill="{ROSE}"/><circle cx="24" cy="23" r="2.6" fill="{ROSE}"/><circle cx="32" cy="23" r="2.6" fill="{ROSE}"/></svg>'
end_html = f'''<div id="end" class="clip pt" data-start="{EC}" data-duration="{round(TOTAL - EC, 3)}" data-track-index="4">
    <div id="end-in" class="end-in">
      <div class="chips"><div id="ec0" class="chip">防晒 6A</div><div id="ecp0" class="plus">+</div><div id="ec1" class="chip">4号</div><div id="ecp1" class="plus">+</div><div id="ec2" class="chip">5号</div></div>
      <div id="end-line" class="end-line">一起擦，<span class="r">才有感</span></div>
      <div id="end-en" class="end-en">Use them together to feel the difference</div>
      <div id="cta" class="pills"><div id="pl0" class="pill p1">{BUBBLE}留言<b>「6A」</b></div><div id="pl1" class="pill p2">＋ 关注我</div></div>
      <div id="cta-en" class="cta-en">Comment “6A” &amp; follow for more tips</div>
    </div></div>'''
for i, sel in enumerate(["#ec0", "#ecp0", "#ec1", "#ecp1", "#ec2"]):
    ft(sel, {"y": 30, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.45, "ease": "back.out(1.6)"}, EC + 0.05 + i * 0.08)
ft("#end-line", {"y": 20, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "power3.out"}, EC + 0.45)
ft("#end-en", {"opacity": 0}, {"opacity": 1, "duration": 0.4}, EC + 0.65)
pop("#pl0", EC + 0.9, 0.45, 0.7)
pop("#pl1", EC + 1.05, 0.45, 0.7)
ft("#cta-en", {"opacity": 0}, {"opacity": 1, "duration": 0.4}, EC + 1.25)
ft("#pl1", {"scale": 1}, {"scale": 1.07, "duration": 0.35, "ease": "sine.inOut", "yoyo": True, "repeat": 3}, EC + 1.8)

# ---------------- audio ----------------
sfx = [("pop", s, 0.1) for _, s, *_ in P] + [("chime", EC + 0.05, 0.1), ("pop", EC + 1.05, 0.12)]
dur = {"pop": 0.72, "chime": 2.544}
sfx_html = "\n  ".join(f'<audio id="sfx{i}" src="assets/sfx/{n}.mp3" data-start="{round(t, 3)}" data-duration="{dur[n]}" data-track-index="{14 + i % 3}" data-volume="{v}"></audio>' for i, (n, t, v) in enumerate(sfx))
bed_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.06}, {"t": EC - 0.3, "v": 0.06}, {"t": EC + 0.4, "v": 0.3}, {"t": TOTAL - 0.8, "v": 0.3}, {"t": TOTAL, "v": 0}]}]}
voice_auto = {"version": 1, "lanes": [{"target": "volume", "points": [{"t": 0, "v": 0}, {"t": 0.04, "v": 1}, {"t": VID - 0.1, "v": 1}, {"t": VID, "v": 0}]}]}

css = f'''
  @font-face {{ font-family: "Noto Sans SC"; src: url(assets/fonts/NotoSansSC-VF.ttf) format("truetype"); font-weight: 100 900; }}
  @font-face {{ font-family: "Noto Serif SC"; src: url(assets/fonts/NotoSerifSC-VF.ttf) format("truetype"); font-weight: 200 900; }}
  body {{ margin: 0; background: #FBF6F1; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Noto Sans SC", sans-serif;
    background: linear-gradient(180deg, #FBF5F0 0%, #FBEFEF 55%, #F7E4E6 100%); }}
  .bk {{ position: absolute; border-radius: 50%; pointer-events: none; }}
  #cardwrap {{ position: absolute; inset: 0; z-index: 1; }}
  #cam {{ position: absolute; inset: 0; overflow: hidden; }}
  #push {{ position: absolute; inset: 0; }}
  #push video, #push img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
  #card-shadow {{ position: absolute; left: {CARD_L}px; top: {TY}px; width: {CARD_W}px; height: {CARD_H}px; border-radius: 36px;
    box-shadow: 0 34px 80px rgba(140, 70, 85, .28), 0 6px 18px rgba(140, 70, 85, .12); background: #fff; }}
  #card-rim {{ position: absolute; left: {CARD_L}px; top: {TY}px; width: {CARD_W}px; height: {CARD_H}px; border-radius: 36px; box-sizing: border-box;
    border: 2px solid rgba(201, 163, 106, .75); pointer-events: none; }}
  #bar {{ position: absolute; left: {CARD_L}px; width: {CARD_W}px; top: {TY + CARD_H - BAR_H}px; height: {BAR_H}px; border-radius: 0 0 36px 36px;
    background: linear-gradient(90deg, #7E5C30, #9C7440 50%, #7E5C30); display: flex; align-items: center; justify-content: center;
    gap: 18px; color: #fff; font-family: "Noto Serif SC", serif; font-weight: 800; font-size: 30px; letter-spacing: 4px;
    text-shadow: 0 1px 2px rgba(120, 80, 30, .35); }}
  #bar i {{ width: 8px; height: 8px; border-radius: 50%; background: #fff; display: inline-block; }}
  #rule {{ position: absolute; left: 120px; top: 262px; width: 768px; height: 2px; z-index: 1;
    background: linear-gradient(90deg, rgba(201,163,106,0), rgba(201,163,106,.9) 20%, rgba(201,163,106,.9) 80%, rgba(201,163,106,0)); }}
  .pt {{ position: absolute; inset: 0; z-index: 3; pointer-events: none; }}
  .pt-in {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
  .ill {{ position: absolute; left: 112px; top: 314px; width: 260px; height: 260px; overflow: visible; }}
  .txt {{ position: absolute; left: 400px; top: 282px; width: 520px; height: 324px; display: flex; flex-direction: column; justify-content: center; }}
  .tag {{ color: #94672E; font-weight: 700; font-size: 30px; letter-spacing: 4px; margin-bottom: 6px; display: flex; align-items: center; gap: 14px; white-space: nowrap; }}
  .tag b {{ display: inline-block; width: 44px; height: 3px; background: {GOLD}; }}
  .big {{ font-family: "Noto Serif SC", serif; font-weight: 900; line-height: 1.06; letter-spacing: 2px; }}
  .ln {{ white-space: nowrap; position: relative; display: inline-block; }}
  .ch {{ display: inline-block; }}
  .cap-host {{ position: absolute; inset: 0; z-index: 4; pointer-events: none; }}
  .cap {{ position: absolute; left: 90px; width: 900px; top: 616px; text-align: center; }}
  .cap .zh {{ font-size: 42px; font-weight: 600; color: #5A4640; letter-spacing: 3px; white-space: nowrap; }}
  .cap .en {{ margin-top: 4px; font-size: 30px; font-weight: 500; color: #94672E; letter-spacing: .5px; white-space: nowrap; }}
  .hook-host {{ position: absolute; inset: 0; z-index: 6; pointer-events: none; }}
  .hook-in {{ position: absolute; left: 0; top: 0; width: 1080px; height: 660px;
    background: linear-gradient(180deg, rgba(251,245,240,.96) 0%, rgba(251,245,240,.92) 86%, rgba(251,245,240,0) 100%); text-align: center; }}
  .hook-tag {{ padding-top: 130px; color: #94672E; font-weight: 700; font-size: 34px; letter-spacing: 8px; }}
  .hook-l1 {{ font-family: "Noto Serif SC", serif; font-weight: 900; font-size: 190px; line-height: 1.05; color: {ROSE}; letter-spacing: 8px; display: inline-block; }}
  .hook-l2 {{ font-family: "Noto Serif SC", serif; font-weight: 900; font-size: 92px; line-height: 1.1; color: {INK}; letter-spacing: 6px; }}
  .hook-en {{ margin-top: 6px; font-size: 34px; font-weight: 600; color: {MUTED}; }}
  .hook-st {{ position: absolute; width: 60px; height: 60px; }}
  .hcap {{ position: absolute; left: 60px; width: 960px; top: 1610px; text-align: center; color: #fff;
    text-shadow: 0 2px 8px rgba(0,0,0,.55), 0 0 2px rgba(0,0,0,.6); }}
  .hcap .zh {{ font-size: 50px; font-weight: 700; letter-spacing: 3px; white-space: nowrap; }}
  .hcap .en {{ font-size: 32px; font-weight: 600; white-space: nowrap; }}
  .end-in {{ position: absolute; left: 60px; top: 292px; width: 960px; text-align: center; }}
  .chips {{ display: flex; justify-content: center; gap: 18px; }}
  .chip {{ font-family: "Noto Serif SC", serif; font-weight: 900; font-size: 46px; color: #fff; padding: 6px 30px; border-radius: 60px;
    background: linear-gradient(135deg, #D9B77F, #B8894D 60%, #9C7440); box-shadow: 0 8px 20px rgba(156,116,64,.3); white-space: nowrap; }}
  .plus {{ font-size: 46px; font-weight: 900; color: {GOLD}; align-self: center; }}
  .end-line {{ margin-top: 18px; font-family: "Noto Serif SC", serif; font-weight: 900; font-size: 74px; color: {INK}; letter-spacing: 4px; white-space: nowrap; }}
  .end-line .r {{ color: {ROSE}; }}
  .end-en {{ font-size: 30px; font-weight: 500; color: {MUTED}; }}
  .pills {{ margin-top: 22px; display: flex; justify-content: center; gap: 24px; }}
  .pill {{ display: flex; align-items: center; gap: 10px; padding: 12px 34px; border-radius: 70px; font-weight: 900; font-size: 42px; letter-spacing: 2px; white-space: nowrap; }}
  .pill .ic {{ width: 44px; height: 44px; }}
  .p1 {{ background: #fff; color: {INK}; border: 3px solid {ROSE}; }}
  .p1 b {{ color: {ROSE}; }}
  .p2 {{ background: {ROSE}; color: #fff; box-shadow: 0 10px 24px rgba(210,69,122,.35); }}
  .cta-en {{ margin-top: 8px; font-size: 28px; font-weight: 500; color: {MUTED}; }}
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
<title>防晒 6A + 4号 + 5号</title>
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
    <div id="bar">防晒 6A<i></i>4号<i></i>5号</div>
    <div id="card-rim"></div></div>
  <div id="hook" class="clip hook-host" data-start="0" data-duration="{HOOK}" data-track-index="5">
    <div id="hook-in" class="hook-in"><div class="hook-tag">— 防晒 6A · 4号 · 5号 —</div>
      <div id="hook-l1" class="hook-l1">暗沉</div><div class="hook-l2">一直好不了？</div>
      <div class="hook-en">Dull skin that never clears up?</div>
      <svg id="hook-s0" class="hook-st" style="left:250px;top:250px" viewBox="0 0 60 60"><path d="M30 6 L36 24 L54 30 L36 36 L30 54 L24 36 L6 30 L24 24 Z" fill="{GOLD}"/></svg>
      <svg id="hook-s1" class="hook-st" style="left:770px;top:300px" viewBox="0 0 60 60"><path d="M30 6 L36 24 L54 30 L36 36 L30 54 L24 36 L6 30 L24 24 Z" fill="{ROSE}"/></svg></div></div>
  <div id="hcap" class="clip hook-host" data-start="0" data-duration="{HOOK}" data-track-index="7">
    <div id="hcap-in" class="hcap"><div class="zh">防晒 6A，配 4号、5号才有感</div><div class="en">Sunscreen 6A works best with No. 4 and No. 5</div></div></div>
  {"".join(points_html)}
  {end_html}
  {"".join(caps)}
  <audio id="voice" src="assets/talk.mp4" data-start="0" data-duration="{VID}" data-media-start="0" data-track-index="10" data-automation='{json.dumps(voice_auto)}'></audio>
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
