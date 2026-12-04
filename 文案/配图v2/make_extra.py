"""优雅 7 天挑战：预告帖（第 0 天）和完成卡（1080x1350）。
用法：python3 make_extra.py
"""
import pathlib
from playwright.sync_api import sync_playwright
from icons import icon, DAY_ICON

HERE = pathlib.Path(__file__).resolve().parent
PHOTOS = HERE.parent / "照片"
FONTS = (HERE.parent.parent / "reels/eye-cream-ad/assets/fonts").as_uri()

HABITS = ["好好提升自己", "活成自己的光", "早上 5 分钟", "每天 10 分钟读书",
          "睡前写下 3 件小事", "说话慢一点", "优雅是养出来的"]

BASE = f"""
@font-face{{font-family:BrandSerif;src:url('{FONTS}/NotoSerifSC-VF.ttf');font-weight:200 900}}
@font-face{{font-family:BrandSans;src:url('{FONTS}/NotoSansSC-VF.ttf');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:BrandSans;color:#FBF3E8;position:relative}}
.serif{{font-family:BrandSerif}}
b{{color:#E9C285}}
"""

# 预告帖：照片在右，7 天清单在左
kickoff = f"""<!doctype html><html><head><meta charset=utf-8><style>{BASE}
.ph{{position:absolute;inset:0}}
.ph img{{width:100%;height:100%;object-fit:cover;object-position:62% 0%}}
.shade{{position:absolute;inset:0;background:linear-gradient(to right,rgba(14,12,6,.96) 0%,rgba(14,12,6,.9) 46%,rgba(14,12,6,.2) 75%,rgba(14,12,6,0) 100%),
  linear-gradient(to top,rgba(10,9,5,.9) 0%,rgba(10,9,5,0) 30%)}}
.k{{position:absolute;left:72px;top:72px;padding:10px 24px;border-radius:40px;background:#E2B877;color:#1E1A0E;font-weight:700;font-size:30px;letter-spacing:2px}}
h1{{position:absolute;left:72px;top:160px;font-weight:800;font-size:92px;line-height:1.18}}
.sub{{position:absolute;left:72px;top:400px;font-size:34px;font-weight:500;color:#F3E9DC}}
ol{{position:absolute;left:72px;top:480px;list-style:none}}
li{{font-size:34px;font-weight:500;margin:0 0 20px;display:flex;align-items:center;gap:20px;color:#F3E9DC}}
li em{{flex:none;color:#E9C285;display:flex}}
li span{{flex:none;font-family:BrandSerif;font-weight:700;font-size:24px;color:#1E1A0E;background:#E2B877;border-radius:24px;padding:4px 14px}}
.cta{{position:absolute;left:72px;right:72px;bottom:130px;padding:22px 30px;border-radius:16px;background:linear-gradient(90deg,#E9C285,#D3A867);color:#1E1A0E;
  font-size:36px;font-weight:800;line-height:1.4;text-align:center}}
.frame{{position:absolute;inset:28px;border:1.5px solid rgba(226,184,119,.45);border-radius:6px}}
.foot{{position:absolute;left:72px;right:72px;bottom:64px;display:flex;justify-content:space-between;font-size:28px;font-weight:600;color:#E9C285}}
.foot .sig{{color:rgba(246,235,221,.8);font-weight:500}}
</style></head><body>
<div class="ph"><img src="{(PHOTOS/'侧身微笑.jpg').as_uri()}"></div><div class="shade"></div><div class="frame"></div>
<div class="k">明天开始</div>
<h1 class="serif">优雅<br><b>7 天挑战</b></h1>
<div class="sub">每天一个小习惯，7 天后遇见更好的自己</div>
<ol>{''.join(f'<li><span>第 {i} 天</span><em>{icon(DAY_ICON[i], 40)}</em>{h}</li>' for i, h in enumerate(HABITS, 1))}</ol>
<div class="cta">想一起参加？留言「我要参加」🤍</div>
<div class="foot"><span>每天早上 9 点｜关注我，别错过</span><span class="sig">青春逆龄～龄姐姐</span></div>
</body></html>"""

# 完成卡：给大家存下来、转发的「完成证书」
done = f"""<!doctype html><html><head><meta charset=utf-8><style>{BASE}
body{{background:radial-gradient(ellipse at 50% 30%,#4A4417 0%,#2A2810 55%,#15140A 100%)}}
.frame{{position:absolute;inset:48px;border:2px solid rgba(226,184,119,.75);border-radius:28px}}
.frame2{{position:absolute;inset:64px;border:1px solid rgba(226,184,119,.35);border-radius:20px}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.k{{top:150px;font-size:32px;letter-spacing:12px;color:#E2B877;font-weight:600}}
h1{{top:230px;font-weight:800;font-size:110px;line-height:1.2}}
.line{{top:520px;left:50%;width:120px;height:4px;background:#E2B877;transform:translateX(-50%)}}
.me{{top:570px;font-size:40px;font-weight:500;color:#F3E9DC}}
.grid{{position:absolute;left:150px;right:150px;top:670px;display:grid;grid-template-columns:1fr 1fr;gap:20px 40px}}
.grid div{{font-size:32px;color:#F3E9DC;display:flex;align-items:center;gap:16px}}
.grid div i{{flex:none;width:52px;height:52px;border-radius:50%;background:#E2B877;color:#1E1A0E;font-style:normal;font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center}}
.q{{top:1040px;font-size:44px;font-weight:700;line-height:1.5}}
.sig{{bottom:110px;font-size:28px;color:rgba(246,235,221,.75)}}
</style></head><body>
<div class="frame"></div><div class="frame2"></div>
<div class="c k">CHALLENGE COMPLETE</div>
<h1 class="c serif">我完成了<br><b>优雅 7 天挑战</b></h1>
<div class="c line" style="position:absolute"></div>
<div class="c me">这 7 天，我好好照顾了自己</div>
<div class="grid">{''.join(f'<div><i>{icon(DAY_ICON[i], 30, 3)}</i>{h}</div>' for i, h in enumerate(HABITS, 1))}</div>
<div class="c q serif">越爱自己，<b>越闪闪发光</b></div>
<div class="c sig">优雅 7 天挑战｜青春逆龄～龄姐姐</div>
</body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for name, src in [("第0天-挑战预告", kickoff), ("第8天-挑战完成卡", done)]:
        f = HERE / "_tmp.html"
        f.write_text(src, encoding="utf-8")
        pg.goto(f.as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(HERE / f"{name}.jpg"), type="jpeg", quality=92)
        print(name)
    f.unlink()
    b.close()
