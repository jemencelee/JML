#!/usr/bin/env python3
"""LadyBoss 30 天演说影响力训练营：完课庆祝短视频（1080x1920，约 28 秒）。
开场「30 天 我做到了」→ 完课荣耀榜，镜头推到「李秀玲」→ 优秀学员证书 → 成长蜕变奖 → 同学们的祝福 → 感恩收尾。
写出 index.html；渲染：node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render --quality delivery --skill=hyperframes -o finals/raw.mp4
"""
import json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 32.0
GOLD, ROSE, CREAM = "#E8C27E", "#F06C9B", "#FBF3E8"
GG = "linear-gradient(180deg,#FBE3B0 0%,#E8C27E 50%,#B98A48 100%)"

# scene windows (start, end); neighbours overlap by 0.4 s for cross-fades
S = {1: (0.0, 4.6), 2: (4.2, 11.0), 3: (10.6, 16.0), 4: (15.6, 22.0), 5: (21.6, 26.0), 6: (25.6, TOTAL)}
XF = 0.4

tl, based = [], set()


def ft(sel, frm, to, at):
    base = "" if sel in based else f'gsap.set("{sel}", {json.dumps(frm)}); '
    based.add(sel)
    tl.append(f'{base}tl.fromTo("{sel}", {json.dumps(frm)}, {json.dumps({**to, "immediateRender": False})}, {round(max(0, at), 3)});')


def rise(sel, at, dy=40, dur=0.6, blur=True):
    frm = {"y": dy, "opacity": 0}
    to = {"y": 0, "opacity": 1, "duration": dur, "ease": "power3.out"}
    if blur:
        frm["filter"], to["filter"] = "blur(10px)", "blur(0px)"
    ft(sel, frm, to, at)


def pop(sel, at, dur=0.5, frm=0.4):
    ft(sel, {"scale": frm, "opacity": 0, "transformOrigin": "50% 50%"},
       {"scale": 1, "opacity": 1, "duration": dur, "ease": "back.out(2)"}, at)


SPARK = '<svg viewBox="0 0 40 40" width="{s}" height="{s}"><path d="M20 0 L24 16 L40 20 L24 24 L20 40 L16 24 L0 20 L16 16 Z" fill="{c}"/></svg>'


def spark(i, x, y, s, c=GOLD):
    return f'<div class="sp" id="sp{i}" style="left:{x}px;top:{y}px">{SPARK.format(s=s, c=c)}</div>'


LAUREL = '''<svg viewBox="0 0 120 220" width="{w}" height="{h}" style="{st}"><g fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round">
<path d="M100 210 C40 170 20 100 50 20"/></g><g fill="{c}">''' + "".join(
    f'<ellipse cx="{x}" cy="{y}" rx="9" ry="20" transform="rotate({r} {x} {y})"/>'
    for x, y, r in [(46, 40, -30), (36, 72, -45), (32, 106, -55), (36, 140, -65), (48, 172, -75), (66, 196, -85),
                    (66, 50, 30), (58, 84, 20), (56, 118, 10), (60, 152, 0), (74, 182, -10)]) + '</g></svg>'

# ---------------------------------------------------------------- scene 1: 30 天，我做到了
s1 = f'''<div class="ph"><img id="s1-img" src="assets/p-open.jpg" style="object-position:50% 12%"></div>
<div class="shade"></div>
<div class="txt" style="top:760px">
  <div class="kick" id="s1-k">LadyBoss · 30 天演说影响力训练营</div>
  <div class="hero" id="s1-h" style="font-size:230px;line-height:1.05">30 天</div>
  <div class="sub" id="s1-s">我做到了！</div>
</div>'''
ft("#s1-img", {"scale": 1.0, "transformOrigin": "50% 30%"}, {"scale": 1.08, "duration": 4.8, "ease": "none"}, 0)
rise("#s1-k", 0.3)
ft("#s1-h", {"scale": 1.4, "opacity": 0, "filter": "blur(14px)", "transformOrigin": "50% 50%"},
   {"scale": 1, "opacity": 1, "filter": "blur(0px)", "duration": 0.8, "ease": "power3.out"}, 0.6)
rise("#s1-s", 1.4)

# ---------------------------------------------------------------- scene 2: 荣耀榜，推到她的名字
IMG_W = 840
SC = IMG_W / 1086
NX, NY = 622 * SC, 853 * SC          # 「李秀玲」 in the honour roll, card coordinates
FRAME_L, FRAME_T, FRAME_W, FRAME_H = 120, 390, IMG_W, 700
s2 = f'''<div class="cap" id="s2-t" style="top:290px">荣登 <b>完课荣耀榜</b> 👑</div>
<div id="s2-frame" style="left:{FRAME_L}px;top:{FRAME_T}px;width:{FRAME_W}px;height:{FRAME_H}px">
  <div id="s2-wrap" style="width:{IMG_W}px">
    <img src="assets/honor.png" style="width:{IMG_W}px;display:block">
    <div id="s2-ring" style="left:{NX - 62:.0f}px;top:{NY - 24:.0f}px"></div>
  </div>
</div>
<div class="pill" id="s2-p" style="top:1130px">27 位荣誉学员，其中一位就是我 ✨</div>'''
t2 = S[2][0]
rise("#s2-t", t2 + 0.3)
ft("#s2-frame", {"y": 80, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.7, "ease": "power3.out"}, t2 + 0.3)
ft("#s2-wrap", {"y": 0}, {"y": -40, "duration": 1.6, "ease": "sine.inOut"}, t2 + 0.9)
# zoom onto her name, bringing it near the frame centre
cx, cy = FRAME_W / 2, FRAME_H / 2 - 60
Z = 2.6
ft("#s2-wrap", {"scale": 1, "x": 0, "transformOrigin": f"{NX:.0f}px {NY:.0f}px"},
   {"scale": Z, "x": cx - NX, "duration": 1.3, "ease": "power3.inOut"}, t2 + 2.5)
ft("#s2-wrap", {"y": -40}, {"y": cy - NY, "duration": 1.3, "ease": "power3.inOut", "immediateRender": False}, t2 + 2.5)
ft("#s2-ring", {"opacity": 0, "scale": 1.6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 0.5, "ease": "back.out(2)"}, t2 + 3.6)
ft("#s2-ring", {"boxShadow": "0 0 0px rgba(255,214,140,0)"}, {"boxShadow": "0 0 26px rgba(255,214,140,.95)", "duration": 0.6, "ease": "sine.inOut", "yoyo": True, "repeat": 2}, t2 + 4.1)
pop("#s2-p", t2 + 3.9)

# ---------------------------------------------------------------- scene 3: 优秀学员证书
CW = 580
CH = round(CW * 1501 / 1179)
s3 = f'''<div class="hero" id="s3-t" style="top:290px;font-size:96px">优秀学员证书</div>
<div id="s3-card" style="left:{(1080 - CW) // 2}px;top:420px;width:{CW}px;height:{CH}px">
  <img src="assets/cert.jpg" style="width:100%;height:100%;display:block">
  <div id="s3-shine"></div>
</div>
<div class="tags" id="s3-tags" style="top:{420 + CH + 12}px"><span id="s3-a">积极打卡</span><span id="s3-b">坚持完课</span><span id="s3-c">表现优异</span></div>'''
t3 = S[3][0]
rise("#s3-t", t3 + 0.3)
ft("#s3-card", {"scale": 0.86, "opacity": 0, "rotation": -3, "transformOrigin": "50% 50%"},
   {"scale": 1, "opacity": 1, "rotation": 0, "duration": 0.9, "ease": "power3.out"}, t3 + 0.4)
ft("#s3-shine", {"x": -900}, {"x": 900, "duration": 1.1, "ease": "power2.inOut"}, t3 + 1.4)
ft("#s3-card", {"scale": 1}, {"scale": 1.03, "duration": 3.6, "ease": "none", "immediateRender": False}, t3 + 1.3)
for i, k in enumerate("abc"):
    pop(f"#s3-{k}", t3 + 2.2 + i * 0.25)

# ---------------------------------------------------------------- scene 4: 成长蜕变奖
s4 = f'''<div class="kick" id="s4-k" style="position:absolute;top:300px;width:100%;text-align:center">LadyBoss 群里宣布</div>
<div id="s4-award" style="top:360px">
  {LAUREL.format(w=150, h=270, c=GOLD, st="position:absolute;left:30px;top:0")}
  {LAUREL.format(w=150, h=270, c=GOLD, st="position:absolute;right:30px;top:0;transform:scaleX(-1)")}
  <div class="hero" style="position:absolute;top:50px;width:100%;font-size:150px">成长蜕变奖</div>
</div>
<div id="s4-q">
  <div class="qm">“</div>
  <p>恭喜这位来自马来西亚的同学，<br>荣获「<b>成长蜕变奖</b>」！<br>愿你继续绽放光芒！❤️</p>
  <div class="by">—— LadyBoss</div>
</div>
<div class="pill" id="s4-p" style="top:1140px">🇲🇾 来自马来西亚的骄傲</div>'''
t4 = S[4][0]
rise("#s4-k", t4 + 0.3)
ft("#s4-award", {"scale": 0.5, "opacity": 0, "transformOrigin": "50% 40%"}, {"scale": 1, "opacity": 1, "duration": 0.8, "ease": "back.out(1.7)"}, t4 + 0.5)
rise("#s4-q", t4 + 1.4, dy=60, dur=0.7)
pop("#s4-p", t4 + 2.6)

# ---------------------------------------------------------------- scene 5: 同学们的祝福
BUBBLES = [("恭喜秀玲 🎉🎉🎉", "l"), ("祝贺 🎊🎈🍾", "r"), ("👍👍👍", "l"), ("恭喜恭喜 🥳", "r"), ("为坚持的你喝彩 👏👏", "l")]
s5 = '<div class="cap" id="s5-t" style="top:300px">同学们的祝福 💐</div>' + "".join(
    f'<div class="bub {side}" id="b{i}" style="top:{440 + i * 160}px">{txt}</div>' for i, (txt, side) in enumerate(BUBBLES))
t5 = S[5][0]
rise("#s5-t", t5 + 0.3)
for i, (_, side) in enumerate(BUBBLES):
    ft(f"#b{i}", {"scale": 0.3, "opacity": 0, "x": -60 if side == "l" else 60, "transformOrigin": "0% 100%" if side == "l" else "100% 100%"},
       {"scale": 1, "opacity": 1, "x": 0, "duration": 0.5, "ease": "back.out(2.2)"}, t5 + 0.7 + i * 0.45)

# ---------------------------------------------------------------- scene 6: 感恩收尾
s6 = f'''<div id="s6-ph"><img src="assets/p-end.jpg"></div>
<div class="txt" style="top:720px">
  <div class="sub" id="s6-a" style="font-size:54px">感恩 柳婉琴老师</div>
  <div class="sub" id="s6-b" style="font-size:54px;margin-top:10px">感恩一路陪伴的同学</div>
  <div class="hero" id="s6-h" style="font-size:108px;margin-top:26px">坚持，就会发光</div>
  <div class="sign" id="s6-s">李秀玲 · 青春逆龄～龄姐姐</div>
</div>
<div class="pill" id="s6-p" style="top:1150px">你也在为自己坚持什么？留言告诉我 👇</div>'''
t6 = S[6][0]
ft("#s6-ph", {"scale": 0.6, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "duration": 0.8, "ease": "back.out(1.6)"}, t6 + 0.3)
rise("#s6-a", t6 + 0.9)
rise("#s6-b", t6 + 1.2)
ft("#s6-h", {"scale": 1.3, "opacity": 0, "filter": "blur(12px)", "transformOrigin": "50% 50%"},
   {"scale": 1, "opacity": 1, "filter": "blur(0px)", "duration": 0.8, "ease": "power3.out"}, t6 + 1.7)
rise("#s6-s", t6 + 2.4)
pop("#s6-p", t6 + 2.9)

# ---------------------------------------------------------------- scene cross-fades
for n, (a, b) in S.items():
    if n > 1:
        ft(f"#s{n}", {"opacity": 0}, {"opacity": 1, "duration": XF, "ease": "power1.out"}, a)
    if b < TOTAL:
        ft(f"#s{n}", {"opacity": 1}, {"opacity": 0, "duration": XF, "ease": "power1.in", "immediateRender": False}, b - XF)

# ---------------------------------------------------------------- confetti over the award and the wishes
random.seed(7)
conf = []
COLS = ["#E8C27E", "#F06C9B", "#FBF3E8", "#F7A8C4", "#FFD98A", "#C9A2F0"]
for i in range(46):
    x = random.randint(20, 1060)
    w, h = random.choice([(14, 26), (18, 18), (10, 30)])
    conf.append(f'<i class="cf" id="cf{i}" style="left:{x}px;width:{w}px;height:{h}px;background:{random.choice(COLS)};border-radius:{random.choice([2, 9])}px"></i>')
    start = S[4][0] + 0.5 + random.random() * 5.5
    dur = 2.4 + random.random() * 1.6
    ft(f"#cf{i}", {"y": -60, "rotation": 0, "opacity": 1},
       {"y": 2000, "rotation": random.choice([-1, 1]) * random.randint(240, 720), "x": random.randint(-120, 120), "duration": dur, "ease": "none"}, start)
confetti = f'<div id="conf" class="clip" data-start="{S[4][0]}" data-duration="{round(TOTAL - S[4][0] - 3.5, 2)}" data-track-index="7">{"".join(conf)}</div>'

# ---------------------------------------------------------------- ambient sparkles + glow
sps = [(80, 260, 46), (930, 380, 34), (120, 1500, 30), (960, 1560, 50), (520, 120, 26), (40, 900, 28), (1000, 980, 30)]
sparks = "".join(spark(i, x, y, s, GOLD if i % 2 == 0 else "#F7A8C4") for i, (x, y, s) in enumerate(sps))
for i in range(len(sps)):
    ft(f"#sp{i}", {"scale": 0.3, "rotation": 0, "opacity": 0.2, "transformOrigin": "50% 50%"},
       {"scale": 1, "rotation": 90, "opacity": 1, "duration": 1.8, "ease": "sine.inOut", "yoyo": True, "repeat": int(TOTAL // 3.6)}, 0.2 + i * 0.45)
for i, (dx, dy) in enumerate([(-60, 40), (50, -70), (-40, -50)]):
    ft(f"#gl{i}", {"x": 0, "y": 0}, {"x": dx, "y": dy, "duration": TOTAL, "ease": "sine.inOut"}, 0)

# ---------------------------------------------------------------- audio
sfx = [("whoosh-1", S[2][0] - 0.05, 0.14), ("ding-1", S[2][0] + 3.6, 0.16), ("whoosh-cine", S[3][0] - 0.05, 0.2),
       ("whoosh-1", S[4][0] - 0.05, 0.14), ("ding-1", S[4][0] + 0.55, 0.18), ("whoosh-1", S[5][0] - 0.05, 0.12)]
sfx += [("pop-1", S[5][0] + 0.7 + i * 0.45, 0.16) for i in range(len(BUBBLES))]
sfx += [("whoosh-cine", S[6][0] - 0.05, 0.18), ("ding-1", S[6][0] + 1.75, 0.14)]
DUR = {"whoosh-1": 0.9, "whoosh-cine": 0.313, "ding-1": 0.885, "pop-1": 0.219}
audio = "".join(f'<audio id="sfx{i}" src="assets/sfx/{n}.wav" data-start="{round(t, 2)}" data-duration="{DUR[n]}" data-track-index="{14 + i % 3}" data-volume="{v}"></audio>\n'
                for i, (n, t, v) in enumerate(sfx))
bed = {"version": 1, "lanes": [{"target": "volume", "points": [{"t": 0, "v": 0}, {"t": 0.6, "v": 0.75}, {"t": TOTAL - 1.4, "v": 0.75}, {"t": TOTAL, "v": 0}]}]}

scenes = "".join(f'<div id="s{n}" class="clip scene" data-start="{a}" data-duration="{round(b - a, 2)}" data-track-index="{2 + (n % 2)}">{body}</div>\n'
                 for n, ((a, b), body) in enumerate(zip(S.values(), [s1, s2, s3, s4, s5, s6]), 1))

HTML = f'''<!doctype html>
<html lang="zh">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>LadyBoss 30 天演说影响力训练营 · 完课</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
  @font-face {{ font-family: "Noto Sans SC"; src: url(assets/fonts/NotoSansSC-VF.ttf) format("truetype"); font-weight: 100 900; }}
  @font-face {{ font-family: "Noto Color Emoji"; src: url(assets/fonts/NotoColorEmoji.ttf) format("truetype"); }}
  @font-face {{ font-family: "Noto Serif SC"; src: url(assets/fonts/NotoSerifSC-VF.ttf) format("truetype"); font-weight: 200 900; }}
  body {{ margin: 0; background: #14090A; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; color: {CREAM};
    font-family: "Noto Sans SC", "Noto Color Emoji", sans-serif;
    background: radial-gradient(120% 80% at 50% 0%, #4A1A22 0%, #24100F 55%, #120808 100%); }}
  .glow {{ position: absolute; border-radius: 50%; filter: blur(80px); }}
  .scene {{ position: absolute; inset: 0; }}
  .ph {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1440px; overflow: hidden; }}
  .ph img {{ width: 100%; height: 100%; object-fit: cover; }}
  .shade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(18,8,8,.35) 0%, rgba(18,8,8,0) 18%, rgba(18,8,8,0) 38%, rgba(24,10,10,.85) 56%, #120808 72%); }}
  .txt {{ position: absolute; left: 130px; right: 130px; text-align: center; }}
  .kick {{ font-size: 34px; font-weight: 700; color: {GOLD}; letter-spacing: 2px; }}
  .hero {{ font-family: "Noto Serif SC", serif; font-weight: 900; line-height: 1.12; text-align: center; width: 100%;
    background: {GG}; -webkit-background-clip: text; color: transparent; filter: drop-shadow(0 6px 20px rgba(0,0,0,.5)); }}
  .scene > .hero {{ position: absolute; left: 0; }}
  .sub {{ font-family: "Noto Serif SC", serif; font-weight: 800; font-size: 104px; color: {CREAM}; text-shadow: 0 4px 18px rgba(0,0,0,.6); }}
  .cap {{ position: absolute; width: 100%; text-align: center; font-size: 64px; font-weight: 800; color: {CREAM}; }}
  .cap b {{ color: {GOLD}; }}
  .pill {{ position: absolute; left: 50%; margin-left: -390px; width: 780px; padding: 22px 0; border-radius: 60px; text-align: center;
    background: linear-gradient(90deg, #E9C285, #D3A867); color: #2A1408; font-size: 38px; font-weight: 900; box-shadow: 0 14px 34px rgba(0,0,0,.45); }}
  #s2-frame {{ position: absolute; overflow: hidden; border-radius: 30px; box-shadow: 0 30px 80px rgba(0,0,0,.6), 0 0 0 3px rgba(232,194,126,.7); }}
  #s2-wrap {{ position: absolute; left: 0; top: 0; }}
  #s2-ring {{ position: absolute; width: 124px; height: 48px; border: 4px solid #FFD98A; border-radius: 26px; }}
  #s3-card {{ position: absolute; overflow: hidden; border-radius: 18px; box-shadow: 0 30px 80px rgba(0,0,0,.6), 0 0 0 3px rgba(232,194,126,.8); }}
  #s3-shine {{ position: absolute; top: -20%; left: 0; width: 60%; height: 140%;
    background: linear-gradient(100deg, rgba(255,255,255,0) 0%, rgba(255,255,255,.55) 50%, rgba(255,255,255,0) 100%); }}
  .tags {{ position: absolute; width: 100%; display: flex; justify-content: center; gap: 22px; }}
  .tags span {{ padding: 16px 34px; border-radius: 40px; border: 2px solid {GOLD}; color: {GOLD}; font-size: 40px; font-weight: 800; background: rgba(40,16,14,.7); }}
  #s4-award {{ position: absolute; left: 0; width: 1080px; height: 280px; }}
  #s4-q {{ position: absolute; left: 150px; right: 150px; top: 680px; padding: 44px 40px 36px; border-radius: 34px;
    background: rgba(255,245,235,.08); border: 2px solid rgba(232,194,126,.55); }}
  #s4-q .qm {{ position: absolute; left: 30px; top: -40px; font-family: "Noto Serif SC", serif; font-size: 160px; color: {GOLD}; line-height: 1; }}
  #s4-q p {{ margin: 0; font-family: "Noto Serif SC", serif; font-weight: 700; font-size: 48px; line-height: 1.55; color: {CREAM}; text-align: center; }}
  #s4-q p b {{ color: {GOLD}; }}
  #s4-q .by {{ margin-top: 24px; text-align: right; font-size: 34px; color: {GOLD}; font-weight: 700; }}
  .bub {{ position: absolute; padding: 26px 44px; border-radius: 40px; background: #FFFDF9; color: #2A1A16; font-size: 56px; font-weight: 800;
    box-shadow: 0 12px 30px rgba(0,0,0,.4); }}
  .bub.l {{ left: 130px; border-bottom-left-radius: 8px; }}
  .bub.r {{ right: 190px; border-bottom-right-radius: 8px; background: #FCE3EC; }}
  #s6-ph {{ position: absolute; left: 350px; top: 290px; width: 380px; height: 380px; border-radius: 50%; overflow: hidden;
    box-shadow: 0 0 0 8px {GOLD}, 0 30px 80px rgba(0,0,0,.6); }}
  #s6-ph img {{ width: 100%; height: 100%; object-fit: cover; object-position: 50% 12%; }}
  .sign {{ margin-top: 36px; font-size: 38px; color: {GOLD}; font-weight: 700; letter-spacing: 3px; }}
  .sp {{ position: absolute; z-index: 6; }}
  .cf {{ position: absolute; top: 0; display: block; }}
  #conf {{ position: absolute; inset: 0; z-index: 8; pointer-events: none; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{TOTAL}" data-fps="30">
  <div class="glow" id="gl0" style="left:-200px;top:200px;width:620px;height:620px;background:rgba(240,108,155,.28)"></div>
  <div class="glow" id="gl1" style="right:-220px;top:1100px;width:700px;height:700px;background:rgba(232,194,126,.22)"></div>
  <div class="glow" id="gl2" style="left:300px;top:1500px;width:500px;height:500px;background:rgba(240,108,155,.18)"></div>
{scenes}  {confetti}
  {sparks}
  <audio id="bed" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="11" data-automation='{json.dumps(bed)}'></audio>
{audio}</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  {chr(10).join("  " + l for l in tl)}
  window.__timelines["main"] = tl;
</script>
</body>
</html>
'''

open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(HTML)
print(f"index.html: {TOTAL}s, {len(tl)} tweens")
