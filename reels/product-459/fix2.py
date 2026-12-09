# Re-do the lift frames: locate tube-3 digit by blurred-template matching, then draw a legible 9
import cv2, numpy as np, sys
sys.path.insert(0,'/tmp/claude-0/s/308885248303/scratchpad/work')
from fix import find_digit, glyph, FR, OUT
# rough manual centres (full-frame px) read off gridded crops
EST={10:(455,985),11:(462,932),12:(471,861),13:(471,825),14:(469,796),
     17:(471,774),18:(473,797),29:(469,817),30:(473,770),31:(473,761)}
def L(img): return cv2.cvtColor(img,cv2.COLOR_BGR2LAB)[:,:,0].astype(np.float32)
# sharp reference digit (the original '5') from frame 21
ref=cv2.imread(FR%21); m,bb=find_digit(ref,474,808+17*0.8,0.8)
x0,y0,x1,y1=bb; P=4
T=L(ref)[y0-P:y1+P,x0-P:x1+P]; Th,Tw=y1-y0,x1-x0
col=ref[m>0].astype(np.float32); ll=L(ref)[m>0]; COL=col[ll>=np.percentile(ll,70)].mean(0)
def vblur(a,n):
    if n<2: return a
    k=np.ones((n,1),np.float32)/n; return cv2.filter2D(np.pad(a,((n,n),(0,0)),mode='edge'),-1,k)[n:-n]
for i,(ex,ey) in EST.items():
    img=cv2.imread(FR%i); l=L(img); best=None
    for s in (0.85,0.92,1.0,1.08):
        t0=cv2.resize(T,None,fx=s,fy=s)
        for n in range(0,26,3):
            t=vblur(t0,n)
            R=30; X0,Y0=int(ex-t.shape[1]/2-R),int(ey-t.shape[0]/2-R)
            reg=l[Y0:Y0+t.shape[0]+2*R, X0:X0+t.shape[1]+2*R]
            r=cv2.matchTemplate(reg,t,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
            if best is None or mv>best[0]:
                best=(mv,X0+ml[0]+t.shape[1]/2,Y0+ml[1]+t.shape[0]/2,s,n)
    mv,cx,cy,s,n=best
    if i==10: cx,cy=466,998   # whole frame smeared: put it on the text column
    h=Th*s; w=Tw*s
    # erase: brighter-than-surround pixels inside the (blur-extended) digit box
    bx0,bx1=int(cx-w/2-4),int(cx+w/2+4); by0,by1=int(cy-h/2-n/2-4),int(cy+h/2+n/2+4)
    sub=l[by0:by1,bx0:bx1]
    bg=cv2.medianBlur(np.clip(l,0,255).astype(np.uint8),31)[by0:by1,bx0:bx1].astype(np.float32)
    mk=np.zeros(l.shape,np.uint8); mk[by0:by1,bx0:bx1]=((sub-bg)>8)
    mk=cv2.dilate(mk,np.ones((3,3),np.uint8),iterations=2)
    clean=cv2.inpaint(img,mk,5,cv2.INPAINT_TELEA).astype(np.float32)
    a=glyph('9',int(round(h)),COL,(0,min(n,5)))   # keep it legible: cap blur at 5px
    a=cv2.GaussianBlur(a,(0,0),0.4)
    gh,gw=a.shape; X,Y=int(round(cx-gw/2)),int(round(cy-gh/2))
    sh=np.zeros_like(a); sh[1:,1:]=a[:-1,:-1]
    roi=clean[Y:Y+gh,X:X+gw]; roi[:]=roi*(1-0.25*sh[...,None]); roi[:]=roi*(1-a[...,None])+COL*a[...,None]
    cv2.imwrite(OUT%i,np.clip(clean,0,255).astype(np.uint8))
    print(i,'score',round(mv,2),'centre',round(cx),round(cy),'scale',s,'blur',n)
