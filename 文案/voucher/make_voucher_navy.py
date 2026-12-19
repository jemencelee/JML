"""免费体验券（深蓝金色，跟名片同一风格，不放产品）。
输出（单面，2480x1170，可印 210x99mm）：体验券.jpg（照片小、朦）、体验券-清晰照片.jpg（照片大、清楚）、体验券-对比照.jpg（使用前后对比）。BACK 是旧的背面版本，现在不输出。
用法：python3 make_voucher_navy.py
"""
import pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
A = (HERE / "assets").as_uri()
PHONE = "+6013-968 3413"
LOCATION = "Juru Sentral"
VALID = "30/6/2027"
PIN = """<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="#E8C58A" stroke-width="1.8"><path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>"""
CALI = """<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="#E8C58A" stroke-width="1.8" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>"""
W, H = 1240, 585

LOTUS = """<svg viewBox="0 0 40 24" width="34" height="20" fill="none" stroke="#E8C58A" stroke-width="1.4" stroke-linejoin="round">
<path d="M20 3c3 4 3 10 0 15c-3-5-3-11 0-15z"/><path d="M20 18c-3-6-8-8-12-8c1 5 6 8 12 8z"/><path d="M20 18c3-6 8-8 12-8c-1 5-6 8-12 8z"/>
<path d="M20 18c-5-2-11-2-15 0c4 2 10 2 15 0z"/><path d="M20 18c5-2 11-2 15 0c-4 2-10 2-15 0z"/></svg>"""
WAVES = """<svg class="waves" viewBox="0 0 1240 585" preserveAspectRatio="none">
<g fill="none" stroke="#8E86E0" stroke-width="1">
<path d="M560 585 C760 470 980 520 1240 380" opacity=".18"/><path d="M600 585 C800 490 1000 540 1240 410" opacity=".14"/>
<path d="M640 585 C840 510 1020 560 1240 440" opacity=".10"/><path d="M680 585 C880 530 1040 575 1240 470" opacity=".08"/></g></svg>"""
WA = """<svg viewBox="0 0 24 24" width="22" height="22"><circle cx="12" cy="12" r="11" fill="#E8C58A"/>
<path d="M8.6 7.2c.3-.3.8-.3 1 .1l.9 1.6c.2.3.1.7-.1.9l-.6.6c.5 1.2 1.5 2.2 2.7 2.7l.6-.6c.2-.2.6-.3.9-.1l1.6.9c.4.2.4.7.1 1l-.8.9c-.5.5-1.3.6-2 .3c-2.3-1-4.1-2.8-5.1-5.1c-.3-.7-.2-1.5.3-2z" fill="#140D57"/></svg>"""

CSS = f"""
@font-face{{font-family:Gara;src:url('{A}/EBGaramond-400.woff2');font-weight:400}}
@font-face{{font-family:Gara;src:url('{A}/EBGaramond-700.woff2');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#120B4E}}
.card{{position:absolute;inset:0;overflow:hidden;color:#F3EEFF;font-family:'Noto Sans CJK SC',sans-serif;
  background:radial-gradient(ellipse at 70% 20%,#2A2178 0%,#1A1262 45%,#120B4E 100%)}}
.waves{{position:absolute;inset:0;width:100%;height:100%}}
.gold{{color:#E8C58A}}
.ser{{font-family:'Noto Serif CJK SC',serif}}
.gar{{font-family:Gara,'Noto Serif CJK SC',serif}}
"""

PORTRAIT = f"""<div class="photo"><img src="{A}/photo_navy.jpg"></div>
<svg class="arc" viewBox="0 0 520 585"><path d="M-20 360 C120 470 260 560 430 600" fill="none" stroke="#E8C58A" stroke-width="1.6" opacity=".8"/></svg>"""

# before / after pair (real customer photos, laid out as given; no retouching)
BA_CSS = """.photo{display:none}
.ba{position:absolute;left:36px;top:72px;display:flex;gap:12px}
.ba figure{position:relative;width:240px;height:310px;border-radius:14px;overflow:hidden;border:1.5px solid rgba(232,197,138,.75);
  box-shadow:0 10px 24px rgba(0,0,0,.35)}
.ba img{width:100%;height:100%;object-fit:cover;display:block}
.ba figcaption{position:absolute;left:0;right:0;bottom:0;padding:22px 0 9px;text-align:center;
  background:linear-gradient(0deg,rgba(14,9,64,.92),rgba(14,9,64,0));color:#E8C58A;font-family:Gara;font-size:15px;letter-spacing:4px}
.ba figcaption b{display:block;font-family:'Noto Serif CJK SC',serif;font-size:21px;letter-spacing:4px;color:#FBE7BE;font-weight:700}
.bahead{position:absolute;left:36px;top:400px;width:492px;text-align:center;font-family:'Noto Serif CJK SC',serif;font-size:20px;
  letter-spacing:5px;color:#E8C58A}
.note{position:absolute;left:36px;top:434px;width:492px;text-align:center;font-size:13px;letter-spacing:2px;color:rgba(207,200,242,.7)}"""
BA = f"""<div class="ba"><figure><img src="{A}/ba_before.jpg"><figcaption><b>使用前</b>BEFORE</figcaption></figure>
<figure><img src="{A}/ba_after.jpg"><figcaption><b>使用后</b>AFTER</figcaption></figure></div>
<div class="bahead">— 淡斑 · 淡细纹 —</div>
<div class="note">* 效果因人而异</div>"""


def front(PHOTO_CSS, MID_L, MID_W, LEFT=None, TITLE_PX=82):
    if LEFT is None:
        LEFT = PORTRAIT
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
{PHOTO_CSS}
.arc{{position:absolute;left:0;top:0;width:520px;height:585px}}
.mid{{position:absolute;left:{MID_L}px;width:{MID_W}px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.en{{font-family:Gara;font-size:19px;letter-spacing:7px;color:#E8C58A}}
.title{{font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:{TITLE_PX}px;letter-spacing:8px;line-height:1.15;margin-top:6px;
  background:linear-gradient(180deg,#FBE7BE 0%,#E8C58A 50%,#C79A55 100%);-webkit-background-clip:text;color:transparent}}
.sub{{font-size:25px;letter-spacing:6px;margin-top:8px;color:#F3EEFF}}
.sub b{{color:#E8C58A;font-weight:400}}
.div{{display:flex;align-items:center;gap:14px;margin:18px 0 18px}}
.div i{{width:120px;height:1px;background:linear-gradient(90deg,rgba(232,197,138,0),#E8C58A)}}
.div i.r{{background:linear-gradient(90deg,#E8C58A,rgba(232,197,138,0))}}
.pills{{display:flex;gap:16px}}
.pill{{border:1.5px solid #E8C58A;border-radius:40px;padding:10px 26px;font-family:'Noto Serif CJK SC',serif;font-weight:700;
  font-size:30px;letter-spacing:4px;color:#FBE7BE;background:rgba(232,197,138,.07)}}
.free{{margin-top:16px;font-size:19px;letter-spacing:3px;color:#CFC8F2}}
.info{{margin-top:22px;display:flex;align-items:center;gap:8px;font-size:18px;letter-spacing:2px;color:#E6E1FA;white-space:nowrap}}
.info b{{font-family:Gara;font-weight:400;font-size:21px;letter-spacing:1px;color:#F3EEFF}}
.info i{{font-style:normal;color:rgba(232,197,138,.7);margin:0 10px}}
.who{{position:absolute;left:30px;bottom:22px;font-family:Gara;font-size:20px;letter-spacing:1px;color:#F3EEFF;z-index:3}}
.who b{{font-family:'Noto Serif CJK SC',serif;color:#E8C58A;font-weight:700;margin-left:6px}}
.who small{{display:block;font-family:'Noto Sans CJK SC';font-size:14px;letter-spacing:3px;color:#CFC8F2;margin-top:2px}}
.stub{{position:absolute;left:1000px;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}}
.perf{{position:absolute;left:996px;top:30px;bottom:30px;border-left:2px dashed rgba(232,197,138,.7)}}
.notch{{position:absolute;left:984px;width:26px;height:26px;border-radius:50%;background:#0B0733;box-shadow:inset 0 0 0 1.5px rgba(232,197,138,.55)}}
.notch.t{{top:-13px}} .notch.b{{bottom:-13px}}
.need{{font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:40px;letter-spacing:6px;color:#E8C58A}}
.lim{{font-size:16px;letter-spacing:4px;color:#CFC8F2;margin-top:-6px}}
.qr{{background:#fff;padding:7px;border-radius:8px;width:150px;height:150px;margin-top:4px}}
.qr img{{width:100%;height:100%;display:block}}
.wa{{font-family:Gara;font-size:15px;letter-spacing:4px;color:#E8C58A;margin-top:-2px}}
.ph{{display:flex;align-items:center;gap:8px;font-family:Gara;font-size:22px;color:#F3EEFF;letter-spacing:.5px}}
.no{{position:absolute;right:20px;top:16px;font-family:Gara;font-size:14px;letter-spacing:2px;color:rgba(232,197,138,.8)}}
</style></head><body><div class="card">
{WAVES}
{LEFT}
<div class="who">Jemence Lee<b>龄姐姐</b><small>肌肤管理顾问</small></div>
<div class="mid">
  <div class="en">FREE TRIAL VOUCHER</div>
  <div class="title">免费体验券</div>
  <div class="sub">产品体验 <b>＋</b> 肌肤测试</div>
  <div class="div"><i></i>{LOTUS}<i class="r"></i></div>
  <div class="pills"><div class="pill">淡斑体验</div><div class="pill">淡细纹体验</div></div>
  <div class="info">{PIN}地点：<b>{LOCATION}</b><i>|</i>{CALI}有效期至：<b>{VALID}</b></div>
</div>
<div class="perf"></div><div class="notch t"></div><div class="notch b"></div>
<div class="no">No. ________</div>
<div class="stub">
  <div class="need">需预约</div>
  <div class="lim">名额有限 · 先约先得</div>
  <div class="qr"><img src="{A}/qr_whatsapp.png"></div>
  <div class="wa">SCAN · WHATSAPP</div>
  <div class="ph">{WA}{PHONE}</div>
</div>
</div></body></html>"""

BACK = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.left{{position:absolute;left:0;width:440px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.left img{{width:210px}}
.left .n{{font-family:'Noto Serif CJK SC',serif;font-weight:700;font-size:34px;letter-spacing:5px;color:#E8C58A;margin-top:10px}}
.left .e{{font-family:Gara;font-size:24px;letter-spacing:1px;color:#F3EEFF;margin-top:4px}}
.left i{{display:block;width:200px;height:1px;background:#E8C58A;opacity:.7;margin-top:14px}}
.vl{{position:absolute;left:440px;top:60px;bottom:60px;width:1px;background:linear-gradient(180deg,rgba(232,197,138,0),#E8C58A 20%,#E8C58A 80%,rgba(232,197,138,0))}}
.right{{position:absolute;left:490px;right:56px;top:46px;bottom:40px}}
.h{{display:flex;align-items:baseline;gap:14px}}
.h .z{{font-family:'Noto Serif CJK SC',serif;font-weight:700;font-size:32px;letter-spacing:6px;color:#E8C58A}}
.h .en{{font-family:Gara;font-size:18px;letter-spacing:5px;color:#CFC8F2}}
ol{{list-style:none;margin-top:16px;display:flex;flex-direction:column;gap:9px}}
ol li{{display:flex;gap:12px;font-size:20px;line-height:1.45;color:#F3EEFF;letter-spacing:1px}}
ol li span{{flex:none;width:28px;height:28px;border-radius:50%;border:1.3px solid #E8C58A;color:#E8C58A;font-family:Gara;font-size:17px;
  display:flex;align-items:center;justify-content:center;margin-top:1px}}
.fields{{margin-top:20px;display:grid;grid-template-columns:1fr 1fr;gap:14px 30px}}
.f{{display:flex;align-items:flex-end;gap:10px;font-size:19px;color:#CFC8F2;letter-spacing:2px}}
.f i{{flex:1;border-bottom:1.3px solid rgba(232,197,138,.75);height:24px}}
.tag{{position:absolute;left:0;right:0;bottom:0;border:1.5px solid #E8C58A;border-radius:40px;padding:11px 0;text-align:center;
  font-size:19px;letter-spacing:6px;color:#E8C58A}}
</style></head><body><div class="card">
{WAVES}
<div class="left">
  <img src="{A}/logo_jl.png">
  <div class="n">龄姐姐 人生第二曲线</div>
  <div class="e">Jemence Lee | Keep Rising</div><i></i>
</div>
<div class="vl"></div>
<div class="right">
  <div class="h"><div class="z">使用须知</div><div class="en">TERMS &amp; CONDITIONS</div></div>
  <ol>
    <li><span>1</span>本券可免费体验淡斑、淡细纹产品，并享免费肌肤测试</li>
    <li><span>2</span>须提前预约，名额有限，先约先得</li>
    <li><span>3</span>每人限用一次，不可兑换现金</li>
    <li><span>4</span>请于预约时间出示此券</li>
  </ol>
  <div class="fields">
    <div class="f">姓名<i></i></div><div class="f">电话<i></i></div>
    <div class="f">预约日期<i></i></div><div class="f">时间<i></i></div>
    <div class="f" style="grid-column:1/3">有效期至<i></i></div>
  </div>
  <div class="tag">肌肤管理 · 逆龄保养 · 自信魅力 · 优雅生活</div>
</div>
</div></body></html>"""


PHOTO_SOFT = """.photo{position:absolute;left:0;bottom:0;width:400px;height:540px;overflow:hidden;opacity:.55;-webkit-mask-image:linear-gradient(90deg,#000 0%,#000 50%,rgba(0,0,0,0) 95%),linear-gradient(0deg,#000 70%,rgba(0,0,0,0) 100%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,#000 0%,#000 50%,rgba(0,0,0,0) 95%),linear-gradient(0deg,#000 70%,rgba(0,0,0,0) 100%);mask-composite:intersect}
.photo img{position:absolute;left:-6px;bottom:-30px;width:420px;filter:blur(1.2px) saturate(.85)}
.photo:after{content:'';position:absolute;inset:0;background:linear-gradient(0deg,rgba(18,11,78,.5) 0%,rgba(18,11,78,0) 30%)}
"""
PHOTO_CLEAR = """.photo{position:absolute;left:0;top:0;bottom:0;width:520px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,#000 0%,#000 62%,rgba(0,0,0,0) 96%);mask-image:linear-gradient(90deg,#000 0%,#000 62%,rgba(0,0,0,0) 96%)}
.photo img{position:absolute;left:-40px;top:-60px;width:560px}
.photo:after{content:'';position:absolute;inset:0;background:linear-gradient(0deg,rgba(18,11,78,.55) 0%,rgba(18,11,78,0) 30%)}
"""


def shot(pg, html, out):
    f = HERE / "_tmp.html"
    f.write_text(html, encoding="utf-8")
    pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(out), type="jpeg", quality=94)
    f.unlink()


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        shot(pg, front(PHOTO_SOFT, 390, 600), HERE / "体验券.jpg")            # 照片小、朦
        shot(pg, front(PHOTO_CLEAR, 470, 520), HERE / "体验券-清晰照片.jpg")  # 照片大、清楚
        shot(pg, front(BA_CSS, 548, 440, BA, 70), HERE / "体验券-对比照.jpg")  # 使用前后对比
        b.close()
    print("ok")
