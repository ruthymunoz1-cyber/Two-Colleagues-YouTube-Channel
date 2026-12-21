# Benchmark Brief — Two Colleagues English Video Studio

**Purpose:** Ruthy is having a separate tool built to generate/lip-sync these videos more cost-effectively than the current pipeline (fal.ai models via the "Ramping It Up" studio). This brief gives that build a concrete quality bar to test against, using real graded examples from this repo rather than abstract specs.

**Repo:** `https://github.com/ruthymunoz1-cyber/Two-Colleagues-YouTube-Channel`
**Branch:** `claude/channel-content-creation-8ls0uj` (not the default branch — check this one out explicitly)

## Where the test clips are

`restaurant-track/test-clip/recap-layout-review/` — 16 short clips (`j0`–`j8` = James, `m1`–`m8` = Maria) from Video 1's whiteboard recap segment. Each is one line of dialogue, generated from locked reference stills via fal OmniHuman + ElevenLabs audio. That folder's own `README.md` has the full per-clip grading; this brief pulls out the method and the clearest examples.

## Locked identity requirements (must match, not just "close")

- **James's voice:** ElevenLabs voice ID `c1rY2UegY9FCAFayo2PO` ("James - Natural. Conversational, Warm"). No deeper written brief exists beyond this label — if a build claims to sound like James, re-verify against this ID, not a description.
- **Maria's voice:** her own locked designed ElevenLabs voice (`eleven_v3` model) — see `restaurant-track/characters/character-lab-entries.md` for the ID.
- **Wardrobe/appearance:** no lanyards on anyone; James clean-shaven; Maria wears two small studs in each ear (not one, not drop earrings). Full spec and canonical reference images in `restaurant-track/characters/character-lab-entries.md` and `restaurant-track/characters/approved-assets/` (use the `-v2` files, not the originals — those are superseded).

## Lip-sync QA method (how every clip should be graded — by the build itself, ideally, before showing Ruthy)

1. Run `ffmpeg -af silencedetect=noise=-30dB:d=0.05` on the clip's audio to find the real silence/pause windows (not guessed — measured).
2. Pull video frames from inside each pause window, plus a couple just outside its edges.
3. **Pass bar:** mouth is closed or neutral for the duration of a real pause, and only opens/moves when audio resumes.
4. **Fail bar:** mouth is open in an active talking shape *through* a measured silent window — this means the mouth animation isn't actually driven by the audio timing in that section.

## Known-good example: PASS

**`m7.mp4`** — "How would you like that cooked?..." Audio has a genuine ~1-second pause from ~1.56s–2.60s. Checked frame-by-frame across that whole window: mouth stays closed/neutral the entire time, only opens right as speech resumes at the boundary. This is the target: mouth state tracks real audio timing, not a loop or approximation.

## Known-bad example: FAIL

**`m6.mp4`** — "...Was that with fries or a salad?" Audio has a genuine ~0.8-second pause from ~0.83s–1.64s. Checked frame-by-frame: mouth stays wide open in an active talking shape for the *entire* pause and doesn't close at any point in that window. This is the failure mode to avoid — mouth movement that isn't actually locked to when sound is or isn't happening.

## Known borderline example (for calibration, not a hard line)

**`m4.mp4`** — "Let me make sure I got that..." During its ~0.5s pause (~1.52s–2.08s), the mouth holds a static closed-lip smile with teeth showing — not actively talking, but not a fully neutral closed mouth either. Graded borderline, not failed. Useful as a sense of where the line sits between a clear pass and a clear fail.

## Other things worth checking, not just lip sync

- No visual artifacts appearing partway through a clip (a past failed build had a shadow appear on Maria's clothing and a white mist appear behind James mid-shot — regenerated clips should have neither).
- Background/setting stays static across the whole clip (no new objects appearing, no drift).
- Eye color and facial identity stay consistent frame-to-frame (no morphing into a different-looking person mid-clip — this has happened before and is the single biggest red flag to watch for).

## Bottom line for whoever's testing

If this new tool can reproduce `m7`'s result (lip movement that's actually synced to real audio timing, confirmed by measurement, not just eyeballed) at lower cost than the current fal.ai pipeline, and avoid `m6`'s failure mode, that's a genuine win worth switching to. If it can't beat `m6`, it's not ready to replace the current pipeline yet, cost savings aside.
