# Gate report: recap v6 + outro v5 (2026-12-22)

Run against the other session's `recap-v5-outro-qa-gate.md`, on the ASSEMBLED files (not the source clips).

## 1. Script fidelity: PASS (after fix)
- Board phrases match the locked phrase bank in `script-draft.md` (lines 20-28): #6 "How would you like that cooked?", #7 "Was that with fries or a salad?", #8 "Anything else for you?".
- Cause of the v5 bug: clips were generated and assembled in recap-dialogue order (fries first). Fixed by swapping the two Q/A pairs in the edit (j7/m7 = cooked is now slot 6; j6/m6 = fries is slot 7). The two questions are standalone, so no regeneration.
- Evidence: frames pulled during Q6 answer (board writes "How would you like that cooked?" in slot 6), Q7 answer (slot 7 fries) and the final held board (all 8 in order).
- Prompt banners (yellow) updated to match the new order; the Q6 banner overflowed its box in v4/v5, now auto-fits.
- NOT done: speech-to-text of the audio against the script (audio content was verified only by construction: each clip was generated from the script line, see recap-layout-review/README.md). A transcription pass would close this.

## 2. Cross-clip continuity: FAIL (partially mitigated)
- James and Maria stills show different parts of the room (James: doorway/column + shelf; Maria: window/coffee grinder side). Confirmed by direct frame comparison.
- Mitigation only: both videos now use tight close-ups, so the whiteboard, the column-size difference and most of the wall differences are cropped out. A different wall behind each speaker is still visible when cut back to back; James's background also shifts when he leans.
- Real fix (not done): ONE shared room plate/reference for both characters, then regenerate clips. Needed anyway for the cold open and shift scenes.

## 3. Lip sync: pauses PASS; word-level sync NOT VERIFIED
Tool: `tools/lip_gate.py` (MediaPipe face landmarks, inner-lip aperture / face height; closed = < 0.045). Every silence >= 0.15 s (ffmpeg silencedetect -30 dB) on the assembled file is checked; raw output is in `*-gate-output.txt`.
- Recap v6: 69 silences checked, 68 PASS, 1 flagged: 100.95-101.21 (0.26 s) is the instant before Maria's last answer starts (anticipatory mouth opening before the first word). Informational.
- Outro v5: 9 silences, 7 PASS, 2 flagged short gaps (0.16 s inside James's "thick skin" phrase = gap between two words; 0.21 s at the Maria to James handoff). Both < 0.3 s.
- What was wrong before and is fixed: (a) every recap clip kept moving its mouth 0.1-0.4 s after the audio ended (tails now trimmed to last word + 0.04 s); (b) freeze-frame holds/countdowns froze on a mouth-open frame (now a mouth-closed frame picked by the landmark tool); (c) long pauses with the mouth open (m4, m5, m6, j0, j6, close, outro lines): shortened to ~0.15 s in the edit; (d) outro handoffs held an open-mouth first frame (removed).
- The tool's per-segment "lag" output is NOT reliable (scattered +-0.5 s, weak correlation, also on clips that look fine). It was validated only to the extent that a deliberately delayed audio track shifted the reading by the right amount. Do not treat it as proof of word-level sync either way. Ruthy reported timing looked off on recap Q5 and across the outro; this is not explained by editing (cut/audio alignment measured exact, within 0.02 s) so it is in the fal clips themselves. Needs her eyes or a stronger sync model.

## 4. Set dressing: PASS
Blank background whiteboard is no longer visible in either video (tight crops). If a wider shot is ever used again it must either be removed from the plate or carry the show title.
