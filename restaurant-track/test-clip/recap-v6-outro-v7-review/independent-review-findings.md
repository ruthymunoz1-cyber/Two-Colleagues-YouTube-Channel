# Independent review: recap v6 + outro v7 (2026-12-22)

Checked against `GATE-REPORT.md`'s own claims, on the actual assembled files.

## Confirmed real fixes
- **Shared room:** verified. Pulled a James frame and a Maria frame side by side — same shelf, same bottles, same doorway position/size, same wall tone and light direction. This is a genuine fix, not a partial one.
- **Phrase order (6/7):** verified. Board now reads #6 "How would you like that cooked?", #7 "Was that with fries or a salad?" — matches the locked script.
- **Glare:** no visible lens flare/white glare found in 14 frames sampled across outro v7 (every ~2.5s).

## New issue not caught by the gate report's own tools
**An unexplained person appears in the background of Maria's outro clip.** Sampled frames at 21.5s/22.0s/22.5s show an empty doorway; frames at 23.0s and later show a dark human silhouette standing in it, walking through. This wasn't flagged because `glare.py` only measures near-white pixel share and `facerange.py` only tracks Maria's own face position — neither checks whether a new object/person enters the background mid-clip, which is the exact failure the regeneration prompt says it's trying to avoid ("nothing new appears in the background").

**Recommendation:** add a check for this specifically — e.g., diff a background-only crop (excluding the speaker's face/body region) between the first frame and later frames of each clip, flag anything above a small pixel-difference threshold. Brightness and face-position checks don't cover "did something new walk into frame."

**Update (2026-12-22, Ruthy's call):** Ruthy had already spotted this background figure independently and decided it's acceptable for this clip — not worth a rerun just for that. Not a blocker. (For the record: the glare fix in this round was also Ruthy's catch and request, not a finding from this review — this file only confirmed it was actually fixed.) The gate-expansion recommendation above still stands as a good idea for future clips, just not something to act on retroactively here.

## Not independently re-verified here
- Word-level lip sync (gate report already flags this as NOT VERIFIED — agreed, still open)
- The 11 flagged pause windows in the two gate-output.txt files — not re-checked individually in this pass
