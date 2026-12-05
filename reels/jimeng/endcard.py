"""End card for the Jimeng 4/5/6A clip: last frame in a card, headline above, comment + follow call below."""
import pathlib, subprocess
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
work = here / "work"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "9.7", "-i", str(here / "clips/src.mp4"), "-frames:v", "1",
                "-vf", "scale=-2:1920:flags=lanczos,crop=1080:1920", str(work / "last.png")], check=True)
INK, ROSE, GOLD = "#2B1E1A", "#D2457A", "#B8894D"
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body {{ margin:0; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Noto Sans CJK SC",sans-serif;
  background: linear-gradient(180deg,#FBF5F0 0%,#FBEFEF 55%,#F7E4E6 100%); }}
.bk {{ position:absolute; border-radius:50%; }}
.head {{ position:absolute; left:0; right:0; top:150px; text-align:center; }}
.chips {{ display:flex; justify-content:center; gap:22px; }}
.chip {{ font-family:"Noto Serif CJK SC",serif; font-weight:900; font-size:54px; color:#fff; padding:8px 34px; border-radius:60px;
  background:linear-gradient(135deg,#D9B77F,#B8894D 60%,#9C7440); box-shadow:0 8px 20px rgba(156,116,64,.3); }}
.plus {{ font-size:54px; font-weight:900; color:{GOLD}; align-self:center; }}
.line {{ margin-top:30px; font-family:"Noto Serif CJK SC",serif; font-weight:900; font-size:76px; color:{INK}; letter-spacing:4px; }}
.line .r {{ color:{ROSE}; }}
.en {{ margin-top:6px; font-size:36px; font-weight:500; color:#7A625B; letter-spacing:1px; }}
.card {{ position:absolute; left:{(1080-600)//2}px; top:500px; width:600px; height:860px; border-radius:36px; overflow:hidden;
  box-shadow:0 34px 80px rgba(140,70,85,.28),0 6px 18px rgba(140,70,85,.12); border:3px solid rgba(201,163,106,.8); }}
.card img {{ position:absolute; left:-240px; top:-475px; width:1080px; height:1920px; transform:scale(.78); transform-origin:50% 50%; }}
.cta {{ position:absolute; left:0; right:0; top:1410px; text-align:center; }}
.pills {{ display:flex; justify-content:center; gap:26px; }}
.pill {{ display:flex; align-items:center; gap:14px; padding:20px 40px; border-radius:70px; font-weight:900; font-size:50px; letter-spacing:2px; }}
.p1 {{ background:#fff; color:{INK}; border:3px solid {ROSE}; }}
.p1 b {{ color:{ROSE}; }}
.p2 {{ background:{ROSE}; color:#fff; box-shadow:0 10px 24px rgba(210,69,122,.35); }}
.cta .en {{ margin-top:22px; font-size:38px; }}
.sig {{ margin-top:14px; font-family:"Noto Serif CJK SC",serif; font-weight:700; font-size:36px; color:#94672E; letter-spacing:6px; }}
</style></head><body><div id="root">
<div class="bk" style="left:-160px;top:980px;width:620px;height:620px;background:radial-gradient(circle,rgba(242,184,200,.55),rgba(255,255,255,0) 70%)"></div>
<div class="bk" style="left:640px;top:1300px;width:560px;height:560px;background:radial-gradient(circle,rgba(241,221,180,.55),rgba(255,255,255,0) 70%)"></div>
<div class="bk" style="left:760px;top:-120px;width:420px;height:420px;background:radial-gradient(circle,rgba(241,221,180,.4),rgba(255,255,255,0) 70%)"></div>
<div class="head">
  <div class="chips"><div class="chip">6A</div><div class="plus">+</div><div class="chip">4号</div><div class="plus">+</div><div class="chip">5号</div></div>
  <div class="line">一起擦，<span class="r">才有感</span></div>
  <div class="en">Use them together to feel the difference</div>
</div>
<div class="card"><img src="last.png"></div>
<div class="cta">
  <div class="pills"><div class="pill p1">💬 留言<b>「6A」</b></div><div class="pill p2">＋ 关注我</div></div>
  <div class="en">Comment “6A” &amp; follow for more tips</div>
  <div class="sig">— 龄姐姐 · 一个一个回你 —</div>
</div>
</div></body></html>'''
(work / "endcard.html").write_text(html, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((work / "endcard.html").as_uri()); pg.wait_for_timeout(300)
    pg.screenshot(path=str(work / "endcard.png")); b.close()
