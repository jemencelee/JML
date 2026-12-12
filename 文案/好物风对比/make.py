"""好物风对比图（1080x1080）：6B 厚敷前后、3 号眼霜正确用法。用法：python3 make.py"""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parent.parent / "reels/eye-cream-ad/assets/fonts").as_uri()
CSS = f"""
@font-face{{font-family:S;src:url('{FONTS}/NotoSerifSC-VF.ttf');font-weight:200 900}}
@font-face{{font-family:N;src:url('{FONTS}/NotoSansSC-VF.ttf');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1080px;overflow:hidden;background:#FBF6EF;font-family:N;color:#2A1D18}}
.top{{height:250px;padding:44px 60px 0;text-align:center}}
.k{{font-size:34px;font-weight:600;color:#9A6B4F;letter-spacing:2px}}
.h{{font-family:S;font-weight:900;font-size:66px;line-height:1.2;margin-top:10px}}
.h b{{color:#C2526F}}
.row{{position:absolute;left:40px;right:40px;top:250px;bottom:118px;display:flex;gap:16px}}
.p{{flex:1;position:relative;border-radius:22px;overflow:hidden;box-shadow:0 10px 26px rgba(60,30,20,.18)}}
.p img{{width:100%;height:100%;object-fit:cover}}
.lab{{position:absolute;left:16px;top:16px;padding:10px 22px;border-radius:30px;font-size:32px;font-weight:800;
  background:rgba(255,255,255,.92);color:#2A1D18}}
.lab.on{{background:#C2526F;color:#fff}}
.lab small{{font-size:24px;font-weight:600;opacity:.8;margin-left:6px}}
.foot{{position:absolute;left:0;right:0;bottom:36px;text-align:center;font-size:34px;font-weight:700;color:#5A3A2C}}
.foot span{{color:#C2526F}}
.sig{{position:absolute;right:56px;bottom:40px;font-size:24px;color:#9A6B4F;font-weight:600}}
.arrow{{position:absolute;left:50%;top:50%;margin:-34px 0 0 -34px;width:68px;height:68px;border-radius:50%;background:#C2526F;
  color:#fff;font-size:40px;font-weight:900;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(0,0,0,.25)}}
"""
def img(n): return (HERE / n).as_uri()
PAGES = {
 "6B-厚敷前后对比.jpg": f"""<div class="top"><div class="k">6B 厚敷 · 2 小时实测</div>
  <div class="h">原来我一直<b>保养错了</b> 😣</div></div>
  <div class="row"><div class="p"><img src="{img('6b-before.jpg')}" style="object-position:50% 30%"><div class="lab">厚敷时</div></div>
  <div class="p"><img src="{img('6b-after.jpg')}" style="object-position:50% 30%"><div class="lab on">2 小时后 · 推开</div></div></div>
  <div class="arrow">→</div>
  <div class="foot">厚厚一层 → 等 2 小时 → <span>轻轻推开</span></div>""",
 "3号-眼霜正确用法.jpg": f"""<div class="top"><div class="k">3 号眼霜 · 正确用法</div>
  <div class="h">眼霜原来一直<b>用错了</b> 😣</div></div>
  <div class="row"><div class="p"><img src="{img('eye6.3.jpg')}" style="object-position:30% 45%"><div class="lab">01<small>用量要足</small></div></div>
  <div class="p"><img src="{img('eye7.5.jpg')}" style="object-position:55% 40%"><div class="lab">02<small>厚厚敷一层</small></div></div>
  <div class="p"><img src="{img('eye8.6.jpg')}" style="object-position:55% 40%"><div class="lab on">03<small>不搓揉</small></div></div></div>
  <div class="foot">只点一点点？<span>像敷脸一样厚敷</span>才对</div>""",
}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1080})
    f = HERE / "_tmp.html"
    for name, body in PAGES.items():
        f.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{body}</body>", encoding="utf-8")
        pg.goto(f.as_uri()); pg.wait_for_timeout(500)
        pg.screenshot(path=str(HERE / name), type="jpeg", quality=92); print(name)
    f.unlink(); b.close()
