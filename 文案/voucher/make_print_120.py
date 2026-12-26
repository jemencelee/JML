"""120 x 69 mm 体验券的印刷文件（3 mm 出血，RGB + CMYK）。"""
from make_voucher_120 import HTML, W, H, PERF, HERE
from print_kit import render, build

out = HERE / "印刷-120x69"; out.mkdir(exist_ok=True)
# 靠边的小字离裁切线 > 4.5 mm
html = HTML.replace("right:24px;top:20px", "right:30px;top:27px").replace("left:22px;bottom:22px", "left:28px;bottom:27px")
png = out / "_art.png"
render(html, W, H, png, HERE)
size, wmm, hmm = build(png, 120, 69, (PERF + 0.8) / W * 120, "体验券120x69", out)
png.unlink()
print(size, f"{wmm:.1f} x {hmm:.1f} mm", f"perf {(PERF + 0.8) / W * 120:.1f} mm")
