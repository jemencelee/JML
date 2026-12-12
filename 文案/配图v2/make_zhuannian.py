"""「从高维看世界，转念就是出路」配图（1080x1350），沿用 7 天挑战的黑金风格。
用法：python3 make_zhuannian.py [照片文件名]  → 转念-从高维看世界.jpg
"""
import sys, pathlib
from playwright.sync_api import sync_playwright
from icons import icon
from make_images import CSS, PHOTOS, HERE

photo = sys.argv[1] if len(sys.argv) > 1 else "站姿-黑旗袍.jpg"
pos = sys.argv[2] if len(sys.argv) > 2 else "50% 4%"
zoom = sys.argv[3] if len(sys.argv) > 3 else "1.25"
img = (PHOTOS / photo).as_uri()
cards = "".join(f'<div class="card">{icon(ic, 84)}<p style="font-size:31px">{t}</p></div>' for ic, t in [
    ("compass", "把视角拉高<br>问题就变小"), ("spark", "念头一转<br>路就出来了")])
EXTRA = """
.tag{position:absolute;left:72px;top:68px;font-size:26px;font-weight:700;letter-spacing:6px;color:#E2B877}
.tag i{display:block;width:120px;height:5px;border-radius:3px;background:#E2B877;margin-top:16px}
.hero.s{font-size:132px}
.q{margin-top:22px;font-family:BrandSerif;font-size:34px;font-weight:700;line-height:1.5;color:#F3E9DC;
  border-left:5px solid #E2B877;padding-left:22px}
"""
HTML = f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}{EXTRA}</style></head><body>
<div class="ph"><img src="{img}" style="object-position:{pos};transform-origin:{pos};transform:scale({zoom})"></div>
<div class="shade"></div><div class="frame"></div>
<div class="tag">龄姐姐 · 成长小语<i></i></div>
<div class="txt"><div class="kicker">从高维看世界</div><div class="hero s">转念就是出路</div>
<div class="cards" style="grid-template-columns:repeat(2,1fr)">{cards}</div>
<div class="q">遇到烦心事，先问自己一句：<br>「一年后的我来看，这件事还重要吗？」</div>
<div class="cta">你最近有什么事，是转个念就放下了的？留言告诉我 👇</div>
<div class="foot"><span>#转念 #女性成长</span><span class="sig">青春逆龄～龄姐姐</span></div></div>
</body></html>"""

if __name__ == "__main__":
    f = HERE / "_tmp.html"
    f.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto(f.as_uri()); pg.wait_for_timeout(500)
        out = HERE / "转念-从高维看世界.jpg"
        pg.screenshot(path=str(out), type="jpeg", quality=92)
        b.close()
    f.unlink()
    print(out.name)
