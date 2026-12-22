# Assembled-cut QA gate

This is a standing checklist. It runs once an episode (or segment) is assembled into its final cut — not on individual source clips — and must pass before it's presented to Ruthy as done. The point of this file: every real problem found in this project so far (reversed phrase order, mismatched rooms, open mouth through a pause) was invisible when reviewing clips one at a time, and only showed up once things were stitched together. Checking clips individually is not a substitute for this gate, and this gate is not optional polish — skipping it is what has been costing the most time and money, because issues get discovered late, after more has been built on top of them.

## 1. Script fidelity

Every spoken/written line in the assembled cut — including board text, on-screen captions, and prompt boxes — gets diffed against the locked script file for that episode. Any mismatch (wrong order, wrong wording, missing line) is a blocking failure, not a note.

## 2. Cross-clip continuity

For every pair of consecutive shots that are supposed to share a location: pull one full frame from each, and compare background elements directly (not just impression) — same objects, same relative scale, same lighting direction. If they don't match, that's a blocking failure, regardless of how good either shot looks in isolation.

## 3. Lip sync, exhaustive not sampled

For every clip with dialogue, in the final assembled file (not the pre-assembly source clip):
1. Run `ffmpeg -af silencedetect=noise=-30dB:d=0.05` to find every real pause.
2. For every pause found, pull a frame inside it and confirm mouth is closed/neutral.
3. Report every pause and its result — not a sample, not "looked fine overall."

## 4. Set dressing check

Anything visible in frame that isn't functional (a prop, a board, a sign) should either be doing something or shouldn't be there. A blank/unused prop sitting in every shot is a failure of this check, the same as a continuity or sync failure.

## Reporting format

For each of the four checks: PASS, with what was verified, or FAIL, with the specific timestamp/frame/line that fails. No check gets marked PASS without the specific evidence that was checked — "looks fine" is not a result.
