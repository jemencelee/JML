# WhatsApp Business catalogue: one 1080x1080 navy/gold image per product + copy-paste text.
import json, re, pathlib, subprocess, base64
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).parent
SITE = pathlib.Path("/home/user/lingjiejie")
URL = "https://jemencelee.github.io/lingjiejie/"
src = (SITE/"index.html").read_text(encoding="utf-8")
block = src[src.index("const series = ["):src.index("const routine")]
data = subprocess.run(["node","-e",block.replace("const series =","const s=")+";console.log(JSON.stringify(s))"],capture_output=True,text=True,check=True).stdout
series = json.loads(data)
mask = re.search(r"const mask = `(.*?)`;", src, re.S).group(1)
label = lambda n: n+"号" if n.isdigit() else n

def page(g, p):
    pic = mask.replace('width="160" height="200"','width="420" height="525"') if p.get("noimg") else '<img src="data:image/webp;base64,' + base64.b64encode((SITE/"img/p"/(p["n"]+".webp")).read_bytes()).decode() + '">'
    return f"""<html><head><style>
body{{margin:0;width:1080px;height:1080px;font-family:'Noto Serif CJK SC',serif;color:#f3e3c3;
background:radial-gradient(circle at 50% 42%,#2a3a8a 0,#141a52 55%,#0b0f35 100%);position:relative;overflow:hidden}}
.frame{{position:absolute;inset:34px;border:2px solid rgba(232,197,138,.55);border-radius:28px}}
.top{{position:absolute;top:70px;left:0;right:0;text-align:center;font-size:30px;letter-spacing:6px;color:#e8c58a}}
.pic{{position:absolute;top:140px;left:0;right:0;height:620px;display:flex;align-items:center;justify-content:center}}
.pic img{{max-height:600px;max-width:640px;filter:drop-shadow(0 24px 30px rgba(0,0,0,.45))}}
.glow{{position:absolute;left:50%;top:450px;width:560px;height:560px;margin:-280px;border-radius:50%;background:radial-gradient(rgba(232,197,138,.22),transparent 65%)}}
.name{{position:absolute;top:800px;left:0;right:0;text-align:center}}
.name b{{display:inline-block;background:#e8c58a;color:#141a52;font-size:44px;padding:4px 22px;border-radius:14px;margin-right:18px;vertical-align:middle;font-family:'Noto Sans CJK SC',sans-serif}}
.name span{{font-size:62px;font-weight:900;vertical-align:middle}}
.fx{{position:absolute;top:905px;left:110px;right:110px;text-align:center;font-size:28px;line-height:1.45;color:#d9cdb5;font-family:'Noto Sans CJK SC',sans-serif}}
</style></head><body><div class="glow"></div><div class="frame"></div>
<div class="top">逆龄姐姐 · {g["name"]}</div><div class="pic">{pic}</div>
<div class="name"><b>{p["n"]}</b><span>{p["name"]}</span></div><div class="fx">{p["fx"]}</div></body></html>"""

lines = ["# WhatsApp Business 产品目录（复制贴上用）", "", f"链接（每个产品都填这个）：{URL}", "价格：先不填", ""]
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1080})
    i = 0
    for g in series:
        lines += [f"## 系列：{g['name']}（{g['tag']}）", ""]
        for p in g["items"]:
            i += 1
            fn = f"{i:02d}-{p['n']}-{p['name'].replace(' ','')}.jpg"
            pg.set_content(page(g, p)); pg.wait_for_timeout(300)
            pg.screenshot(path=str(HERE/fn), type="jpeg", quality=92)
            desc = p["fx"] + "。"
            if p["ing"]: desc += "\n主要成分：" + "、".join(p["ing"][:4]) + "。"
            if p.get("tip"): desc += "\n龄姐姐小提醒：" + p["tip"]
            desc += "\n价格请 WhatsApp 询问龄姐姐 🤍"
            lines += [f"### {i}. 图片：{fn}", "", f"**名称：** {label(p['n'])} {p['name']}", "", "**描述：**", "", desc, ""]
    b.close()
(HERE/"目录文字.md").write_text("\n".join(lines), encoding="utf-8")
print(i, "products")
