"""渲染三支卡通短片（1080x1920, 30fps）。用法：python3 render.py [片名关键字]"""
import json, sys, subprocess, pathlib, shutil
from playwright.sync_api import sync_playwright
from scripts import VIDEOS
import art

HERE = pathlib.Path(__file__).parent
REPO = HERE.parents[1]
FPS, W, H = 30, 1080, 1920
END = 2.6                       # 结尾卡
LIB = pathlib.Path.home() / ".claude/skills/ghost-editor/library"
MUSIC = LIB / "music/happy-times.mp3"
POP = LIB / "sfx/pop-2.wav"
FINAL = REPO / "reels/cartoon-ads/finals"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#0b0f35;font-family:'Noto Sans CJK SC',sans-serif}
#bg{position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#2b3b8f 0,#172062 45%,#0b0f35 100%)}
.bgstar{position:absolute;width:30px;height:30px}
#chip{position:absolute;top:240px;left:0;right:0;text-align:center}
#chip span{display:inline-block;border:2px solid rgba(232,197,138,.7);border-radius:40px;padding:8px 30px;color:#E8C58A;font-size:30px;letter-spacing:6px;font-family:'Noto Serif CJK SC',serif}
#head{position:absolute;top:320px;left:110px;right:110px;height:270px;text-align:center}
#h1{color:#F3EEFF;font-size:60px;font-weight:700;letter-spacing:4px;font-family:'Noto Serif CJK SC',serif}
#h2{font-size:108px;font-weight:900;letter-spacing:6px;line-height:1.2;font-family:'Noto Serif CJK SC',serif;
 background:linear-gradient(180deg,#FFF1D2 0%,#E8C58A 55%,#C08D4E 100%);-webkit-background-clip:text;color:transparent;
 filter:drop-shadow(0 6px 10px rgba(0,0,0,.35))}
#char{position:absolute;left:190px;top:1080px;width:700px;height:840px;transform-origin:50% 100%}
#char svg{width:100%;height:100%}
#halo{position:absolute;left:240px;top:1130px;width:600px;height:600px;border-radius:50%;background:radial-gradient(rgba(232,197,138,.28),rgba(232,197,138,0) 65%)}
#zone{position:absolute;left:100px;top:595px;width:880px;height:470px}
.item{position:absolute;bottom:0;display:flex;flex-direction:column;align-items:center;transform-origin:50% 100%}
.item svg{width:100%;height:auto}
.item .lab{margin-top:-4px;color:#FBE7BE;font-size:30px;letter-spacing:2px;font-family:'Noto Serif CJK SC',serif;font-weight:700;white-space:nowrap;text-shadow:0 2px 6px rgba(0,0,0,.5)}
.ovl{position:absolute;left:190px;top:20px;width:500px;height:460px}
.ovl svg{width:100%;height:100%}
#cap{position:absolute;left:90px;right:90px;top:1080px;min-height:120px;display:flex;align-items:center;justify-content:center}
#cap div{background:rgba(11,15,53,.82);border:2px solid rgba(232,197,138,.75);border-radius:26px;padding:18px 34px;color:#fff;
 font-size:46px;line-height:1.35;letter-spacing:2px;text-align:center;font-weight:500;text-wrap:balance}
#brand{position:absolute;left:0;right:0;top:1290px;text-align:center;color:rgba(232,197,138,.85);font-size:30px;letter-spacing:6px;font-family:'Noto Serif CJK SC',serif}
#end{position:absolute;inset:0;opacity:0;display:flex;flex-direction:column;align-items:center;padding-top:300px;background:radial-gradient(circle at 50% 40%,#2b3b8f 0,#172062 50%,#0b0f35 100%)}
#end .t1{color:#F3EEFF;font-size:56px;letter-spacing:6px;font-family:'Noto Serif CJK SC',serif}
#end .t2{font-size:120px;font-weight:900;letter-spacing:8px;font-family:'Noto Serif CJK SC',serif;margin-top:8px;
 background:linear-gradient(180deg,#FFF1D2 0%,#E8C58A 55%,#C08D4E 100%);-webkit-background-clip:text;color:transparent}
#end .row{display:flex;gap:30px;align-items:flex-end;margin-top:40px;height:380px}
#end .row svg{height:360px;width:auto}
#end .wa{margin-top:40px;background:#25D366;color:#fff;font-size:44px;font-weight:700;border-radius:60px;padding:18px 46px;letter-spacing:2px}
#end .pg{margin-top:28px;color:#E8C58A;font-size:34px;letter-spacing:4px;font-family:'Noto Serif CJK SC',serif}
#end .ech{position:absolute;top:1330px;left:50%;width:500px;height:600px;margin-left:-250px}
#end .ech svg{width:100%;height:100%}
"""

JS = r"""
const D = window.DATA;
const ease = x => 1 - Math.pow(1 - Math.min(Math.max(x,0),1), 3);
const back = x => { x = Math.min(Math.max(x,0),1); const c=1.9; return 1 + (c+1)*Math.pow(x-1,3) + c*Math.pow(x-1,2); };
function sceneAt(t){ let k=0; D.timing.forEach((s,i)=>{ if(t>=s.start-0.12) k=i; }); return k; }
let lastScene=-1;
function layout(keys){
  const main = keys.filter(k=>!D.overlays.includes(k));
  const n = main.length, Z=880;
  return main.map((k,i)=>{
    const isP = D.products.includes(k);
    let w = isP ? (k=='BIO'?270:136) : (n==1?400:300);
    const gap = n==1?0:(Z - w*n)/(n+1);
    const left = n==1 ? (Z-w)/2 : gap + i*(w+gap);
    return {k, w, left};
  });
}
window.seek = function(t){
  const vEnd = D.voice_end, T = D.total;
  // background stars twinkle
  document.querySelectorAll('.bgstar').forEach((e,i)=>{ e.style.opacity = 0.25 + 0.35*Math.sin(t*2+i*1.7)**2; });
  // end card
  const ein = ease((t - vEnd + 0.2)/0.5);
  document.getElementById('end').style.opacity = ein;
  const k = sceneAt(t), s = D.lines[k], st = D.timing[k].start;
  // headline
  const [a,b] = s.head.split('|');
  if(k!==lastScene){
    document.getElementById('h1').textContent = b===undefined ? '' : a;
    document.getElementById('h2').textContent = b===undefined ? a : b;
    document.getElementById('cap').innerHTML = '<div>'+s.text+'</div>';
    // items
    const prev = lastScene>=0 ? D.lines[lastScene].show : [];
    const L = layout(s.show), zone = document.getElementById('zone');
    zone.innerHTML = '';
    L.forEach((it,i)=>{
      const d = document.createElement('div'); d.className='item'; d.dataset.k=it.k;
      d.dataset.born = prev.includes(it.k) ? -9 : (st - 0.12 + i*0.14);
      d.style.left = it.left+'px'; d.style.width = it.w+'px';
      d.innerHTML = (D.products.includes(it.k) ? D.prodSvg[it.k] + '<div class="lab">'+(it.k.match(/^\d+$/)?it.k+'号':'')+'</div>' : D.iconSvg[it.k]);
      zone.appendChild(d);
    });
    s.show.filter(x=>D.overlays.includes(x)).forEach(x=>{
      const o=document.createElement('div'); o.className='ovl'; o.dataset.born = prev.includes(x)?-9:st+0.2; o.innerHTML=D.ovSvg[x]; zone.appendChild(o);
    });
    lastScene = k;
  }
  const ht = (t - st + 0.12)/0.45;
  const hd = document.getElementById('head'); hd.style.opacity = ease(ht); hd.style.transform = `translateY(${(1-ease(ht))*30}px) scale(${0.94+0.06*back(ht)})`;
  const cp = document.getElementById('cap'); cp.style.opacity = ease((t - st + 0.12)/0.25);
  document.querySelectorAll('#zone .item').forEach(e=>{
    const p = (t - parseFloat(e.dataset.born))/0.5;
    e.style.transform = `translateY(${Math.sin(t*2.2+e.offsetLeft)*6}px) scale(${back(p)})`; e.style.opacity = Math.min(1, p*3);
  });
  document.querySelectorAll('#zone .ovl').forEach(e=>{ const p=(t-parseFloat(e.dataset.born))/0.4; e.style.opacity=ease(p); e.style.transform=`scale(${0.8+0.2*back(p)})`; });
  document.querySelectorAll('.drop').forEach(e=>{ const d=parseFloat(e.style.getPropertyValue('--d')); const y=((t+d)%1.4)/1.4; e.style.opacity = Math.sin(Math.PI*y); });
  document.querySelectorAll('.tw').forEach(e=>{ const d=parseFloat(e.style.getPropertyValue('--d')); e.style.opacity = 0.2+0.8*Math.sin((t+d)*4)**2; });
  // character: bob, mouth, blink
  const f = Math.min(D.env.length-1, Math.floor(t*30));
  const o = t < vEnd ? (D.env[f]*0.75 + (D.env[Math.max(f-1,0)]||0)*0.25) : 0;
  setMouth(o);
  const ch = document.getElementById('char'); ch.style.transform = `translateY(${Math.sin(t*1.6)*6}px) rotate(${Math.sin(t*0.9)*1.2}deg)`;
  const bl = (t % 3.4); const sy = bl < 0.14 ? Math.abs(bl-0.07)/0.07*0.9+0.1 : 1;
  document.getElementById('eyes').setAttribute('transform', `translate(0 280) scale(1 ${sy}) translate(0 -280)`);
  // end card character mouth closed
};
function setMouth(o){
  o = Math.sqrt(Math.min(1, Math.max(0, o))); const w = 26 - 4*o, top = 334 - 2*o, bot = 341 + 40*o;
  document.getElementById('m_out').setAttribute('d', `M${250-w} 336 Q250 ${top-4} ${250+w} 336 Q250 ${bot} ${250-w} 336Z`);
  document.getElementById('m_in').setAttribute('d', o<0.15 ? '' : `M${250-w+7} ${339+2*o} Q250 ${336} ${250+w-7} ${339+2*o} Q250 ${bot-4} ${250-w+7} ${339+2*o}Z`);
  document.getElementById('m_teeth').setAttribute('d', `M${250-w+5} 337 Q250 ${340} ${250+w-5} 337 Q250 ${341+4*o} ${250-w+5} 337Z`);
}
"""

def page(name, lines, tm):
    prod = {k: v[0] for k, v in art.PRODUCTS.items()}
    data = dict(lines=lines, timing=tm["timing"], env=tm["env"], voice_end=tm["voice_end"], total=tm["voice_end"] + END,
                products=list(art.PRODUCTS), overlays=list(art.OVERLAYS), prodSvg=prod, iconSvg=art.ICONS, ovSvg=art.OVERLAYS)
    used = []
    for ln in lines:
        for k in ln["show"]:
            if k in art.PRODUCTS and k not in used: used.append(k)
    stars = "".join(f'<svg class="bgstar" style="left:{x}px;top:{y}px" viewBox="-26 -26 52 52"><path d="M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7Z" fill="#E8C58A"/></svg>'
                    for x, y in [(90, 330), (960, 300), (70, 760), (990, 820), (130, 1080), (950, 1150), (500, 220), (860, 560)])
    endch = art.character().replace('id="', 'id="e_').replace('url(#', 'url(#e_')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div id="bg"></div>{stars}
<div id="chip"><span>龄姐姐 · 保养小教室</span></div>
<div id="head"><div id="h1"></div><div id="h2"></div></div>
<div id="halo"></div><div id="char">{art.character()}</div>
<div id="zone"></div>
<div id="cap"></div>
<div id="end"><div class="t1">想知道怎么用？</div><div class="t2">私讯龄姐姐</div>
 <div class="row">{''.join(art.PRODUCTS[k][0] for k in used)}</div>
 <div class="wa">WhatsApp +6017-853 8513</div><div class="pg">青春逆龄～龄姐姐</div><div class="ech">{endch}</div></div>
<script>window.DATA={json.dumps(data, ensure_ascii=False)};{JS}</script></body></html>"""

def build(name):
    d = HERE / "build" / name
    tm = json.load(open(d / "timing.json"))
    lines = VIDEOS[name]
    html = d / "index.html"; html.write_text(page(name, lines, tm), encoding="utf-8")
    total = tm["voice_end"] + END; n = int(total * FPS)
    fr = d / "frames"; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(html.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        for i in range(n):
            pg.evaluate(f"seek({i / FPS})")
            pg.screenshot(path=str(fr / f"{i:05d}.jpg"), type="jpeg", quality=92)
        b.close()
    # audio: voice + music bed + pops
    pops = []
    prev = []
    for k, ln in enumerate(lines):
        new = [x for x in ln["show"] if x not in prev and x in art.PRODUCTS]
        for j, _ in enumerate(new):
            pops.append(tm["timing"][k]["start"] - 0.1 + j * 0.14)
        prev = ln["show"]
    inputs = ["-i", str(d / "voice.wav"), "-stream_loop", "-1", "-i", str(MUSIC)]
    filt = [f"[2:a]atrim=0:{total},volume=0.10,afade=t=in:d=0.6,afade=t=out:st={total-1.2}:d=1.2[m]"]
    mix = ["[0:a]apad[v]", "[m]"]
    for i, t in enumerate(pops):
        inputs += ["-i", str(POP)]
        filt.append(f"[{i+3}:a]volume=0.35,adelay={int(max(t,0)*1000)}|{int(max(t,0)*1000)}[p{i}]"); mix.append(f"[p{i}]")
    filt.insert(0, "[1:a]aformat=sample_rates=44100:channel_layouts=stereo,apad[v]"); mix[0] = "[v]"
    filt.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{total},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[a]")
    FINAL.mkdir(exist_ok=True)
    out = FINAL / f"卡通-{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fr / "%05d.jpg"), *inputs,
                    "-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    shutil.rmtree(fr)
    print("done", out, round(total, 2))

if __name__ == "__main__":
    want = sys.argv[1] if len(sys.argv) > 1 else ""
    for name in VIDEOS:
        if want in name:
            build(name)
