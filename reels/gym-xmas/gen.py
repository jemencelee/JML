#!/usr/bin/env python3
"""健身姐妹圣诞短片（1080x1920, 30fps, 24 s）：python3 gen.py → index.html
A 合照（封面，Merry Christmas）→ B 跳操片段（金边卡片，保留现场声音）→ C 合照 → D 合照 + 关注。
全程飘雪 + 顶上一串会闪的圣诞彩灯；切点白闪一下。"""
import json, math, pathlib, random

ROOT = pathlib.Path(__file__).resolve().parent
W, H = 1080, 1920
A, B, C, D, TOTAL = 0.0, 3.2, 16.6, 19.8, 24.0
CARD = dict(left=40, top=700, w=1000, h=562)

rnd = random.Random(2512)
SNOW = [dict(x=rnd.uniform(10, 1070), y0=rnd.uniform(-1900, 1900), r=rnd.choice([8, 10, 12, 14, 18, 22]),
             o=rnd.uniform(.45, .9), drift=rnd.uniform(-90, 90), fall=rnd.uniform(1700, 2300)) for _ in range(90)]


def garland():
    # 顶上两段下垂的灯串（二次贝塞尔），灯泡沿线摆放
    segs = [((0, 70), (270, 190), (540, 70)), ((540, 70), (810, 190), (1080, 70))]
    path = "M0 70 Q270 190 540 70 Q810 190 1080 70"
    cols = ["#E5383B", "#2EC27E", "#F2C14E", "#FFF4D6"]
    bulbs, k = [], 0
    for (p0, p1, p2) in segs:
        for t in [0.1, 0.27, 0.44, 0.61, 0.78, 0.95]:
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
            bulbs.append((x, y, cols[k % 4]))
            k += 1
    g = "".join(
        f'<g transform="translate({x:.1f},{y:.1f})"><rect x="-6" y="-4" width="12" height="10" rx="2" fill="#3B3A2E"/>'
        f'<ellipse id="b{i}" cx="0" cy="20" rx="11" ry="16" fill="{c}" style="filter:drop-shadow(0 0 10px {c})"/></g>'
        for i, (x, y, c) in enumerate(bulbs))
    svg = (f'<svg id="lights" width="{W}" height="260" viewBox="0 0 {W} 260" style="position:absolute;left:0;top:0;overflow:visible">'
           f'<path d="{path}" fill="none" stroke="#2D2B22" stroke-width="4"/>{g}</svg>')
    return svg, len(bulbs)


def build():
    lights, nb = garland()
    snow = "".join(f'<i id="sn{i}" style="left:{s["x"]:.0f}px;top:{s["y0"]:.0f}px;width:{s["r"]}px;height:{s["r"]}px;opacity:{s["o"]:.2f}"></i>'
                   for i, s in enumerate(SNOW))
    tl = []

    def ft(sel, a, b, t):
        b = dict(b, immediateRender=False)
        tl.append(f'tl.fromTo("{sel}", {json.dumps(a)}, {json.dumps(b)}, {round(t, 3)});')

    # 照片慢推
    for pid, a, b in (("pa", A, B), ("pc", C, D), ("pd", D, TOTAL)):
        ft(f"#{pid} img", {"scale": 1.08}, {"scale": 1.0, "duration": b - a, "ease": "sine.out"}, a)
    # 切点白闪
    for t in (B, C, D):
        ft("#flashin", {"opacity": 0.55}, {"opacity": 0, "duration": 0.28, "ease": "power2.out"}, t)
    # 雪
    for i, s in enumerate(SNOW):
        ft(f"#sn{i}", {"y": 0, "x": 0}, {"y": s["fall"], "x": s["drift"], "duration": TOTAL, "ease": "none"}, 0)
    # 彩灯：交错闪烁（有限次数）
    for i in range(nb):
        rep = int((TOTAL - 0.2) / 0.7) - 1
        ft(f"#b{i}", {"opacity": 1 if i % 2 else 0.35}, {"opacity": 0.35 if i % 2 else 1, "duration": 0.7, "ease": "sine.inOut",
                                                          "repeat": rep, "yoyo": True}, 0.05 * (i % 3))
    # A：标题（第 0 帧就清楚）
    ft("#mc", {"backgroundPosition": "100% 0%"}, {"backgroundPosition": "0% 0%", "duration": 2.0, "ease": "sine.inOut"}, 0.1)
    ft("#asub", {"opacity": 0.0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.6, "ease": "power2.out"}, 0.3)
    # B：卡片 + 字
    ft("#cardframe", {"scale": 0.96, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.5, "ease": "power3.out"}, B)
    ft("#bh", {"y": 30, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.7, "ease": "power3.out"}, B + 0.1)
    ft("#bh", {"backgroundPosition": "100% 0%"}, {"backgroundPosition": "0% 0%", "duration": 1.8, "ease": "sine.inOut"}, B + 0.3)
    ft("#bs", {"y": 16, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.6, "ease": "power2.out"}, B + 0.5)
    ft("#bmc", {"y": 20, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.8, "ease": "power2.out"}, B + 1.0)
    ft("#bmc", {"backgroundPosition": "100% 0%"}, {"backgroundPosition": "0% 0%", "duration": 2.0, "ease": "sine.inOut"}, B + 1.2)
    # C、D：字
    for sec, t in (("c", C), ("d", D)):
        ft(f"#{sec}h", {"y": 30, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.7, "ease": "power3.out"}, t + 0.1)
        ft(f"#{sec}h", {"backgroundPosition": "100% 0%"}, {"backgroundPosition": "0% 0%", "duration": 1.8, "ease": "sine.inOut"}, t + 0.3)
        ft(f"#{sec}s", {"y": 16, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.6, "ease": "power2.out"}, t + 0.5)
    ft("#follow", {"scale": 0.7, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.55, "ease": "back.out(1.8)"}, D + 1.1)
    ft("#sig", {"opacity": 0}, {"opacity": 1, "duration": 0.6, "ease": "power1.out"}, D + 1.4)
    ft("#follow", {"scale": 1}, {"scale": 1.06, "duration": 0.35, "ease": "sine.inOut"}, D + 2.4)
    ft("#follow", {"scale": 1.06}, {"scale": 1, "duration": 0.35, "ease": "sine.inOut"}, D + 2.75)

    def photo(pid, src, a, b):
        return (f'  <div id="{pid}" class="clip lay" data-start="{a}" data-duration="{round(b - a, 2)}" data-track-index="0">'
                f'<img class="ph" src="assets/{src}" alt=""><div class="topshade"></div><div class="botshade"></div></div>')

    doc = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>健身姐妹的圣诞节</title>
<style>
@font-face{{font-family:"BrandSerif";src:url(assets/fonts/NotoSerifSC-VF.ttf);font-weight:200 900}}
@font-face{{font-family:"BrandSans";src:url(assets/fonts/NotoSansSC-VF.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0C1712}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:"BrandSans";color:#FBF3E8;background:#0C1712}}
.lay{{position:absolute;inset:0}}
.ph{{position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover;transform-origin:50% 40%}}
.topshade{{position:absolute;left:0;top:0;width:{W}px;height:760px;
  background:linear-gradient(to bottom,rgba(10,26,18,.94) 0%,rgba(10,26,18,.78) 45%,rgba(10,26,18,0) 100%)}}
.botshade{{position:absolute;left:0;top:1560px;width:{W}px;height:360px;background:linear-gradient(to bottom,rgba(10,26,18,0),rgba(10,26,18,.7))}}
#green{{background:radial-gradient(ellipse at 50% 45%,#1B3B2E 0%,#10261C 55%,#0A160F 100%)}}
#cardframe{{position:absolute;left:{CARD['left'] - 12}px;top:{CARD['top'] - 12}px;width:{CARD['w'] + 24}px;height:{CARD['h'] + 24}px;
  border:3px solid rgba(226,184,119,.9);border-radius:28px;box-shadow:0 30px 70px rgba(0,0,0,.55)}}
#dance{{position:absolute;left:{CARD['left']}px;top:{CARD['top']}px;width:{CARD['w']}px;height:{CARD['h']}px;object-fit:cover;border-radius:18px}}
#snow i{{position:absolute;display:block;border-radius:50%;background:radial-gradient(circle,#FFFFFF 0%,rgba(255,255,255,.85) 40%,rgba(255,255,255,0) 72%)}}
#flashin{{position:absolute;inset:0;background:#FFF8EC;opacity:0}}
.gold{{background-image:linear-gradient(100deg,#B98642 0%,#E2B877 30%,#FFF2D2 48%,#E2B877 66%,#B98642 100%);
  background-size:260% 100%;background-position:0% 0%;-webkit-background-clip:text;background-clip:text;color:transparent}}
.mc{{font-family:"Playfair Display";font-style:italic;font-weight:700;white-space:nowrap;letter-spacing:1px}}
#mc{{position:absolute;left:0;width:{W}px;top:262px;text-align:center;font-size:104px;line-height:1.1}}
#asub{{position:absolute;left:0;width:{W}px;top:400px;text-align:center;font-family:"BrandSerif";font-weight:700;font-size:50px;letter-spacing:6px;color:#FBF3E8;
  text-shadow:0 3px 14px rgba(0,0,0,.5)}}
.blk{{position:absolute;left:120px;top:250px;width:840px}}
.hero{{font-family:"BrandSerif";font-weight:900;font-size:92px;line-height:1.12;letter-spacing:8px;white-space:nowrap}}
.sub{{font-family:"BrandSerif";font-weight:600;font-size:46px;line-height:1.35;color:#F3E9DC;letter-spacing:3px;margin-top:4px;white-space:nowrap;
  text-shadow:0 3px 12px rgba(0,0,0,.5)}}
#bmc{{position:absolute;left:0;width:{W}px;top:{CARD['top'] + CARD['h'] + 44}px;text-align:center;font-size:84px;line-height:1.1}}
#endrow{{display:flex;align-items:center;gap:26px;margin-top:16px}}
#follow{{padding:14px 34px;border-radius:40px;background:linear-gradient(90deg,#E9C285,#D3A867);color:#1E1A0E;font-size:36px;font-weight:800;white-space:nowrap}}
#sig{{font-size:32px;color:#FBF3E8;white-space:nowrap;padding:8px 18px;border-radius:30px;background:rgba(10,26,18,.72)}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-width="{W}" data-height="{H}" data-start="0" data-duration="{TOTAL}">
{photo("pa", "p2.jpg", A, B)}
  <div id="green" class="clip lay" data-start="{B}" data-duration="{round(C - B, 2)}" data-track-index="0"><div id="cardframe"></div></div>
  <video id="dance" class="clip" src="assets/dance.mp4" data-start="{B}" data-duration="{round(C - B, 2)}" data-media-start="0"
    data-track-index="1" data-has-audio="true" data-volume="0.9" playsinline></video>
{photo("pc", "p1.jpg", C, D)}
{photo("pd", "p3.jpg", D, TOTAL)}

  <div id="ta" class="clip lay" data-start="{A}" data-duration="{B}" data-track-index="3">
    <div id="mc" class="mc gold">Merry Christmas</div><div id="asub">健身姐妹，圣诞快乐</div></div>
  <div id="tb" class="clip lay" data-start="{B}" data-duration="{round(C - B, 2)}" data-track-index="3">
    <div class="blk"><div class="hero gold" id="bh">一起动起来</div><div class="sub" id="bs">健身姐妹的圣诞派对</div></div>
    <div id="bmc" class="mc gold">Merry Christmas</div></div>
  <div id="tc" class="clip lay" data-start="{C}" data-duration="{round(D - C, 2)}" data-track-index="3">
    <div class="blk"><div class="hero gold" id="ch">谢谢有你们</div><div class="sub" id="cs">一起流汗，一起笑</div></div></div>
  <div id="td" class="clip lay" data-start="{D}" data-duration="{round(TOTAL - D, 2)}" data-track-index="3">
    <div class="blk"><div class="hero gold" id="dh">圣诞快乐</div><div class="sub" id="ds">新的一年，一起更强壮</div>
    <div id="endrow"><div id="follow">关注我，一起逆龄</div><div id="sig">青春逆龄～龄姐姐</div></div></div></div>

  <div id="fx" class="clip lay" data-start="0" data-duration="{TOTAL}" data-track-index="4">
    <div id="snow">{snow}</div>{lights}<div id="flashin"></div></div>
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
