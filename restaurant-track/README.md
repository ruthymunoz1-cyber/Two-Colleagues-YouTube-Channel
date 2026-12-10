# Restaurant Track — ACTIVE (current priority)

Worker-side restaurant/hospitality English for immigrant workers (B1–B2). vidIQ breakout score **171x** — the #1 niche from the July 2026 Big Three research. The gap: all existing content is customer-side ("how to order food"); nobody makes worker-side content (taking orders, angry customers, kitchen English, shift handovers).

**Source of truth:** [`docs/handoff-2026-07/handoff-v2.md`](../docs/handoff-2026-07/handoff-v2.md)

## Launch Plan (handoff v2)

**Launch batch:** all 5 videos below composed and released together to open the channel, then 3 videos/week ongoing.

| # | Video | Script status | Where |
|---|-------|--------------|-------|
| 1 | How to Take an Order in English — Even When the Customer Speaks Fast | 🟡 Rewritten v4 (Dec 2026, v2/v3 combination per Ruthy's notes) — awaiting Ruthy review | [`video-01-taking-orders/`](video-01-taking-orders/script-draft.md) |
| 2 | When the Customer Is Angry — De-escalation Phrases That Work | 🟡 Rewritten v3 (Dec 2026, v1/v2 combination, same method as V1) — awaiting Ruthy review | [`video-02-angry-customer/`](video-02-angry-customer/script-draft.md) |
| 3 | Kitchen English: What the Chef Is Actually Saying to You | 🟡 Rewritten v3 (Dec 2026, v1/v2 combination, same method as V1) — awaiting Ruthy review | [`video-03-kitchen-english/`](video-03-kitchen-english/script-draft.md) |
| 4 | Calling In Sick — What to Say to Your Manager (Without Feeling Guilty) 🆕 | 🟡 Rewritten v3 (Dec 2026, v1/v2 combination, same method as V1) — awaiting Ruthy review | [`video-04-calling-in-sick/`](video-04-calling-in-sick/script-draft.md) |
| 5 | Shift Handover: Telling the Next Server What They Need to Know 🆕 | 🟡 Rewritten v3 (Dec 2026, v1/v2 combination, same method as V1) — awaiting Ruthy review | [`video-05-shift-handover/`](video-05-shift-handover/script-draft.md) |

## Pipeline

| # | Step (from handoff v2) | Status | Where |
|---|--------------------|--------|-------|
| 1 | 15–30s cinematic test clip — **production gate** | 🟡 **CONDITIONAL PASS 2026-07-19** — anatomy/menu/background risk cleared, but face-identity-drift found during an uncommanded camera close-up; follow-up test needed before Kling v3 Pro is fully locked | [`test-clip/test-clip-brief.md`](test-clip/test-clip-brief.md) |
| 2 | Design + name the duo (server + manager) | ✅ Names LOCKED: Maria + James; turnaround sheets + face closeups approved | [`characters/character-lab-entries.md`](characters/character-lab-entries.md) |
| 3 | Lock reference images | ✅ Both characters' turnaround sheets approved and are the anchor reference for all future scene generation | [`characters/character-lab-entries.md`](characters/character-lab-entries.md) |
| 3a | Lip Sync test on the approved clip | ☐ Not started | [`test-clip/test-clip-brief.md`](test-clip/test-clip-brief.md) |
| 3b | Whiteboard recap segment test | ☐ Not started — standing rule: face/ear closeups in recap framing are production-critical, same rigor as hands | [`characters/character-lab-entries.md`](characters/character-lab-entries.md) |
| 4 | Full scripts for ALL 5 launch videos (each with whiteboard recap) | 🟡 All 5 drafted — awaiting Ruthy review | see launch table above |
| 5 | Dual voiceovers for the launch batch | ☐ Blocked on 4 | — |
| 6 | Compose all 5 episodes; evaluate vs. risk flag before launch + 3/week cadence | ☐ Blocked on 5 | — |

## Tooling (per handoff v2 caveat — vendor is NOT locked, constraints are)

Split pipeline, decided July 2026 after head-to-head review:

| Job | Tool |
|-----|------|
| Keyword research, outliers, title/thumbnail scoring | vidIQ (its unique strength — live YouTube data) |
| Character design + turnaround sheets, video generation (Kling v3 Pro), lip sync, dual-voice dialogue, whiteboard recap segment, clip assembly | **RAMP "Ramping It Up" studio** ([repo](https://github.com/ruthymunoz1-cyber/Ramping-it-up-video-and-content-studio)) — direct frontier models at wholesale rates; has Lip Sync Studio + Avatar Pipeline (vidIQ cannot lip-sync at all) and a purpose-built Whiteboard & Recap Studio |

## Standing Rules (handoff v2)

- **Whiteboard appears ONLY in the end-segment recap** (question → 3s pause → answer). Never during the main dialogue.
- **No captions burned into the video.** Word-timed `.srt` uploaded to YouTube as an optional closed-caption track.
- Every episode ends with the whiteboard recap. Non-negotiable.
- Marcia & Dave (office track) are **never** used here.
- Scripts stay format-agnostic so the still-image fallback remains available.
