"""2、5、9、12 号卡通短视频（1080x1920，12 秒）。
用法：python3 gen.py 2   → 写出 n2/index.html；再到 n2/ 里渲染：
  node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render --quality delivery --skill=hyperframes -o finals/<名>.mp4
卡通画来自 文案/卡通梗图/make_set2.py 的 PARTS（中间人物、左道具、右道具）。"""
import sys, json, shutil, pathlib
HERE = pathlib.Path(__file__).resolve().parent
CART = HERE.parent.parent / "文案/卡通梗图"
sys.path.insert(0, str(CART))
from base import dots, PINK, GOLD
from make_set2 import PARTS, SETS

META = {
 "2":  ("2 号 · 平衡柔肤露", "你洗完脸会擦化妆水吗？", "2号-平衡柔肤露"),
 "5":  ("5 号 · 均衡调理霜", "你的老角质最常卡在哪里？", "5号-均衡调理霜"),
 "9":  ("9 号 · 保湿修护霜", "你最常干的是哪里？", "9号-万用霜"),
 "12": ("12 号 · 焕采青春露", "你是只沾指尖，还是倒满手心？", "12号-焕采青春露"),
}
TOTAL = 12.0
LINE_T = [1.0, 2.7, 4.4, 6.1]
ASK_T = 8.0

def build(n):
    title, ask, name = META[n]
    lines = [s for s in SETS if s[2].startswith(name)][0][0]
    C, Lp, Rp = PARTS[n]
    d = HERE / f"n{n}"; (d / "assets").mkdir(parents=True, exist_ok=True); (d / "finals").mkdir(exist_ok=True)
    src = HERE.parent / "ladyboss"
    shutil.copy(src / "hyperframes.json", d)
    for sub in ("fonts", "sfx"):
        if not (d / "assets" / sub).exists(): shutil.copytree(src / "assets" / sub, d / "assets" / sub)
    shutil.copy(HERE.parent / "6b-full/assets/music.mp3", d / "assets/music.mp3")

    txt = "".join(f'<div class="ln" id="l{i}">{a}<b id="h{i}">{b}</b></div>' for i, (a, b) in enumerate(lines))
    svg = f'''<svg viewBox="0 0 1080 700" width="1080" height="700" overflow="visible">
<defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{PINK}" stop-opacity=".75"/>
<stop offset=".55" stop-color="{GOLD}" stop-opacity=".18"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>
<g id="stars">{dots()}</g><ellipse id="glow" cx="540" cy="380" rx="420" ry="330" fill="url(#g)"/>
<path id="ground" d="M40 650 H1040" stroke="#777" stroke-width="5" stroke-linecap="round"/>
<g id="pL">{Lp}</g><g id="pR">{Rp}</g><g id="pC">{C}</g></svg>'''

    tw = []
    def T(sel, frm, to, at):
        to = dict(to, immediateRender=False)
        tw.append(f'gsap.set("{sel}", {json.dumps(frm)}); tl.fromTo("{sel}", {json.dumps(frm)}, {json.dumps(to)}, {at});')
    def A(sel, to, at):
        tw.append(f'tl.to("{sel}", {json.dumps(dict(to, immediateRender=False))}, {at});')

    T("#tag", {"opacity": 0, "y": -30}, {"opacity": 1, "y": 0, "duration": .5, "ease": "power3.out"}, .1)
    T("#glow", {"opacity": 0, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 1.0, "ease": "power2.out"}, .2)
    T("#stars", {"opacity": 0}, {"opacity": 1, "duration": 1.0}, .2)
    T("#pC", {"opacity": 0, "scale": .3, "y": 120, "transformOrigin": "50% 100%"}, {"opacity": 1, "scale": 1, "y": 0, "duration": .7, "ease": "back.out(1.8)"}, .4)
    for i, t in enumerate(LINE_T):
        T(f"#l{i}", {"opacity": 0, "y": 50}, {"opacity": 1, "y": 0, "duration": .45, "ease": "power3.out"}, t)
        T(f"#h{i}", {"scale": 1.35, "display": "inline-block", "transformOrigin": "0% 70%"}, {"scale": 1, "duration": .5, "ease": "back.out(2.5)"}, t + .25)
        # 人物每行轻轻一跳
        A("#pC", {"y": -22, "duration": .18, "ease": "power2.out", "yoyo": True, "repeat": 1}, t + .2)
    T("#pL", {"opacity": 0, "x": -260}, {"opacity": 1, "x": 0, "duration": .6, "ease": "back.out(1.4)"}, LINE_T[0] + .5)
    T("#pR", {"opacity": 0, "x": 260}, {"opacity": 1, "x": 0, "duration": .6, "ease": "back.out(1.4)"}, LINE_T[2] + .5)
    # 道具轻轻浮动
    A("#pL", {"y": -12, "duration": 1.2, "ease": "sine.inOut", "yoyo": True, "repeat": 6}, LINE_T[0] + 1.1)
    A("#pR", {"y": -12, "duration": 1.2, "ease": "sine.inOut", "yoyo": True, "repeat": 4}, LINE_T[2] + 1.1)
    A("#glow", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": 1.5, "ease": "sine.inOut", "yoyo": True, "repeat": 5}, 1.2)
    T("#ask", {"opacity": 0, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .55, "ease": "back.out(2)"}, ASK_T)
    A("#ask", {"scale": 1.05, "duration": .6, "ease": "sine.inOut", "yoyo": True, "repeat": 4}, ASK_T + .7)
    A("#all", {"opacity": 0, "duration": .5, "ease": "power1.in"}, TOTAL - .5)

    sfx = [("pop-1.wav", .4, .219, .14)] + [("pop-1.wav", t + .2, .219, .16) for t in LINE_T] + \
          [("whoosh-1.wav", LINE_T[0] + .45, .9, .10), ("whoosh-1.wav", LINE_T[2] + .45, .9, .10), ("ding-1.wav", ASK_T, .885, .18)]
    aud = "".join(f'<audio id="sfx{i}" src="assets/sfx/{f}" data-start="{s:.2f}" data-duration="{du}" data-track-index="{14 + i % 3}" data-volume="{v}"></audio>\n'
                  for i, (f, s, du, v) in enumerate(sfx))
    bed = {"version": 1, "lanes": [{"target": "volume", "points": [{"t": 0, "v": 0}, {"t": .4, "v": .55}, {"t": TOTAL - 1.2, "v": .55}, {"t": TOTAL, "v": 0}]}]}

    html = f'''<!doctype html>
<html lang="zh">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>{title}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
  @font-face {{ font-family: "Noto Sans SC"; src: url(assets/fonts/NotoSansSC-VF.ttf) format("truetype"); font-weight: 100 900; }}
  @font-face {{ font-family: "Noto Color Emoji"; src: url(assets/fonts/NotoColorEmoji.ttf) format("truetype"); }}
  @font-face {{ font-family: "N"; src: url(assets/fonts/NotoSansSC-VF.ttf) format("truetype"); font-weight: 100 900; }}
  body {{ margin: 0; background: #0d0d0d; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #0d0d0d; color: #fff;
    font-family: "Noto Sans SC", "Noto Color Emoji", sans-serif; }}
  #all {{ position: absolute; inset: 0; }}
  #tag {{ position: absolute; top: 300px; left: 0; right: 0; text-align: center; }}
  #tag span {{ display: inline-block; padding: 12px 40px; border: 3px solid {GOLD}; border-radius: 50px; color: {GOLD}; font-size: 40px; font-weight: 800; letter-spacing: 2px; }}
  .t {{ position: absolute; top: 410px; left: 120px; right: 120px; text-align: center; font-weight: 900; font-size: 76px; line-height: 1.3; letter-spacing: 2px; }}
  .t b {{ color: {PINK}; }}
  .art {{ position: absolute; left: 0; top: 860px; }}
  #ask {{ position: absolute; left: 140px; right: 140px; top: 835px; padding: 22px 0; border-radius: 60px; text-align: center;
    background: linear-gradient(90deg, {PINK}, #FFB8CC); color: #2a0f18; font-size: 44px; font-weight: 900; line-height: 1.35; box-shadow: 0 14px 40px rgba(0,0,0,.6); }}
  .sig {{ position: absolute; left: 0; right: 0; top: 1590px; text-align: center; color: #999; font-size: 30px; font-weight: 600; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{TOTAL}" data-fps="30">
<div id="all" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1">
  <div id="tag"><span>{title}</span></div>
  <div class="t">{txt}</div>
  <div class="art">{svg}</div>
  <div id="ask">{ask}<br>留言告诉我 👇</div>
  <div class="sig">青春逆龄～龄姐姐</div>
</div>
<audio id="bed" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="11" data-automation='{json.dumps(bed)}'></audio>
{aud}</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  {chr(10).join("  " + x for x in tw)}
  window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
    (d / "index.html").write_text(html, encoding="utf-8")
    print(d / "index.html")

if __name__ == "__main__":
    for n in (sys.argv[1:] or ["2", "5", "9", "12"]): build(n)
