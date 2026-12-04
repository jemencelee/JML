"""6B 厚敷 2 小时实测：粉色大字封面（跟 3 号封面同一路线）1080x1920。
用法：python3 cover/make_cover_pop.py  → finals/6B厚敷-封面（粉色大字）.jpg
after-full.jpg = assets/talk.mp4 第 24.2 秒整帧；before.jpg = 第 1.0 秒（裁掉字幕）。
"""
import pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "finals" / "6B厚敷-封面（粉色大字）.jpg"
FONTS = (ROOT / "assets" / "fonts").as_uri()
PINK, DEEP = "#F2588F", "#C22D66"
SPARK = '<path d="M20 0 L24 16 L40 20 L24 24 L20 40 L16 24 L0 20 L16 16 Z" fill="{c}"/>'

def spark(x, y, s, c="#fff", o=1):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;opacity:{o};filter:drop-shadow(0 0 10px rgba(255,255,255,.9))" width="{s}" height="{s}" viewBox="0 0 40 40">{SPARK.format(c=c)}</svg>'

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: BrandSans; src: url({FONTS}/NotoSansSC-VF.ttf); font-weight: 100 900; }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: 1080px; height: 1920px; overflow: hidden; position: relative; font-family: BrandSans; background: #EDE6E2; }}
#photo {{ position: absolute; left: -27px; top: 250px; width: 1134px; height: 2016px; object-fit: cover; filter: saturate(1.06) brightness(1.04); }}
#tri {{ position: absolute; inset: 0; }}
.t {{ position: absolute; width: 100%; text-align: center; color: #fff; font-weight: 900; line-height: 1;
  text-shadow: 0 6px 0 {DEEP}, 0 12px 26px rgba(120,10,50,.35); }}
#t1 {{ top: 66px; font-size: 216px; letter-spacing: 4px; }}
#t2 {{ top: 318px; font-size: 128px; }}
#t3 {{ top: 474px; font-size: 92px; color: #FFF3B8; }}
#before {{ position: absolute; left: 34px; top: 1170px; width: 330px; height: 330px; border-radius: 50%;
  background: url(before.jpg) -78px -150px / 430px auto no-repeat; border: 10px solid #fff;
  box-shadow: 0 18px 40px rgba(90,20,50,.35); }}
.pill {{ position: absolute; height: 84px; padding: 0 36px; border-radius: 42px; display: flex; align-items: center;
  font-size: 46px; font-weight: 900; letter-spacing: 2px; box-shadow: 0 10px 24px rgba(90,20,50,.3); }}
#pb {{ left: 66px; top: 1462px; background: #fff; color: {DEEP}; }}
#pa {{ right: 40px; top: 1128px; background: linear-gradient(90deg, {PINK}, {DEEP}); color: #fff; }}
#ribbon {{ position: absolute; left: 0; top: 1640px; width: 100%; height: 200px;
  background: linear-gradient(90deg, {DEEP}, {PINK} 50%, {DEEP}); display: flex; align-items: center; justify-content: center;
  color: #fff; font-size: 96px; font-weight: 900; letter-spacing: 6px; text-shadow: 0 5px 0 rgba(120,10,50,.45); }}
#ribbon em {{ font-style: normal; color: #FFF3B8; }}
</style></head><body>
<img id="photo" src="after-full.jpg">
<svg id="tri" width="1080" height="1920" viewBox="0 0 1080 1920">
  <defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7679C"/><stop offset="1" stop-color="#E9407F"/></linearGradient></defs>
  <path d="M-220 0 H1300 L540 790 Z" fill="rgba(120,10,50,.22)" transform="translate(0 14)"/>
  <path d="M-220 0 H1300 L540 790 Z" fill="url(#g)"/>
</svg>
<div class="t" id="t1">6B厚敷</div>
<div class="t" id="t2">2 小时后</div>
<div class="t" id="t3">细致透亮！</div>
<div id="before"></div>
<div class="pill" id="pb">厚敷时</div>
<div id="ribbon">一推开&nbsp;<em>差好多</em></div>
{spark(560, 1030, 54)}{spark(330, 1080, 34)}{spark(700, 1300, 40)}{spark(80, 560, 46, "#FFF3B8")}{spark(950, 520, 58, "#FFF3B8")}
</body></html>"""

if __name__ == "__main__":
    (HERE / "cover-pop.html").write_text(HTML, encoding="utf-8")
    OUT.parent.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto((HERE / "cover-pop.html").as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT), type="jpeg", quality=92)
        b.close()
    print(OUT)
