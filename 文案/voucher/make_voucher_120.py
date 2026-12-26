"""120 x 69 mm 小张版本。版面重新排：左边照片淡淡在后面，中间标题，右边撕线存根 + 二维码。
输出：体验券-120x69.jpg（1418x815，300dpi）"""
from playwright.sync_api import sync_playwright
from make_voucher_navy import HERE, A, CSS, LOTUS, PIN, CALI, WA, PHONE, LOCATION, VALID

PXMM = 1240 / 210
W, H = round(120 * PXMM), round(69 * PXMM)   # 709 x 407
PERF = 500

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body{{width:{W}px;height:{H}px}}
.waves{{position:absolute;inset:0}}
.photo{{position:absolute;left:0;bottom:0;width:205px;height:{H}px;overflow:hidden;opacity:.5;
 -webkit-mask-image:linear-gradient(90deg,#000 0%,#000 55%,rgba(0,0,0,0) 98%);mask-image:linear-gradient(90deg,#000 0%,#000 55%,rgba(0,0,0,0) 98%)}}
.photo img{{position:absolute;left:-4px;top:38px;width:225px;filter:blur(1px) saturate(.85);-webkit-mask-image:linear-gradient(180deg,rgba(0,0,0,0) 0%,#000 14%,#000 62%,rgba(0,0,0,0) 97%);mask-image:linear-gradient(180deg,rgba(0,0,0,0) 0%,#000 14%,#000 62%,rgba(0,0,0,0) 97%)}}
.photo:after{{content:'';position:absolute;inset:0;background:linear-gradient(0deg,rgba(18,11,78,.6) 0%,rgba(18,11,78,0) 35%)}}
.who{{position:absolute;left:22px;bottom:22px;font-family:Gara;font-size:14px;color:#F3EEFF;z-index:3}}
.who b{{font-family:'Noto Serif CJK SC',serif;color:#E8C58A;font-weight:700;margin-left:4px}}
.who small{{display:block;font-family:'Noto Sans CJK SC';font-size:11px;letter-spacing:2px;color:#CFC8F2;margin-top:1px}}
.mid{{position:absolute;left:172px;width:318px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.en{{font-family:Gara;font-size:12px;letter-spacing:5px;color:#E8C58A}}
.title{{font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:52px;letter-spacing:5px;line-height:1.15;margin-top:2px;
 background:linear-gradient(180deg,#FBE7BE 0%,#E8C58A 50%,#C79A55 100%);-webkit-background-clip:text;color:transparent}}
.sub{{font-size:16px;letter-spacing:4px;margin-top:3px;color:#F3EEFF}} .sub b{{color:#E8C58A;font-weight:400}}
.div{{display:flex;align-items:center;gap:10px;margin:8px 0 9px}}
.div i{{width:70px;height:1px;background:linear-gradient(90deg,rgba(232,197,138,0),#E8C58A)}} .div i.r{{background:linear-gradient(90deg,#E8C58A,rgba(232,197,138,0))}}
.pills{{display:flex;gap:10px}}
.pill{{border:1.3px solid #E8C58A;border-radius:30px;padding:5px 15px;font-family:'Noto Serif CJK SC',serif;font-weight:700;font-size:18px;letter-spacing:3px;color:#FBE7BE;background:rgba(232,197,138,.07)}}
.info{{margin-top:11px;display:flex;flex-direction:column;gap:4px;font-size:12.5px;letter-spacing:1.5px;color:#E6E1FA}}
.info div{{display:flex;align-items:center;justify-content:center;gap:5px;white-space:nowrap}}
.info b{{font-family:Gara;font-weight:400;font-size:15px;letter-spacing:.5px;color:#F3EEFF}}
.info svg{{width:14px;height:14px}}
.perf{{position:absolute;left:{PERF}px;top:18px;bottom:18px;border-left:1.6px dashed rgba(232,197,138,.7)}}
.notch{{position:absolute;left:{PERF-10}px;width:20px;height:20px;border-radius:50%;background:#0B0733;box-shadow:inset 0 0 0 1.3px rgba(232,197,138,.55)}}
.notch.t{{top:-10px}} .notch.b{{bottom:-10px}}
.stub{{position:absolute;left:{PERF+4}px;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px}}
.need{{font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:27px;letter-spacing:4px;color:#E8C58A}}
.lim{{font-size:11px;letter-spacing:2px;color:#CFC8F2;margin-top:-4px}}
.qr{{background:#fff;padding:6px;border-radius:7px;width:132px;height:132px;margin-top:3px}} .qr img{{width:100%;height:100%;display:block}}
.wa{{font-family:Gara;font-size:10.5px;letter-spacing:3px;color:#E8C58A}}
.ph{{display:flex;align-items:center;gap:5px;font-family:Gara;font-size:15px;color:#F3EEFF}} .ph svg{{width:16px;height:16px}}
.no{{position:absolute;right:24px;top:20px;font-family:Gara;font-size:10.5px;letter-spacing:1.5px;color:rgba(232,197,138,.8)}}
</style></head><body><div class="card">
<svg class="waves" viewBox="0 0 {W} {H}" preserveAspectRatio="none"><g fill="none" stroke="#8E86E0" stroke-width="1">
<path d="M300 {H} C420 330 540 360 {W} 260" opacity=".16"/><path d="M330 {H} C450 345 560 380 {W} 290" opacity=".11"/></g></svg>
<div class="photo"><img src="{A}/photo_navy.jpg"></div>
<svg style="position:absolute;left:0;top:0" width="300" height="{H}"><path d="M-10 250 C70 320 150 380 250 420" fill="none" stroke="#E8C58A" stroke-width="1.3" opacity=".8"/></svg>
<div class="who">Jemence Lee<b>龄姐姐</b><small>肌肤管理顾问</small></div>
<div class="mid">
 <div class="en">FREE TRIAL VOUCHER</div>
 <div class="title">免费体验券</div>
 <div class="sub">产品体验 <b>＋</b> 肌肤测试</div>
 <div class="div"><i></i>{LOTUS}<i class="r"></i></div>
 <div class="pills"><div class="pill">淡斑体验</div><div class="pill">淡细纹体验</div></div>
 <div class="info"><div>{PIN}地点：<b>{LOCATION}</b></div><div>{CALI}有效期至：<b>{VALID}</b></div></div>
</div>
<div class="perf"></div><div class="notch t"></div><div class="notch b"></div>
<div class="no">No. ______</div>
<div class="stub"><div class="need">需预约</div><div class="lim">名额有限 · 先约先得</div>
 <div class="qr"><img src="{A}/qr_whatsapp.png"></div><div class="wa">SCAN · WHATSAPP</div><div class="ph">{WA}{PHONE}</div></div>
</div></body></html>"""

if __name__ == "__main__":
    f = HERE / "_120.html"; f.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(HERE / "体验券-120x69.jpg"), type="jpeg", quality=94); b.close()
    f.unlink(); print("ok", W, H)
