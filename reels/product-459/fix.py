import cv2, numpy as np, json, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/tmp/claude-0/s/308885248303/scratchpad/work')
from track import track
FR='/tmp/claude-0/s/308885248303/scratchpad/v/fr/%03d.png'
OUT='/tmp/claude-0/s/308885248303/scratchpad/v/out/%03d.png'
FONT='/usr/share/fonts/opentype/inter/Inter-Regular.otf'

# segment: (key, track box (cx,cy,w,h), first, last, digit center offset at key (dx,dy), new digit)
SEGS=[
 dict(name='A1',key=1, box=(470,1120,64,100), a=1, b=9,  off=(0,16), new='9'),
 dict(name='A2',key=40,box=(484,770,70,110),  a=15,b=54, off=(0,17), new='9'),
 dict(name='B1',key=80,box=(161,795,60,90),   a=55,b=95, off=(0,0),  new='4'),
 dict(name='B2',key=100,box=(152,789,56,84),  a=96,b=118,off=(0,0), new='4'),
]

def L(img): return cv2.cvtColor(img,cv2.COLOR_BGR2LAB)[:,:,0].astype(np.float32)

def find_digit(img, cx, cy, scale):
    """return mask (full-frame) and bbox of the digit near (cx,cy)"""
    hw,hh=int(22*scale),int(30*scale)
    x0,y0,x1,y1=int(cx-hw),int(cy-hh),int(cx+hw),int(cy+hh)
    l=L(img)[y0:y1,x0:x1]
    bg=cv2.medianBlur(l.astype(np.uint8),21).astype(np.float32)
    m=((l-bg)>18).astype(np.uint8)
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    best=None
    for k in range(1,n):
        x,y,w,h,area=st[k]
        if area<15*scale*scale: continue
        d=np.hypot(cen[k][0]-hw,cen[k][1]-hh)
        sc=area-3*d
        if best is None or sc>best[0]: best=(sc,k)
    if best is None: return None
    k=best[1]
    # digit may be split in pieces: take all comps whose bbox overlaps central box of main comp
    x,y,w,h,_=st[k]
    keep=np.zeros_like(m)
    for j in range(1,n):
        xj,yj,wj,hj,aj=st[j]
        if hj<0.45*h: continue  # skip thin separator lines
        if xj<x+w+3 and xj+wj>x-3 and yj<y+h+3 and yj+hj>y-3: keep[lab==j]=1
    ys,xs=np.nonzero(keep)
    full=np.zeros(img.shape[:2],np.uint8); full[y0:y1,x0:x1]=keep
    return full,(x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1)

def glyph(ch, h_px, color, blur_vec=(0,0)):
    S=8; fs=int(h_px*S*1.45)
    font=ImageFont.truetype(FONT,fs)
    im=Image.new('L',(fs*2,fs*2),0); d=ImageDraw.Draw(im)
    d.text((fs//2,fs//4),ch,font=font,fill=255)
    a=np.array(im); ys,xs=np.nonzero(a)
    a=a[ys.min():ys.max()+1, xs.min():xs.max()+1]
    th=h_px; tw=max(1,round(a.shape[1]*th/a.shape[0]))
    a=cv2.resize(a,(tw,th),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    pad=8; a=np.pad(a,pad)
    vx,vy=blur_vec; ln=int(round(np.hypot(vx,vy)))
    if ln>=2:
        k=np.zeros((2*ln+1,2*ln+1),np.float32)
        cv2.line(k,(ln-int(vx/2),ln-int(vy/2)),(ln+int(vx/2),ln+int(vy/2)),1,1)
        k/=k.sum(); a=np.pad(a,ln); a=cv2.filter2D(a,-1,k)
    return a

def process():
    done={}
    for s in SEGS:
        tr=track(s['key'],s['box'],s['a'],s['b'])
        w0=s['box'][2]
        rel=None
        ks=sorted(tr)
        for i in ks:
            t=tr[i]; cx,cy,w,h=t[:4]; sc=w/w0
            img=cv2.imread(FR%i)
            dc=(cx+s['off'][0]*sc, cy+s['off'][1]*sc)
            r=find_digit(img,*dc,sc*(1 if s['name'][0]=='A' else 1))
            if r is None: print('miss',i); continue
            mask,(x0,y0,x1,y1)=r
            # vel
            p=tr.get(i-1,t); q=tr.get(i+1,t)
            v=((q[0]-p[0])/2*0.8,(q[1]-p[1])/2*0.8)
            done[i]=[s,mask,(x0,y0,x1,y1),v]
        # stabilise size and centre within the segment
        seg=[i for i in sorted(done) if done[i][0] is s]
        hs=np.array([done[i][2][3]-done[i][2][1] for i in seg]); hmed=np.median(hs)
        cs=np.array([((done[i][2][0]+done[i][2][2])/2,(done[i][2][1]+done[i][2][3])/2) for i in seg])
        win=3 if s['name'][0]=='A' else 9
        for n,i in enumerate(seg):
            lo,hi=max(0,n-win//2),min(len(seg),n+win//2+1)
            c=np.median(cs[lo:hi],0)
            scl=(done[i][1].shape and 1)
            h=hmed*(tr[i][2]/w0) if s['name'][0]=='B' else float(np.median(hs[max(0,n-2):n+3]))
            done[i][2]=(c[0]-1,c[1]-h/2,c[0]+1,c[1]+h/2)
    return done

def render(i,s,mask,bb,v):
    img=cv2.imread(FR%i)
    x0,y0,x1,y1=bb
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB)
    pix=img[mask>0].astype(np.float32)
    l=lab[:,:,0][mask>0]
    col=pix[l>=np.percentile(l,70)].mean(0)
    em=cv2.dilate(mask,np.ones((3,3),np.uint8),iterations=2)
    # include dark emboss edge just below/right
    em=cv2.dilate(em,np.ones((3,3),np.uint8))
    clean=cv2.inpaint(img,em,5,cv2.INPAINT_TELEA)
    clean=cv2.GaussianBlur(clean,(3,3),0)*(em[...,None]>0)+clean*(em[...,None]==0)
    h=int(round(y1-y0))
    vl=np.hypot(*v); v=(v[0]*min(1,4/vl),v[1]*min(1,4/vl)) if vl>4 else v  # keep legible
    a=glyph(s['new'],h,col,v)
    gh,gw=a.shape
    cx=(x0+x1)/2; cy=(y0+y1)/2
    X=int(round(cx-gw/2)); Y=int(round(cy-gh/2))
    out=clean.astype(np.float32)
    # soft dark emboss shadow (offset 1px down-right)
    sh=np.zeros_like(a); sh[1:,1:]=a[:-1,:-1]
    roi=out[Y:Y+gh,X:X+gw]
    roi[:]=roi*(1-0.25*sh[...,None])
    # slight softening to match video
    a=cv2.GaussianBlur(a,(0,0),0.3)
    roi[:]=roi*(1-a[...,None])+np.array(col)*a[...,None]
    return np.clip(out,0,255).astype(np.uint8)

if __name__=='__main__':
    import os
    os.makedirs(os.path.dirname(OUT),exist_ok=True)
    done=process()
    for i in range(1,242):
        if i in done:
            cv2.imwrite(OUT%i,render(i,*done[i]))
        else:
            cv2.imwrite(OUT%i,cv2.imread(FR%i))
    print('patched',sorted(done))
