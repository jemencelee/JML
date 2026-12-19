# Facebook 专页封面（卡通版）：1640x624。手机上只显示中间约 1110px，重要内容都放在中间。
import pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
A = (HERE.parent / "voucher" / "assets").as_uri()
CARTOON = (HERE / "cartoon.svg").read_text(encoding="utf-8")
CARTOON = CARTOON.replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 600">',
                          '<svg class="me" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 600">')

def spark(x, y, s, o=1):
    return (f'<path d="M{x} {y-s} L{x+s*.28} {y-s*.28} L{x+s} {y} L{x+s*.28} {y+s*.28} L{x} {y+s} '
            f'L{x-s*.28} {y+s*.28} L{x-s} {y} L{x-s*.28} {y-s*.28} Z" fill="#F6DDAA" opacity="{o}"/>')

SPARKS = "".join(spark(*a) for a in [
    (330, 150, 16), (392, 96, 9, .7), (800, 120, 13), (770, 470, 10, .8), (300, 430, 8, .6),
    (1420, 110, 10, .6), (1470, 560, 7, .5), (180, 250, 9, .5), (1500, 430, 12, .5), (860, 560, 6, .6)])
DOTS = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E8C58A" opacity="{o}"/>' for x, y, r, o in [
    (360, 220, 3, .7), (760, 220, 2.5, .6), (420, 520, 3, .5), (720, 380, 2, .6), (1380, 300, 3, .4),
    (240, 520, 2.5, .4), (1460, 220, 2, .5), (880, 90, 2.5, .5)])

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Gara;src:url('{A}/EBGaramond-400.woff2');font-weight:400}}
@font-face{{font-family:Gara;src:url('{A}/EBGaramond-700.woff2');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1640px;height:624px;overflow:hidden;position:relative;
  background:radial-gradient(ellipse 70% 120% at 36% 55%,#2E2390 0%,#1C1468 45%,#120C4A 100%)}}
.deco{{position:absolute;inset:0}}
.ring{{position:absolute;left:330px;top:84px;width:470px;height:470px;border-radius:50%;
  background:radial-gradient(circle,#3A2FA8 0%,#271D86 60%,rgba(39,29,134,0) 72%)}}
.ring2{{position:absolute;left:310px;top:64px;width:510px;height:510px;border-radius:50%;border:2px solid rgba(232,197,138,.55)}}
.ring3{{position:absolute;left:290px;top:44px;width:550px;height:550px;border-radius:50%;border:1px dashed rgba(232,197,138,.3)}}
.me{{position:absolute;left:325px;top:64px;width:467px;height:560px;filter:drop-shadow(0 10px 30px rgba(0,0,0,.35))}}
.txt{{position:absolute;left:828px;top:0;height:624px;width:540px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}}
.logo{{width:96px;height:auto;margin-bottom:6px;margin-left:-8px}}
.en{{font-family:Gara;letter-spacing:7px;color:#E8C58A;font-size:20px}}
.name{{font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:118px;letter-spacing:14px;line-height:1.1;margin:4px 0 6px;
  background:linear-gradient(180deg,#FBE7BE 0%,#E8C58A 55%,#C79A55 100%);-webkit-background-clip:text;color:transparent}}
.role{{font-family:'Noto Sans CJK SC',sans-serif;color:#F4ECDD;font-size:30px;letter-spacing:10px}}
.role b{{font-family:Gara;font-weight:400;letter-spacing:2px;color:#E8C58A;font-size:30px;margin-right:16px}}
.line{{display:flex;align-items:center;gap:14px;margin:22px 0 18px}}
.line i{{display:block;width:150px;height:1px;background:linear-gradient(90deg,rgba(232,197,138,0),#E8C58A)}}
.line i:last-child{{background:linear-gradient(90deg,#E8C58A,rgba(232,197,138,0))}}
.slogan{{font-family:'Noto Serif CJK SC',serif;font-weight:700;color:#FBE7BE;font-size:34px;letter-spacing:8px}}
.slogan span{{font-family:Gara;font-style:italic;font-weight:400;letter-spacing:2px;color:#E8C58A;margin-left:14px;font-size:32px}}
.tags{{margin-top:22px;display:flex;gap:12px}}
.tags div{{font-family:'Noto Sans CJK SC',sans-serif;font-size:20px;letter-spacing:3px;color:#F4ECDD;white-space:nowrap;
  border:1.5px solid rgba(232,197,138,.75);border-radius:30px;padding:7px 14px;background:rgba(255,255,255,.04)}}
</style></head><body>
<svg class="deco" viewBox="0 0 1640 624">
  <g fill="none" stroke="#E8C58A" stroke-opacity=".18" stroke-width="1.5">
    <path d="M0 520 C300 440 520 600 860 520 S1400 380 1640 450"/>
    <path d="M0 560 C320 480 560 640 900 560 S1420 420 1640 490"/>
    <path d="M0 90 C260 150 420 30 700 70"/>
  </g>
  {SPARKS}{DOTS}
</svg>
<div class="ring3"></div><div class="ring2"></div><div class="ring"></div>
{CARTOON}
<div class="txt">
  <img class="logo" src="{A}/logo_jl.png">
  <div class="en">SKIN CARE · ANTI-AGING</div>
  <div class="name">龄姐姐</div>
  <div class="role"><b>Jemence Lee</b>肌肤管理顾问</div>
  <div class="line"><i></i><svg viewBox="0 0 40 24" width="34" height="20" fill="none" stroke="#E8C58A" stroke-width="1.4" stroke-linejoin="round"><path d="M20 3 C15 9 15 15 20 21 C25 15 25 9 20 3Z"/><path d="M20 21 C13 19 9 14 8 8 C13 9 17 13 20 21Z"/><path d="M20 21 C27 19 31 14 32 8 C27 9 23 13 20 21Z"/><path d="M4 21 H36"/></svg><i></i></div>
  <div class="slogan">人生第二曲线<span>Keep Rising</span></div>
  <div class="tags"><div>肌肤管理</div><div>逆龄保养</div><div>自信魅力</div><div>优雅生活</div></div>
</div>
</body></html>"""

if __name__ == "__main__":
    f = HERE / "_tmp.html"; f.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1640, "height": 624}, device_scale_factor=1)
        pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.screenshot(path=str(HERE / "FB封面-卡通.jpg"), type="jpeg", quality=95)
        b.close()
    f.unlink(); print("ok")
