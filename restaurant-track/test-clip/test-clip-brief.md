# Test Clip Brief — Production Gate

**Purpose:** Validate the realistic-cinematic approach on a 15–30 second clip **before** committing a full episode. This is the #1 next step in the handoff and the gate for everything downstream.

**Why:** A prior full-AI character video attempt produced detached body parts and missing furniture/environment. Realistic + cinematic + two characters + physical object interaction is the highest-risk combination for that failure. This clip deliberately reproduces that combination at minimal cost.

## The Test

One 15–30 second clip: **the manager hands the server a menu across the counter, the server takes it and opens it.** A single simple hand-off of a single object — the minimal version of exactly what full episodes will require constantly.

### Draft Generation Prompt

```
Realistic cinematic video, warm restaurant interior during pre-shift prep, soft natural
window light. Two people at the service counter. Maria: adult woman, late 20s, medium
olive skin, dark hair in a low bun, brown eyes, black server apron over black polo,
name tag. James: adult man, 40s, light-medium skin, short dark hair graying at the
temples, dark button-down shirt with rolled sleeves, no lanyard or badge.
James picks up a menu from the counter and hands it to Maria. Maria takes the menu
with both hands and opens it, looking down at it. Static camera, medium two-shot,
no camera movement. Natural body mechanics, both characters fully in frame.
```

(Character descriptions are the DRAFT proposals from `../characters/duo-proposals.md` — fine for the test; lock before full production.)

## Pass / Fail Checklist

Watch frame-by-frame at the hand-off moment. **Any one failure = FAIL.**

- [x] Both characters have correct, attached anatomy for the full clip (hands, arms, faces)
- [x] The menu exists continuously — it doesn't appear, vanish, duplicate, or morph
- [x] The hand-off reads as one object passing between two people's hands
- [x] The counter and background furniture remain present and stable
- [x] Both characters remain visually consistent start-to-finish (clothing, hair, face)
- [x] No extra limbs, phantom hands, or merged bodies at the interaction moment

## Outcomes

**PASS →** Lock the cinematic approach. Proceed to reference-image lock and Video 1 production per the script in `../video-01-taking-orders/`.

**FAIL →** Fall back to the still-image format (the handoff's designated fallback, which vidIQ flagged as the more reliable standard for faceless channels):

- Illustrated character cards (consistent still images per character/pose)
- Gentle pan/zoom animation over the cards
- Dual AI voiceover carries the dialogue (unchanged from the cinematic plan)
- Real B-roll for restaurant environment shots
- Animated whiteboard vocabulary + captions (unchanged)

Note: the Video 1 script is written to be **format-agnostic** — dialogue, whiteboard cues, and recap segment work identically in either format; only the scene-direction lines change.

## Model Plan (from the RAMP studio registry, July 2026)

| Model | Price | Role in this project |
|-------|-------|---------------------|
| **Kling v3 Pro (image→video)** | $0.168/s | **Primary.** Cinematic quality, image-to-video (accepts the turnaround sheets), best value in the registry. A 20s test ≈ $3.36. |
| Seedance 2.0 Pro (image→video) | $0.680/s | **Challenger — run ONLY if Kling fails the checklist.** 4× Kling's price; its headline feature (synced audio) is wasted here since we replace clip audio with our own VO + ambience mix. 20s test ≈ $13.60. |
| Seedance 2.0 Fast | $0.242/s | Skip — 720p drafts that cost MORE than Kling Pro's full quality. |
| Hailuo 02 (text→video) | $0.045/s | Never for character scenes (no start image = can't use turnaround sheets). Excellent for cheap establishing/B-roll shots (restaurant exterior, street, city morning). |
| Kling v3 4K | $0.42/s | Not needed — 1080p is fine for YouTube educational; Topaz upscale exists if ever required. |

**Decision rule:** Kling v3 Pro first. Pass → it's the workhorse for all 5 episodes. Fail → pay for one Seedance 2.0 Pro attempt with the same prompt + sheets. Both fail → still-image fallback format (no further model shopping).

## Result Log

| Date | Tool/model | Result | Notes |
|------|-----------|--------|-------|
| 2026-07-19 | Kling v3 Pro | ❌ FAIL (attempt 1) | 15s, 1076×1924 (wrong aspect ratio — start image was baked at 9:16 before the aspect-ratio dropdown was set correctly; fixed in the studio for future runs). Menu morphed mid-clip from a plain single card into a two-page booklet with different art/text between ~7.5s–9s — hard fail per the "menu must not morph" rule. Identity, hands, and background were otherwise clean. |
| 2026-07-19 | Kling v3 Pro | ⚠️ **PASS with a flagged identity-drift issue** (attempt 2) | 15s, 1924×1076 (correct 16:9). Re-composed the two-shot start frame with aspect ratio set correctly first, added explicit menu-continuity language to the motion prompt. Anatomy, menu continuity, hand-off, background stability, and phantom-limb checks all pass. **Camera was not fully static as instructed** — it drifted from a wide two-shot into a tight solo close-up on Maria by ~9s, cropping James out of frame. **2026-07-19, later review at higher zoom: Maria's face shows visible identity drift during that close-up** — eyebrow shape reads thicker/flatter than her locked reference, face structure reads slightly narrower through the lower face. Missed on first QA pass because wide two-shot frames didn't resolve enough facial detail to catch it; caught on closer inspection of the solo close-up stills. Working theory: the uncommanded camera push-in is likely the cause — the larger the reframe away from the start image's original framing, the more room Kling has to improvise facial detail not tied to the reference. |

**VERDICT: CONDITIONAL PASS.** The core anatomy/object-interaction risk (the reason this gate exists) is cleared — no detached limbs, no menu morphing, stable background. However, a real face-identity-drift risk was found during an uncommanded camera move, which directly threatens the character-lock strategy the whole project depends on. Before fully committing Kling v3 Pro as the workhorse for all 5 episodes, run a follow-up test specifically targeting this: generate another short clip that deliberately includes a push-in/close-up on one character, and check identity consistency at the tightest framing. If drift is confirmed as camera-move-correlated, mitigations to try: stronger identity-lock language in video motion prompts (not just still-composition prompts), and/or scene-director guidance to avoid large uncommanded reframes — possibly by keeping shots shorter or re-anchoring each new framing with a fresh reference-locked start image rather than letting one continuous generation drift through multiple framings.

## Lip Sync + Whiteboard Recap Test — Result Log

| Date | Build | Result | Notes |
|------|-------|--------|-------|
| 2026-12-15 | Recap v3 (2m32s, alternating close-ups + whiteboard reveal) | ❌ **FAIL** | Ruthy's review of the full recap cut: **(1) Voice casting:** James does not sound like James — his locked ElevenLabs voice (`c1rY2UegY9FCAFayo2PO`, "James - Natural. Conversational, Warm") does not appear to be the voice actually used in this build; needs to be re-verified/re-applied. Maria's voice is correct and sounds like her. **(2) Lip sync quality:** poor on both speakers — described as "horrendous," not a minor artifact. **(3) Visual artifacts:** a shadow appears on Maria's clothing partway through the clip; a white mist/haze artifact appears behind James partway through. **(4) Pause pacing reads wrong:** the Q→pause→A rhythm is meant to invite the audience to answer along, but with no visual/audio cue marking "this pause is for you," it instead reads as Maria failing to understand James and taking too long to respond — undercutting her character rather than inviting participation. Needs an explicit signal during the pause (on-screen cue, sound cue, or similar) that the question is being posed to the viewer, not just dead air on her face. **(5) Whiteboard mechanic not actually implemented:** a board is present behind each character, but it sits blank/inert — it does not populate with the spoken answer as each line lands. **This is not a nice-to-have — it's the core design of the segment**, per every episode script's recap stage direction: question asked → real pause for the viewer → spoken answer → that phrase is written onto the board, one at a time, so the board is fully revealed exactly as the dialogue finishes. Right now the segment has no board animation syncing to the dialogue, which is also part of why the pauses read as confusing rather than participatory — there's no visual progress for the viewer to track. |

**VERDICT: FAIL.** Do not use this build. A rebuild needs to fix: (1) confirm/re-apply James's locked voice ID before generating any audio; (2) resolve the lip sync quality problem — if it doesn't improve with another attempt, treat it the same as the earlier two-shot lip sync finding and escalate to the shot/reverse-shot team for a root-cause look, not just a retry; (3) regenerate the clips that show the shadow/mist artifacts; (4) add a clear, deliberate cue during each pause marking it as the audience's turn to answer (not silence alone); (5) build the actual whiteboard-reveal animation synced phrase-by-phrase to the dialogue, which was the entire point of this segment and hasn't been attempted yet in any build.

| 2026-12-18 | Recap layout mock-up (split-screen: solo close-up + persistent whiteboard panel) | ✅ **PASS — layout/mechanic approved, placeholder audio only** | Ruthy approved this mock-up. It directly fixes the two structural problems from the v3 FAIL above: **(a) participation cue** — opens with an on-screen line, "Your turn to play. I ask, you answer out loud, then Maria shows the answer," and each question appears in a highlighted prompt box above the board (e.g. "Customer talks too fast. You say…") before the phrase is written in — makes the ask-the-viewer beat explicit instead of reading as Maria stalling. **(b) whiteboard mechanic** — now a persistent split-screen panel (solo speaker close-up on the left, full numbered 8-line board on the right) that fills in one phrase at a time in sync with the spoken line, ends on a fully completed board, closes with the same CTA line as the script ("Next shift, pick one and try it on a real customer..."). Confirmed by sampling 12 frames across the full 2:04 mock-up. **Not yet tested here:** this mock-up is explicitly placeholder audio ("PLACEHOLDER: no voices yet" burned into frame) over what look like static character portraits, not full lip-synced video — the real voice casting (James's correct locked ID), lip sync quality, and the shadow/mist visual artifacts from the v3 FAIL still need to be verified once this approved layout is rebuilt with the actual final video/audio pipeline.
