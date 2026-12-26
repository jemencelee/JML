"""印刷文件：体验券（照片小、朦那张）。
成品 210 x 99 mm，四边各加 3 mm 出血（216 x 105 mm），300 dpi。
输出：
  体验券-印刷-出血3mm.pdf   给印刷店的主文件（含出血，无裁切线）
  体验券-印刷-裁切线.pdf     同一张，外加裁切线和撕线位置标记
  体验券-印刷-出血3mm.jpg   同上的图片版（有的印刷店要 JPG）
  体验券-印刷-说明图.jpg     给自己看：红线=裁切，虚线=安全区，金线=撕线
"""
import pathlib
from PIL import Image, ImageOps, ImageDraw
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from make_voucher_navy import HERE, W, H, front, PHOTO_SOFT

DPI = 300
SCALE = 2                      # 1240x585 css px -> 2480x1170 px = 210x99 mm @300dpi
PXMM = W * SCALE / 210         # 11.81 px per mm
B = round(3 * PXMM)            # 3 mm bleed = 35 px
PERF_MM = 997 / W * 210        # 撕线位置（距左边）

html = front(PHOTO_SOFT, 390, 600)
# 印刷时让靠边的小字离裁切线远一点（> 4 mm）
html = html.replace("right:20px;top:16px", "right:30px;top:26px").replace("left:30px;bottom:22px", "left:32px;bottom:28px")

tmp = HERE / "_print.html"; png = HERE / "_print.png"
tmp.write_text(html, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=SCALE)
    pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(png)); b.close()
tmp.unlink()

art = Image.open(png).convert("RGB"); png.unlink()
tw, th = art.size
# 出血：把四边镜像延伸 3 mm（背景是渐层，镜像接起来看不出接缝）
full = Image.new("RGB", (tw + 2 * B, th + 2 * B))
full.paste(ImageOps.mirror(ImageOps.flip(art)), (0, 0))  # placeholder fill
big = ImageOps.expand(art, border=0)
# build mirrored borders
L = ImageOps.mirror(art.crop((0, 0, B, th))); R = ImageOps.mirror(art.crop((tw - B, 0, tw, th)))
mid = Image.new("RGB", (tw + 2 * B, th)); mid.paste(L, (0, 0)); mid.paste(art, (B, 0)); mid.paste(R, (B + tw, 0))
T = ImageOps.flip(mid.crop((0, 0, tw + 2 * B, B))); Bo = ImageOps.flip(mid.crop((0, th - B, tw + 2 * B, th)))
full.paste(T, (0, 0)); full.paste(mid, (0, B)); full.paste(Bo, (0, B + th))
fw, fh = full.size
jpg = HERE / "体验券-印刷-出血3mm.jpg"
full.save(jpg, quality=100, subsampling=0, dpi=(DPI, DPI))

pw, ph = fw / DPI * 72, fh / DPI * 72           # points
# 1) 主文件
c = canvas.Canvas(str(HERE / "体验券-印刷-出血3mm.pdf"), pagesize=(pw, ph))
c.setTitle("体验券 210x99mm 出血3mm"); c.drawImage(str(jpg), 0, 0, pw, ph); c.showPage(); c.save()

# 2) 带裁切线
M = 12 * mm; bl = B / PXMM * mm
c = canvas.Canvas(str(HERE / "体验券-印刷-裁切线.pdf"), pagesize=(pw + 2 * M, ph + 2 * M))
c.drawImage(str(jpg), M, M, pw, ph)
x0, y0, x1, y1 = M + bl, M + bl, M + pw - bl, M + ph - bl   # 成品裁切框
c.setLineWidth(0.25); c.setStrokeColorCMYK(0, 0, 0, 1)
g = 2 * mm; ln = 7 * mm
for x in (x0, x1):
    c.line(x, y0 - bl - g, x, y0 - bl - g - ln); c.line(x, y1 + bl + g, x, y1 + bl + g + ln)
for y in (y0, y1):
    c.line(x0 - bl - g, y, x0 - bl - g - ln, y); c.line(x1 + bl + g, y, x1 + bl + g + ln, y)
xp = x0 + PERF_MM * mm
c.setDash(2, 2); c.line(xp, y0 - bl - g, xp, y0 - bl - g - ln); c.line(xp, y1 + bl + g, xp, y1 + bl + g + ln); c.setDash()
c.setFont("Helvetica", 6.5); c.setFillColorCMYK(0, 0, 0, 1)
c.drawString(x0, 3.5 * mm, f"Voucher  trim 210 x 99 mm  |  bleed 3 mm (216 x 105 mm)  |  300 dpi  |  dashed tick = perforation {PERF_MM:.1f} mm from left")
c.showPage(); c.save()

# 3) 说明图（给自己看，不要拿去印）
guide = full.copy(); d = ImageDraw.Draw(guide)
d.rectangle([B, B, B + tw - 1, B + th - 1], outline=(255, 40, 40), width=3)
s = round(3 * PXMM)
for i in range(B + s, B + tw - s, 24): d.line([i, B + s, i + 12, B + s], fill=(120, 230, 255), width=2); d.line([i, B + th - s, i + 12, B + th - s], fill=(120, 230, 255), width=2)
for j in range(B + s, B + th - s, 24): d.line([B + s, j, B + s, j + 12], fill=(120, 230, 255), width=2); d.line([B + tw - s, j, B + tw - s, j + 12], fill=(120, 230, 255), width=2)
xp = B + round(PERF_MM * PXMM); d.line([xp, 0, xp, fh], fill=(255, 215, 0), width=3)
guide.save(HERE / "体验券-印刷-说明图.jpg", quality=88)
print(full.size, f"{fw/PXMM:.1f} x {fh/PXMM:.1f} mm", f"perf {PERF_MM:.1f} mm")
