# Cream close-up (frames 119-146): the pump nozzle at the bottom becomes the top of tube 4
import cv2, numpy as np, sys
sys.path.insert(0,'/tmp/claude-0/s/308885248303/scratchpad/work')
from fix import FR, OUT
from track import track
V='/tmp/claude-0/s/308885248303/scratchpad/v/'
ref=cv2.imread(OUT%105).astype(np.float32)          # tube 5 (table shot) as source
tm=cv2.imread(V+'t5mask.png',0).astype(np.float32)/255
Z=float(sys.argv[1]) if len(sys.argv)>1 else 1.95
src=ref[494-4:494+130, 262-6:452+7]; sm=tm[494-4:494+130, 262-6:452+7]
P=cv2.resize(src,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)
A=cv2.GaussianBlur(cv2.resize(sm,None,fx=Z,fy=Z),(0,0),1.6)
P=cv2.GaussianBlur(P,(0,0),0.9)                     # match the softer focus
KEY=130
def corner(img):
    # top-left corner of the real tube 5 (right edge of frame)
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    return g
tr=track(KEY,(640,1100,90,80),119,146,search=30)
# real tube 5 top-left corner in the key frame -> new tube placement
k=cv2.imread(FR%KEY)
hsv=cv2.cvtColor(k,cv2.COLOR_BGR2HSV)
reg=(hsv[1000:1254,560:720,1]>70)&(hsv[1000:1254,560:720,2]<200)
ys,xs=np.nonzero(reg); x5=560+np.percentile(xs,1); y5=1000+np.percentile(ys,1)
print('tube5 corner',x5,y5)
gap=28*Z
x4=x5-gap-(452-262+13)*Z+6*Z   # left of plate
y4=y5-4*Z
# colour match: plate's left strip vs real tube 5 visible strip
real=k[int(y5)+15:1250,int(x5)+15:715].reshape(-1,3).astype(np.float32)
pl=P[int(15):int(1250-y4)-5, int(6*Z+15):int(6*Z+15+ (715-x5-15))].reshape(-1,3)
gain=real.mean(0)/pl.mean(0); print('gain',gain)
P=np.clip(P*gain,0,255)
for i in range(119,147):
    img=cv2.imread(OUT%i).astype(np.float32)
    dx=tr[i][0]-tr[KEY][0]; dy=tr[i][1]-tr[KEY][1]
    X=int(round(x4+dx)); Y=int(round(y4+dy))
    h=min(P.shape[0],1254-Y); w=P.shape[1]
    x0=max(0,X); x1=min(720,X+w)
    a=A[:h,x0-X:x1-X,None]
    roi=img[Y:Y+h,x0:x1]; roi[:]=roi*(1-a)+P[:h,x0-X:x1-X]*a
    cv2.imwrite(OUT%i,np.clip(img,0,255).astype(np.uint8))
print('ok')
