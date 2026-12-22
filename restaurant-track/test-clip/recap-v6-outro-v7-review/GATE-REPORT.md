# Gate report: recap v6 (shared room) + outro v7 (2026-12-22)

Supersedes the recap-v6 / outro-v5 report. Run on the ASSEMBLED files, against `recap-v5-outro-qa-gate.md`.

## What changed since the last review
1. **Shared room (continuity fix).** Maria's still was rebuilt from James's room plate (`james-wb-1920.jpg`) plus her approved reference only: `maria-SHARED-room-1920.jpg` (included). All 12 Maria clips were regenerated from it (fal OmniHuman v1.5, 1080p). James and Maria now sit in front of the same wall, shelf, doorway and warm light.
2. **Glare fix (outro v7).** Ruthy flagged a white light drifting across the frame in Maria's shots. Cause: Maria's first outro clip `m-o1` (10.9 s) had a travelling lens flare from about 3 s, plus a hallucinated plant behind her left shoulder, a drift to the right (nose x 919 vs ~700), a garbled name tag and a lot of hand movement. Fix: regenerated that line as two pieces (split at the 0.6 s pause: 4.76 s + 6.12 s) with a prompt that pins head, shoulders, hands and lighting ("no lens flare, no glare, no light leaks, nothing new appears in the background"). Recap v6 is unchanged.

## 1. Script fidelity: PASS by construction
- Board order matches the locked phrase bank (6 cooked, 7 fries, 8 anything else), verified from frames in the previous round.
- NOT done: speech-to-text of the audio against the script.

## 2. Cross-clip continuity: PASS after fixes
- Same room and lighting in James and Maria clips (frame sheets compared recap and outro).
- Outro v7: no plant, no glare, name tag reads MARIA, hands down.
- Residual: new `m-o1a` sits slightly right (nose x median 777, range 689-817 vs ~700 elsewhere). Static crop x0=195 for both m-o1 pieces absorbs it.

## 3. Glare / background check (new, `tools/glare.py`, `tools/glare2.py`)
- `glare.py`: share of near-white pixels per frame. Room still = 0.034 (bright window). Clean clips peak at about 0.005. Old `m-o1` peaked at 0.045 with 19 of 93 sampled frames over 0.01.
- Scan of all 12 Maria clips and all James clips: only old `m-o1` flagged. New `m-o1a` / `m-o1b` peak at 0.0048 / 0.0041. Assembled outro-v7 peaks at 0.0079 with 0 of 270 sampled frames over 0.01.
- Face position check (`tools/facerange.py`): new pieces spread 129 px / 73 px (A / B) vs 256 px for the old clip; other Maria clips 34-76 px.
- `glare2.py` (rise vs first frame) is only meaningful within one speaker's clip; it reads high on cuts and head moves. Use `glare.py` as the gate.

## 4. Lip sync: pauses mostly PASS; word-level sync NOT VERIFIED
Tool: `tools/lip_gate.py` (MediaPipe, aperture/face height, closed < 0.045), every silence >= 0.15 s on the assembled file.
- Recap v6: 72 silences, 7 flagged: 27.26-28.41 (frame is Maria's closing smile; visible hold is James mouth closed), 50.15-50.34, 63.94-64.12, 76.10-76.30, 88.06-88.24, 106.99-107.29, 108.79-108.97. All smile-at-end-of-line or gaps <= 0.31 s.
- Outro v7: 11 silences, 4 flagged: 4.43-4.76 (0.34 s, join between the two new m-o1 pieces; a smile, mouth not frozen open), 8.52-8.68, 16.33-16.49, 31.42-31.58 (0.16 s word gaps, aperture 0.07-0.10).
- The "speech segments failed" lag figure is unreliable (scattered, weak correlation) and is not evidence either way. Ruthy earlier reported timing looking off on recap Q5 and in the outro; edit alignment measures exact, so that lives in the fal clips. Needs eyes or a stronger sync model.

## 5. Set dressing: PASS
Whiteboard is cropped out of both videos (appears only in the recap by design).

## Going forward (Ruthy's note)
Keep Maria still when she speaks like James (head, shoulders, hands), keep her clips short (about 6 s or less), no flares or new objects. New clips must pass `glare.py` and `facerange.py` before they are shown.

## Tools
`lip_gate.py`, `glare.py`, `glare2.py`, `facerange.py`, `trim_clip.py` (pause cutter), `bestframe.py`, `build_recap.py`.
