"""印刷文件工具：把一张成品图加 3 mm 出血，输出 PDF / JPG / 裁切线 PDF / 说明图 / CMYK 版。"""
import subprocess
from PIL import Image, ImageOps, ImageDraw, ImageCms
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

DPI = 300
CMYK_ICC = "/usr/share/color/icc/ghostscript/default_cmyk.icc"


def render(html, css_w, css_h, out_png, workdir, scale=2):
    tmp = workdir / "_print.html"; tmp.write_text(html, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": css_w, "height": css_h}, device_scale_factor=scale)
        pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(out_png)); b.close()
    tmp.unlink()


def bleed(art, B):
    tw, th = art.size
    L = ImageOps.mirror(art.crop((0, 0, B, th))); R = ImageOps.mirror(art.crop((tw - B, 0, tw, th)))
    mid = Image.new("RGB", (tw + 2 * B, th)); mid.paste(L, (0, 0)); mid.paste(art, (B, 0)); mid.paste(R, (B + tw, 0))
    full = Image.new("RGB", (tw + 2 * B, th + 2 * B))
    full.paste(ImageOps.flip(mid.crop((0, 0, tw + 2 * B, B))), (0, 0)); full.paste(mid, (0, B))
    full.paste(ImageOps.flip(mid.crop((0, th - B, tw + 2 * B, th))), (0, B + th))
    return full


def build(art_png, trim_w_mm, trim_h_mm, perf_mm, prefix, outdir, cmyk=True):
    art = Image.open(art_png).convert("RGB")
    tw, th = art.size
    pxmm = tw / trim_w_mm
    B = round(3 * pxmm)
    full = bleed(art, B); fw, fh = full.size
    jpg = outdir / f"{prefix}-出血3mm.jpg"
    full.save(jpg, quality=100, subsampling=0, dpi=(DPI, DPI))
    pw, ph = fw / DPI * 72, fh / DPI * 72
    c = canvas.Canvas(str(outdir / f"{prefix}-出血3mm.pdf"), pagesize=(pw, ph))
    c.drawImage(str(jpg), 0, 0, pw, ph); c.showPage(); c.save()
    # 裁切线
    M = 12 * mm; bl = B / pxmm * mm
    c = canvas.Canvas(str(outdir / f"{prefix}-裁切线.pdf"), pagesize=(pw + 2 * M, ph + 2 * M))
    c.drawImage(str(jpg), M, M, pw, ph)
    x0, y0, x1, y1 = M + bl, M + bl, M + pw - bl, M + ph - bl
    c.setLineWidth(0.25); c.setStrokeColorCMYK(0, 0, 0, 1); g, ln = 2 * mm, 7 * mm
    for x in (x0, x1):
        c.line(x, y0 - bl - g, x, y0 - bl - g - ln); c.line(x, y1 + bl + g, x, y1 + bl + g + ln)
    for y in (y0, y1):
        c.line(x0 - bl - g, y, x0 - bl - g - ln, y); c.line(x1 + bl + g, y, x1 + bl + g + ln, y)
    xp = x0 + perf_mm * mm
    c.setDash(2, 2); c.line(xp, y0 - bl - g, xp, y0 - bl - g - ln); c.line(xp, y1 + bl + g, xp, y1 + bl + g + ln); c.setDash()
    c.setFont("Helvetica", 6); c.setFillColorCMYK(0, 0, 0, 1)
    c.drawString(x0 - bl, 3.5 * mm, f"trim {trim_w_mm:g} x {trim_h_mm:g} mm | bleed 3 mm | 300 dpi | dashed tick = perforation {perf_mm:.1f} mm from left")
    c.showPage(); c.save()
    # 说明图
    guide = full.copy(); d = ImageDraw.Draw(guide); s = round(3 * pxmm)
    d.rectangle([B, B, B + tw - 1, B + th - 1], outline=(255, 40, 40), width=3)
    for i in range(B + s, B + tw - s, 24):
        d.line([i, B + s, i + 12, B + s], fill=(120, 230, 255), width=2); d.line([i, B + th - s, i + 12, B + th - s], fill=(120, 230, 255), width=2)
    for j in range(B + s, B + th - s, 24):
        d.line([B + s, j, B + s, j + 12], fill=(120, 230, 255), width=2); d.line([B + tw - s, j, B + tw - s, j + 12], fill=(120, 230, 255), width=2)
    xpx = B + round(perf_mm * pxmm); d.line([xpx, 0, xpx, fh], fill=(255, 215, 0), width=3)
    guide.save(outdir / f"{prefix}-说明图.jpg", quality=88)
    if cmyk:
        for f in ("出血3mm", "裁切线"):
            subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.4",
                            "-sColorConversionStrategy=CMYK", "-sProcessColorModel=DeviceCMYK", "-dOverrideICC",
                            f"-sOutputICCProfile={CMYK_ICC}", "-dRenderIntent=0", "-dAutoFilterColorImages=false",
                            "-dColorImageFilter=/DCTEncode", "-dJPEGQ=98", "-dDownsampleColorImages=false",
                            "-o", str(outdir / f"{prefix}-{f}-CMYK.pdf"), str(outdir / f"{prefix}-{f}.pdf")], check=True)
        prof = ImageCms.getOpenProfile(CMYK_ICC)
        cm = ImageCms.profileToProfile(full, ImageCms.createProfile("sRGB"), prof, renderingIntent=0, outputMode="CMYK")
        cm.save(outdir / f"{prefix}-出血3mm-CMYK.tif", compression="tiff_lzw", dpi=(DPI, DPI), icc_profile=prof.tobytes())
    return full.size, fw / pxmm, fh / pxmm
