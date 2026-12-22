# Findings: Recap v5 + outro test cut (reviewed 2026-12-22)

Independent review of `Two_colleagues_episode_1_recap.mp4` and `two_colleagues_test_outtro.mp4`, checked against the locked script and against each other (not just as isolated clips).

## 1. Board phrase order is wrong (new finding)

Locked phrase bank in `restaurant-track/video-01-taking-orders/script-draft.md`:
- #6 "How would you like that cooked?"
- #7 "Was that with fries or a salad?"

The assembled recap video has these **reversed**: board position 6 shows "Was that with fries or a salad?" and position 7 shows "How would you like that cooked?"

Root cause: the clips in the original `recap-layout-review` batch were generated in this reversed order (see that folder's README: m6 = fries, m7 = cooked) and the mismatch against the script was never caught, because nothing checks the assembled board text against the script — only individual clip quality was reviewed.

**Fix:** either regenerate j6/m6 and j7/m7 in the correct order, or swap their position in the assembly. Then re-check the full 8-item board against the script line by line before calling it done.

## 2. James and Maria are not in the same room (confirmed, Ruthy's finding)

Compared a James frame and a Maria frame directly: the doorway/column structure and wine bottle shelf are at different scale and position, and the whiteboard easel appears much larger/closer in Maria's shot than in James's. These were generated against the same nominal location, but don't match as one continuous space.

**Fix:** regenerate from a single shared background plate/reference (same camera distance, same lens framing) for both characters, not independently composed shots that happen to share a prop list.

## 3. The background whiteboard easel is never used (Ruthy's finding, confirmed)

It sits blank in every frame of both videos. The recap's own graphic overlay (the side panel) is what actually carries the phrase-by-phrase reveal — so the in-scene whiteboard prop has no function and reads as empty set dressing.

**Fix (Ruthy's call to make):** either remove the blank whiteboard prop from the background, or give it an actual purpose (e.g. have it show the "Taking Orders" title or a static logo rather than being blank), since leaving it empty looks unfinished.

## 4. Lip sync: spot check passed, but needs full systematic re-check, not more spot checks

Measured one pause in the outro test (~17.8s-18.3s) against real audio silence timing: mouth closes correctly, only reopens when speech resumes. That's a clean pass. But this doesn't clear the whole video — a single spot check can't prove the rest, and Ruthy's own impression watching it was that timing was off. The only way to actually settle this is the full method, every pause, not another sample.

**Fix:** run the measured method (ffmpeg silencedetect → frame check per window) across **every** detected pause in the final assembled video, not just a sample, and not just on the separate source clips before assembly — timing can shift during editing/trimming, so the assembled file is what needs checking, not just its ingredients.

## Bottom line

None of these four issues could have been caught by reviewing individual clips in isolation — all four are properties of the *assembled* cut. See `recap-v5-outro-qa-gate.md` for the standing check this should go through before anything is presented as finished again.
