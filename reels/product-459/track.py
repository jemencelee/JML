import cv2, numpy as np, json, sys
FR='/tmp/claude-0/s/308885248303/scratchpad/v/fr/%03d.png'
def g(i): return cv2.cvtColor(cv2.imread(FR%i),cv2.COLOR_BGR2GRAY)
def track(key, box, a, b, search=45):
    """box=(cx,cy,w,h) context at keyframe; returns {frame:(cx,cy,w,h)}"""
    out={key:box}
    for rng in (range(key+1,b+1), range(key-1,a-1,-1)):
        cx,cy,w,h=box; prev=g(key)
        tmpl=prev[int(cy-h/2):int(cy+h/2), int(cx-w/2):int(cx+w/2)]
        for i in rng:
            cur=g(i); best=None
            for s in (0.94,0.97,1.0,1.03,1.06):
                tw,th=int(w*s),int(h*s)
                t=cv2.resize(tmpl,(tw,th))
                x0=max(0,int(cx-tw/2-search)); y0=max(0,int(cy-th/2-search))
                x1=min(cur.shape[1],int(cx+tw/2+search)); y1=min(cur.shape[0],int(cy+th/2+search))
                reg=cur[y0:y1,x0:x1]
                if reg.shape[0]<th or reg.shape[1]<tw: continue
                r=cv2.matchTemplate(reg,t,cv2.TM_CCOEFF_NORMED)
                _,mv,_,ml=cv2.minMaxLoc(r)
                if best is None or mv>best[0]: best=(mv,x0+ml[0]+tw/2,y0+ml[1]+th/2,tw,th)
            mv,cx,cy,w,h=best
            tmpl=cur[int(cy-h/2):int(cy+h/2), int(cx-w/2):int(cx+w/2)]
            out[i]=(cx,cy,w,h,round(mv,3))
    return out
if __name__=='__main__':
    # shot A: tube 3 context (digit + JOLI + lines) keyed on frame 40
    A=track(40,(484,770,70,110),1,54)
    B1=track(80,(161,795,60,90),55,95)
    B2k=96
    json.dump({'A':A,'B1':B1},open('/tmp/claude-0/s/308885248303/scratchpad/work/tracks.json','w'))
    for k,v in sorted(A.items()): print('A',k,[round(x) if isinstance(x,float) else x for x in v])
