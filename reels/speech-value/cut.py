# 90-second highlight cut of 勇敢说出自己的价值 (original already has burned captions + outro).
# Cut points sit in the gaps between the burned-in captions (checked frame by frame).
import subprocess, sys
segs=[(0.00,35.15),(53.40,62.85),(73.30,108.20),(120.40,135.30)]
out=sys.argv[1] if len(sys.argv)>1 else "finals/勇敢说出自己的价值-90秒.mp4"
f=[];v=[]
for i,(a,b) in enumerate(segs):
    d=b-a
    f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04[a{i}]")
    v.append(f"[v{i}][a{i}]")
fc=";".join(f)+";"+"".join(v)+f"concat=n={len(segs)}:v=1:a=1[v][a0];[a0]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(["ffmpeg","-v","error","-y","-i","assets/talk.mp4","-filter_complex",fc,"-map","[v]","-map","[a]",
 "-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-profile:v","high","-r","30",
 "-c:a","aac","-b:a","256k","-ar","48000","-movflags","+faststart",out],check=True)
t=0
for a,b in segs: t+=b-a; print(f"cut at {t:.2f}")
