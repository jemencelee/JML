"""WhatsApp 新年祝福（1080x1920，可当限时动态或直接传给朋友）（1080x1350），沿用黑金风格。
用法：python3 make_newyear_wa.py [照片文件名] [object-position] [zoom] → 新年祝福-WhatsApp.jpg
"""
import sys, random
from playwright.sync_api import sync_playwright
from icons import icon
from make_images import CSS, PHOTOS, HERE

photo = sys.argv[1] if len(sys.argv) > 1 else "手放胸口.jpg"
pos = sys.argv[2] if len(sys.argv) > 2 else "50% 4%"
zoom = sys.argv[3] if len(sys.argv) > 3 else "1.0"
img = (PHOTOS / photo).as_uri()

random.seed(7)
def spot():  # 避开脸（x 300–880, y 100–640）
    while True:
        x, y = random.randint(60, 1010), random.randint(160, 1050)
        if not (300 < x < 880): return x, y
stars = "".join(
    f'<i style="left:{x}px;top:{y}px;'
    f'font-size:{random.choice([16,20,26,34])}px;opacity:{random.choice([.45,.6,.8])}">{random.choice("✦✧✦✧✨")}</i>'
    for x, y in (spot() for _ in range(22)))
cards = "".join(f'<div class="card">{icon(ic, 72)}<p>{t}</p></div>' for ic, t in [
    ("sun", "开开心心<br>每一天"), ("blossom", "越来越<br>美丽"), ("heart", "越来越<br>健康")])
EXTRA = """
.ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,40,28,.35),rgba(18,40,28,0) 40%)}
.snow i{position:absolute;color:#F2D39A;font-style:normal;text-shadow:0 0 10px rgba(242,211,154,.6)}
.tag{position:absolute;left:72px;top:68px;font-size:26px;font-weight:700;letter-spacing:6px;color:#E2B877}
.tag i{display:block;width:120px;height:5px;border-radius:3px;background:#E2B877;margin-top:16px}
.en{font-family:BrandSerif;font-size:40px;font-weight:600;letter-spacing:12px;color:#E2B877}
.hero.s{font-size:150px}
.cards{grid-template-columns:repeat(3,1fr)}
.card p{font-size:28px}
"""
HTML = f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}{EXTRA}</style></head><body>
<div class="ph"><img src="{img}" style="object-position:{pos};transform-origin:{pos};transform:scale({zoom})"></div>
<div class="shade"></div><div class="snow">{stars}</div><div class="frame"></div>
<div class="tag">龄姐姐 · 新年祝福<i></i></div>
<div class="txt"><div class="en">HAPPY NEW YEAR 2027</div><div class="hero s">新年快乐</div>
<div class="kicker" style="font-size:40px;margin-top:6px">新的一年，新的开始 ✨</div>
<div class="cards">{cards}</div>
<div class="cta">祝福你和家人，2027 一起越来越好 🎆</div>
<div class="foot"><span>HAPPY NEW YEAR</span><span class="sig">青春逆龄～龄姐姐</span></div></div>
</body></html>"""

if __name__ == "__main__":
    f = HERE / "_tmp.html"
    f.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(f.as_uri()); pg.wait_for_timeout(600)
        out = HERE / "新年祝福-WhatsApp.jpg"
        pg.screenshot(path=str(out), type="jpeg", quality=92)
        b.close()
    f.unlink()
    print(out.name)
