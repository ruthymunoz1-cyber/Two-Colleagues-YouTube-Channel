import subprocess, re, os, wave, struct, math, sys
from PIL import Image, ImageDraw, ImageFont
BASE = 'C:/Users/labio/OneDrive/Ramping It Up Studios/gate-tests/'
CL = BASE + 'recap-layout/clips2/'
OUT = BASE + 'recap-layout/build/'
os.makedirs(OUT, exist_ok=True)
FF = "C:/Users/labio/AppData/Local/Temp/claude/s/215481677456/scratchpad/ffpy/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
W, H, FPS = 1920, 1080, 24
PW = 1100; BX = PW; BW = W - PW
X0 = {'J': 300, 'M': 520}
NAME = {'J': 'JAMES', 'M': 'MARIA'}
CLIPS = {'M3': BASE + 'recap-layout/clips/maria-test-m3.mp4', 'JCLOSE': BASE + 'recap-layout/clips3/final/j-close.mp4', 'MCLOSE': BASE + 'recap-layout/clips3/final/m-close.mp4'}

def run(args):
    r = subprocess.run([FF, '-y', '-hide_banner', '-loglevel', 'error'] + args, capture_output=True, text=True)
    if r.returncode: print(r.stderr); sys.exit(1)

def dur(path):
    r = subprocess.run([FF, '-hide_banner', '-i', path], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))

def clip(n):
    tr = CL + 'trim/' + n + '.mp4'
    if os.path.exists(tr): return tr
    if n.upper() in CLIPS: return CLIPS[n.upper()]
    fx = CL + 'fix/' + n + '.mp4'
    return fx if os.path.exists(fx) else CL + n + '.mp4'

# ---- name tags
fB = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 40)
for k, v in NAME.items():
    im = Image.new('RGBA', (226, 56), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 225, 55), 12, fill=(20, 20, 20, 255)); d.text((113, 28), v, font=fB, fill=(255, 255, 255, 255), anchor='mm')
    im.save(OUT + f'tag-{k}.png')

# ---- timeline: (kind, who, q, clipname)
Q = [('j0', -1)] + []
order = [('j0', None, -1)]
segs = [('say', 'J', -1, 'j0')]
CLIPNO = [1, 2, 3, 4, 5, 7, 6, 8]   # board slot -> clip number (locked phrase bank: #6 cooked, #7 fries)
for q in range(1, 9):
    c = CLIPNO[q - 1]
    segs += [('say', 'J', q - 1, f'j{c}'), ('count', 'J', q - 1, f'j{c}'), ('answer', 'M', q - 1, f'm{c}'), ('hold', 'M', q - 1, f'm{c}')]
segs += [('say', 'J', 99, 'jclose'), ('answer2', 'M', 99, 'mclose'), ('hold', 'M', 99, 'mclose')]

import json as _j
BEST = _j.load(open('C:/Users/labio/AppData/Local/Temp/claude/s/215481677456/scratchpad/sync/bestframes.json'))
def closed_frame(cn):
    fr = OUT + f'cf-{cn}.png'
    if not os.path.exists(fr): run(['-ss', str(BEST.get(cn, 0.0)), '-i', clip(cn), '-frames:v', '1', '-update', '1', fr])
    return fr
frames_of = lambda s: round(s * FPS)
tl = []; t = 0.0; files = []
for i, (kind, who, q, cn) in enumerate(segs):
    src = clip(cn)
    if kind in ('say', 'answer', 'answer2'):
        n = frames_of(dur(src)); d_ = n / FPS
    elif kind == 'count':
        n = frames_of(5.0); d_ = n / FPS
    else:
        n = frames_of(3.0 if q == 99 else (0.6 if q == 7 else 1.0)); d_ = n / FPS
    seg = OUT + f'seg{i:02d}.mp4'
    vf = f"scale=1920:1080,fps={FPS},crop=800:786:{X0[who]}:0,scale={PW}:{H}:flags=lanczos,setsar=1,format=yuv420p"
    fc = f"[0:v]{vf}[b];[b][1:v]overlay={PW-250}:24,format=yuv420p[v]"
    if kind in ('say', 'answer', 'answer2'):
        run(['-i', src, '-i', OUT + f'tag-{who}.png', '-filter_complex', fc + ";[0:a]loudnorm=I=-16:TP=-1.5,aresample=44100,aformat=channel_layouts=mono,apad[a]",
             '-map', '[v]', '-map', '[a]', '-frames:v', str(n), '-t', f'{d_:.4f}', '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', '-ar', '44100', '-ac', '1', seg])
    else:
        if kind == 'hold':   # hold on the NEXT speaker's first frame (mouth closed), not on a frozen open mouth
            nxt = segs[i + 1] if i + 1 < len(segs) else None
            hcn, hwho = (nxt[3], nxt[1]) if nxt else (cn, who)
            fr = closed_frame(hcn)
            tagwho = hwho
            vf = f"scale=1920:1080,fps={FPS},crop=800:786:{X0[hwho]}:0,scale={PW}:{H}:flags=lanczos,setsar=1,format=yuv420p"
            fc = f"[0:v]{vf}[b];[b][1:v]overlay={PW-250}:24,format=yuv420p[v]"
        else:
            fr = closed_frame(cn); tagwho = who
        run(['-loop', '1', '-framerate', str(FPS), '-i', fr, '-i', OUT + f'tag-{tagwho}.png', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono',
             '-filter_complex', fc, '-map', '[v]', '-map', '2:a', '-frames:v', str(n), '-t', f'{d_:.4f}', '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', seg])
    tl.append(dict(t0=t, dur=d_, kind=kind, who=who, q=q)); t += d_; files.append(seg)
total = t; print('total', round(total, 2), 's')
open(OUT + 'list.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
run(['-f', 'concat', '-safe', '0', '-i', OUT + 'list.txt', '-c', 'copy', OUT + 'left.mp4'])

# ---- board
ANS = ["Can I get you started with something to drink?", "Are you ready to order?", "Sorry, could you say that again a little slower?",
       "Let me make sure I got that.", "So that's... (repeat the order back)", "How would you like that cooked?", "Was that with fries or a salad?", "Anything else for you?"]
PROMPT = ["Customer just sat down. You say first...", "They've seen the menu. You ask...", "Customer talks too fast. You say...", "You caught only part of it. You say...",
          "Before you walk away. You...", "They didn't say how they want it cooked. You ask...", "Burger, medium, no side. You ask...", "Last thing before you leave. You ask..."]
fT = ImageFont.truetype('C:/Windows/Fonts/segoeprb.ttf', 44); fP = ImageFont.truetype('C:/Windows/Fonts/segoepr.ttf', 30)
fS = ImageFont.truetype('C:/Windows/Fonts/segoepr.ttf', 37); fN = ImageFont.truetype('C:/Windows/Fonts/segoeprb.ttf', 37)
fBold = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 40)
FITS = {}
def fit(s):
    if s not in FITS:
        sz = 37
        while sz > 22 and ImageFont.truetype('C:/Windows/Fonts/segoepr.ttf', sz).getlength(s) > BW - 190: sz -= 1
        FITS[s] = ImageFont.truetype('C:/Windows/Fonts/segoepr.ttf', sz)
    return FITS[s]
bgr = Image.new('RGB', (BW, H), (120, 80, 45))

def state(sec):
    done = set(); prog = {}; prompt = None; cd = None; qn = -1
    for e in tl:
        if e['t0'] <= sec < e['t0'] + e['dur'] or (sec >= e['t0'] and e is tl[-1]):
            qn = e['q']; prompt = PROMPT[qn] if 0 <= qn < 8 else None
            if e['kind'] == 'count': cd = max(1, 5 - int(sec - e['t0']))
            if e['kind'] == 'answer': prog = {qn: min(1, max(0, (sec - e['t0']) / max(0.1, e['dur'] - 0.2)))}
            break
    for e in tl:
        if e['kind'] == 'answer' and e['t0'] + e['dur'] <= sec + 1e-6: done.add(e['q'])
    return done, prog, prompt, cd, qn

def render(k):
    done, prog, prompt, cd, qn = k
    im = bgr.copy(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((22, 40, BW - 22, 1040), 16, fill=(246, 246, 242))
    d.text((BW // 2, 95), "Taking Orders", font=fT, fill=(25, 70, 170), anchor='mm'); d.line((170, 130, BW - 170, 130), fill=(25, 70, 170), width=4)
    if prompt:
        _sz = 30
        while _sz > 18 and ImageFont.truetype('C:/Windows/Fonts/segoepr.ttf', _sz).getlength(prompt) > BW - 130: _sz -= 1
        d.rounded_rectangle((50, 150, BW - 50, 215), 12, fill=(255, 243, 196)); d.text((BW // 2, 183), prompt, font=ImageFont.truetype('C:/Windows/Fonts/segoepr.ttf', _sz), fill=(120, 70, 0), anchor='mm')
    for i in range(8):
        y = 235 + i * 80; col = (25, 70, 170) if i % 2 == 0 else (190, 40, 40)
        d.text((60, y), f"{i+1}.", font=fN, fill=col); d.line((120, y + 58, BW - 60, y + 58), fill=(205, 205, 200), width=2)
        if i in done: d.text((120, y + (37 - fit(ANS[i]).size) // 2), ANS[i], font=fit(ANS[i]), fill=col)
        elif i in prog and prog[i] > 0:
            tmp = Image.new('RGBA', (BW, 70), (0, 0, 0, 0)); td = ImageDraw.Draw(tmp)
            td.text((0, (37 - fit(ANS[i]).size) // 2), ANS[i], font=fit(ANS[i]), fill=col + (255,))
            cut = int(prog[i] * (BW - 170)); tmp = tmp.crop((0, 0, max(1, cut), 70)); im.paste(tmp, (120, y), tmp)
            d.ellipse((120 + cut - 5, y + 30, 120 + cut + 5, y + 40), fill=(20, 20, 20))
        elif qn == i and not prog: d.text((120, y), "?", font=fS, fill=(160, 160, 160))
    if cd:
        d.ellipse((70, 900, 190, 1020), fill=(255, 255, 255), outline=(190, 40, 40), width=8)
        d.text((130, 962), str(cd), font=ImageFont.truetype('C:/Windows/Fonts/segoeprb.ttf', 70), fill=(190, 40, 40), anchor='mm')
        d.rounded_rectangle((215, 915, BW - 50, 1005), 16, fill=(190, 40, 40)); d.text((215 + (BW - 265) // 2, 960), "YOUR TURN: say it out loud!", font=fBold, fill=(255, 255, 255), anchor='mm')
    return im

p = subprocess.Popen([FF, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{BW}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-an', OUT + 'board.mp4'], stdin=subprocess.PIPE)
cache = {}; n = round(total * FPS)
for f in range(n):
    k = state(f / FPS); kk = (tuple(sorted(k[0])), tuple(sorted((a, round(b, 2)) for a, b in k[1].items())), k[2], k[3], k[4])
    if kk not in cache:
        if len(cache) > 60: cache.clear()
        cache[kk] = render(k).tobytes()
    p.stdin.write(cache[kk])
p.stdin.close(); p.wait()

# ---- tick/ding audio
SR = 44100; buf = bytearray(int((total + 1) * SR) * 2)
def burst(t0, freq, d_, amp):
    for i in range(int(d_ * SR)):
        v = int(amp * math.sin(2 * math.pi * freq * i / SR) * math.exp(-6 * i / (d_ * SR))); j = (int(t0 * SR) + i) * 2
        if j + 2 <= len(buf): buf[j:j + 2] = struct.pack('<h', v)
for e in tl:
    if e['kind'] == 'count':
        for k in range(5): burst(e['t0'] + k, 1000 if k < 4 else 1500, 0.12, 9000)
    if e['kind'] == 'answer': burst(e['t0'], 660, 0.4, 6000)
w = wave.open(OUT + 'fx.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(bytes(buf)); w.close()

final = BASE + 'recap-layout/recap-v6.mp4'
run(['-i', OUT + 'left.mp4', '-i', OUT + 'board.mp4', '-i', OUT + 'fx.wav',
     '-filter_complex', '[0:v][1:v]hstack=inputs=2[v];[0:a][2:a]amix=inputs=2:duration=first:normalize=0[a]',
     '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', final])
print('done', final, round(dur(final), 2))
import json; json.dump(tl, open(OUT + 'tl.json', 'w'))
