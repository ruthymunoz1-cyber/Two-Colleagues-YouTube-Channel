import sys, json, cv2, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path="C:/Users/labio/AppData/Local/Temp/claude/s/215481677456/scratchpad/models/face_landmarker.task"), num_faces=1, running_mode=vision.RunningMode.IMAGE))
out = {}
for spec in sys.argv[1:]:
    name, path = spec.split('=')
    cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS); best = (9, 0.0); i = 0
    while i / fps <= 1.3:
        ok, fr = cap.read()
        if not ok: break
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)))
        if r.face_landmarks:
            p = r.face_landmarks[0]; a = abs(p[14].y - p[13].y) / (abs(p[152].y - p[10].y) + 1e-6)
            if a < best[0] - 0.003: best = (a, i / fps)
        i += 1
    out[name] = round(best[1], 3); print(name, round(best[0], 3), round(best[1], 3))
json.dump(out, open("C:/Users/labio/AppData/Local/Temp/claude/s/215481677456/scratchpad/sync/bestframes.json", "w"))
