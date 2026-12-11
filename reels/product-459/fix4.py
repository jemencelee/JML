# Table shots: turn product 4 (pump bottle) into a tube identical to tube 5, labelled 4
import cv2, numpy as np, sys
sys.path.insert(0,'/tmp/claude-0/s/308885248303/scratchpad/work')
from fix import find_digit, glyph, FR, OUT
from track import track
V='/tmp/claude-0/s/308885248303/scratchpad/v/'
REF=105
ref=cv2.imread(OUT%REF).astype(np.float32)
tm=cv2.imread(V+'t5mask.png',0)
# --- plate: tube 5 with its '5' turned into a '4'
m5,bb5=find_digit(ref.astype(np.uint8),359,689,1.3)
H=bb5[3]-bb5[1]; c5=((bb5[0]+bb5[2])/2,(bb5[1]+bb5[3])/2)
lab=cv2.cvtColor(ref.astype(np.uint8),cv2.COLOR_BGR2LAB)[:,:,0]
pix=ref[m5>0]; l=lab[m5>0]; col=pix[l>=np.percentile(l,70)].mean(0)
plate=cv2.inpaint(ref.astype(np.uint8),cv2.dilate(m5,np.ones((3,3),np.uint8),iterations=3),6,cv2.INPAINT_TELEA).astype(np.float32)
a=cv2.GaussianBlur(glyph('4',int(H),col),(0,0),0.35); gh,gw=a.shape
X,Y=int(round(c5[0]-gw/2)),int(round(c5[1]-gh/2))
sh=np.zeros_like(a); sh[1:,1:]=a[:-1,:-1]
roi=plate[Y:Y+gh,X:X+gw]; roi[:]=roi*(1-0.25*sh[...,None]); roi[:]=roi*(1-a[...,None])+col*a[...,None]
# alpha: tube silhouette + its reflection on the table, fading out
alpha=cv2.GaussianBlur(tm.astype(np.float32)/255,(0,0),1.2)
ys,xs=np.nonzero(tm); bot=ys.max()
capcols=tm[bot-20]>0
cx0,cx1=np.nonzero(capcols)[0][[0,-1]]
for y in range(bot-2,1254):
    f=max(0.0,1-(y-bot)/170.0)
    alpha[y,cx0-6:cx1+7]=np.maximum(alpha[y,cx0-6:cx1+7],f*0.9)
alpha=cv2.GaussianBlur(alpha,(0,0),1.0)
DX=-218   # same spacing as between tube 5 and tube 9

def five_tracks():
    t={}
    t.update(track(80,(367,695,70,100),55,95))
    t.update(track(REF,(359,689,70,100),96,118))
    return t
def skin(img):
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    return (((h<=11)|(h>=168))&(s>65)&(s<190)&(v>70)).astype(np.uint8)

if __name__=='__main__':
    tr=five_tracks()
    r0=tr[REF]
    for i in range(55,119):
        img=cv2.imread(OUT%i); orig=cv2.imread(FR%i)
        dx=tr[i][0]-r0[0]+DX; dy=tr[i][1]-r0[1]
        M=np.float32([[1,0,dx],[0,1,dy]])
        P=cv2.warpAffine(plate,M,(720,1254),borderMode=cv2.BORDER_REFLECT)
        A=cv2.warpAffine(alpha,M,(720,1254))
        # remove what is left of the pump bottle around the new tube
        g=np.zeros(img.shape[:2],np.uint8); bgd=np.zeros((1,65)); fgd=np.zeros((1,65))
        cv2.grabCut(orig,g,(int(95+dx+218-(tr[i][0]-r0[0])*0),int(540+dy),140,560),bgd,fgd,4,cv2.GC_INIT_WITH_RECT)
        pump=np.where((g==1)|(g==3),1,0).astype(np.uint8)
        cdx=int(round(tr[i][0]-r0[0])); cdy=int(round(tr[i][1]-r0[1]))
        pump[555+cdy:1180+cdy, 98+cdx:234+cdx]=1   # whole pump bottle + its reflection
        pump=cv2.dilate(pump,np.ones((5,5),np.uint8),iterations=2)
        hole=(pump>0)&(A<0.98)
        base=cv2.inpaint(img,hole.astype(np.uint8),7,cv2.INPAINT_TELEA).astype(np.float32)
        out=base*(1-A[...,None])+P*A[...,None]
        # her fingers stay in front of the tube
        sk=skin(orig)
        if i>95: sk[:]=0          # second table shot: no hand over tube 4
        top=int(612+dy)
        sk[top:]=0
        sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        n,lb,st,_=cv2.connectedComponentsWithStats(sk)
        keep=np.zeros_like(sk)
        for k in range(1,n):
            if st[k][4]>150: keep[lb==k]=1
        ka=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.2)[...,None]
        out=out*(1-ka)+orig.astype(np.float32)*ka
        cv2.imwrite(OUT%i,np.clip(out,0,255).astype(np.uint8))
    print('ok')
