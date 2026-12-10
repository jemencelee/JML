"""优雅 7 天挑战：每晚「今天打卡了吗？」限时动态（1080x1920），跟挑战配图同一套黑金风格。
用法：python3 make_story.py 1   → 限时动态-第1天打卡.jpg（数字 = 今天是第几天）
"""
import pathlib, sys, html
from playwright.sync_api import sync_playwright
from icons import icon, DAY_ICON
from make_images import DAYS, PHOTOS, FONTS

HERE = pathlib.Path(__file__).resolve().parent
# 每天的「今天的小练习」，一句话
PRACTICE = {1: "对自己说一句<br>「我值得变得更好」", 2: "写下一件<br>「我靠自己做到的事」",
            3: "擦好保养品，对镜子笑一下<br>写下今天最想完成的一件事", 4: "读几页书<br>抄下一句喜欢的话",
            5: "睡前写下 3 件小事", 6: "说话前，先停一秒", 7: "选一个最想保持的习惯<br>继续温柔地养下去"}
PHOTO = {1: ("侧身微笑.jpg", "50% 0%"), 2: ("手放胸口.jpg", "50% 0%"), 3: ("近照-手托颈.jpg", "50% 0%"),
         4: ("站姿-黑旗袍.jpg", "62% 0%"), 5: ("坐姿-低头.jpg", "50% 0%"), 6: ("近照-双手衣领.jpg", "50% 0%"),
         7: ("站姿-黑旗袍.jpg", "50% 0%")}

CSS = f"""
@font-face{{font-family:BrandSerif;src:url('{FONTS}/NotoSerifSC-VF.ttf');font-weight:200 900}}
@font-face{{font-family:BrandSans;src:url('{FONTS}/NotoSansSC-VF.ttf');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:BrandSans;color:#FBF3E8;background:#14120A;position:relative}}
.ph{{position:absolute;left:0;top:0;width:1080px;height:1300px;overflow:hidden}}
.ph img{{width:100%;height:100%;object-fit:cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(20,18,8,.55) 0%,rgba(20,18,8,0) 14%,
  rgba(20,18,8,0) 36%,rgba(14,12,6,.8) 54%,rgba(10,9,5,.97) 66%,rgba(10,9,5,1) 100%)}}
.frame{{position:absolute;inset:28px;border:1.5px solid rgba(226,184,119,.45);border-radius:6px}}
.top{{position:absolute;left:0;right:0;top:806px;text-align:center}}
.brand{{font-size:30px;font-weight:700;letter-spacing:8px;color:#E2B877;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.dots{{display:flex;gap:10px;justify-content:center;margin-top:18px}}
.dots i{{width:46px;height:6px;border-radius:3px;background:rgba(246,235,221,.35)}}
.dots i.on{{background:#E2B877}}
.txt{{position:absolute;left:80px;right:80px;top:900px;text-align:center}}
.kicker{{font-family:BrandSerif;font-weight:700;font-size:64px;color:#F3E9DC;letter-spacing:4px}}
.hero{{font-family:BrandSerif;font-weight:900;font-size:170px;line-height:1.1;letter-spacing:4px;
  background:linear-gradient(180deg,#F7DDA8 0%,#E2B877 55%,#C08F4C 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 4px 18px rgba(0,0,0,.45))}}
.card{{margin:34px auto 0;width:820px;border:1.5px solid rgba(226,184,119,.55);border-radius:26px;background:rgba(28,25,14,.7);
  padding:28px 30px;display:flex;align-items:center;gap:28px;text-align:left}}
.card svg{{color:#E9C285;flex:none}}
.card .lab{{font-size:28px;font-weight:700;letter-spacing:3px;color:#E2B877}}
.card p{{font-size:40px;font-weight:700;line-height:1.35;color:#FBF3E8;margin-top:6px}}
.cta{{margin:34px auto 0;width:820px;padding:24px 28px;border-radius:20px;background:linear-gradient(90deg,#E9C285,#D3A867);
  color:#1E1A0E;font-size:40px;font-weight:900;line-height:1.4}}
.foot{{margin-top:30px;font-size:34px;font-weight:600;color:#E9C285}}
.sig{{margin-top:14px;font-size:28px;color:rgba(246,235,221,.75);letter-spacing:3px}}
"""


def page(n):
    d = DAYS[n - 1]
    photo, pos = PHOTO[n]
    dots = "".join(f'<i class="{"on" if i <= n else ""}"></i>' for i in range(1, 8))
    nxt = d["next"].replace("明天｜", "")
    foot = "明早 9 点｜第 %d 天 · %s" % (n + 1, html.escape(nxt)) if n < 7 else "明早 9 点｜送你一张完成卡"
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class="ph"><img src="{(PHOTOS / photo).as_uri()}" style="object-position:{pos}"></div>
<div class="shade"></div><div class="frame"></div>
<div class="top"><div class="brand">优雅 7 天挑战 · 第 {n} 天</div><div class="dots">{dots}</div></div>
<div class="txt"><div class="kicker">今天的你</div><div class="hero">打卡了吗？</div>
<div class="card">{icon(DAY_ICON[n], 96)}<div><div class="lab">今天的小练习｜{html.escape(d['name'])}</div><p>{PRACTICE[n]}</p></div></div>
<div class="cta">{"坚持到最后的你，到专页第 7 天的帖子<br>留言「完成」🤍" if n == 7 else f"做到了，到专页第 {n} 天的帖子<br>留言「打卡」🤍"}</div>
<div class="foot">{foot}</div><div class="sig">青春逆龄～龄姐姐</div></div>
</body></html>"""


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        f = HERE / "_story.html"
        f.write_text(page(n), encoding="utf-8")
        pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        out = HERE / f"限时动态-第{n}天打卡.jpg"
        pg.screenshot(path=str(out), type="jpeg", quality=92)
        f.unlink(); b.close()
        print(out)
