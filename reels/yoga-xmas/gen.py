#!/usr/bin/env python3
"""瑜伽姐妹圣诞短片（1080x1920, 30fps, 22.5 s）：python3 gen.py → index.html
五张照片放在金边相框里（3:4，不裁掉任何一位姐妹），上方是每张的一句话，
墨绿底 + 金色字 + 缓缓飘落的金色光点。切点落在音乐拍子上（0.51 + n 秒）。"""
import json, pathlib, random

ROOT = pathlib.Path(__file__).resolve().parent
W, H = 1080, 1920
CUTS = [0, 4.51, 8.51, 12.51, 16.51]
TOTAL = 22.5

SCENES = [  # (照片, 大字, 小字)
    ("p1", "圣诞快乐", "和瑜伽姐妹们一起过节"),
    ("p2", "一起撑住", "姐妹在，就有力量"),
    ("p3", "一起平衡", "站成最美的样子"),
    ("p4", "一起变好", "每一次练习，都算数"),
    ("p5", "谢谢有你", "圣诞快乐，新年更美"),
]

rnd = random.Random(1225)
DOTS = []
for i in range(34):
    DOTS.append(dict(x=rnd.uniform(40, 1040), y0=rnd.uniform(-200, 1700), r=rnd.choice([6, 8, 10, 12, 14]),
                     o=rnd.uniform(.35, .85), drift=rnd.uniform(-60, 60), fall=rnd.uniform(240, 520)))


def build():
    ends = CUTS[1:] + [TOTAL]
    photos = "\n".join(f'      <img id="{p}" class="ph" src="assets/{p}.jpg" alt="">' for p, _, _ in SCENES)
    texts = []
    for i, ((p, hero, sub), a, b) in enumerate(zip(SCENES, CUTS, ends)):
        texts.append(
            f'  <div id="t{i + 1}" class="clip lay" data-start="{a}" data-duration="{round(b - a, 2)}" data-track-index="3">'
            f'<div class="txt" id="t{i + 1}in"><div class="hero gold" id="t{i + 1}h">{hero}</div>'
            f'<div class="sub" id="t{i + 1}s">{sub}</div></div></div>')
    dots = "".join(f'<i id="d{i}" style="left:{d["x"]:.0f}px;top:{d["y0"]:.0f}px;width:{d["r"]}px;height:{d["r"]}px;opacity:{d["o"]:.2f}"></i>'
                   for i, d in enumerate(DOTS))

    tl = []

    def ft(sel, a, b, t):
        b = dict(b, immediateRender=False)
        tl.append(f'tl.fromTo("{sel}", {json.dumps(a)}, {json.dumps(b)}, {t});')

    # 照片：交叉淡入 0.6 s，每张慢慢推近
    for i, ((p, _, _), a, b) in enumerate(zip(SCENES, CUTS, ends)):
        if i > 0:
            ft(f"#{p}", {"opacity": 0}, {"opacity": 1, "duration": 0.6, "ease": "sine.inOut"}, round(a - 0.3, 2))
        ft(f"#{p}", {"scale": 1.08}, {"scale": 1.0, "duration": round(b - a + 0.6, 2), "ease": "sine.out"}, round(max(0, a - 0.3), 2))
    # 句子
    for i, (a, b) in enumerate(zip(CUTS, ends)):
        n = i + 1
        if i:
            ft(f"#t{n}h", {"y": 30, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.7, "ease": "power3.out"}, a + 0.05)
        ft(f"#t{n}h", {"backgroundPosition": "100% 0%"}, {"backgroundPosition": "0% 0%", "duration": 1.8, "ease": "sine.inOut"}, a + 0.2)
        if i:
            ft(f"#t{n}s", {"y": 16, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.6, "ease": "power2.out"}, a + 0.45)
        if n < len(SCENES):
            ft(f"#t{n}in", {"opacity": 1}, {"opacity": 0, "duration": 0.3, "ease": "power1.in"}, round(b - 0.35, 2))
    # 相框、光点
    ft("#card", {"scale": 0.97}, {"scale": 1, "duration": 1.2, "ease": "power3.out"}, 0)
    ft("#kick b", {"scaleX": 0}, {"scaleX": 1, "duration": 0.6, "ease": "power3.out"}, 0.2)
    for i, d in enumerate(DOTS):
        ft(f"#d{i}", {"y": 0, "x": 0}, {"y": d["fall"], "x": d["drift"], "duration": TOTAL, "ease": "none"}, 0)
    # 结尾：关注
    t_end = CUTS[-1] + 1.4
    ft("#follow", {"scale": 0.7, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.55, "ease": "back.out(1.8)"}, t_end)
    ft("#sig", {"opacity": 0}, {"opacity": 1, "duration": 0.6, "ease": "power1.out"}, t_end + 0.3)
    ft("#follow", {"scale": 1}, {"scale": 1.06, "duration": 0.35, "ease": "sine.inOut"}, t_end + 1.4)
    ft("#follow", {"scale": 1.06}, {"scale": 1, "duration": 0.35, "ease": "sine.inOut"}, t_end + 1.75)

    bed = {"version": 1, "lanes": [{"target": "volume", "points": [
        {"t": 0, "v": 0.85}, {"t": TOTAL - 1.6, "v": 0.85}, {"t": TOTAL, "v": 0}]}]}

    doc = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>瑜伽姐妹的圣诞节</title>
<style>
@font-face{{font-family:"BrandSerif";src:url(assets/fonts/NotoSerifSC-VF.ttf);font-weight:200 900}}
@font-face{{font-family:"BrandSans";src:url(assets/fonts/NotoSansSC-VF.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0C1712}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:"BrandSans";color:#FBF3E8;
  background:radial-gradient(ellipse at 50% 30%,#18342A 0%,#0F221A 55%,#0A140F 100%)}}
.lay{{position:absolute;inset:0}}
#dots i{{position:absolute;display:block;border-radius:50%;background:radial-gradient(circle,#FFF3D1 0%,#E2B877 45%,rgba(226,184,119,0) 72%)}}
#frame{{position:absolute;inset:30px;border:1.5px solid rgba(226,184,119,.5);border-radius:8px}}
#kick{{position:absolute;left:120px;top:270px;display:flex;align-items:center;gap:16px;font-size:34px;font-weight:700;letter-spacing:8px;color:#E2B877}}
#kick b{{display:inline-block;width:48px;height:3px;background:#E2B877;transform-origin:0 50%}}
#card{{position:absolute;left:120px;top:660px;width:840px;height:1120px;border-radius:22px;overflow:hidden;
  box-shadow:0 30px 70px rgba(0,0,0,.55);outline:3px solid rgba(226,184,119,.85);outline-offset:10px}}
.ph{{position:absolute;inset:0;width:840px;height:1120px;object-fit:cover;opacity:0;transform-origin:50% 45%}}
#p1{{opacity:1}}
.txt{{position:absolute;left:120px;top:320px;width:840px}}
.gold{{background-image:linear-gradient(100deg,#B98642 0%,#E2B877 30%,#FFF2D2 48%,#E2B877 66%,#B98642 100%);
  background-size:260% 100%;background-position:0% 0%;-webkit-background-clip:text;background-clip:text;color:transparent}}
.hero{{font-family:"BrandSerif";font-weight:900;font-size:104px;line-height:1.12;letter-spacing:8px;white-space:nowrap}}
.sub{{font-family:"BrandSerif";font-weight:600;font-size:44px;line-height:1.35;color:#F3E9DC;letter-spacing:3px;margin-top:4px;white-space:nowrap}}
#endrow{{position:absolute;left:120px;top:530px;width:840px;display:flex;align-items:center;gap:26px}}
#follow{{padding:14px 34px;border-radius:40px;background:linear-gradient(90deg,#E9C285,#D3A867);color:#1E1A0E;font-size:36px;font-weight:800;white-space:nowrap}}
#sig{{font-size:32px;color:rgba(246,235,221,.9);white-space:nowrap}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-width="{W}" data-height="{H}" data-start="0" data-duration="{TOTAL}">
  <div id="bg" class="clip lay" data-start="0" data-duration="{TOTAL}" data-track-index="0">
    <div id="dots">{dots}</div><div id="frame"></div>
    <div id="kick"><b></b>龄姐姐的瑜伽日常</div>
  </div>
  <div id="photos" class="clip lay" data-start="0" data-duration="{TOTAL}" data-track-index="1">
    <div id="card">
{photos}
    </div>
  </div>
{chr(10).join(texts)}
  <div id="end" class="clip lay" data-start="{CUTS[-1]}" data-duration="{round(TOTAL - CUTS[-1], 2)}" data-track-index="4">
    <div id="endrow"><div id="follow">关注我，一起变美</div><div id="sig">青春逆龄～龄姐姐</div></div>
  </div>
  <audio id="bed" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="10" data-automation='{json.dumps(bed)}'></audio>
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
    (ROOT / "index.html").write_text(doc, encoding="utf-8")
    print(ROOT / "index.html")


if __name__ == "__main__":
    build()
