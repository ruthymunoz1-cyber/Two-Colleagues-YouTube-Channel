import cv2, numpy as np, sys, glob, os
def stats(path, step=3):
    cap=cv2.VideoCapture(path); out=[]; i=0
    while True:
        ok,f=cap.read()
        if not ok: break
        if i%step==0:
            g=cv2.cvtColor(cv2.resize(f,(480,272)),cv2.COLOR_BGR2GRAY)
            out.append(((g>235).mean(), np.percentile(g,99.5)))
        i+=1
    return out
ref=cv2.imread(sys.argv[1]); g=cv2.cvtColor(cv2.resize(ref,(480,272)),cv2.COLOR_BGR2GRAY)
print("STILL bright frac %.4f p99.5 %.0f"%((g>235).mean(),np.percentile(g,99.5)))
for p in sys.argv[2:]:
    s=stats(p); b=[x[0] for x in s]; pk=[x[1] for x in s]
    print("%-28s maxfrac %.4f meanfrac %.4f maxp99.5 %.0f frames>0.01: %d/%d"%(os.path.basename(p),max(b),np.mean(b),max(pk),sum(1 for x in b if x>0.01),len(b)))
