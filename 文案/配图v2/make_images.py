"""优雅 7 天挑战：7 张配图（1080x1350），品牌广告风：大字主题 + 每个重点一张线条插图。
用法：python3 make_images.py  → 在同一个文件夹输出 第N天-*.jpg
"""
import pathlib, html
from playwright.sync_api import sync_playwright
from icons import icon

HERE = pathlib.Path(__file__).resolve().parent
PHOTOS = HERE.parent / "照片"
FONTS = (HERE.parent.parent / "reels/eye-cream-ad/assets/fonts").as_uri()

# kicker = 小字引言, hero = 大字主题, points = (插图, 文字)
DAYS = [
    dict(n=1, name="好好提升自己", photo="坐姿-低头.jpg", pos="50% 0%", zoom=1.0,
         kicker="女人，要好好", hero="提升自己",
         points=[("key", "独立生活<br>有自己的底气"), ("blossom", "从容富足<br>每天优雅绽放")],
         cta="你最想先提升哪一个？留言 A 气色 / B 底气 / C 经济独立",
         next="明天｜活成自己的光"),
    dict(n=2, name="活成自己的光", photo="手放胸口.jpg", pos="50% 0%", zoom=1.0,
         kicker="不必等谁来照亮，你就是", hero="自己的光",
         points=[("spark", "有自己的<br>能力"), ("compass", "有自己的<br>方向")],
         cta="你是 A 一直靠自己，还是 B 正在学着靠自己？",
         next="明天｜早上 5 分钟的小习惯"),
    dict(n=3, name="早上5分钟", photo="近照-手托颈.jpg", pos="50% 0%", zoom=1.0,
         kicker="早上先给自己", hero="5 分钟",
         points=[("mirror", "擦好保养品<br>对镜子笑一下"), ("notebook", "写下今天最想<br>完成的一件事")],
         cta="你是 A 起床先看手机，还是 B 先照顾自己？",
         next="明天｜每天 10 分钟，越来越有底气"),
    dict(n=4, name="每天10分钟", photo="站姿-黑旗袍.jpg", pos="62% 6%", zoom=1.55,
         kicker="每天 10 分钟", hero="喂养脑袋",
         points=[("book", "读几页书"), ("headphones", "听一集分享"), ("pen", "抄下一句<br>喜欢的话")],
         cta="你喜欢 A 看书，还是 B 听分享？留言 A 或 B",
         next="明天｜睡前 3 分钟的魔法"),
    dict(n=5, name="睡前3分钟", photo="侧身微笑.jpg", pos="50% 0%", zoom=1.0,
         kicker="睡前 3 分钟，写下", hero="3 件小事",
         points=[("star", "今天做得好的<br>一件事"), ("heart", "今天感谢的<br>一个人"), ("moon", "明天想为自己<br>做的事")],
         cta="留言今天做得最好的一件事，三个字也可以",
         next="明天｜说话的气质"),
    dict(n=6, name="说话慢一点", photo="近照-双手衣领.jpg", pos="50% 0%", zoom=1.0,
         kicker="说话，", hero="慢一点",
         points=[("pause", "说话前<br>先停一秒"), ("bubble", "少说「随便」<br>多说「我想要」")],
         cta="你最常说 A「随便」B「都可以」C「我想要」？",
         next="明天｜挑战最后一天"),
    dict(n=7, name="优雅是养出来的", photo="站姿-黑旗袍.jpg", pos="50% 0%", zoom=1.0,
         kicker="优雅，是一天一天", hero="养出来的",
         points=[("sun", "早上<br>照顾自己"), ("book", "每天<br>读一点书"), ("moon", "睡前<br>肯定自己"),
                 ("bubble", "说话<br>慢一点")],
         cta="坚持到最后的你，留言「完成」🤍",
         next="明天｜送你一张完成卡"),
]

CSS = f"""
@font-face{{font-family:BrandSerif;src:url('{FONTS}/NotoSerifSC-VF.ttf');font-weight:200 900}}
@font-face{{font-family:BrandSans;src:url('{FONTS}/NotoSansSC-VF.ttf');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:BrandSans;color:#FBF3E8;background:#14120A}}
.ph{{position:absolute;inset:0;overflow:hidden}}
.ph img{{position:absolute;width:100%;height:100%;object-fit:cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(20,18,8,.6) 0%,rgba(20,18,8,0) 15%,
  rgba(20,18,8,0) 34%,rgba(14,12,6,.78) 52%,rgba(10,9,5,.96) 72%,rgba(10,9,5,.98) 100%)}}
.frame{{position:absolute;inset:28px;border:1.5px solid rgba(226,184,119,.45);border-radius:6px;pointer-events:none}}
.top{{position:absolute;left:72px;right:72px;top:68px;display:flex;justify-content:space-between;align-items:flex-start}}
.brand{{font-size:26px;font-weight:700;letter-spacing:6px;color:#E2B877}}
.dots{{display:flex;gap:8px;margin-top:16px}}
.dots i{{width:38px;height:5px;border-radius:3px;background:rgba(246,235,221,.3)}}
.dots i.on{{background:#E2B877}}
.day{{text-align:right;font-family:BrandSerif;color:#FBF3E8;text-shadow:0 2px 12px rgba(0,0,0,.5)}}
.day .en{{font-size:22px;letter-spacing:6px;color:#E2B877;font-family:BrandSans;font-weight:600}}
.day .num{{font-size:64px;font-weight:800;line-height:1}}
.day .num small{{font-size:28px;font-weight:600;color:rgba(246,235,221,.75)}}
.txt{{position:absolute;left:72px;right:72px;bottom:62px}}
.kicker{{font-family:BrandSerif;font-weight:700;font-size:46px;color:#F3E9DC;letter-spacing:2px}}
.hero{{font-family:BrandSerif;font-weight:900;font-size:158px;line-height:1.08;letter-spacing:4px;margin-top:4px;
  background:linear-gradient(180deg,#F7DDA8 0%,#E2B877 55%,#C08F4C 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 4px 18px rgba(0,0,0,.45))}}
.cards{{display:grid;gap:18px;margin-top:30px}}
.card{{border:1.5px solid rgba(226,184,119,.5);border-radius:22px;background:rgba(28,25,14,.62);
  padding:22px 14px 20px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center}}
.card svg{{color:#E9C285}}
.card p{{font-size:30px;font-weight:600;line-height:1.35;color:#FBF3E8}}
.cta{{margin-top:24px;padding:18px 28px;border-radius:16px;background:linear-gradient(90deg,#E9C285,#D3A867);
  color:#1E1A0E;font-size:31px;font-weight:800;line-height:1.4;text-align:center}}
.foot{{margin-top:20px;display:flex;justify-content:space-between;font-size:27px;font-weight:600;color:#E9C285}}
.foot .sig{{color:rgba(246,235,221,.8);font-weight:500}}
"""


def page(d):
    n = len(d["points"])
    cols = 4 if n == 4 else n
    isz = 84 if n == 2 else (66 if n == 3 else 58)
    psz = "27px" if n == 4 else ("29px" if n == 3 else "31px")
    dots = "".join(f'<i class="{"on" if i <= d["n"] else ""}"></i>' for i in range(1, 8))
    cards = "".join(f'<div class="card">{icon(ic, isz)}<p style="font-size:{psz}">{t}</p></div>'
                    for ic, t in d["points"])
    img = (PHOTOS / d["photo"]).as_uri()
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class="ph"><img src="{img}" style="object-position:{d['pos']};transform-origin:{d['pos']};transform:scale({d['zoom']})"></div>
<div class="shade"></div><div class="frame"></div>
<div class="top"><div><div class="brand">优雅 7 天挑战</div><div class="dots">{dots}</div></div>
<div class="day"><div class="en">DAY</div><div class="num">{d['n']:02d}<small> / 07</small></div></div></div>
<div class="txt"><div class="kicker">{html.escape(d['kicker'])}</div><div class="hero">{html.escape(d['hero'])}</div>
<div class="cards" style="grid-template-columns:repeat({cols},1fr)">{cards}</div>
<div class="cta">{html.escape(d['cta'])}</div>
<div class="foot"><span>{html.escape(d['next'])}</span><span class="sig">青春逆龄～龄姐姐</span></div></div>
</body></html>"""


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        f = HERE / "_tmp.html"
        for d in DAYS:
            f.write_text(page(d), encoding="utf-8")
            pg.goto(f.as_uri()); pg.wait_for_timeout(400)
            out = HERE / f"第{d['n']}天-{d['name']}.jpg"
            pg.screenshot(path=str(out), type="jpeg", quality=92)
            print(out.name)
        f.unlink()
        b.close()
