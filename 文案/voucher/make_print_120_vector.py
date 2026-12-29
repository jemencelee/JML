"""120 x 69 mm 体验券：矢量印刷 PDF。
文字、二维码、框线、图标 = 矢量（放大不糊）；只有背景（蓝色渐层、照片、淡线）是 600 dpi 图片。
所有半透明效果都已经压进背景图里，CMYK 转换不会丢东西。
输出到 印刷-120x69/：
  体验券120x69-矢量-出血3mm.pdf / -CMYK.pdf   126 x 75 mm（含 3 mm 出血）
  体验券120x69-矢量-裁切线.pdf / -CMYK.pdf    外加白边、裁切线、撕线标记
"""
import subprocess, base64
from playwright.sync_api import sync_playwright
from make_voucher_120 import HTML, W, H, PERF, HERE
from print_kit import CMYK_ICC

OUT = HERE / "印刷-120x69"
PXMM = W / 120
B = 3 * PXMM                  # 出血
XB = 5 * PXMM                 # 背景图多画一点，避免边缘白线
M = 12 * PXMM                 # 裁切线版的白边
SCALE = (1 / PXMM) / (25.4 / 96)
PERF_MM = (PERF + 0.8) / W * 120
DPI_SCALE = 4                 # 150 css px/inch x 4 = 600 dpi

base = HTML.replace("right:24px;top:20px", "right:30px;top:27px").replace("left:22px;bottom:22px", "left:28px;bottom:27px")
BG_CSS = f"""
#bleedbg{{position:absolute;left:0;top:0;width:{W+2*XB}px;height:{H+2*XB}px;
  background:radial-gradient(ellipse {W*0.95}px {H*1.25}px at {XB+0.7*W}px {XB+0.2*H}px,#2A2178 0%,#1A1262 45%,#120B4E 100%)}}
body{{width:{W+2*XB}px;height:{H+2*XB}px;position:relative;margin:0}}
.card{{left:{XB}px !important;top:{XB}px !important;right:auto !important;bottom:auto !important;width:{W}px;height:{H}px;overflow:visible !important;background:none !important}}
"""
# 第 1 步：背景图（只留渐层、照片、淡线、撕线、缺口、按钮底色）
RASTER_CSS = BG_CSS + """
.who,.mid,.stub,.no{visibility:hidden}
.div i{visibility:visible}
.pill{visibility:visible;color:transparent !important;border-color:transparent !important}
"""
def raster_bg(pg):
    h = base.replace("</style>", RASTER_CSS + "</style>").replace('<body><div class="card">', '<body><div id="bleedbg"></div><div class="card">')
    t = HERE / "_bg.html"; t.write_text(h, encoding="utf-8")
    pg.set_viewport_size({"width": int(W + 2 * XB) + 1, "height": int(H + 2 * XB) + 1})
    pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
    png = pg.screenshot(clip=dict(x=0, y=0, width=W + 2 * XB, height=H + 2 * XB))
    t.unlink(); return png

# 第 2 步：矢量层（背景换成上面那张图，半透明的东西都藏起来）
def vector_page(bg_png, margin):
    ox = margin + B
    # 出血版：背景图超出页面，让页面自己裁，边缘不会有白线；裁切线版：背景只到出血线
    cl, cw, ch = (ox - XB, W + 2 * XB, H + 2 * XB) if margin == 0 else (margin, W + 2 * B, H + 2 * B)
    css = f"""
body{{width:{W+2*ox}px;height:{H+2*ox}px;background:#fff;position:relative;margin:0}}
#bgimg{{position:absolute;left:{ox-XB}px;top:{ox-XB}px;width:{W+2*XB}px;height:{H+2*XB}px}}
#clip{{position:absolute;left:{cl}px;top:{cl}px;width:{cw}px;height:{ch}px;overflow:hidden}}
#clip img{{position:absolute;left:{ox-XB-cl}px;top:{ox-XB-cl}px;width:{W+2*XB}px;height:{H+2*XB}px}}
.card{{left:{ox}px !important;top:{ox}px !important;right:auto !important;bottom:auto !important;width:{W}px;height:{H}px;overflow:visible !important;background:none !important}}
.waves,.photo,.perf,.notch,.div i{{visibility:hidden}}
.pill{{background:none !important}}
.no{{color:#C2A47D !important}}
.mk{{position:absolute;background:#000}}
"""
    marks = ""
    if margin:
        g, ln, t = 2 * PXMM, 7 * PXMM, 0.35
        x0, y0, x1, y1 = ox, ox, ox + W, ox + H
        for x in (x0, x1):
            marks += f'<div class="mk" style="left:{x-t/2}px;top:{y0-B-g-ln}px;width:{t}px;height:{ln}px"></div>'
            marks += f'<div class="mk" style="left:{x-t/2}px;top:{y1+B+g}px;width:{t}px;height:{ln}px"></div>'
        for y in (y0, y1):
            marks += f'<div class="mk" style="top:{y-t/2}px;left:{x0-B-g-ln}px;height:{t}px;width:{ln}px"></div>'
            marks += f'<div class="mk" style="top:{y-t/2}px;left:{x1+B+g}px;height:{t}px;width:{ln}px"></div>'
        xp = x0 + PERF_MM * PXMM
        for yy in (y0 - B - g - ln, y1 + B + g):
            for k in range(4):
                marks += f'<div class="mk" style="left:{xp-t/2}px;top:{yy+k*ln/4}px;width:{t}px;height:{ln/8}px"></div>'
        marks += (f'<div style="position:absolute;left:{x0}px;top:{y1+B+g+ln+3}px;font:5.5px Helvetica,Arial,sans-serif;color:#000;white-space:nowrap">'
                  f'trim 120 x 69 mm | bleed 3 mm | dashed tick = perforation {PERF_MM:.1f} mm from left</div>')
    src = "data:image/png;base64," + base64.b64encode(bg_png).decode()
    h = base.replace("</style>", css + "</style>").replace('<body><div class="card">',
        f'<body><div id="clip"><img src="{src}"></div>{marks}<div class="card">')
    return h, (W + 2 * ox) / PXMM, (H + 2 * ox) / PXMM

TITLE_JS = """() => {
  const t = document.querySelector('.title'), r = t.getBoundingClientRect(), txt = t.textContent;
  t.style.background = 'none'; t.style.width = r.width + 'px'; t.style.height = r.height + 'px';
  t.innerHTML = `<svg width="${r.width}" height="${r.height}" style="display:block;overflow:visible">
   <defs><linearGradient id="tg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBE7BE"/><stop offset=".5" stop-color="#E8C58A"/><stop offset="1" stop-color="#C79A55"/></linearGradient></defs>
   <text x="${r.width/2 + 2.5}" y="${r.height/2}" text-anchor="middle" dominant-baseline="central" letter-spacing="5"
    style="font-family:'Noto Serif CJK SC',serif;font-weight:900;font-size:52px" fill="url(#tg)">${txt}</text></svg>`;
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    rp = b.new_page(device_scale_factor=DPI_SCALE)
    bg = raster_bg(rp)
    (OUT / "_bg_check.png").write_bytes(bg)
    pg = b.new_page()
    for margin, name in ((0, "出血3mm"), (M, "裁切线")):
        h, wmm, hmm = vector_page(bg, margin)
        t = HERE / "_vec.html"; t.write_text(h, encoding="utf-8")
        pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.evaluate(TITLE_JS)
        out = OUT / f"体验券120x69-矢量-{name}.pdf"
        pg.pdf(path=str(out), width=f"{wmm:.3f}mm", height=f"{hmm:.3f}mm", scale=SCALE, print_background=True,
               margin=dict(top="0", right="0", bottom="0", left="0"), page_ranges="1")
        t.unlink()
        subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.4",
                        "-sColorConversionStrategy=CMYK", "-sProcessColorModel=DeviceCMYK", "-dOverrideICC",
                        f"-sOutputICCProfile={CMYK_ICC}", "-dRenderIntent=0", "-dDownsampleColorImages=false",
                        "-dAutoFilterColorImages=false", "-dColorImageFilter=/FlateEncode", "-dNoOutputFonts",
                        "-o", str(OUT / f"体验券120x69-矢量-{name}-CMYK.pdf"), str(out)], check=True)
        print(name, f"{wmm:.1f} x {hmm:.1f} mm")
    b.close()
(OUT / "_bg_check.png").unlink()
