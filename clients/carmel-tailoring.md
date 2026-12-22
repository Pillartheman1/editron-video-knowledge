# Carmel Tailoring

Client Daniel makes videos for (work started 20 Dec 2026). On-camera presenter: **Moon**. Style reference: Daniel's earlier Carmel Tailoring videos in Google Drive (https://drive.google.com/drive/folders/1Y8PSfY5dQfeTPo-ZU3r2weOd9IezdCMz), **especially the more recent ones** (Drive Projects 11–14), because they follow the same style. Daniel pointed the bot to these on 22 Dec 2026.

**Video 1** is a store walkthrough announcing the move to a new, bigger space: a doubled fabric library (Loro Piana, Zegna, Holland and Sherry, Scabal) and an exclusive Indiana partnership with LGFG Fashion House. It is like the Zaidi event walkthrough, **only with A-roll instead of pure voiceover**, and it needs a lot of B-roll. Horizontal 1920×1080, 29.97 fps (30000/1001). The approved cut is **Round 7** (`carmel_v2_broll_r7_share.mp4`, 58.39 s, −13.3 LUFS, −1.3 dBTP), which Daniel approved on 22 Dec 2026 with "VERY GOOD! you nailed it."

## 1. What went wrong before Round 7 (so it doesn't happen again)
- 20 Dec: B-roll selection "still really bad".
- 21 Dec: Daniel agreed ("yeah pretty much") with the diagnosis: shot motion had been judged from **sparse contact sheets instead of real playback**; **literal keyword-matching** forced mediocre coverage onto script lines instead of the strongest cinematic shots (including dedicated montage footage); framing and continuity were weak (presenter filmed from behind, flat shots, a clip cut before the action finished, two halves of the same pan with a jump between them).
- 22 Dec: "still really struggling"; then, after studying his past Carmel videos, the pass "did not have nearly enough B-roll".
- Round 6 → Round 7 feedback: some B-roll was shaky; pan / pull-away shots **included both directions** (camera moves right, stops, then moves left); Moon's mouth is visibly moving in silent B-roll; not enough of Moon's tour of the place.

## 2. Shot hierarchy (Daniel, 22 Dec 2026)
1. **A-roll** (Moon's talking-head anchors) is the #1 priority.
2. **Moon walking around and showing off each part of the space** as he speaks about it. This should be the **majority of the B-roll** (Round 7: 14 of 25 B-roll shots).
3. **Establishing shots and close-up detail shots**, roughly equal to each other.

Pattern: as Moon talks about a feature (rooms, fabrics), show him walking around and **gesturing toward it** (e.g. the fabric wall or the racks); keep that shot while he talks about it, then **promptly cut to 1–2 close-up details or an establishing shot of that feature**.

Round 7 structure: 58.39 s total; 4 A-roll anchors (12.38 s, 21%); 25 B-roll shots (46.01 s, 79%); average B-roll shot 1.84 s; closing unbroken A-roll for the last 4.84 s (CTA).

## 3. B-roll selection
- **Single direction only** (universal rule, `shot-selection.md` §7): Daniel films pans, sweeps and pull-aways in both directions back-to-back. Trim each shot to one fluid direction and cut before the camera slows, stops or reverses.
- **Smooth, intentional shots:** drop shaky or handheld-wobble windows (Round 7 swapped a slightly wobbly exterior sign clip), dark shots, and windows where the framing bobs out and back.
- **Mouth closed in silent B-roll:** Moon was talking during some tour takes. Where possible avoid shots where his mouth is visibly moving under the A-roll audio; prefer mouth closed or face turned away. This is a **lower priority** than camera smoothness and single-direction motion, and is sometimes unavoidable.
- **Verify motion in real playback**, not contact sheets (`workflow-and-qc.md` §11).
- Smooth continuous motion, tactile hands-on garment/fabric details, timed literally to Moon's words, but choose the **strongest cinematic shot** for the line rather than the most literal keyword match.
- No repeated B-roll in one edit (standing rule). Round 7 replaced a repeated LGFG cabinet shot.

## 4. Pacing
- **100% hard cuts**, no transitions.
- Fast, punchy B-roll bursts of **1.0–2.5 s per shot**, often 2–4 shots clustered back-to-back on lists or key nouns. Never slow 3.5–4 s "wallpaper".

## 5. Keyframing (learned from Drive Projects 12 and 14; used in Rounds 6–7)
- **Every A-roll clip** gets a smooth, sub-pixel **linear push-in** of about **0.3–0.5% per second**, anchored on the speaker's eye line:
  - wide framing: 100% → 103–105%;
  - emphasis lines: a **hard punch-in jump** to about 115%, then continuing to about 118–120%.
- Round 7 values: A1 1.00→1.04; A2 1.00→1.025, then punch 1.14→1.17 where "We just partnered" begins; A3 1.10→1.135; A4 1.00→1.03, then punch 1.14→1.18 where "Give us a call" begins. Eye-line anchor about (0.50–0.52, 0.37–0.38) of the frame.
- Render the zooms as sub-pixel linear transforms (Round 7: `cv2.warpAffine` INTER_CUBIC on float frames) so the slow push doesn't stutter.
- **Slow or static B-roll** gets a subtle **2–5% linear push-in** (Round 7 mostly 1.00→1.03, centre anchored; the door crest 1.00→1.04).

## 6. Music and mix
- Subtle jazzy / lo-fi bed, low in the mix. Round 7 track: "Sunset Boulevard" (baegel, Epidemic Sound).
- **Music starts immediately** (Round 7: 0.15 s fade-in).
- Music sits around **−21 LUFS**, about **6–8 dB under** speech at about −13.5 LUFS. Round 7 mix: voice +1.5 dB, music −13.5 dB relative, +0.8 dB master gain, limiters.
- Total about **−13 LUFS** (Round 7: −13.3 LUFS integrated, −1.3 dBTP).
- **2–3 s end fade-out** (Round 7: 56.19–58.39 s, 2.2 s).

## 7. A-roll
- Best take of each line; cuts flow seamlessly with no noticeable gaps; clean up the gaps inside Moon's speech where he has trouble delivering lines (Daniel called this A-roll "MUCH better", 20 Dec).

## 8. Colour
- Grade is pending: Daniel plans to hand-grade one A-roll still in LightCraft to match a client example, then have it copied across the cut. Do not invent a Carmel grade before that.

## 9. Captions and vertical version
- After approving Round 7, Daniel asked for captions in the same very simple style as past Carmel Tailoring content, checked against his script for spelling, in **two versions**: the horizontal cut and a **vertical crop** that re-crops B-roll to keep subjects centred and re-fits the captions. Not yet validated, so no caption rules are recorded here yet.

## 10. Open items
- Carmel's caption style details (font, size, position) to be confirmed from the past Drive videos.
- Vertical 9:16 reframing rules once the vertical version is reviewed.
- Carmel montage video planned for later.
