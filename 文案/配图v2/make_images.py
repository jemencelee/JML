"""优雅 7 天挑战：重做 7 张配图（1080x1350）。
用法：python3 make_images.py  → 在同一个文件夹输出 第N天-*.jpg
"""
import pathlib, html
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
PHOTOS = HERE.parent / "照片"
FONTS = HERE.parent.parent / "reels/eye-cream-ad/assets/fonts"

# photo, object-position, zoom, theme, title lines (<b> = highlight), steps, CTA, tomorrow
DAYS = [
    dict(n=1, name="好好提升自己", photo="坐姿-低头.jpg", pos="50% 0%", zoom=1.0, theme="dark",
         title=["女人，", "要好好<b>提升</b>自己"],
         steps=["独立生活，有自己的底气", "从容富足，每天优雅绽放"],
         cta="你最想先提升哪一个？留言 A 气色 / B 底气 / C 经济独立",
         next="明天｜活成自己的光"),
    dict(n=2, name="活成自己的光", photo="手放胸口.jpg", pos="50% 0%", zoom=1.0, theme="dark",
         title=["不必等谁来照亮，", "你就是<b>自己的光</b>"],
         steps=["有自己的能力", "有自己的方向"],
         cta="你是 A 一直靠自己，还是 B 正在学着靠自己？",
         next="明天｜优雅，是养出来的"),
    dict(n=3, name="优雅是养出来的", photo="站姿-黑旗袍.jpg", pos="50% 0%", zoom=1.0, theme="dark",
         title=["优雅，", "是一天一天<b>养</b>出来的"],
         steps=["说话慢一点", "心放宽一点", "每天多一点从容"],
         cta="今天为自己做一件小事，留言「打卡」",
         next="明天｜早上 5 分钟的小习惯"),
    dict(n=4, name="早上5分钟", photo="近照-手托颈.jpg", pos="50% 0%", zoom=1.0, theme="dark",
         title=["早上先给自己", "<b>5 分钟</b>"],
         steps=["好好擦保养品，对镜子笑一下", "写下今天最想完成的一件事"],
         cta="你是 A 起床先看手机，还是 B 先照顾自己？",
         next="明天｜每天 10 分钟，越来越有底气"),
    dict(n=5, name="每天10分钟", photo="近照-双手衣领.jpg", pos="50% 0%", zoom=1.0, theme="dark",
         title=["每天 10 分钟，", "<b>喂养</b>自己的脑袋"],
         steps=["读几页书，或听一集分享", "读到喜欢的一句话，抄下来"],
         cta="你喜欢 A 看书，还是 B 听分享？留言 A 或 B",
         next="明天｜睡前 3 分钟的魔法"),
    dict(n=6, name="睡前3分钟", photo="侧身微笑.jpg", pos="50% 0%", zoom=1.0, theme="dark",
         title=["睡前 3 分钟，", "写下 <b>3 件</b>小事"],
         steps=["今天做得好的一件事", "今天感谢的一个人", "明天想为自己做的一件事"],
         cta="留言今天做得最好的一件事，三个字也可以",
         next="明天｜挑战最后一天"),
    dict(n=7, name="说话慢一点", photo="站姿-黑旗袍.jpg", pos="62% 6%", zoom=1.55, theme="dark",
         title=["说话，", "<b>慢一点</b>"],
         steps=["说话前，先停一秒", "少说「随便」，多说「我想要」"],
         cta="你最常说 A「随便」B「都可以」C「我想要」？",
         next="完成 7 天挑战，留言「完成」🤍"),
]

CSS = """
@font-face{font-family:BrandSerif;src:url('%(fonts)s/NotoSerifSC-VF.ttf');font-weight:200 900}
@font-face{font-family:BrandSans;src:url('%(fonts)s/NotoSansSC-VF.ttf');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:BrandSans}
.ph{position:absolute;inset:0;overflow:hidden}
.ph img{position:absolute;width:100%%;height:100%%;object-fit:cover;transform-origin:var(--pos)}
.shade{position:absolute;inset:0}
.dark .shade{background:linear-gradient(to bottom,rgba(20,18,8,.55) 0%%,rgba(20,18,8,0) 16%%,rgba(20,18,8,0) 40%%,rgba(14,12,6,.82) 62%%,rgba(10,9,5,.95) 100%%)}
.light .shade{background:linear-gradient(to bottom,rgba(250,246,240,.6) 0%%,rgba(250,246,240,0) 15%%,rgba(250,246,240,0) 42%%,rgba(250,245,238,.9) 63%%,rgba(250,245,238,.97) 100%%)}
.badge{position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:18px;
  font-weight:700;font-size:30px;letter-spacing:2px}
.badge .k{padding:10px 24px;border-radius:40px}
.dark .badge .k{background:#E2B877;color:#1E1A0E}
.light .badge .k{background:#B03A64;color:#fff}
.badge .d{font-family:BrandSerif;font-weight:700;font-size:32px}
.dark .badge .d{color:#F6EBDD;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.light .badge .d{color:#2B1E1A;background:rgba(250,246,240,.85);padding:6px 16px;border-radius:30px}
.dots{position:absolute;left:72px;top:136px;display:flex;gap:10px}
.dots i{width:44px;height:6px;border-radius:3px}
.dark .dots i{background:rgba(246,235,221,.35)} .dark .dots i.on{background:#E2B877}
.light .dots i{background:rgba(43,30,26,.18)} .light .dots i.on{background:#B03A64}
.txt{position:absolute;left:72px;right:72px;bottom:64px}
h1{font-family:BrandSerif;font-weight:800;font-size:84px;line-height:1.22;letter-spacing:2px}
.dark h1{color:#FBF3E8} .dark h1 b{color:#E9C285}
.light h1{color:#2B1E1A} .light h1 b{color:#B03A64}
.rule{width:96px;height:4px;margin:30px 0 26px}
.dark .rule{background:#E2B877} .light .rule{background:#B03A64}
ul{list-style:none}
li{font-size:38px;font-weight:500;line-height:1.5;margin:6px 0;display:flex;gap:18px;align-items:baseline}
.dark li{color:#F3E9DC} .light li{color:#2B1E1A}
li span.n{flex:none;width:44px;height:44px;border-radius:50%%;font-size:26px;font-weight:700;
  display:inline-flex;align-items:center;justify-content:center;transform:translateY(-4px)}
.dark li span.n{background:#E2B877;color:#1E1A0E} .light li span.n{background:#B03A64;color:#fff}
.cta{margin-top:34px;padding:20px 30px;border-radius:20px;font-size:32px;font-weight:700;line-height:1.45}
.dark .cta{background:rgba(246,235,221,.12);border:2px solid rgba(226,184,119,.75);color:#FBF3E8}
.light .cta{background:#fff;border:2px solid #B03A64;color:#2B1E1A}
.foot{margin-top:26px;display:flex;justify-content:space-between;font-size:28px;font-weight:600}
.dark .foot{color:#E9C285} .light .foot{color:#8A2E52}
.foot .sig{font-weight:500}
.dark .foot .sig{color:rgba(246,235,221,.8)} .light .foot .sig{color:#5A4740}
"""


def page(d):
    dots = "".join(f'<i class="{"on" if i <= d["n"] else ""}"></i>' for i in range(1, 8))
    lis = "".join(f'<li><span class="n">{i}</span><span>{html.escape(s)}</span></li>'
                  for i, s in enumerate(d["steps"], 1))
    title = "<br>".join(d["title"])
    img = (PHOTOS / d["photo"]).as_uri()
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS % {'fonts': FONTS.as_uri()}}</style></head>
<body class="{d['theme']}">
<div class="ph"><img src="{img}" style="object-position:{d['pos']};--pos:{d['pos']};transform:scale({d['zoom']})"></div>
<div class="shade"></div>
<div class="badge"><span class="k">优雅 7 天挑战</span><span class="d">第 {d['n']} 天 / 共 7 天</span></div>
<div class="dots">{dots}</div>
<div class="txt"><h1>{title}</h1><div class="rule"></div><ul>{lis}</ul>
<div class="cta">{html.escape(d['cta'])}</div>
<div class="foot"><span>{html.escape(d['next'])}</span><span class="sig">青春逆龄～龄姐姐</span></div></div>
</body></html>"""


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for d in DAYS:
        f = HERE / "_tmp.html"
        f.write_text(page(d), encoding="utf-8")
        pg.goto(f.as_uri()); pg.wait_for_timeout(400)
        out = HERE / f"第{d['n']}天-{d['name']}.jpg"
        pg.screenshot(path=str(out), type="jpeg", quality=92)
        print(out.name)
    f.unlink()
    b.close()
