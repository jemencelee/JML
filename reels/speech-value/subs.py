# Clean one-line captions for the 90s cut; text taken from the original burned-in subtitles
# (whisper mishears), timing from whisper on the cut (build/out.words.json).
import json
d=json.load(open('build/out.words.json'))
S=d['segments']
fix={0:'我们常常会羡慕那些站在台上',1:'自信表达的人',2:'觉得他们光芒四射',3:'毫无胆怯',
 13:'练得多了',14:'做事自然就稳了',15:'底气也就长出来了',19:'哪怕只是一点点小小的进步',
 31:'但我一定要勇敢开口'}
merge={12:13,44:45}   # 因为+练得多了, 最后+用一句话送给自己
lines=[]
skip=set()
for i,s in enumerate(S):
    if i in skip: continue
    t=fix.get(i,s['text'].strip()); a,b=s['start'],s['end']
    if i in merge:
        j=merge[i]; t=s['text'].strip()+fix.get(j,S[j]['text'].strip()); b=S[j]['end']; skip.add(j)
    if t.startswith('我真棒'):  # split at 也
        w=s['words']; k=next(x for x in w if x['word'].startswith('也'))
        lines.append((a,k['start'],'我真棒')); lines.append((k['start'],b,t[3:])); continue
    sp={'我愿意撕掉别人给我贴上的标签':7,'不再把别人的要求当成自己的标准':8}
    if t in sp:
        k=sp[t]; m=a+(b-a)*k/len(t)
        lines.append((a,m,t[:k])); lines.append((m,b,t[k:])); continue
    lines.append((a,b,t))
def ts(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60; return f"{h}:{m:02d}:{s:05.2f}"
END=90.25
ev=[]
for k,(a,b,t) in enumerate(lines):
    nb=lines[k+1][0] if k+1<len(lines) else END
    b=min(nb, max(b+0.35, b)) if nb-b<0.6 else b+0.35
    ev.append(f"Dialogue: 0,{ts(a)},{ts(min(b,END))},Cap,,0,0,0,,{t}")
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Noto Sans CJK SC,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,2,0,1,0,2,8,30,30,1430,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open('build/caps.ass','w',encoding='utf-8').write(hdr+"\n".join(ev)+"\n")
for e in ev: print(e.split(',',9)[1],e.split(',',9)[9])
