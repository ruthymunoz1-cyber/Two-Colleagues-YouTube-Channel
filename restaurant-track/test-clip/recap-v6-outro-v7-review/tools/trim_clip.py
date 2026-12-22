import subprocess, re, sys
F="C:/Users/labio/AppData/Local/Temp/claude/s/215481677456/scratchpad/ffpy/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
src,dst,head_keep,tail_keep=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
r=subprocess.run([F,"-hide_banner","-i",src,"-af","silencedetect=n=-33dB:d=0.12","-f","null","-"],capture_output=True,text=True).stderr
dur=sum(float(x)*m for x,m in zip(re.search(r"Duration: (\d+):(\d+):([\d.]+)",r).groups(),(3600,60,1)))
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",r)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",r)]
sil=list(zip(st,en+[dur]*(len(st)-len(en))))
start=0.0; end=dur
# leading / trailing silence
if sil and sil[0][0]<0.05: start=max(0,sil[0][1]-head_keep); sil=sil[1:]
if sil and sil[-1][1]>=dur-0.05: end=min(dur,sil[-1][0]+tail_keep); sil=sil[:-1]
segs=[]; cur=start
for a,b in sil:
    if b-a>0.30:
        segs.append((cur,a+0.08)); cur=b-0.08
segs.append((cur,end))
v="".join(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}];" for i,(a,b) in enumerate(segs))
c="".join(f"[v{i}][a{i}]" for i in range(len(segs)))
total=sum(b-a for a,b in segs)
fc=v+f"{c}concat=n={len(segs)}:v=1:a=1[vv][aa];[aa]afade=t=out:st={total-0.04:.3f}:d=0.04[ao]"
subprocess.run([F,"-v","error","-y","-i",src,"-filter_complex",fc,"-map","[vv]","-map","[ao]","-c:v","libx264","-crf","14","-preset","slow","-pix_fmt","yuv420p","-r","25","-c:a","aac","-b:a","192k",dst],check=True)
print(dst,"segs",[(round(a,2),round(b,2)) for a,b in segs],"len %.2f"%total)
