"""把 120x69 体验券整理成一个给印刷店的包：文件 + 中英印刷说明（PDF）+ 压缩档。"""
import base64, shutil, zipfile
from playwright.sync_api import sync_playwright
from make_voucher_navy import HERE
SRC = HERE / "印刷-120x69"; OUT = SRC / "给印刷店"; OUT.mkdir(exist_ok=True)
FILES = {
    "1-印刷主文件-CMYK-PrintFile.pdf": "体验券120x69-矢量-出血3mm-CMYK.pdf",
    "2-裁切线-CMYK-CropMarks.pdf": "体验券120x69-矢量-裁切线-CMYK.pdf",
    "3-RGB备用-RGB-Backup.pdf": "体验券120x69-矢量-出血3mm.pdf",
    "4-裁切说明图-Guide-DoNotPrint.jpg": "体验券120x69-说明图.jpg",
}
for dst, src in FILES.items():
    shutil.copy(SRC / src, OUT / dst)

img = base64.b64encode((SRC / "体验券120x69-说明图.jpg").read_bytes()).decode()
rows = [
    ("项目 Job", "免费体验券 Free Trial Voucher"),
    ("成品尺寸 Finished size", "<b>120 × 69 mm</b>"),
    ("出血 Bleed", "四边各 3 mm（文件尺寸 126 × 75 mm）<br>3 mm each side (file size 126 × 75 mm)"),
    ("颜色 Colour", "CMYK（4 色）· 文件 1 为印刷主文件<br>CMYK · use file 1 for printing"),
    ("文件 File", "矢量 PDF：文字已转外框，背景图 600 dpi<br>Vector PDF, text outlined, background image 600 dpi"),
    ("印刷面 Sides", "单面 Single-sided (4/0)"),
    ("纸张 Paper", "300–350 gsm 哑面卡纸 Matte art card<br>（可选：哑膜 optional matte lamination）"),
    ("撕线 Perforation", "垂直撕线，距左边 <b>84.8 mm</b>（见说明图黄线 / 裁切线文件上的虚线标记）<br>Vertical perforation <b>84.8 mm from the left edge</b> (yellow line on guide, dashed tick on crop-mark file)"),
    ("裁切 Cutting", "直角 Square corners"),
    ("数量 Quantity", "<b>500 张 pcs</b>"),
    ("打样 Proof", "<b>大量印刷前请先打样确认颜色</b><br>Please send a printed proof for colour approval before the full run"),
    ("联络 Contact", "Jemence Lee（龄姐姐）· +6013-968 3413"),
]
tr = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
files = "".join(f"<li><b>{k}</b></li>" for k in FILES)
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:A4;margin:16mm 16mm}}
body{{font-family:'Noto Sans CJK SC',sans-serif;color:#1d1a3a;font-size:10pt}}
h1{{font-family:'Noto Serif CJK SC',serif;font-size:20pt;margin:0;color:#141a52}}
.sub{{color:#7a6a4a;margin:2px 0 12px;letter-spacing:1px}}
table{{width:100%;border-collapse:collapse;margin-top:6px}}
th,td{{border:1px solid #d8d2c4;padding:4px 8px;text-align:left;vertical-align:top;line-height:1.45}}
th{{width:30%;background:#f5f1e8;font-weight:700;color:#141a52}}
img{{display:block;width:72%;margin:4px auto 0;border:1px solid #ccc}}
.cap{{font-size:8.5pt;color:#555;margin:3px 0 8px;text-align:center}}
h2{{font-size:12pt;margin:14px 0 4px;color:#141a52}}
ul{{margin:4px 0 0 18px;padding:0}}
</style></head><body>
<h1>印刷说明 Print Specification</h1>
<div class="sub">免费体验券 Free Trial Voucher · 120 × 69 mm</div>
<img src="data:image/jpeg;base64,{img}">
<div class="cap">说明图（不要印）：红线 = 裁切线　蓝虚线 = 安全区　黄线 = 撕线 ｜ Guide (do not print): red = trim, blue dashed = safe area, yellow = perforation</div>
<table>{tr}</table>
<h2>文件 Files</h2><ul>{files}</ul>
</body></html>"""
t = OUT / "_spec.html"; t.write_text(html, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready")
    pg.pdf(path=str(OUT / "0-印刷说明-PrintSpec.pdf"), format="A4", print_background=True); b.close()
t.unlink()
z = SRC / "体验券120x69-给印刷店.zip"
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
    for f in sorted(OUT.iterdir()):
        zf.write(f, f"体验券120x69-给印刷店/{f.name}")
print(z, z.stat().st_size // 1024, "KB")
