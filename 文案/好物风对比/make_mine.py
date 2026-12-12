"""她自己的前后对比照（1080x1080）。用法：python3 make_mine.py <左右拼好的原图>  → 龄姐姐-前后对比.jpg"""
import sys, pathlib, re
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
CSS = re.search(r'CSS = f"""(.*?)"""', (HERE / "make.py").read_text(), re.S).group(1)
FONTS = (HERE.parent.parent / "reels/eye-cream-ad/assets/fonts").as_uri()
CSS = CSS.replace("{FONTS}", FONTS).replace("{{", "{").replace("}}", "}")
src = Image.open(sys.argv[1]).convert("RGB"); w, h = src.size
src.crop((0, 0, w // 2, h)).save(HERE / "_l.jpg", quality=95); src.crop((w // 2, 0, w, h)).save(HERE / "_r.jpg", quality=95)
body = f"""<div class="top"><div class="k">龄姐姐 · 我的保养日记</div>
<div class="h">以前的我，<b>保养都做错了</b> 😣</div></div>
<div class="row"><div class="p"><img src="{(HERE/'_l.jpg').as_uri()}" style="object-position:50% 40%"><div class="lab">以前</div></div>
<div class="p"><img src="{(HERE/'_r.jpg').as_uri()}" style="object-position:50% 45%"><div class="lab on">现在</div></div></div>
<div class="arrow">→</div>
<div class="foot">用对方法，<span>气色真的不一样</span> ✨</div>
<div style="position:absolute;left:0;right:0;bottom:8px;text-align:center;font-size:20px;color:#9A6B4F">个人使用经验，效果因人而异</div>"""
f = HERE / "_tmp.html"; f.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{body}</body>", encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1080})
    pg.goto(f.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(HERE / "龄姐姐-前后对比.jpg"), type="jpeg", quality=92); b.close()
for x in ("_tmp.html", "_l.jpg", "_r.jpg"): (HERE / x).unlink()
print("龄姐姐-前后对比.jpg")
