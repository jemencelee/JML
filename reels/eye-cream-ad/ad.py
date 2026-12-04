#!/usr/bin/env python3
"""Branded product-ad cut of the 3号 talk: cover -> ivory/rose page with the speaker in a rounded card below and,
above it inside the platforms' shared safe area (y 288-1248, x 120-888), one illustrated point per spoken idea with
a big serif headline and the spoken line -> summary end card. Writes index.html.
The cover image closes the film. Times: T = original seconds + OFF."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OFF = 0.0            # the talk starts on frame 0
COV = 1.8            # the cover closes the film
VID = 10.033333      # talk.mp4 length used
TOTAL = round(10.033333 + 2.6 + COV, 3)
T = lambda orig: round(orig + OFF, 3)

INK, ROSE, GOLD, MUTED = "#2B1E1A", "#D2457A", "#B8894D", "#7A625B"

# ---------------- illustrations (viewBox 0 0 280 280) ----------------
def disc(pid):
    return f'''<defs><radialGradient id="{pid}-bg" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#FFF5F7"/><stop offset="1" stop-color="#F5D3DC"/></radialGradient>
    <linearGradient id="{pid}-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1DDB4"/><stop offset=".55" stop-color="#C9A36A"/><stop offset="1" stop-color="#9C7440"/></linearGradient></defs>
    <circle id="{pid}-disc" cx="140" cy="140" r="128" fill="url(#{pid}-bg)"/>
    <circle cx="140" cy="140" r="134" fill="none" stroke="{GOLD}" stroke-width="1.6" opacity=".55"/>'''

def eye(pid, y=0, s=1.0):
    return f'''<g transform="translate(140 {128+y}) scale({s}) translate(-140 -128)">
    <path id="{pid}-eye" pathLength="1" d="M48 128 Q140 58 232 128 Q140 186 48 128 Z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
    <g id="{pid}-iris"><circle cx="140" cy="124" r="29" fill="#7A513C"/><circle cx="140" cy="124" r="13" fill="{INK}"/><circle cx="131" cy="115" r="6" fill="#fff"/></g>
    <path d="M78 104 l-10 -14 M104 88 l-5 -16 M140 82 l0 -17 M176 88 l5 -16 M202 104 l10 -14" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/></g>'''

ILL = {
 "p0": lambda p: disc(p) + f'''
    <g id="{p}-b2"><path d="M150 60 h86 a22 22 0 0 1 22 22 v38 a22 22 0 0 1 -22 22 h-40 l-18 18 v-18 h-28 a22 22 0 0 1 -22 -22 v-38 a22 22 0 0 1 22 -22z" fill="#fff" stroke="{GOLD}" stroke-width="3"/>
      <circle cx="171" cy="101" r="6" fill="{GOLD}"/><circle cx="193" cy="101" r="6" fill="{GOLD}"/><circle cx="215" cy="101" r="6" fill="{GOLD}"/></g>
    <g id="{p}-b1"><path d="M40 112 h140 a26 26 0 0 1 26 26 v62 a26 26 0 0 1 -26 26 h-96 l-26 24 v-24 h-18 a26 26 0 0 1 -26 -26 v-62 a26 26 0 0 1 26 -26z" fill="#fff" stroke="{INK}" stroke-width="4"/>
      <g transform="translate(66 128) rotate(-12 18 50)"><rect x="0" y="0" width="36" height="78" rx="7" fill="url(#{p}-gold)"/><rect x="7" y="78" width="22" height="14" rx="3" fill="#8C6A3C"/></g>
      <text x="150" y="200" text-anchor="middle" font-size="76" font-weight="900" fill="{ROSE}" font-family="Noto Sans SC">?</text></g>''',
 "p1": lambda p: disc(p) + eye(p) + f'''
    <path id="{p}-bag1" pathLength="1" d="M66 160 Q140 210 214 160" fill="none" stroke="#D9708F" stroke-width="6" stroke-linecap="round"/>
    <path id="{p}-bag2" pathLength="1" d="M84 184 Q140 226 196 184" fill="none" stroke="#D9708F" stroke-width="4.5" stroke-linecap="round" opacity=".7"/>
    <g id="{p}-q"><circle cx="226" cy="58" r="32" fill="{ROSE}"/><text x="226" y="73" text-anchor="middle" font-size="44" font-weight="800" fill="#fff" font-family="Noto Sans SC">?</text></g>''',
 "p2": lambda p: disc(p) + "".join(f'''
    <g id="{p}-t{i}" transform="translate({x} 70) rotate({r} 23 70)">
      <rect x="0" y="0" width="46" height="118" rx="9" fill="url(#{p}-gold)"/>
      <rect x="8" y="118" width="30" height="24" rx="4" fill="#8C6A3C"/>
      <rect x="10" y="30" width="26" height="3" rx="1.5" fill="#fff" opacity=".7"/><text x="23" y="72" text-anchor="middle" font-size="22" font-weight="700" fill="#fff" font-family="Noto Sans SC">3</text></g>'''
    for i, (x, r) in enumerate([(62, -8), (117, 0), (172, 8)])) + f'''
    <path id="{p}-x" pathLength="1" d="M70 80 L210 220 M210 80 L70 220" fill="none" stroke="{ROSE}" stroke-width="10" stroke-linecap="round"/>''',
 "p3": lambda p: disc(p) + f'''
    <g transform="translate(58 40) rotate(-38 40 60)"><rect x="0" y="0" width="56" height="132" rx="10" fill="url(#{p}-gold)"/>
      <rect x="12" y="132" width="32" height="22" rx="4" fill="#8C6A3C"/><text x="28" y="78" text-anchor="middle" font-size="26" font-weight="700" fill="#fff" font-family="Noto Sans SC">3</text></g>
    <path id="{p}-rib0" pathLength="1" d="M128 132 C160 150 108 178 146 196 C186 214 128 236 176 244" fill="none" stroke="#F2B8C8" stroke-width="34" stroke-linecap="round"/>
    <path id="{p}-rib" pathLength="1" d="M128 132 C160 150 108 178 146 196 C186 214 128 236 176 244" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round"/>
    <rect x="216" y="64" width="30" height="170" rx="15" fill="#fff" stroke="{GOLD}" stroke-width="3"/>
    <rect id="{p}-lvl" x="222" y="70" width="18" height="158" rx="9" fill="{ROSE}"/>
    <g id="{p}-ok"><circle cx="231" cy="44" r="20" fill="{GOLD}"/><path d="M221 44 l7 7 l13 -14" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></g>''',
 "p4": lambda p: disc(p) + eye(p, y=-18, s=.9) + "".join(f'''
    <path id="{p}-c{i}" d="M66 150 Q140 {192+i*22} 214 150 Q140 170 66 150 Z" fill="#fff" stroke="#F2B8C8" stroke-width="3" opacity="{1 - i*0.0}"/>'''
    for i in range(3)) + "".join(f'''
    <path id="{p}-s{i}" d="M{x} {y} l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5 z" fill="{GOLD}"/>'''
    for i, (x, y) in enumerate([(52, 206), (214, 200), (196, 52)])),
 "p5": lambda p: disc(p) + f'''
    <path d="M112 270 L112 168 Q112 134 140 134 Q168 134 168 168 L168 270" fill="#F3D2C1" stroke="{INK}" stroke-width="4.5"/>
    <path d="M126 160 Q140 146 154 160 L154 176 Q140 184 126 176 Z" fill="#fff" stroke="{INK}" stroke-width="3"/>
    <g id="{p}-spin"><path d="M140 82 A60 60 0 1 1 82 126" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>
      <path d="M70 116 L82 130 L96 118" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>
    <circle id="{p}-ban" pathLength="1" cx="140" cy="140" r="104" fill="none" stroke="{ROSE}" stroke-width="13"/>
    <path id="{p}-slash" pathLength="1" d="M68 68 L212 212" stroke="{ROSE}" stroke-width="13" stroke-linecap="round"/>''',
 "p6": lambda p: disc(p) + f'''
    <path d="M30 186 Q85 172 140 186 T250 186" fill="none" stroke="#E9BFAE" stroke-width="7" stroke-linecap="round"/>
    <path d="M38 214 Q89 200 140 214 T242 214" fill="none" stroke="#DDA592" stroke-width="7" stroke-linecap="round"/>
    <path d="M56 240 Q98 228 140 240 T224 240" fill="none" stroke="#CC8D7A" stroke-width="7" stroke-linecap="round"/>
    <ellipse id="{p}-ring" cx="140" cy="186" rx="40" ry="10" fill="none" stroke="#fff" stroke-width="4"/>
    <path id="{p}-drop" d="M140 40 C140 40 104 92 104 114 A36 36 0 0 0 176 114 C176 92 140 40 140 40 Z" fill="#fff" stroke="#F2B8C8" stroke-width="4"/>
    ''' + "".join(f'<circle id="{p}-d{i}" cx="{x}" cy="200" r="5" fill="#fff"/>' for i, x in enumerate([112, 140, 168])),
}

# ---------------- points ----------------
# id, start, end (T), tag, headline lines [(text, color)], size, sub, caption (None = same as headline)
P = [
 ("p0", 0.0, T(2.46), "很多人问", [("用了几支", INK), ("3号", ROSE)], 112, None, None),
 ("p1", T(2.46), T(3.36), "Q", [("眼袋", ROSE), ("还是明显？", INK)], 92, None, None),
 ("p2", T(3.36), T(4.90), "关键", [("不是", INK), ("用了几支", INK)], 112, None, "其实关键不是用了几支"),
 ("p3", T(4.90), T(5.86), "关键", [("用量要足", ROSE)], 112, None, "而是用量要足"),
 ("p4", T(5.86), T(7.72), "01", [("厚敷", ROSE)], 170, "像敷脸一样", "3号要像敷脸一样厚敷"),
 ("p5", T(7.72), T(8.94), "02", [("不按摩", INK), ("不搓揉", INK)], 128, None, None),
 ("p6", T(8.94), round(OFF + VID, 3), "03", [("自然吸收", ROSE)], 112, None, "让它自然吸收"),
]

tl = []          # timeline lines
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
for pid, s, e, tag, lines, size, sub, cap in P:
    chars, ci = [], 0
    lines_html = []
    for text, col in lines:
        spans = []
        for ch in text:
            spans.append(f'<span id="{pid}-ch{ci}" class="ch" style="color:{col}">{ch}</span>')
            chars.append(f"#{pid}-ch{ci}"); ci += 1
        if pid == "p2" and text == "用了几支":
            lines_html.append(f'<div class="ln strike">{"".join(spans)}<i id="p2-strike"></i></div>')
        else:
            lines_html.append(f'<div class="ln">{"".join(spans)}</div>')
    sub_html = f'<div id="{pid}-sub" class="sub">{sub}</div>' if sub else ""
    points_html.append(f'''<div id="{pid}" class="clip pt" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="3">
    <div id="{pid}-in" class="pt-in">
      <svg id="{pid}-ill" class="ill" viewBox="0 0 280 280">{ILL[pid](pid)}</svg>
      <div class="txt"><div id="{pid}-tag" class="tag"><b></b>{tag}</div><div class="big" style="font-size:{size}px">{"".join(lines_html)}</div>{sub_html}</div>
    </div></div>''')
    enter = s
    # enter: illustration disc pops, headline characters rise out of a blur, tag slides in (p0 is built on frame 0)
    if pid != "p0":
        ft(f"#{pid}-in", {"opacity": 0}, {"opacity": 1, "duration": 0.25, "ease": "power1.out"}, enter)
        pop(f"#{pid}-ill", enter, 0.55, 0.6)
        ft(f"#{pid}-tag", {"x": -24, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.4, "ease": "power3.out"}, enter + 0.05)
        for k, c in enumerate(chars):
            ft(c, {"y": 46, "opacity": 0, "filter": "blur(10px)"}, {"y": 0, "opacity": 1, "filter": "blur(0px)", "duration": 0.5, "ease": "power3.out"}, enter + 0.08 + k * 0.045)
    if sub:
        ft(f"#{pid}-sub", {"y": 16, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.4, "ease": "power2.out"}, enter + 0.35)
    # exit (not the last point: the end card replaces it with its own move)
    ft(f"#{pid}-in", {"y": 0, "opacity": 1}, {"y": -26, "opacity": 0, "duration": 0.24, "ease": "power2.in"}, e - 0.26)

# per-illustration motion, keyed to the words
pop("#p0-b2", T(0.84) + 0.1, 0.45)
draw("#p1-eye", T(2.46), 0.45); draw("#p1-bag1", T(2.46) + 0.3, 0.4); draw("#p1-bag2", T(2.64) + 0.3, 0.4); pop("#p1-q", T(3.0), 0.35)
for i in range(3): ft(f"#p2-t{i}", {"y": 40, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.4, "ease": "back.out(1.6)"}, T(4.32) - 0.3 + i * 0.12)
ft("#p2-strike", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1, "duration": 0.32, "ease": "power2.inOut"}, T(4.62))
draw("#p2-x", T(4.62), 0.35)
draw("#p3-rib0", T(5.20), 0.55); draw("#p3-rib", T(5.22), 0.55)
ft("#p3-lvl", {"attr": {"y": 228, "height": 0}}, {"attr": {"y": 70, "height": 158}, "duration": 0.6, "ease": "power2.out"}, T(5.30))
pop("#p3-ok", T(5.66), 0.35)
draw("#p4-eye", T(5.90), 0.45)
for i, w in enumerate([6.72, 7.06, 7.30]):       # 敷 .. 一样 .. 厚: the cream layer gets thicker
    ft(f"#p4-c{i}", {"scaleY": 0.2, "opacity": 0, "transformOrigin": "50% 0%"}, {"scaleY": 1, "opacity": 1, "duration": 0.38, "ease": "back.out(1.8)"}, T(w))
for i, w in enumerate([7.40, 7.50, 7.62]):
    ft(f"#p4-s{i}", {"scale": 0, "rotation": -40, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 0, "opacity": 1, "duration": 0.4, "ease": "back.out(2.4)"}, T(w))
ft("#p5-spin", {"rotation": 0, "svgOrigin": "140 140"}, {"rotation": 300, "duration": 1.0, "ease": "power1.inOut"}, T(7.72))
draw("#p5-ban", T(7.75), 0.4); draw("#p5-slash", T(8.32), 0.3)
ft("#p6-drop", {"y": -10, "scale": 1, "opacity": 1, "transformOrigin": "50% 100%"}, {"y": 66, "scale": 0.45, "opacity": 0, "duration": 0.85, "ease": "power2.in"}, T(9.06))
ft("#p6-ring", {"opacity": 0}, {"opacity": 0.9, "duration": 0.08}, T(9.55))
ft("#p6-ring", {"attr": {"rx": 8, "ry": 2}, "opacity": 0.9}, {"attr": {"rx": 104, "ry": 18}, "opacity": 0, "duration": 0.7, "ease": "power1.out"}, T(9.63))
for i in range(3):
    ft(f"#p6-d{i}", {"opacity": 0}, {"opacity": 1, "duration": 0.1}, T(9.6) + i * 0.1)
    ft(f"#p6-d{i}", {"y": 0, "opacity": 1}, {"y": 56, "opacity": 0, "duration": 0.7, "ease": "power1.in"}, T(9.7) + i * 0.1)

# ---------------- captions ----------------
caps = []
for cid, s, e, text in [("cq0", T(0.0), T(0.84), "最近很多人问我"), ("cq1", T(0.84), T(2.46), "老师，为什么用了几支3号")]:
    caps.append(f'<div id="{cid}" class="clip cap-b-host" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="6"><div id="{cid}-in" class="cap-b">{text}</div></div>')
    if cid != "cq0": ft(f"#{cid}-in", {"opacity": 0}, {"opacity": 1, "duration": 0.25, "ease": "power1.out"}, s)
    ft(f"#{cid}-in", {"opacity": 1}, {"opacity": 0, "duration": 0.15}, e - 0.17)
for pid, s, e, tag, lines, size, sub, cap in P:
    if not cap: continue
    caps.append(f'<div id="c{pid}" class="clip cap-b-host" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="6"><div id="c{pid}-in" class="cap-b">{cap}</div></div>')
    ft(f"#c{pid}-in", {"opacity": 0}, {"opacity": 1, "duration": 0.3, "ease": "power1.out"}, s + 0.15)
    ft(f"#c{pid}-in", {"opacity": 1}, {"opacity": 0, "duration": 0.2}, e - 0.24)

# ---------------- camera: the speaker card, a slow push inside it ----------------
CS = round(TOTAL - COV, 3)   # the cover comes in here
ft("#push", {"scale": 1.0, "transformOrigin": "50% 32%"}, {"scale": 1.06, "duration": TOTAL - OFF, "ease": "none"}, OFF)
# cover: settles in from a soft blur over the end card, then a slow push to the last frame
ft("#cover-img", {"scale": 1.1, "opacity": 0, "filter": "blur(8px)", "transformOrigin": "50% 45%"}, {"scale": 1.0, "opacity": 1, "filter": "blur(0px)", "duration": 0.5, "ease": "power3.out"}, CS)
ft("#cover-img", {"scale": 1.0, "opacity": 1, "filter": "blur(0px)"}, {"scale": 1.035, "duration": COV - 0.52, "ease": "none"}, CS + 0.52)
# page bokeh drifts
for i, (dx, dy) in enumerate([(60, -40), (-50, 30), (40, 50), (-30, -60)]):
    ft(f"#bk{i}", {"x": 0, "y": 0}, {"x": dx, "y": dy, "duration": TOTAL, "ease": "sine.inOut"}, 0)

for i in range(3):
    ft(f"#sp{i}", {"scale": 0.4, "rotation": 0, "opacity": 0.3, "transformOrigin": "50% 50%"}, {"scale": 1, "rotation": 90, "opacity": 1, "duration": 2.2, "ease": "sine.inOut", "yoyo": True, "repeat": 2}, 0.6 + i * 0.7)

# ---------------- end card ----------------
EC = round(OFF + VID, 3)
chips = [("厚敷", "ec-a"), ("不按摩搓揉", "ec-b"), ("自然吸收", "ec-c")]
mini = {
 "ec-a": f'<path d="M30 52 Q60 82 90 52 Q60 70 30 52Z" fill="#fff" stroke="#F2B8C8" stroke-width="3"/><path d="M26 46 Q60 18 94 46" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>',
 "ec-b": f'<circle cx="60" cy="60" r="38" fill="none" stroke="{ROSE}" stroke-width="7"/><path d="M33 33 L87 87" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/><path d="M60 40 A20 20 0 1 1 40 60" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>',
 "ec-c": f'<path d="M60 18 C60 18 42 44 42 56 A18 18 0 0 0 78 56 C78 44 60 18 60 18Z" fill="#fff" stroke="#F2B8C8" stroke-width="3"/><path d="M22 90 Q41 82 60 90 T98 90" fill="none" stroke="#DDA592" stroke-width="5" stroke-linecap="round"/>',
}
chips_html = "".join(f'<div id="{cid}" class="chip"><svg viewBox="0 0 120 120" class="chip-ic">{mini[cid]}</svg><div class="chip-n">0{i+1}</div><div class="chip-l">{t}</div></div>' for i, (t, cid) in enumerate(chips))
end_html = f'''<div id="end" class="clip pt" data-start="{EC}" data-duration="{round(TOTAL - EC, 3)}" data-track-index="3">
    <div id="end-in" class="end-in"><div class="chips">{chips_html}</div>
    <div id="end-line" class="end-line"><span class="r">用量要足</span><span class="dot"></span>像敷脸一样<span class="r">厚敷</span></div></div></div>'''
for i, (t, cid) in enumerate(chips):
    ft(f"#{cid}", {"y": 40, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "back.out(1.6)"}, EC + 0.1 + i * 0.14)
ft("#end-line", {"y": 20, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "power3.out"}, EC + 0.6)

# ---------------- audio ----------------
sfx = [("whoosh-1", CS - 0.08, 0.18), ("pop-1", T(4.90) + 0.02, 0.16), ("pop-1", T(5.86) + 0.02, 0.16), ("ding-1", EC + 0.1, 0.12)]
dur = {"whoosh-1": 0.9, "pop-1": 0.219, "ding-1": 0.885}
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
  /* the speaker card: x 90-990, y 740-1876; shows source rows 110-1473 at 0.8333 */
  #cardwrap {{ position: absolute; inset: 0; z-index: 1; }}
  #cam {{ position: absolute; inset: 0; overflow: hidden; transform-origin: 50% 0; transform: translateY(648.3px) scale(0.8333);
    clip-path: inset(110px 0px 447px 0px round 53px); }}
  #push {{ position: absolute; inset: 0; }}
  #push video, #push img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
  #card-shadow {{ position: absolute; left: 90px; top: 740px; width: 900px; height: 1136px; border-radius: 44px;
    box-shadow: 0 34px 80px rgba(140, 70, 85, .28), 0 6px 18px rgba(140, 70, 85, .12); background: #fff; }}
  #card-rim {{ position: absolute; left: 90px; top: 740px; width: 900px; height: 1136px; border-radius: 44px; box-sizing: border-box;
    border: 2px solid rgba(201, 163, 106, .75); pointer-events: none; }}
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
  .strike i {{ position: absolute; left: -6px; right: -6px; top: 50%; height: 12px; margin-top: -6px; border-radius: 6px; background: {ROSE}; }}
  .sub {{ font-size: 40px; font-weight: 500; color: {MUTED}; letter-spacing: 4px; margin-top: 10px; }}
  .cap-b-host {{ position: absolute; inset: 0; z-index: 4; pointer-events: none; }}
  .cap-b {{ position: absolute; left: 120px; width: 768px; top: 652px; text-align: center; font-size: 40px; font-weight: 500; color: {MUTED};
    letter-spacing: 3px; white-space: nowrap; }}
  .end-in {{ position: absolute; left: 120px; top: 318px; width: 768px; }}
  .chips {{ display: flex; justify-content: space-between; }}
  .chip {{ width: 250px; display: flex; flex-direction: column; align-items: center; }}
  .chip-ic {{ width: 132px; height: 132px; border-radius: 50%; background: radial-gradient(circle at 40% 35%, #FFF5F7, #F5D3DC); box-shadow: 0 0 0 2px rgba(201,163,106,.6); }}
  .chip-n {{ color: #94672E; font-weight: 700; font-size: 26px; letter-spacing: 4px; margin-top: 12px; }}
  .chip-l {{ font-family: "Noto Serif SC", serif; font-weight: 900; font-size: 42px; color: {INK}; white-space: nowrap; }}
  .end-line {{ text-align: center; margin-top: 30px; font-family: "Noto Serif SC", serif; font-weight: 700; font-size: 44px; color: {INK}; letter-spacing: 3px; white-space: nowrap; }}
  .end-line .r {{ color: {ROSE}; font-weight: 900; }}
  .end-line .dot {{ display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: {GOLD}; margin: 0 16px; vertical-align: middle; }}
  #cover {{ position: absolute; inset: 0; z-index: 9; }}
  #cover-img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
'''
bokeh = "".join(f'<div id="bk{i}" class="bk" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;background:radial-gradient(circle, {c} 0%, rgba(255,255,255,0) 70%)"></div>'
                for i, (x, y, d, c) in enumerate([(-160, 980, 620, "rgba(242,184,200,.55)"), (640, 1300, 560, "rgba(241,221,180,.55)"),
                                                  (300, 1650, 520, "rgba(242,184,200,.4)"), (760, -120, 420, "rgba(241,221,180,.35)")]))

DECO = '  <svg id="deco" viewBox="0 0 1080 280" style="position:absolute;left:0;top:0;width:1080px;height:280px;z-index:0;overflow:visible">\n    <path d="M760 150 C800 70 930 40 1010 90 C1060 122 1040 190 980 200 C920 210 900 160 850 175 C810 188 740 205 760 150 Z" fill="#F6C9D6" opacity=".55"/>\n    <path d="M790 140 C830 95 920 80 975 110" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>\n    <circle cx="120" cy="170" r="46" fill="#F6C9D6" opacity=".45"/><circle cx="190" cy="120" r="20" fill="#F1DDB4" opacity=".7"/>\n    <path id="sp0" d="M300 150 l6 -18 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6 z" fill="#C9A36A"/><path id="sp1" d="M700 90 l6 -18 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6 z" fill="#C9A36A"/><path id="sp2" d="M560 200 l6 -18 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6 z" fill="#C9A36A"/>\n  </svg>\n'
html = f'''<!doctype html>
<html lang="zh">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>3号 厚敷</title>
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
      <video id="talk" class="clip" src="assets/talk.mp4" data-start="{OFF}" data-duration="{VID}" data-media-start="0" data-track-index="0" muted playsinline></video>
      <img id="hold" class="clip" src="assets/outro.jpg" data-start="{EC}" data-duration="{round(TOTAL - EC, 3)}" data-track-index="1" />
    </div></div>
    <div id="card-rim"></div></div>
  {"".join(points_html)}
  {end_html}
  {"".join(caps)}
  <div id="cover" class="clip" data-start="{CS}" data-duration="{COV}" data-track-index="8"><img id="cover-img" src="assets/cover.jpg" /></div>
  <audio id="voice" src="assets/talk.mp4" data-start="{OFF}" data-duration="{VID}" data-media-start="0" data-track-index="10" data-automation='{json.dumps(voice_auto)}'></audio>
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
