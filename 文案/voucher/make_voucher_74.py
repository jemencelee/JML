"""210 x 74 mm 版本（A4 切 4 张）。在原来的版面上缩紧字距和大小。
输出：体验券-74mm.jpg（2480x874，300dpi）"""
from playwright.sync_api import sync_playwright
from make_voucher_navy import HERE, W, front, PHOTO_SOFT
H74 = round(W * 74 / 210)   # 437 css px

OVR = """
.photo{height:437px !important;width:330px !important}
.photo img{width:345px !important;bottom:-22px !important}
.arc{height:437px !important}
.who{bottom:24px !important;left:32px !important;font-size:17px !important}
.who small{font-size:12px !important}
.en{font-size:15px;letter-spacing:6px}
.title{font-size:66px;letter-spacing:7px;margin-top:2px}
.sub{font-size:21px;margin-top:4px}
.div{margin:9px 0 10px}
.pill{font-size:24px;padding:6px 22px}
.info{margin-top:12px;font-size:15px}
.info b{font-size:18px}
.stub{gap:6px}
.need{font-size:32px}
.lim{font-size:13px;margin-top:-4px}
.qr{width:140px;height:140px;padding:6px}
.wa{font-size:12px}
.ph{font-size:18px}
.perf{top:22px;bottom:22px}
.no{right:30px !important;top:22px !important;font-size:12px}
"""

def html74(photo=PHOTO_SOFT, mid_l=340, mid_w=640):
    h = front(photo, mid_l, mid_w)
    return h.replace("</style>", OVR + "</style>")

if __name__ == "__main__":
    f = HERE / "_74.html"; f.write_text(html74(), encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H74}, device_scale_factor=2)
        pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(HERE / "体验券-74mm.jpg"), type="jpeg", quality=94); b.close()
    f.unlink(); print("ok", H74)
