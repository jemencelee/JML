"""免费产品体验券（淡斑 · 淡细纹），1080x1350，深色金色品牌风，带撕线和存根。
用法：python3 make_voucher.py  → 输出 免费体验券.jpg
要改联络方式、有效期，改下面 CONTACT / VALID。
"""
import pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
BRAND = "青春逆龄"
CONTACT = "私讯我 / WhatsApp：______________"
VALID = "有效期至：____ 年 ____ 月 ____ 日"

CHECK = '<svg viewBox="0 0 24 24" width="30" height="30"><circle cx="12" cy="12" r="11" fill="#B88A4A"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#FBF3E8" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CAL = '<svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="#1E1A0E" stroke-width="1.8" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M8.5 14.5l2.2 2.2 4.6-4.6"/></svg>'

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:'Noto Sans CJK SC',sans-serif;
  background:radial-gradient(ellipse at 50% 30%,#3A2E18 0%,#1A160C 55%,#100D07 100%);position:relative}}
.sparkle{{position:absolute;color:#E2B877;opacity:.55;font-size:26px}}
.ticket{{position:absolute;left:70px;top:64px;width:940px;height:1222px;border-radius:34px;
  background:linear-gradient(170deg,#FFF9F0 0%,#FBF1E2 55%,#F4E4CC 100%);
  box-shadow:0 30px 70px rgba(0,0,0,.55);overflow:hidden}}
.ticket:before{{content:'';position:absolute;inset:16px;border:2px solid #D9B57A;border-radius:24px;pointer-events:none}}
.ticket:after{{content:'';position:absolute;inset:24px;border:1px solid rgba(217,181,122,.5);border-radius:18px;pointer-events:none}}
.notch{{position:absolute;top:948px;width:64px;height:64px;border-radius:50%;background:#16120A}}
.notch.l{{left:-32px}} .notch.r{{right:-32px}}
.perf{{position:absolute;left:58px;right:58px;top:979px;border-top:3px dashed #CFA765}}
.main{{position:absolute;left:0;right:0;top:60px;text-align:center}}
.brand{{font-size:26px;font-weight:700;letter-spacing:10px;color:#B88A4A}}
.en{{margin-top:10px;font-size:20px;font-weight:600;letter-spacing:9px;color:#C9A26A}}
.title{{margin-top:14px;font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:120px;line-height:1.1;letter-spacing:8px;
  background:linear-gradient(180deg,#8A5E25 0%,#B88A4A 45%,#6E4A1C 100%);-webkit-background-clip:text;color:transparent}}
.sub{{margin-top:12px;font-family:'Noto Serif CJK SC',serif;font-size:40px;font-weight:700;color:#3A2A14;letter-spacing:4px}}
.sub b{{color:#B88A4A}}
.mid{{position:absolute;left:64px;right:64px;top:440px;height:480px;display:flex;align-items:center;gap:26px}}
.tubes{{width:450px;height:470px;display:flex;align-items:center;justify-content:center;position:relative}}
.tubes:before{{content:'';position:absolute;left:30px;right:30px;bottom:6px;height:46px;border-radius:50%;
  background:radial-gradient(ellipse,rgba(120,85,40,.35),rgba(120,85,40,0) 70%)}}
.tubes img{{height:450px;position:relative;filter:drop-shadow(0 10px 14px rgba(80,55,20,.3))}}
.right{{flex:1;display:flex;flex-direction:column;gap:22px}}
.pill{{border-radius:22px;padding:20px 22px;background:linear-gradient(135deg,#2A2112,#3C2F18);color:#F7DDA8;
  display:flex;align-items:center;gap:16px;box-shadow:0 8px 18px rgba(60,40,10,.25)}}
.pill .k{{white-space:nowrap;font-family:'Noto Serif CJK SC',serif;font-size:54px;font-weight:900;letter-spacing:4px;line-height:1}}
.pill .t{{white-space:nowrap;font-size:25px;font-weight:600;color:#E9C98E;letter-spacing:2px;line-height:1.3}}
.ck{{display:flex;flex-direction:column;gap:12px;margin-top:4px;padding-left:6px}}
.ck div{{display:flex;align-items:center;gap:12px;font-size:32px;font-weight:700;color:#3A2A14}}
.free{{position:absolute;right:46px;top:40px;width:128px;height:128px;border-radius:50%;
  background:linear-gradient(145deg,#D9B06C,#A87A3A);color:#FFF9F0;display:flex;flex-direction:column;align-items:center;justify-content:center;
  transform:rotate(12deg);box-shadow:0 8px 18px rgba(100,70,20,.35);border:3px solid #FFF3DC}}
.free .a{{font-family:'Noto Serif CJK SC',serif;font-size:44px;font-weight:900;line-height:1;letter-spacing:2px}}
.free .b{{font-size:18px;font-weight:700;letter-spacing:4px;margin-top:6px}}
.stub{{position:absolute;left:58px;right:58px;top:1006px;display:flex;align-items:center;gap:26px}}
.need{{flex:none;width:290px;height:150px;border-radius:22px;background:linear-gradient(90deg,#E9C285,#D3A867);
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;color:#1E1A0E}}
.need .h{{display:flex;align-items:center;gap:8px;font-size:46px;font-weight:900;letter-spacing:4px}}
.need .s{{font-size:24px;font-weight:700;letter-spacing:3px}}
.info{{flex:1;display:flex;flex-direction:column;gap:12px;font-size:27px;color:#3A2A14;font-weight:600}}
.info .c{{font-size:30px;font-weight:800;color:#2A1E0C}}
.info .n{{font-size:21px;color:#8A6A40;font-weight:500;letter-spacing:1px}}
.no{{position:absolute;right:62px;top:1210px}}
</style></head><body>
<div class="sparkle" style="left:40px;top:24px">✦</div><div class="sparkle" style="right:44px;top:1300px">✦</div>
<div class="ticket">
  <div class="free"><div class="a">免费</div><div class="b">FREE</div></div>
  <div class="main">
    <div class="brand">{BRAND}</div>
    <div class="en">FREE TRIAL VOUCHER</div>
    <div class="title">免费体验券</div>
    <div class="sub">产品体验 <b>＋</b> 肌肤测试</div>
  </div>
  <div class="mid">
    <div class="tubes"><img src="tubes459.png"></div>
    <div class="right">
      <div class="pill"><div class="k">淡斑</div><div class="t">暗沉斑点<br>体验</div></div>
      <div class="pill"><div class="k">淡细纹</div><div class="t">细纹干纹<br>体验</div></div>
      <div class="ck"><div>{CHECK}免费产品体验</div><div>{CHECK}免费肌肤测试</div></div>
    </div>
  </div>
  <div class="notch l"></div><div class="notch r"></div><div class="perf"></div>
  <div class="stub">
    <div class="need"><div class="h">{CAL}需预约</div><div class="s">名额有限 · 先约先得</div></div>
    <div class="info">
      <div class="c">预约：{CONTACT.split('：')[0]}：</div>
      <div class="c" style="margin-top:-6px">{CONTACT.split('：',1)[1]}</div>
      <div>{VALID}</div>
      <div class="n">* 每人限用一次 · 请于预约时间出示此券</div>
    </div>
  </div>
</div>
</body></html>"""

if __name__ == "__main__":
    f = HERE / "_voucher.html"
    f.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.screenshot(path=str(HERE / "免费体验券.jpg"), type="jpeg", quality=93)
        b.close()
    f.unlink()
    print("ok")
