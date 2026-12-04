#!/usr/bin/env python3
"""优雅 7 天挑战短视频（1080x1920, 30fps, 13 s）。
用法：python3 gen.py 1   → 生成 day1/index.html 并准备 day1/assets/
画面：照片慢推 + 大字主题（第 0 帧就在画面上）→ 两三张插图卡片 → 留言选择题 → 明天预告 + 关注。
文字都在竖屏安全区内（y 288–1248, x 120–888）。"""
import html, json, re, shutil, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent.parent
sys.path.insert(0, str(REPO / "文案/配图v2"))
from icons import _P  # noqa: E402
from make_images import DAYS  # noqa: E402

LIB = pathlib.Path.home() / ".claude/skills/ghost-editor/library"
FONTS = REPO / "reels/eye-cream-ad/assets/fonts"

# 视频专用：留言题目拆成选项，明天预告拆成两行
VIDEO = {
    1: dict(q="你最想先提升哪一个？", opts=["A 气色", "B 底气", "C 经济独立"], hint="留言 A、B 或 C 告诉我",
            tmr="活成自己的光"),
    2: dict(q="你是哪一种？", opts=["A 一直靠自己", "B 学着靠自己"], hint="留言 A 或 B 告诉我", tmr="早上 5 分钟"),
    3: dict(q="起床第一件事？", opts=["A 先看手机", "B 先照顾自己"], hint="留言 A 或 B 告诉我", tmr="喂养自己的脑袋"),
    4: dict(q="你喜欢哪一种？", opts=["A 看书", "B 听分享"], hint="留言 A 或 B 告诉我", tmr="睡前 3 分钟"),
    5: dict(q="今天做得最好的事？", opts=["三个字也可以"], hint="留言告诉我，我为你鼓掌", tmr="说话，慢一点"),
    6: dict(q="你最常说哪一句？", opts=["A 随便", "B 都可以", "C 我想要"], hint="留言 A、B 或 C 告诉我", tmr="挑战最后一天"),
    7: dict(q="坚持到最后的你", opts=["留言「完成」"], hint="明天送你一张完成卡", tmr="挑战完成卡"),
}

W, H, TOTAL = 1080, 1920, 13.0


def draw_icon(name, size):
    body = re.sub(r"<(path|circle|ellipse|rect)\b", r'<\1 pathLength="1"', _P[name])
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 64 64" fill="none" stroke="currentColor" '
            f'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


def build(n):
    d = next(x for x in DAYS if x["n"] == n)
    v = VIDEO[n]
    out = ROOT / f"day{n}"
    (out / "assets/fonts").mkdir(parents=True, exist_ok=True)
    (out / "assets/sfx").mkdir(parents=True, exist_ok=True)
    shutil.copy(REPO / "文案/照片" / d["photo"], out / "assets/photo.jpg")
    for f in ("NotoSerifSC-VF.ttf", "NotoSansSC-VF.ttf"):
        shutil.copy(FONTS / f, out / "assets/fonts" / f)
    shutil.copy(LIB / "music/a-new-life.mp3", out / "assets/music.mp3")
    for s in ("whoosh-1", "pop-1", "ding-1", "cc0-swell-short"):
        shutil.copy(LIB / f"sfx/{s}.wav", out / f"assets/sfx/{s}.wav")

    T_CARDS, T_ASK, T_END = 1.5, 5.0, 9.4
    pts = d["points"]
    cols = len(pts)
    isz = 84 if cols == 2 else (80 if cols == 3 else 66)
    tsz = 38 if cols == 2 else (32 if cols == 3 else 28)
    cards = "".join(f'<div class="card" id="c{i}">{draw_icon(ic, isz)}<p style="font-size:{tsz}px">{t}</p></div>'
                    for i, (ic, t) in enumerate(pts))
    chips = "".join(f'<div class="chip" id="o{i}">{html.escape(o)}</div>' for i, o in enumerate(v["opts"]))
    dots = "".join(f'<i class="{"on" if i <= n else ""}"></i>' for i in range(1, 8))
    nxt = (f"明天 · 第 {n + 1} 天" if n < 7 else "明天")

    tl = []

    def ft(sel, a, b, t):
        b = dict(b, immediateRender=False)
        tl.append(f'tl.fromTo("{sel}", {json.dumps(a)}, {json.dumps(b)}, {t});')

    # 背景慢推 + 主题字（第 0 帧就清楚可读）
    ft("#photo", {"scale": 1.1}, {"scale": 1.0, "duration": TOTAL, "ease": "sine.out"}, 0)
    ft("#hero", {"scale": 1.07, "transformOrigin": "0% 100%"}, {"scale": 1, "duration": 1.4, "ease": "power3.out"}, 0)
    ft("#hero", {"backgroundPosition": "100% 0%"}, {"backgroundPosition": "0% 0%", "duration": 1.6, "ease": "sine.inOut"}, 0.25)
    ft("#rule", {"scaleX": 0}, {"scaleX": 1, "duration": 0.7, "ease": "power3.out"}, 0.6)
    ft("#dots i.on", {"scaleX": 0}, {"scaleX": 1, "duration": 0.35, "ease": "power2.out", "stagger": 0.08}, 0.3)
    # 插图卡片
    for i in range(cols):
        t = T_CARDS + 0.1 + i * 0.55
        ft(f"#c{i}", {"y": 70, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.7, "ease": "power3.out"}, t)
        ft(f"#c{i} .ic *", {"strokeDashoffset": 1}, {"strokeDashoffset": 0, "duration": 1.1, "ease": "power2.inOut", "stagger": 0.06}, t + 0.15)
        ft(f"#c{i} p", {"y": 16, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "power2.out"}, t + 0.45)
    ft(".card", {"y": 0, "opacity": 1}, {"y": -40, "opacity": 0, "duration": 0.4, "ease": "power2.in", "stagger": 0.06}, T_ASK - 0.55)
    # 留言选择题
    ft("#q", {"y": 40, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.6, "ease": "power3.out"}, T_ASK)
    for i in range(len(v["opts"])):
        ft(f"#o{i}", {"scale": 0.6, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.45, "ease": "back.out(2)"}, T_ASK + 0.5 + i * 0.4)
    t_hint = T_ASK + 0.6 + len(v["opts"]) * 0.4
    ft("#hint", {"y": 20, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "power2.out"}, t_hint)
    ft("#ask-in", {"y": 0, "opacity": 1}, {"y": -40, "opacity": 0, "duration": 0.4, "ease": "power2.in"}, T_END - 0.45)
    # 明天预告 + 关注
    ft("#nx", {"y": 30, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "power3.out"}, T_END)
    ft("#tmr", {"y": 40, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.7, "ease": "power3.out"}, T_END + 0.25)
    ft("#follow", {"scale": 0.7, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.55, "ease": "back.out(1.8)"}, T_END + 0.8)
    ft("#follow", {"scale": 1}, {"scale": 1.06, "duration": 0.35, "ease": "sine.inOut"}, T_END + 1.9)
    ft("#follow", {"scale": 1.06}, {"scale": 1, "duration": 0.35, "ease": "sine.inOut"}, T_END + 2.25)
    ft("#sig", {"opacity": 0}, {"opacity": 1, "duration": 0.6, "ease": "power1.out"}, T_END + 1.2)

    sfx = [("cc0-swell-short", 0.0, 0.25, 1.5)]
    sfx += [("whoosh-1", T_CARDS + 0.05 + i * 0.55, 0.14, 0.9) for i in range(cols)]
    sfx += [("pop-1", T_ASK + 0.52 + i * 0.4, 0.16, 0.22) for i in range(len(v["opts"]))]
    sfx += [("ding-1", T_END + 0.82, 0.14, 0.885)]
    sfx_html = "\n".join(
        f'<audio id="sfx{i}" src="assets/sfx/{s}.wav" data-start="{round(t, 3)}" data-duration="{dur}" '
        f'data-track-index="{20 + i % 4}" data-volume="{vol}"></audio>' for i, (s, t, vol, dur) in enumerate(sfx))
    bed = {"version": 1, "lanes": [{"target": "volume", "points": [
        {"t": 0, "v": 0}, {"t": 0.4, "v": 0.75}, {"t": TOTAL - 1.2, "v": 0.75}, {"t": TOTAL, "v": 0}]}]}

    doc = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>优雅 7 天挑战 第 {n} 天</title>
<style>
@font-face{{font-family:"BrandSerif";src:url(assets/fonts/NotoSerifSC-VF.ttf);font-weight:200 900}}
@font-face{{font-family:"BrandSans";src:url(assets/fonts/NotoSansSC-VF.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#14120A}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:"BrandSans";color:#FBF3E8}}
.full{{position:absolute;inset:0}}
#photo{{position:absolute;left:0;top:0;width:1080px;height:1440px;object-fit:cover;object-position:{d['pos']};transform-origin:50% 25%}}
#shade{{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(20,18,8,.55) 0%,rgba(20,18,8,0) 13%,
  rgba(20,18,8,0) 30%,rgba(14,12,6,.8) 42%,rgba(10,9,5,.95) 56%,rgba(10,9,5,.97) 100%)}}
#frame{{position:absolute;inset:30px;border:1.5px solid rgba(226,184,119,.45);border-radius:8px}}
.brand{{position:absolute;left:120px;top:568px;font-size:30px;font-weight:700;letter-spacing:8px;color:#E2B877}}
#dots{{position:absolute;left:120px;top:618px;display:flex;gap:9px}}
#dots i{{display:block;width:44px;height:6px;border-radius:3px;background:rgba(246,235,221,.3);transform-origin:0 50%}}
#dots i.on{{background:#E2B877}}
.day{{position:absolute;right:192px;top:544px;text-align:right;font-family:"BrandSerif"}}
.day .en{{font-family:"BrandSans";font-size:28px;letter-spacing:8px;color:#E2B877;font-weight:600}}
.day .num{{font-size:76px;font-weight:800;line-height:1;color:#FBF3E8}}
.day .num small{{font-size:32px;color:rgba(246,235,221,.75);font-weight:600}}
.title{{position:absolute;left:120px;width:740px;top:668px}}
.kicker{{font-family:"BrandSerif";font-weight:700;font-size:54px;letter-spacing:3px;color:#F3E9DC}}
#hero{{font-family:"BrandSerif";font-weight:900;font-size:166px;line-height:1.12;letter-spacing:4px;white-space:nowrap;
  background-image:linear-gradient(100deg,#B98642 0%,#E2B877 30%,#FFF2D2 48%,#E2B877 66%,#B98642 100%);background-size:260% 100%;
  background-position:0% 0%;-webkit-background-clip:text;background-clip:text;color:transparent}}
#rule{{width:120px;height:5px;background:#E2B877;margin-top:10px;transform-origin:0 50%}}
.band{{position:absolute;left:120px;width:740px;top:960px;height:214px}}
.cards{{display:grid;grid-template-columns:repeat({cols},1fr);gap:20px;height:100%}}
.card{{border:1.5px solid rgba(226,184,119,.55);border-radius:24px;background:rgba(28,25,14,.7);
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center}}
.card .ic{{color:#E9C285}}
.card .ic *{{stroke-dasharray:1 1}}
.card p{{font-weight:700;line-height:1.3;color:#FBF3E8}}
#ask-in{{display:flex;flex-direction:column;gap:22px}}
#q{{font-family:"BrandSerif";font-weight:800;font-size:58px;color:#FBF3E8}}
.chips{{display:flex;gap:16px;flex-wrap:wrap}}
.chip{{padding:14px 30px;border-radius:40px;background:linear-gradient(90deg,#E9C285,#D3A867);color:#1E1A0E;font-size:40px;font-weight:800}}
#hint{{font-size:34px;font-weight:600;color:#E9C285}}
.end-in{{display:flex;flex-direction:column;gap:6px}}
#nx{{font-size:34px;font-weight:700;letter-spacing:4px;color:#E2B877}}
#tmr{{font-family:"BrandSerif";font-weight:800;font-size:76px;color:#FBF3E8;line-height:1.2}}
.row{{display:flex;align-items:center;gap:26px;margin-top:14px}}
#follow{{padding:14px 34px;border-radius:40px;background:linear-gradient(90deg,#E9C285,#D3A867);color:#1E1A0E;font-size:36px;font-weight:800}}
#sig{{font-size:30px;color:rgba(246,235,221,.85)}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-width="{W}" data-height="{H}" data-start="0" data-duration="{TOTAL}">
  <div id="bg" class="clip full" data-start="0" data-duration="{TOTAL}" data-track-index="0">
    <img id="photo" src="assets/photo.jpg" alt=""><div id="shade"></div><div id="frame"></div>
  </div>
  <div id="head" class="clip full" data-start="0" data-duration="{TOTAL}" data-track-index="1">
    <div class="brand">优雅 7 天挑战</div><div id="dots">{dots}</div>
    <div class="day" id="daynum"><div class="en">DAY</div><div class="num">{n:02d}<small> / 07</small></div></div>
  </div>
  <div id="title" class="clip title" data-start="0" data-duration="{TOTAL}" data-track-index="2">
    <div class="kicker">{html.escape(d['kicker'])}</div><div id="hero">{html.escape(d['hero'])}</div><div id="rule"></div>
  </div>
  <div id="cards" class="clip band" data-start="{T_CARDS}" data-duration="{round(T_ASK - T_CARDS, 3)}" data-track-index="3">
    <div class="cards">{cards}</div>
  </div>
  <div id="ask" class="clip band" data-start="{T_ASK}" data-duration="{round(T_END - T_ASK, 3)}" data-track-index="3">
    <div id="ask-in"><div id="q">{html.escape(v['q'])}</div><div class="chips">{chips}</div><div id="hint">{html.escape(v['hint'])}</div></div>
  </div>
  <div id="end" class="clip band" data-start="{T_END}" data-duration="{round(TOTAL - T_END, 3)}" data-track-index="3">
    <div class="end-in"><div id="nx">{nxt}</div><div id="tmr">{html.escape(v['tmr'])}</div>
    <div class="row"><div id="follow">关注我，别错过</div><div id="sig">青春逆龄～龄姐姐</div></div></div>
  </div>
  <audio id="bed" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="10" data-automation='{json.dumps(bed)}'></audio>
  {sfx_html}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{paused: true}});
  {chr(10).join('  ' + x for x in tl)}
  window.__timelines["main"] = tl;
</script>
</body></html>
"""
    (out / "index.html").write_text(doc, encoding="utf-8")
    print(out / "index.html")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["1"]:
        build(int(a))
