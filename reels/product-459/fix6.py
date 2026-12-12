# Colour-match the table-shot tubes (and the tube tops in the cream close-up) to the hand-held shot
import cv2, numpy as np, sys
sys.path.insert(0,'/tmp/claude-0/s/308885248303/scratchpad/work')
from fix import OUT, FR
from track import track
V='/tmp/claude-0/s/308885248303/scratchpad/v/'
REF=105
t5=cv2.imread(V+'t5mask.png',0); t9=cv2.imread(V+'t9mask.png',0)
def capsplit(m):
    ys=np.nonzero(m)[0]; return ys.max()-110
# hand shot: body L p10/p90 = 80/137, cap L ~169 ; table: body 80/126, cap ~127
def grade_body(L): return 82+(L-80)*(57/46)
def grade_cap(L):  return 255-(255-L)*(86/128)
def shift(m,dx,dy):
    return cv2.warpAffine(m,np.float32([[1,0,dx],[0,1,dy]]),(720,1254))
tr={}
tr.update(track(80,(367,695,70,100),55,95))
tr.update(track(REF,(359,689,70,100),96,118))
r0=tr[REF]
# tubes: (mask, extra dx, extra dy) relative to reference frame 105
TUBES=[(t5,-218,0),(t5,0,0),(t9,0,0)]
def apply(img,body,cap):
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32)
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    h,s=hsv[...,0],hsv[...,1]
    skin=(((h<=11)|(h>=168))&(s>65)).astype(np.float32)
    L=lab[...,0]
    gold=((h>=12)&(h<=32)).astype(np.float32)          # gold body + its white print stays, skin excluded
    gold=np.maximum(gold,(s<60).astype(np.float32))      # white lettering on the body
    wb=cv2.GaussianBlur(body*gold*(1-skin),(0,0),1.5)
    wc=cv2.GaussianBlur(cap,(0,0),1.5)
    Lb=grade_body(L); Lc=grade_cap(L)
    L2=L*(1-wb-wc)+Lb*wb+Lc*wc
    lab[...,0]=np.clip(L2,0,255)
    lab[...,1]+=1.0*wb; lab[...,2]-=2.0*wb          # body hue: a touch less yellow-green, like the hand shot
    return cv2.cvtColor(lab.astype(np.uint8),cv2.COLOR_LAB2BGR)
if __name__=='__main__':
    for i in range(55,119):
        img=cv2.imread(OUT%i)
        dx=tr[i][0]-r0[0]; dy=tr[i][1]-r0[1]
        body=np.zeros((1254,720),np.float32); cap=np.zeros_like(body)
        for m,ex,ey in TUBES:
            mm=shift(m,dx+ex,dy+ey)
            ct=int(capsplit(m)+dy+ey)
            mf=(cv2.erode(mm,np.ones((3,3),np.uint8))>127).astype(np.float32)
            b=mf.copy(); b[ct:]=0; c=mf.copy(); c[:ct]=0
            body=np.maximum(body,b); cap=np.maximum(cap,c)
        cv2.imwrite(OUT%i,apply(img,body,cap))
    # cream close-up: only tube tops (gold) at the bottom of the frame
    for i in range(119,147):
        img=cv2.imread(OUT%i)
        body=np.zeros((1254,720),np.float32); body[1030:]=1
        cv2.imwrite(OUT%i,apply(img,body,np.zeros_like(body)))
    print('ok')
