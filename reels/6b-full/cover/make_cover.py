"""6B 厚敷 2 小时实测：Reel 封面 1080x1920（前后对比）。
用法：python3 cover/make_cover.py  → finals/6B厚敷-封面.jpg
before.jpg / after.jpg 由 assets/talk.mp4 第 1.0 秒、第 24.2 秒截取（裁掉底部字幕）。
"""
import pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "finals" / "6B厚敷-封面.jpg"
FONTS = (ROOT / "assets" / "fonts").as_uri()
INK, ROSE, GOLD = "#2B1E1A", "#D2457A", "#B8894D"

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: BrandSans; src: url({FONTS}/NotoSansSC-VF.ttf); font-weight: 100 900; }}
@font-face {{ font-family: BrandSerif; src: url({FONTS}/NotoSerifSC-VF.ttf); font-weight: 200 900; }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: 1080px; height: 1920px; overflow: hidden; position: relative; font-family: BrandSans;
  background: linear-gradient(180deg, #FBF5F0 0%, #FBEFEF 55%, #F7E4E6 100%); }}
.glow {{ position: absolute; border-radius: 50%; filter: blur(60px); }}
.brand {{ position: absolute; top: 236px; width: 100%; text-align: center; color: {GOLD};
  font-size: 34px; font-weight: 600; letter-spacing: 10px; }}
.brand b {{ display: inline-block; width: 70px; height: 2px; background: {GOLD}; vertical-align: middle; margin: 0 22px; opacity: .7; }}
h1 {{ position: absolute; top: 300px; width: 100%; text-align: center; font-family: BrandSerif; font-weight: 900;
  font-size: 170px; line-height: 1.05; color: {INK}; }}
h2 {{ position: absolute; top: 490px; width: 100%; text-align: center; font-family: BrandSerif; font-weight: 900;
  font-size: 128px; line-height: 1.05;
  background: linear-gradient(180deg, #E0578C, #B8325F); -webkit-background-clip: text; color: transparent; }}
.card {{ position: absolute; top: 680px; width: 452px; height: 700px; border-radius: 34px; overflow: hidden;
  background-size: cover; border: 6px solid #fff;
  box-shadow: 0 30px 70px rgba(140,70,85,.28), 0 0 0 2px rgba(201,163,106,.55); }}
.l {{ left: 70px; background-image: url(before.jpg); background-position: 50% 30%; }}
.r {{ right: 70px; background-image: url(after.jpg); background-position: 64% 30%; }}
.pill {{ position: absolute; top: 640px; height: 76px; padding: 0 34px; border-radius: 38px; display: flex; align-items: center;
  font-size: 40px; font-weight: 800; letter-spacing: 3px; z-index: 2; }}
.pl {{ left: 110px; background: #fff; color: {INK}; box-shadow: 0 8px 20px rgba(140,70,85,.18); }}
.pr {{ right: 110px; background: linear-gradient(90deg, #E0578C, #C23A69); color: #fff; box-shadow: 0 8px 20px rgba(194,58,105,.35); }}
.arrow {{ position: absolute; left: 470px; top: 960px; width: 140px; height: 140px; border-radius: 50%; z-index: 3;
  background: #fff; box-shadow: 0 12px 30px rgba(140,70,85,.3), 0 0 0 3px {GOLD}; display: flex; align-items: center; justify-content: center; }}
.result {{ position: absolute; top: 1418px; width: 100%; text-align: center; font-family: BrandSerif; font-weight: 900;
  font-size: 92px; color: {INK}; }}
.result em {{ font-style: normal; color: {ROSE}; }}
.bar {{ position: absolute; top: 1560px; left: 190px; width: 700px; height: 86px; border-radius: 43px;
  background: linear-gradient(90deg, #7E5C30, #9C7440 50%, #7E5C30); color: #fff; font-family: BrandSerif;
  font-size: 38px; font-weight: 700; letter-spacing: 6px; display: flex; align-items: center; justify-content: center; gap: 22px; }}
.bar i {{ width: 9px; height: 9px; border-radius: 50%; background: #fff; display: inline-block; }}
.spark {{ position: absolute; }}
</style></head><body>
<div class="glow" style="left:-140px;top:120px;width:460px;height:460px;background:#F6C9D6;opacity:.55"></div>
<div class="glow" style="right:-160px;top:1300px;width:520px;height:520px;background:#F3D9B8;opacity:.6"></div>
<div class="brand"><b></b>前后对比<b></b></div>
<h1>6B 厚敷</h1>
<h2>2 小时实测</h2>
<div class="card l"></div><div class="card r"></div>
<div class="pill pl">厚敷时</div><div class="pill pr">2 小时后 ✦</div>
<div class="arrow"><svg width="78" height="78" viewBox="0 0 80 80"><path d="M14 40 H62 M44 20 L64 40 L44 60" fill="none"
  stroke="{ROSE}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div class="result">推开后 <em>细致透亮</em></div>
<div class="bar">青春逆龄 <i></i> 龄姐姐</div>
<svg class="spark" style="left:110px;top:330px" width="56" height="56" viewBox="0 0 40 40"><path d="M20 0 L24 16 L40 20 L24 24 L20 40 L16 24 L0 20 L16 16 Z" fill="{GOLD}"/></svg>
<svg class="spark" style="left:930px;top:300px" width="40" height="40" viewBox="0 0 40 40"><path d="M20 0 L24 16 L40 20 L24 24 L20 40 L16 24 L0 20 L16 16 Z" fill="{GOLD}"/></svg>
<svg class="spark" style="left:940px;top:560px" width="64" height="64" viewBox="0 0 40 40"><path d="M20 0 L24 16 L40 20 L24 24 L20 40 L16 24 L0 20 L16 16 Z" fill="#E7A9BD"/></svg>
</body></html>"""

if __name__ == "__main__":
    (HERE / "cover.html").write_text(HTML, encoding="utf-8")
    OUT.parent.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto((HERE / "cover.html").as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT), type="jpeg", quality=92)
        b.close()
    print(OUT)
