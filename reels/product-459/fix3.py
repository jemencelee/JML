# Table shots: replace the crooked original '9' on the third tube with an upright 9 sized like the '5'
import cv2, numpy as np, sys
sys.path.insert(0,'/tmp/claude-0/s/308885248303/scratchpad/work')
from fix import find_digit, glyph, FR, OUT
from track import track
SEGS=[dict(key=80,box=(573,683,70,100),a=55,b=95,five=(367,695)),
      dict(key=100,box=(570,680,70,100),a=96,b=118,five=None)]
def L(img): return cv2.cvtColor(img,cv2.COLOR_BGR2LAB)[:,:,0].astype(np.float32)
for s in SEGS:
    tr=track(s['key'],s['box'],s['a'],s['b'])
    k=cv2.imread(FR%s['key'])
    # height of the '5' on the middle tube in the key frame
    if s['five'] is None:
        # locate the 5 relative to the 9 using the key frame of B1 offset
        s['five']=(s['box'][0]-206,s['box'][1]+12)
    m5,bb5=find_digit(k,*s['five'],1.3)
    H=bb5[3]-bb5[1]
    print('five bbox',bb5,'H',H)
    info={}
    for i in sorted(tr):
        cx,cy=tr[i][:2]
        img=cv2.imread(FR%i)
        r=find_digit(img,cx,cy,1.5)
        if r is None: print('miss',i); continue
        info[i]=r
    seg=sorted(info)
    cs=np.array([((info[i][1][0]+info[i][1][2])/2,(info[i][1][1]+info[i][1][3])/2) for i in seg])
    for n,i in enumerate(seg):
        c=np.median(cs[max(0,n-4):n+5],0)
        mask,bb=info[i]
        img=cv2.imread(OUT%i)
        lab=L(img); pix=img[mask>0].astype(np.float32); l=lab[mask>0]
        col=pix[l>=np.percentile(l,70)].mean(0)
        em=cv2.dilate(mask,np.ones((3,3),np.uint8),iterations=3)
        clean=cv2.inpaint(img,em,6,cv2.INPAINT_TELEA).astype(np.float32)
        a=cv2.GaussianBlur(glyph('9',int(H),col),(0,0),0.35)
        gh,gw=a.shape; X,Y=int(round(c[0]-gw/2)),int(round(c[1]-gh/2))
        sh=np.zeros_like(a); sh[1:,1:]=a[:-1,:-1]
        roi=clean[Y:Y+gh,X:X+gw]; roi[:]=roi*(1-0.25*sh[...,None]); roi[:]=roi*(1-a[...,None])+col*a[...,None]
        cv2.imwrite(OUT%i,np.clip(clean,0,255).astype(np.uint8))
    print('done',seg[0],'-',seg[-1],len(seg))
