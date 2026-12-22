import sys, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path="C:/Users/labio/AppData/Local/Temp/claude/s/215481677456/scratchpad/models/face_landmarker.task"), num_faces=1, running_mode=vision.RunningMode.IMAGE))
for p in sys.argv[1:]:
    cap=cv2.VideoCapture(p); xs=[];ys=[];i=0
    while True:
        ok,fr=cap.read()
        if not ok: break
        if i%5==0:
            r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)))
            if r.face_landmarks: xs.append(r.face_landmarks[0][1].x*fr.shape[1]); ys.append(r.face_landmarks[0][1].y*fr.shape[0])
        i+=1
    print("%-22s nose x median %.0f range %.0f-%.0f (spread %.0f) y spread %.0f"%(p.split('/')[-1],np.median(xs),min(xs),max(xs),max(xs)-min(xs),max(ys)-min(ys)))
