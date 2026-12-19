"""2、5、9、12 号卡通短视频（1080x1920，带卡通配音，长度跟着配音走）。
用法：python3 gen.py 2   → 写出 n2/index.html；再到 n2/ 里渲染：
  node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render --quality delivery --skill=hyperframes -o finals/<名>.mp4
卡通画来自 文案/卡通梗图/make_set2.py 的 PARTS（中间人物、左道具、右道具）。"""
import sys, json, shutil, pathlib, subprocess, os, hashlib
HERE = pathlib.Path(__file__).resolve().parent
CART = HERE.parent.parent / "文案/卡通梗图"
sys.path.insert(0, str(CART))
from base import dots, PINK, GOLD
from make_set2 import PARTS, SETS
import make_set3
PARTS = {**PARTS, **make_set3.PARTS}; SETS = SETS + make_set3.SETS

META = {
 "2":  ("2 号 · 平衡柔肤露", "你洗完脸会擦化妆水吗？", "2号-平衡柔肤露"),
 "5":  ("5 号 · 均衡调理霜", "你的老角质最常卡在哪里？", "5号-均衡调理霜"),
 "9":  ("9 号 · 保湿修护霜", "你最常干的是哪里？", "9号-万用霜"),
 "12": ("12 号 · 焕采青春露", "你是只沾指尖，还是直接倒在脸上？", "12号-焕采青春露"),
 "3":  ("3 号 · 全效紧致眼霜", "细纹、法令纹，你最想熨哪里？", "3号-全效紧致眼霜"),
 "4":  ("4 号 · 焕白晶华霜", "你的脸最常哪里暗暗的？", "4号-焕白晶华霜"),
 "8":  ("8 号 · 赋活菁华霜", "你最想让哪里饱满一点？", "8号-赋活菁华霜"),
}
# 结尾照片（文案/照片/里的文件名, object-position）
PHOTO = {"2": ("近照-双手衣领.jpg", "50% 20%"), "5": ("侧身微笑.jpg", "50% 6%"),
         "9": ("近照-手托颈.jpg", "50% 20%"), "12": ("手放胸口.jpg", "50% 12%"),
         "3": ("新-低头双手胸前.jpg", "50% 15%"),   # 12/19 她选的新照片
         "4": ("新-手托颈看前方.jpg", "50% 12%"), "8": ("新-侧脸微笑胸前.jpg", "50% 15%")}
STILL = {"2", "5", "9", "12", "3", "4", "8"}          # 照片之后再接回卡通图的产品
VOICE = "zh-CN-XiaoyiNeural"   # 卡通配音（微软 Edge 语音，卡通、活泼的女声）
RATE = "+8%"

def tts(text, out):
    """用 edge-tts 生成配音（同样的文字不重做），回传秒数。"""
    out = pathlib.Path(out); tag = out.with_suffix(".txt")
    key = f"{VOICE}|{RATE}|{text}"
    if not (out.exists() and tag.exists() and tag.read_text(encoding="utf-8") == key):
        env = dict(os.environ, SSL_CERT_FILE=os.environ.get("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt"))
        cmd = ["edge-tts", "--voice", VOICE, f"--rate={RATE}", "--text", text, "--write-media", str(out)]
        if os.environ.get("HTTPS_PROXY"): cmd[1:1] = ["--proxy", os.environ["HTTPS_PROXY"]]
        subprocess.run(cmd, check=True, env=env, capture_output=True)
        tag.write_text(key, encoding="utf-8")
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)]))

def build(n):
    title, ask, name = META[n]
    still = n in STILL
    lines = [s for s in SETS if s[2].startswith(name)][0][0]
    C, Lp, Rp = PARTS[n]
    d = HERE / f"n{n}"; (d / "assets").mkdir(parents=True, exist_ok=True); (d / "finals").mkdir(exist_ok=True)
    src = HERE.parent / "ladyboss"
    shutil.copy(src / "hyperframes.json", d)
    for sub in ("fonts", "sfx"):
        if not (d / "assets" / sub).exists(): shutil.copytree(src / "assets" / sub, d / "assets" / sub)
    shutil.copy(HERE.parent / "6b-full/assets/music.mp3", d / "assets/music.mp3")
    pf, ppos = PHOTO[n]
    shutil.copy(CART.parent / "照片" / pf, d / "assets/photo.jpg")
    if still: shutil.copy(CART / f"{name}.jpg", d / "assets/still.jpg")

    # ---- 配音：每行一段，再加提问和结尾；画面跟着声音走
    vd = d / "assets/voice"; vd.mkdir(exist_ok=True)
    # 配音里的「龄」写成同音的「玲」，语音才不会念错（画面上还是「龄」）
    say = [(a + b).replace(" ", "") for a, b in lines] + [ask + "留言告诉我！", f"玲姐姐的保养好物，留言{n}号，我教你怎么用！"]
    vdur = [tts(t, vd / f"v{i}.mp3") for i, t in enumerate(say)]
    LINE_T, t = [], 1.0
    for du in vdur[:4]:
        LINE_T.append(round(t, 2)); t += max(du, 1.2) + .25
    ASK_T = round(t + .2, 2)
    CARD_T = round(ASK_T + vdur[4] + .7, 2)
    CARD_V = round(CARD_T + .7, 2)
    STILL_T = round(CARD_V + vdur[5] + .8, 2)
    TOTAL = round(STILL_T + 2.4 if still else CARD_V + vdur[5] + 1.4, 2)
    vstart = LINE_T + [ASK_T + .1, CARD_V]
    voice = "".join(f'<audio id="vo{i}" src="assets/voice/v{i}.mp3" data-start="{st:.2f}" data-duration="{du:.3f}" data-track-index="{20 + i % 2}" data-volume="1"></audio>\n'
                    for i, (st, du) in enumerate(zip(vstart, vdur)))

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
    A("#pL", {"y": -12, "duration": 1.2, "ease": "sine.inOut", "yoyo": True, "repeat": 14}, LINE_T[0] + 1.1)
    A("#pR", {"y": -12, "duration": 1.2, "ease": "sine.inOut", "yoyo": True, "repeat": 10}, LINE_T[2] + 1.1)
    A("#glow", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": 1.5, "ease": "sine.inOut", "yoyo": True, "repeat": 12}, 1.2)
    T("#ask", {"opacity": 0, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .55, "ease": "back.out(2)"}, ASK_T)
    A("#ask", {"scale": 1.05, "duration": .6, "ease": "sine.inOut", "yoyo": True, "repeat": 3}, ASK_T + .7)
    A("#all", {"opacity": 0, "duration": .5, "ease": "power1.in"}, CARD_T - .2)
    T("#card", {"opacity": 0}, {"opacity": 1, "duration": .6, "ease": "power1.out"}, CARD_T)
    T("#card img", {"scale": 1.1, "transformOrigin": "50% 30%"}, {"scale": 1, "duration": TOTAL - CARD_T, "ease": "none"}, CARD_T)
    T("#c-tag", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": .5, "ease": "power3.out"}, CARD_T + .5)
    T("#c-txt", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": .5, "ease": "power3.out"}, CARD_T + .8)
    if still:
        T("#still", {"opacity": 0}, {"opacity": 1, "duration": .5, "ease": "power1.out"}, STILL_T)
        T("#still img", {"scale": .94, "transformOrigin": "50% 50%"}, {"scale": 1, "duration": .6, "ease": "back.out(1.6)"}, STILL_T)

    sfx = [("pop-1.wav", .4, .219, .14)] + [("pop-1.wav", t + .2, .219, .16) for t in LINE_T] + \
          [("whoosh-1.wav", LINE_T[0] + .45, .9, .10), ("whoosh-1.wav", LINE_T[2] + .45, .9, .10), ("ding-1.wav", ASK_T, .885, .18),
           ("whoosh-1.wav", CARD_T - .1, .9, .12), ("ding-1.wav", CARD_T + .8, .885, .14)] + \
          ([("pop-1.wav", STILL_T, .219, .16)] if still else [])
    aud = "".join(f'<audio id="sfx{i}" src="assets/sfx/{f}" data-start="{s:.2f}" data-duration="{du}" data-track-index="{14 + i % 3}" data-volume="{v}"></audio>\n'
                  for i, (f, s, du, v) in enumerate(sfx))
    bed = {"version": 1, "lanes": [{"target": "volume", "points": [{"t": 0, "v": 0}, {"t": .4, "v": .22}, {"t": TOTAL - 1.2, "v": .22}, {"t": TOTAL, "v": 0}]}]}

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
  #card {{ position: absolute; inset: 0; background: #0d0d0d; }}
  #card .ph {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1420px; overflow: hidden; }}
  #card img {{ width: 100%; height: 100%; object-fit: cover; object-position: {ppos}; }}
  #card .fade {{ position: absolute; left: 0; right: 0; top: 900px; height: 520px; background: linear-gradient(180deg, rgba(13,13,13,0), #0d0d0d 92%); }}
  #c-tag {{ position: absolute; top: 1150px; left: 0; right: 0; text-align: center; }}
  #c-tag span {{ display: inline-block; padding: 14px 46px; border-radius: 60px; background: linear-gradient(90deg, #F5C96A, #E2A94B); color: #2a1a05; font-size: 50px; font-weight: 900; letter-spacing: 2px; }}
  #c-txt {{ position: absolute; top: 1270px; left: 0; right: 0; text-align: center; font-size: 46px; font-weight: 800; line-height: 1.5; }}
  #c-txt b {{ color: {PINK}; }}
  #still {{ position: absolute; inset: 0; background: #0d0d0d; }}
  #still img {{ position: absolute; left: 0; top: 285px; width: 1080px; height: 1350px; }}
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
<div id="card" class="clip" data-start="{CARD_T - .1:.2f}" data-duration="{TOTAL - CARD_T + .1:.2f}" data-track-index="2">
  <div class="ph"><img src="assets/photo.jpg"></div><div class="fade"></div>
  <div id="c-tag"><span>{title}</span></div>
  <div id="c-txt">龄姐姐的保养好物 🤍<br><b>留言「{n}号」</b>，我教你怎么用 👇</div>
  <div class="sig">青春逆龄～龄姐姐</div>
</div>
{f'<div id="still" class="clip" data-start="{STILL_T - .1:.2f}" data-duration="{TOTAL - STILL_T + .1:.2f}" data-track-index="3"><img src="assets/still.jpg"></div>' if still else ""}
<audio id="bed" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="11" data-automation='{json.dumps(bed)}'></audio>
{aud}{voice}</div>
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
