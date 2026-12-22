import cv2, numpy as np, sys, os
for p in sys.argv[1:]:
    cap=cv2.VideoCapture(p); base=None; worst=0; wi=0; i=0; fr=cap.get(cv2.CAP_PROP_FPS) or 25
    while True:
        ok,f=cap.read()
        if not ok: break
        g=cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f,(240,136)),cv2.COLOR_BGR2GRAY).astype(np.float32),(9,9),0)
        if base is None: base=g
        d=(g-base)
        # largest positive brightness jump area (>40 levels)
        a=(d>40).mean()
        if a>worst: worst,wi=a,i
        i+=1
    print("%-14s worst bright-rise area %.4f at %.2fs"%(os.path.basename(p),worst,wi/fr))
