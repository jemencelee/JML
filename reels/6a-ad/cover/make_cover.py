"""Reel cover: the smiling frame with the three products, a big question on top, the product line below."""
import pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
INK, ROSE, GOLD = "#2B1E1A", "#D2457A", "#B8894D"
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: "Noto Sans SC"; src: url(../assets/fonts/NotoSansSC-VF.ttf); font-weight: 100 900; }}
@font-face {{ font-family: "Noto Serif SC"; src: url(../assets/fonts/NotoSerifSC-VF.ttf); font-weight: 200 900; }}
body {{ margin: 0; }}
#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Noto Sans SC"; }}
#photo {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform: scale(1.08); transform-origin: 50% 62%; }}
#top {{ position: absolute; left: 0; top: 0; width: 1080px; height: 720px; text-align: center;
  background: linear-gradient(180deg, rgba(251,245,240,.97) 0%, rgba(251,245,240,.94) 80%, rgba(251,245,240,0) 100%); }}
.tag {{ padding-top: 250px; color: #94672E; font-weight: 700; font-size: 36px; letter-spacing: 8px; }}
.l1 {{ font-family: "Noto Serif SC"; font-weight: 900; font-size: 150px; line-height: 1.08; color: {ROSE}; letter-spacing: 4px; }}
.l2 {{ font-family: "Noto Serif SC"; font-weight: 900; font-size: 74px; color: {INK}; letter-spacing: 6px; }}
.st {{ position: absolute; }}
#bot {{ position: absolute; left: 0; right: 0; top: 1530px; display: flex; justify-content: center; }}
.rib {{ display: flex; align-items: center; gap: 16px; padding: 18px 40px; border-radius: 80px; background: rgba(255,255,255,.94);
  box-shadow: 0 12px 30px rgba(120,60,70,.3); border: 3px solid rgba(201,163,106,.9); }}
.chip {{ font-family: "Noto Serif SC"; font-weight: 900; font-size: 46px; color: #fff; padding: 4px 26px; border-radius: 50px;
  background: linear-gradient(135deg, #D9B77F, #B8894D 60%, #9C7440); white-space: nowrap; }}
.plus {{ font-size: 44px; font-weight: 900; color: {GOLD}; }}
.msg {{ font-family: "Noto Serif SC"; font-weight: 900; font-size: 48px; color: {ROSE}; white-space: nowrap; margin-left: 6px; }}
</style></head><body><div id="root">
<img id="photo" src="../assets/outro.jpg">
<div id="top"><div class="tag">— 暗沉一直好不了？—</div><div class="l1">防晒只做一半</div><div class="l2">难怪皮肤不亮！</div>
  <svg class="st" style="left:46px;top:236px" width="56" height="56" viewBox="0 0 60 60"><path d="M30 4 L36 24 L56 30 L36 36 L30 56 L24 36 L4 30 L24 24 Z" fill="{GOLD}"/></svg>
  <svg class="st" style="left:990px;top:250px" width="44" height="44" viewBox="0 0 60 60"><path d="M30 4 L36 24 L56 30 L36 36 L30 56 L24 36 L4 30 L24 24 Z" fill="{ROSE}"/></svg></div>
<div id="bot"><div class="rib"><div class="chip">6A</div><div class="plus">+</div><div class="chip">4号</div><div class="plus">+</div><div class="chip">5号</div><div class="msg">一起擦</div></div></div>
</div></body></html>'''
(here / "cover.html").write_text(html, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((here / "cover.html").as_uri()); pg.wait_for_timeout(800)
    pg.screenshot(path=str(here / "cover.png")); b.close()
