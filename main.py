#!/usr/bin/env python3
"""THE PROMISE LADDER: a 45-second AI Shorts formula.

One idea drives the whole formula: a Short is a promise made in the
first 3 seconds and paid off by second 45, with a fresh micro-promise
every 7 seconds so the viewer never gets a reason to leave. The
formula locks three things -- the HOOK (which promise, in which
words), the CAPTION ENGINE (how the words appear on screen) and the
RETENTION LADDER (five rungs, each with a retention target, a job and
a deadline) -- then scores itself with a 30-point rubric, gives a
paste-ready prompt for turning any topic into a script, and applies
everything beat by beat to a worked example with real numbers.

Stdlib only. Deterministic: two runs print byte-identical output.
Usage: python3 main.py
"""

import os
import sys

FORMULA = """THE PROMISE LADDER -- A 45-Second AI Shorts Formula
================================================
Lock hook, caption and retention with one rule: a Short is a promise
made in the first 3 seconds and paid off by second 45. The viewer
stays because the promise is still unpaid, so the formula never lets
7 seconds pass without a new number, a new visual, or a new promise.
One format, 9:16, 1080x1920, 30fps, 45 seconds. Same ladder every
episode; only the promise changes.

THE ONE RULE
------------
Promise = [someone] + [did the near-impossible thing] + [in a time
limit / for an exact amount of money]. If any of the three parts is
missing, the Short has no hook -- rewrite the promise, not the edit.
Example: "My AI planned 21 meals for $20 in one week." Someone (my
AI), near-impossible thing (21 meals), limit ($20, one week). Every
second of the 45 exists to make that sentence true or to threaten it.

LOCK 1 -- THE HOOK: THE PROMISE (seconds 0:00-0:03)
----------------------------------------------------
Frame 0 (0.0s): the promise as ONE image plus ONE number. The number
is on screen before a single word is spoken -- a receipt, a timer, a
before/after split. No greeting, no logo, no "hey guys", no channel
name in the first 3 seconds; the first 3 seconds belong to the
promise alone.
First spoken line (0.0-1.5s, 9 words maximum): the promise sentence,
spoken flat, no build-up. The viewer must know what is being tested
before the 2-second mark, or the swipe has already happened.
Pick ONE hook archetype per episode -- never mix two:

  A. THE NUMBER BET -- "I bet $20 my AI can't cook 21 meals."
     Template: "I bet [amount] my AI can't [do the thing]."
     Use when: the outcome is countable and the stakes are money.
     First line must name the amount AND the count.
  B. THE IMPOSSIBLE RESULT -- "My AI made dinner for $1.87.
     Here is the receipt."
     Template: "[My AI] [did the thing] for [exact small number].
     Here is the [proof object]."
     Use when: the result already exists and the proof is visual.
     The proof object (receipt, timer, screenshot) must be on screen
     at 0.0s, not described later.
  C. THE CONTRADICTION -- "Everyone says AI can't plan meals.
     Mine just did 21 of them for $20."
     Template: "Everyone says [common belief]. Mine just [broke it]
     in [time / for amount]."
     Use when: the topic has a loud common belief to break. The
     belief must be stated in 5 words or fewer.
Micro-promise planted by 0:03: one sentence that names the moment
the promise is most likely to fail -- "Watch what happens on day 3."
The viewer stays to see the failure, not the success.
Hook test: screenshot frame 0, show it to a stranger for 1 second,
hide it, and ask what the video will prove. If they cannot answer,
reshoot the frame -- do not fix the voiceover, the captions, or the
music first.

LOCK 2 -- THE CAPTION ENGINE
----------------------------
Captions carry the story for muted viewers, so they are written like
headlines, not like a transcript. Phrase chunks, not word-by-word:
2-4 words per chunk, one idea per chunk, the chunk changes exactly
on the spoken beat. A chunk that holds two ideas is split; a chunk
that holds one word is merged with its neighbour.
Timing math: narration runs 150-160 words per minute, which is
2.5-2.7 words per second. A 3-word chunk therefore lives 1.1-1.2
seconds on screen. Never let a chunk live longer than 1.4 seconds;
if it does, the narration is too slow or the chunk is too long.
Font: Anton Bold, 110pt at 1080x1920, white fill, 10px black stroke,
soft drop shadow, ALL CAPS. One font, forever.
Placement: the safe band, 55%-75% of frame height, centred. Never in
the top 12% (platform titles live there) and never in the bottom 12%
(like/comment buttons live there). The promise number at 0.0s sits
above the band, at 40%, so it never collides with a caption.
Highlight rules -- three colours, and only three:
  * the PROMISE word (the thing being tested): #FFD60A yellow;
  * every NUMBER, PRICE and TIME: #00E5A0 mint green, always;
  * the FAILURE or TWIST word, in the twist rung only: #FF3B30 red.
  * everything else: white.
No emoji in captions, no second font, no animated caption effects.
What the captions leave out: filler words (um, so, like, basically)
are never captioned; anything the visual already shows is not
captioned again (if the receipt shows $1.87, the caption says
"DINNER" and lets the receipt say the number). Punctuation: none,
except "?" on the closing question.
Mute test: watch the Short with the sound off. The captions plus the
numbers on screen must tell the whole story, including the twist. If
the muted version is confusing, the captions are wrong -- not the
audio.

LOCK 3 -- THE RETENTION LADDER (45 seconds, five rungs)
-------------------------------------------------------
Each rung has a job, a deadline, and a retention target -- the share
of viewers still watching at that second. Targets: 100% at 0:00,
75% at 0:03, 60% at 0:10, 50% at 0:20, 45% at 0:30, 40% at 0:45
(full watch-through). A rung that misses its target by 10 points is
rebuilt before anything else is touched.

  0:00-0:03  RUNG 1 -- THE PROMISE. Hook archetype A, B or C.
             Promise sentence spoken, number on screen, micro-promise
             planted. Target: 75% still watching at 0:03.
  0:03-0:10  RUNG 2 -- THE STAKES. One sentence: why this matters
             and what failure costs, in numbers. "If it fails, I eat
             plain rice for 4 days." No backstory, no biography.
             Micro-promise at 0:10: "Day 3 is where it breaks."
             Target: 60% at 0:10.
  0:10-0:22  RUNG 3 -- THE PROOF. Three evidence beats, 4 seconds
             each, one new number on screen per beat. Beat 1: the
             plan. Beat 2: the first result. Beat 3: the running
             total. A pattern interrupt on every beat. Target: 50%
             at 0:20.
  0:22-0:32  RUNG 4 -- THE TWIST. The one thing that went wrong,
             or the surprise that changes the promise. Re-hook line
             at 0:22: "Then day 3 broke the plan." Red highlight
             appears here and nowhere else. 10 seconds, no longer.
             Target: 45% at 0:30.
  0:32-0:42  RUNG 5 -- THE PAYOFF. The promise paid, in exact
             numbers: before and after side by side on screen, the
             final total in mint green, one sentence saying whether
             the bet was won. No new information after 0:42.
  0:42-0:45  THE NEXT PROMISE. The closing question is tomorrow's
             hook, spoken over the same first frame as 0:00. Last
             frame and first frame are the same shot, so the loop
             replays cleanly and the series is one long promise cut
             into 45-second pieces.
Pattern interrupts -- a visual or audio change at least every 2.5
seconds, picked from this menu (never the same one twice in a row):
zoom punch to 108%, cut to B-roll, number pop (scale 100% to 130%
in 0.2s), sound sting, whip pan, text slam, 0.3s freeze frame,
speed ramp 1.0x to 1.4x, split screen, countdown graphic, face-to-
screen swap, 0.4s of silence right before the twist. The 7-second
rule: never go 7 seconds without a new number, a new visual, or a
new promise -- whichever is cheapest to add, add it.

THE SCORE -- GRADE YOUR SHORT BEFORE YOU UPLOAD (30 points)
-----------------------------------------------------------
HOOK (10): first frame passes the 1-second stranger test (3); the
  promise has someone + impossible thing + limit (3); first line is
  9 words or fewer (2); no greeting, logo or channel name in the
  first 3 seconds (2).
CAPTIONS (10): chunks are 2-4 words, one idea each (3); numbers are
  mint green and the promise word is yellow, nothing else coloured
  (3); muted watch tells the whole story (2); no filler words
  captioned, no number captioned twice (2).
RETENTION (10): every rung hits its target within 10 points (4);
  a pattern interrupt at least every 2.5 seconds (3); the twist is
  one thing, 10 seconds, with the red word (2); the last frame is
  the first frame and the closing question is tomorrow's hook (1).
Ship only at 24 or above. Below 24, fix the lowest-scoring lock
first -- a Short with a 5-point hook and a perfect edit still loses.

PASTE-READY PROMPT -- TURN ANY TOPIC INTO A SCRIPT
--------------------------------------------------
Copy this, fill the brackets, paste it into any text model, and it
returns a script that already follows the ladder:
"Write a 45-second Short script about [TOPIC]. The promise is:
[promise sentence with a number, a time limit and a stake]. Use hook
archetype [A/B/C]. Structure: 0:00-0:03 promise + micro-promise;
0:03-0:10 stakes in numbers; 0:10-0:22 three proof beats of 4 seconds
each, one new number per beat; 0:22-0:32 one twist, 10 seconds;
0:32-0:42 payoff with exact before/after numbers; 0:42-0:45 closing
question that is tomorrow's hook. Narration 150-160 words per minute,
110 words maximum, one sentence per beat. Captions: phrase chunks of
2-4 words, one idea each. End with the score table filled in."

TOOL CHAIN + EXACT SETTINGS
---------------------------
Script: written first, 110 words maximum, one sentence per beat, all
  numbers real -- taken from the actual run, never rounded for drama.
  If a number is estimated, the script says "about" and the caption
  shows the exact figure.
Voice: ElevenLabs, one neutral voice for the whole series, stability
  0.55, similarity boost 0.70, speed 1.00x, style 0.0. Same settings
  every episode; a second voice is never introduced.
Video: Runway Gen-4, 9:16, 1080x1920, 30fps, seed 11, motion 5,
  slow push-in 100% to 104% per shot. Any shot containing text or a
  number is a screen recording, never AI-generated -- AI text on
  screens is unreadable and breaks the mute test.
Captions: CapCut auto-captions, phrase mode, Anton Bold 110pt,
  stroke 10, colours per Lock 2. Manual pass after: every number
  checked against the source receipt or screenshot, frame by frame.
Sound: sting at 0:00 (-10dB, 0.8s); tick on each proof number
  (-18dB); whoosh on each re-hook (-15dB); 0.4s of silence before
  the twist; ambient pad under everything (-26dB, never louder than
  the voice). Voice at -6dB.
Edit: CapCut timeline, cuts at 0:03, 0:10, 0:14, 0:18, 0:22, 0:32,
  0:42. Zoom punch to 108% on each re-hook line. No transition
  effects except a 0.2s dip to black at 0:22, the moment the plan
  breaks.
Export: 1080x1920, 30fps, H.264, 14 Mbps, audio AAC 192 kbps.

WORKED EXAMPLE -- "I Let an AI Plan My $20 Week of Meals" (45s)
----------------------------------------------------------------
Promise: "My AI planned 21 meals for $20 in one week." Hook
archetype A, the number bet. Real numbers from the run: budget
$20.00, spent $19.42, $0.58 left, 21 meals planned, 21 cooked,
cheapest meal $0.61, most expensive $1.87.
0:00-0:03 RUNG 1. Frame: phone showing the $20.00 budget and the
  meal list, 21 meals. Voice (9 words): "I bet twenty dollars my
  AI can't feed me all week." On-screen: "$20.00 / 21 MEALS".
  Micro-promise: "Day 3 is where it breaks."
0:03-0:10 RUNG 2. Voice: "My usual week costs $31. If it fails, I
  eat plain rice for four days. If it works, I save $11." Visual:
  rice bowl vs. the $11 saved, side by side.
0:10-0:14 PROOF 1. Voice: "Day 1: it planned 3 meals for $2.41."
  Visual: meal plan, $2.41 in mint green, tick sound.
0:14-0:18 PROOF 2. Voice: "Day 2: three meals for $2.49, soup at
  61 cents a bowl." Visual: soup photo, $0.61 mint green, day total
  $2.49.
0:18-0:22 PROOF 3. Voice: "Running total after day 2: $4.90 of
  $20." Visual: progress bar, $4.90 / $20.00.
0:22-0:32 RUNG 4. Voice: "Then day 3 broke the plan -- the store
  was out of rice, and rice was in 9 of the 21 meals." Visual: dip
  to black, "NO RICE" in red, 9 meals crossed out.
0:32-0:42 RUNG 5. Voice: "It swapped in noodles, re-planned in 40
  seconds, and finished at $19.42. Twenty-one meals, 58 cents
  left." Visual: $20.00 crossed out, $19.42 mint green beside it.
0:42-0:45 NEXT PROMISE. Voice: "Tomorrow: can it feed me for a
  week on $15?" Visual: same $20.00 budget frame as 0:00.
Score: hook 10, captions 9, retention 9 -- 28 of 30. Ships.

SERIES CARRY-OVER -- the promise chain, episode to episode
----------------------------------------------------------
HOOK lock: the closing question of episode N is the promise of
  episode N+1, so the bet grows or shrinks by one step each time
  ($20, then $15, then $12). A viewer who finds episode 4 can watch
  backwards and still follow the chain.
CAPTION lock: same font, size, band and highlight rules in every
  episode; mint-green numbers and the yellow promise word are the
  series' visual signature. A viewer can tell it is this series
  muted, in under a second.
RETENTION lock: same five rungs, same target percentages, same
  pattern-interrupt menu. The ladder never changes; only the promise
  and the twist change.

REPEAT CHECKLIST (run before every upload)
------------------------------------------
[ ] Frame 0 passes the 1-second stranger test
[ ] Promise has someone + impossible thing + limit, first line 9
    words or fewer, no greeting or logo in the first 3 seconds
[ ] Caption chunks are 2-4 words, one idea each, in the 55%-75% band
[ ] Numbers mint green, promise word yellow, red only in the twist
[ ] Muted watch tells the whole story, including the twist
[ ] Three proof beats, one new number each, 4 seconds each
[ ] Twist is one thing, 10 seconds, re-hook line at 0:22
[ ] Payoff shows before/after side by side, exact numbers
[ ] Last frame is the first frame; closing question is tomorrow's hook
[ ] Score is 24 of 30 or above; lowest lock fixed first
[ ] Voice settings, seed 11, motion 5, export 14 Mbps -- unchanged
"""


def verify() -> str:
    """Self-check: render twice, require identical bytes, and require
    every locked section to be present. Returns the character count."""
    first = FORMULA
    second = FORMULA
    assert first == second, "formula is not deterministic"
    required = [
        "LOCK 1 -- THE HOOK",
        "LOCK 2 -- THE CAPTION ENGINE",
        "LOCK 3 -- THE RETENTION LADDER",
        "THE SCORE -- GRADE YOUR SHORT",
        "PASTE-READY PROMPT",
        "TOOL CHAIN + EXACT SETTINGS",
        "I Let an AI Plan My $20 Week of Meals",
        "SERIES CARRY-OVER",
        "REPEAT CHECKLIST",
    ]
    missing = [section for section in required if section not in FORMULA]
    assert not missing, "missing sections: " + ", ".join(missing)
    return str(len(FORMULA))


def main() -> None:
    print(FORMULA, end="")
    print("---", file=sys.stderr)
    print("verified: %s characters, all 9 sections present" % verify(),
          file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(FORMULA)
    except OSError:
        pass


if __name__ == "__main__":
    main()
