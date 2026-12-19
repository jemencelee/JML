"""免费体验券：Facebook 直式版（1080x1350），跟单面体验券同一风格（蓝底金字、照片小而朦）。
用法：python3 make_voucher_fb.py → 体验券-FB直式.jpg
"""
import pathlib
from playwright.sync_api import sync_playwright
from make_voucher_navy import A, LOTUS, WA, LOCATION, VALID, PIN, CALI
PHONE = "+6017-853 8513"  # WhatsApp Business（逆龄姐姐），跟二维码同一个号码

HERE = pathlib.Path(__file__).resolve().parent
W, H = 1080, 1350

WAVES = """<svg class="waves" viewBox="0 0 1080 1350" preserveAspectRatio="none"><g fill="none" stroke="#8E86E0" stroke-width="1.2">
<path d="M300 900 C520 760 800 840 1080 640" opacity=".16"/><path d="M340 900 C560 790 820 870 1080 680" opacity=".12"/>
<path d="M380 900 C600 820 840 900 1080 720" opacity=".09"/>
<path d="M0 1350 C260 1240 560 1300 1080 1160" opacity=".10"/><path d="M0 1320 C300 1220 600 1280 1080 1130" opacity=".07"/></g></svg>"""

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Gara;src:url('{A}/EBGaramond-400.woff2');font-weight:400}}
@font-face{{font-family:Gara;src:url('{A}/EBGaramond-700.woff2');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:'Noto Sans CJK SC',sans-serif;color:#F3EEFF;
  background:radial-gradient(ellipse at 70% 22%,#2A2178 0%,#1A1262 45%,#120B4E 100%);position:relative}}
.waves{{position:absolute;inset:0;width:100%;height:100%}}
.frame{{position:absolute;inset:26px;border:1.5px solid rgba(232,197,138,.45);border-radius:18px;pointer-events:none}}
.photo{{position:absolute;left:0;top:120px;width:500px;height:780px;overflow:hidden;opacity:.55;
  -webkit-mask-image:linear-gradient(90deg,#000 0%,#000 48%,rgba(0,0,0,0) 95%),linear-gradient(0deg,rgba(0,0,0,0) 0%,#000 22%,#000 78%,rgba(0,0,0,0) 100%);
  -webkit-mask-composite:source-in}}
.photo img{{position:absolute;left:-60px;top:-10px;width:620px;filter:blur(1.4px) saturate(.85)}}
.arc{{position:absolute;left:0;top:0;width:1080px;height:960px}}
.who{{position:absolute;left:64px;top:812px;font-family:Gara;font-size:30px;letter-spacing:1px}}
.who b{{font-family:'Noto Serif CJK SC',serif;color:#E8C58A;font-weight:700;margin-left:8px}}
.who small{{display:block;font-family:'Noto Sans CJK SC';font-size:20px;letter-spacing:4px;color:#CFC8F2;margin-top:4px}}
.main{{position:absolute;left:430px;right:56px;top:150px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.en{{font-family:Gara;font-size:24px;letter-spacing:8px;color:#E8C58A}}
.title{{font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:104px;letter-spacing:6px;line-height:1.12;margin-top:10px;
  background:linear-gradient(180deg,#FBE7BE 0%,#E8C58A 50%,#C79A55 100%);-webkit-background-clip:text;color:transparent}}
.title span{{display:block}}
.sub{{font-size:32px;letter-spacing:7px;margin-top:18px}}
.sub b{{color:#E8C58A;font-weight:400}}
.div{{display:flex;align-items:center;gap:16px;margin:30px 0 30px}}
.div i{{width:130px;height:1px;background:linear-gradient(90deg,rgba(232,197,138,0),#E8C58A)}}
.div i.r{{background:linear-gradient(90deg,#E8C58A,rgba(232,197,138,0))}}
.pill{{width:400px;border:2px solid #E8C58A;border-radius:60px;padding:16px 0;margin-bottom:20px;font-family:'Noto Serif CJK SC',serif;
  font-weight:700;font-size:44px;letter-spacing:8px;color:#FBE7BE;background:rgba(232,197,138,.08)}}
.perf{{position:absolute;left:70px;right:70px;top:958px;border-top:2.5px dashed rgba(232,197,138,.7)}}
.notch{{position:absolute;top:938px;width:42px;height:42px;border-radius:50%;background:#0B0733;box-shadow:inset 0 0 0 1.5px rgba(232,197,138,.55)}}
.notch.l{{left:-21px}} .notch.r{{right:-21px}}
.stub{{position:absolute;left:80px;right:80px;top:1000px;height:300px;display:flex;align-items:center;justify-content:space-between}}
.need{{display:flex;flex-direction:column;gap:14px}}
.need .h{{font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:86px;letter-spacing:10px;line-height:1;
  background:linear-gradient(180deg,#FBE7BE 0%,#E8C58A 50%,#C79A55 100%);-webkit-background-clip:text;color:transparent}}
.need .s{{font-size:28px;letter-spacing:6px;color:#CFC8F2}}
.need .ph{{display:flex;align-items:center;gap:12px;font-family:Gara;font-size:40px;color:#F3EEFF;margin-top:10px}}
.need .ph svg{{width:38px;height:38px}}
.qrw{{display:flex;flex-direction:column;align-items:center;gap:12px}}
.qr{{background:#fff;padding:12px;border-radius:14px;width:250px;height:250px}}
.qr img{{width:100%;height:100%;display:block}}
.wa{{font-family:Gara;font-size:20px;letter-spacing:6px;color:#E8C58A}}
.info{{margin-top:8px;display:flex;flex-direction:column;gap:12px;align-items:flex-start;font-size:27px;letter-spacing:3px;color:#E6E1FA}}
.info div{{display:flex;align-items:center;gap:12px}}
.info svg{{width:30px;height:30px}}
.info b{{font-family:Gara;font-weight:400;font-size:33px;letter-spacing:1px;color:#F3EEFF}}
</style></head><body>
{WAVES}
<div class="photo"><img src="{A}/photo_navy.jpg"></div>
<div class="frame"></div>
<div class="who">Jemence Lee<b>龄姐姐</b><small>肌肤管理顾问</small></div>
<div class="main">
  <div class="en">FREE TRIAL VOUCHER</div>
  <div class="title"><span>免费</span><span>体验券</span></div>
  <div class="sub">产品体验 <b>＋</b> 肌肤测试</div>
  <div class="div"><i></i>{LOTUS.replace('width="34" height="20"','width="46" height="27"')}<i class="r"></i></div>
  <div class="pill">淡斑体验</div>
  <div class="pill">淡细纹体验</div>
  <div class="info"><div>{PIN}地点：<b>{LOCATION}</b></div><div>{CALI}有效期至：<b>{VALID}</b></div></div>
</div>
<div class="notch l"></div><div class="notch r"></div><div class="perf"></div>
<div class="stub">
  <div class="need">
    <div class="h">需预约</div>
    <div class="s">名额有限 · 先约先得</div>
    <div class="ph">{WA}{PHONE}</div>
  </div>
  <div class="qrw"><div class="qr"><img src="{A}/qr_wa_business.png"></div><div class="wa">SCAN · WHATSAPP</div></div>
</div>
</body></html>"""

if __name__ == "__main__":
    f = HERE / "_fb.html"
    f.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.screenshot(path=str(HERE / "体验券-FB直式.jpg"), type="jpeg", quality=94)
        b.close()
    f.unlink()
    print("ok")
