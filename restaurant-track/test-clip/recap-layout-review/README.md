# Recap clips for review (Dec 19, 2026)

Video 1 "Taking Orders" recap: 8 questions. James asks (j), Maria answers (m).
All generated with fal OmniHuman 1.5, 1080p, from the locked front-facing stills
(Maria: maria-LOCKED-recap-1920.jpg, James: james-wb-1920.jpg). Audio: ElevenLabs
(James voice c1rY2UegY9FCAFayo2PO "full voiced"; Maria designed voice, eleven_v3).

Lip-sync check method: ffmpeg silencedetect for real pauses, then frames inside and just
outside each pause; mouth should be closed/neutral in the pause.

| File | Line | Lip-sync QA |
|---|---|---|
| j0 | Intro: "Your turn to play. I ask, you answer out loud, then Maria shows the answer." | PASS |
| j1 | Q1 "A customer just sat down. What do you say first?" | PASS |
| m1 | "Can I get you started with something to drink?" (new take, accent fixed, user approved audio) | No real pause to test; looks OK |
| j2 | Q2 "They've had a few minutes with the menu. What do you ask now?" | PASS |
| m2 | "Are you ready to order?" (slowed 0.88) | No real pause to test; looks OK |
| j3 | Q3 "The customer talks too fast. What do you say?" | PASS |
| m3 | "Sorry, could you say that again a little slower?" (earlier test clip) | Pause 1 PASS, pause 2 (~0.1 s) mouth open = known minor desync; user judged usable |
| j4 | Q4 "You only caught part of the order. What do you say?" | PASS |
| m4 | "Let me make sure I got that..." | BORDERLINE: smiling with teeth showing in the 1.5-2.1 s pause |
| j5 | Q5 "Before you walk away, what do you do with the order?" | PASS |
| m5 | "Repeat the whole thing back. So that's..." | BORDERLINE: lips slightly parted in the 1.5-2.0 s pause |
| j6 | Q6 "A burger, medium, no side. What's missing?" | PARTIAL: lips slightly parted in two short gaps |
| m6 | "Just the side. Was that with fries or a salad?" | FAIL: mouth wide open through the 0.8-1.6 s pause |
| j7 | Q7 "They didn't say how they want it cooked. What do you ask?" | PASS |
| m7 | "How would you like that cooked? Only what I still need." | PASS (mouth closed in 1.6-2.6 s pause) |
| j8 | Q8 "Last thing before you leave the table. What do you ask?" | PASS |
| m8 | "Anything else for you?" | No pause to test; looks OK |

Also checked in sampled frames: eyes keep their color (Maria warm amber-brown both eyes),
Maria polo stays solid black, no mist or new objects in the background. Maria blinks/tilts
her head slightly in a few frames. Not yet re-generated: m6 (about $0.63 to try again).
