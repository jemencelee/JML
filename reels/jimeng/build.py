"""Jimeng 4/5/6A clip: 1080x1920 with bilingual (zh + en) subtitles."""
import subprocess, pathlib
here = pathlib.Path(__file__).parent
lines = [
    (0.00, 1.86, "防晒 6A，配 4号、5号才有感", "Sunscreen 6A works best with No. 4 and No. 5"),
    (1.86, 3.04, "暗沉、泛黄一直好不了", "Dull, sallow skin that never seems to clear?"),
    (3.04, 4.42, "美白防晒只做了一半", "Your brightening and sun care are only half done"),
    (4.42, 5.72, "没补 6A，白白擦 5号", "Without 6A, No. 5 goes to waste"),
    (5.72, 7.02, "先擦小分子，吸收快", "Small molecules first, they absorb fast"),
    (7.02, 8.28, "吸收后再推开 4号", "Once absorbed, smooth on No. 4"),
    (8.28, 9.22, "防晒就交给它了", "Then let it handle your sun protection"),
    (9.22, 10.08, "让它自然吸收", "Let it absorb naturally"),
]
def t(s):
    return f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Noto Sans CJK SC,68,&H00FFFFFF,&H00FFFFFF,&H00301E10,&H96000000,1,0,0,0,100,100,2,0,1,6,3,8,70,70,190,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
for s, e, zh, en in lines:
    txt = (r"{\fad(120,80)}" + zh + r"\N{\fs48\b1\c&HC8ECFA&\bord5\fsp0}" + en)
    ev.append(f"Dialogue: 0,{t(s)},{t(e)},Sub,,0,0,0,,{txt}")
(here/"subs.ass").write_text(head + "\n".join(ev) + "\n", encoding="utf-8")
subprocess.run(["ffmpeg","-v","error","-y","-i",str(here/"clips/src.mp4"),
  "-vf","scale=-2:1920:flags=lanczos,crop=1080:1920,setsar=1,ass=subs.ass",
  "-c:v","libx264","-preset","slow","-crf","18","-pix_fmt","yuv420p",
  "-c:a","aac","-b:a","192k","-movflags","+faststart",
  str(here/"finals/即梦-4-5-6A-双语字幕.mp4")], check=True, cwd=here)

# ---- end card: comment + follow (endcard.py makes work/endcard.png) ----
subprocess.run(["python3", str(here / "endcard.py")], check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",str(here/"finals/即梦-4-5-6A-双语字幕.mp4"),
  "-loop","1","-t","3.8","-framerate","24","-i",str(here/"work/endcard.png"),
  "-filter_complex","[0:v]fps=24,settb=1/24[m];[1:v]format=yuv420p,setsar=1,fps=24,settb=1/24[ec];[m][ec]xfade=transition=fade:duration=0.4:offset=9.68[v];"
  "[0:a]apad=whole_dur=13.48,afade=t=out:st=9.7:d=0.38[a]",
  "-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","18","-pix_fmt","yuv420p",
  "-c:a","aac","-b:a","192k","-movflags","+faststart","-t","13.48",
  str(here/"finals/即梦-4-5-6A-双语字幕-片尾.mp4")], check=True)

# ---- background music (music.py, original): low under the voice, up on the end card ----
subprocess.run(["python3", str(here / "music.py")], check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",str(here/"finals/即梦-4-5-6A-双语字幕-片尾.mp4"),"-i",str(here/"work/bgm.wav"),
  "-filter_complex",
  "[1:a]lowpass=f=2800,volume='if(lt(t,9.45),0.05,if(lt(t,10.15),0.05+0.25*(t-9.45)/0.7,0.3))':eval=frame[m];"
  "[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
  "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",
  str(here/"finals/即梦-4-5-6A-双语字幕-片尾-音乐.mp4")], check=True)
