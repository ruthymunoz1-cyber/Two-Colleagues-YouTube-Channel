"""Exhaustive lip-sync gate on an assembled video, using MediaPipe face landmarks.
usage: python lip_gate.py video.mp4 [--shift SECONDS]
 - measures mouth aperture (inner-lip gap / face height) on every frame
 - PAUSE CHECK: every audio silence >= 0.15 s (silencedetect -30dB): mouth must be closed (aperture < CLOSED)
 - SYNC CHECK: per speech segment, cross-correlation lag between aperture and audio loudness
Prints one PASS/FAIL line per pause and per speech segment."""
import sys, subprocess, struct, math, re
import numpy as np, cv2
import mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision

FF = "C:/Users/labio/AppData/Local/Temp/claude/s/215481677456/scratchpad/ffpy/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
MODEL = "C:/Users/labio/AppData/Local/Temp/claude/s/215481677456/scratchpad/models/face_landmarker.task"
CLOSED = 0.045   # aperture (inner-lip gap / face height) below this = mouth closed/neutral
video = sys.argv[1]
FPS = 25

opts = vision.FaceLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path=MODEL), num_faces=1, running_mode=vision.RunningMode.IMAGE)
lm = vision.FaceLandmarker.create_from_options(opts)
cap = cv2.VideoCapture(video); vfps = cap.get(cv2.CAP_PROP_FPS) or 24
ap = []; ts = []; i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    t = i / vfps; i += 1
    rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
    res = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    if res.face_landmarks:
        p = res.face_landmarks[0]
        gap = abs(p[14].y - p[13].y); face = abs(p[152].y - p[10].y) + 1e-6
        ap.append(gap / face)
    else:
        ap.append(float('nan'))
    ts.append(t)
ap = np.array(ap); ts = np.array(ts); dur = ts[-1] + 1 / vfps
print(f"{video.split('/')[-1]}: {len(ap)} frames @ {vfps:.2f}fps, face found in {np.sum(~np.isnan(ap))}")

# audio
aud = subprocess.run([FF, "-v", "error", "-i", video, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
a = np.frombuffer(aud, dtype=np.int16).astype(float)
hop = 160  # 10 ms
env = np.array([math.sqrt(np.mean(a[k:k + 320] ** 2) + 1e-9) for k in range(0, len(a) - 320, hop)])
et = np.arange(len(env)) * 0.01
# silence windows
txt = subprocess.run([FF, "-hide_banner", "-i", video, "-af", "silencedetect=noise=-30dB:d=0.05", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.-]+)", txt)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", txt)]
if len(st) > len(en): en.append(dur)
pauses = [(max(0, s), e) for s, e in zip(st, en) if e - s >= 0.15]

fails = 0
print("PAUSE CHECK (mouth must be closed inside every silence >= 0.15 s; 0.06 s grace at each edge):")
for s, e in pauses:
    m = (ts >= s + 0.06) & (ts <= e - 0.04)
    if m.sum() == 0: continue
    seg = ap[m]; seg = seg[~np.isnan(seg)]
    if len(seg) == 0: print(f"  {s:6.2f}-{e:6.2f}  NO FACE"); continue
    mx = float(np.max(seg)); ok = mx < CLOSED
    fails += (not ok)
    print(f"  {s:6.2f}-{e:6.2f} ({e-s:.2f}s)  max aperture {mx:.3f}  {'PASS' if ok else 'FAIL (mouth open in silence)'}")

# speech segments = gaps between pauses
bounds = [0.0] + [x for p in pauses for x in p] + [dur]
segs = [(bounds[k], bounds[k + 1]) for k in range(0, len(bounds) - 1, 2) if bounds[k + 1] - bounds[k] >= 0.5]
print("SYNC CHECK (lag of mouth vs sound per speech segment; positive = mouth late; |lag| must be <= 0.12 s):")
apf = np.interp(np.arange(0, dur, 0.01), ts, np.nan_to_num(ap, nan=0.0))
envn = np.interp(np.arange(0, dur, 0.01), et, env)
def z(x): return (x - x.mean()) / (x.std() + 1e-9)
sfail = 0
for s, e in segs:
    i0, i1 = int(s * 100), int(e * 100)
    best = (-9, 0)
    for L in range(-30, 31):  # +-0.3 s
        j0, j1 = i0 + L, i1 + L
        if j0 < 0 or j1 > len(apf): continue
        c = float(np.mean(z(envn[i0:i1]) * z(apf[j0:j1])))
        if c > best[0]: best = (c, L)
    ok = abs(best[1]) <= 12 and best[0] > 0.25
    sfail += (not ok)
    print(f"  {s:6.2f}-{e:6.2f}  lag {best[1]*0.01:+.2f}s  corr {best[0]:.2f}  {'PASS' if ok else 'FAIL'}")
# GLOBAL lag over the whole file (speech frames only), the reliable number
best=(-9,0); tab={}
sp=envn>0.15*np.percentile(envn,95)
for L in range(-50,51):
    idx=np.arange(len(apf)); j=idx+L; m=(j>=0)&(j<len(apf))&sp
    if m.sum()<50: continue
    c=float(np.corrcoef(envn[m],apf[j[m]])[0,1]); tab[L]=c
    if c>best[0]: best=(c,L)
print(f"GLOBAL LAG: mouth vs sound {best[1]*0.01:+.2f}s (corr {best[0]:.2f}, corr at 0 lag {tab.get(0,0):.2f}; positive = mouth late)")
print(f"RESULT: pauses failed {fails}/{len(pauses)}, speech segments failed {sfail}/{len(segs)}")
