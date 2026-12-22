# Audio

## 1. Music
- **Where to start:** where the **vocals/lyrics enter**, or at the **main drop** for instrumentals, always on a beat. *Zaidi 5 v1 note: start at the lyrics.* Find vocal entry with demucs two-stem separation (vocals vs no_vocals) plus librosa beat tracking.
  - Zaidi 5: 16.509s (beat 32; vocals enter ~16.55s, full at 17.04s). Zaidi 6: 40.449s (main section drop). Zaidi 7: 26.378s (main section beat). Zaidi 8: 2.252s (vocals), band enters +11.66s.
  - Alternative (Zaidi 3, Chainlink): align the song so its **natural ending lands on the last frame**.
- **Runs to the last frame**, short tail fade only: 0.28s (Z6), 0.4s (Z7, Z8), 0.5s (Z5 v6). *Zaidi 4 "silent tail" note.* On a shortened re-cut, re-render the music continuously at the new length rather than cutting it (Zaidi 5 v6).
- **Sync cuts to beats.** Map reference cut times onto our song's beat grid.

## 2. Loudness
- Zaidi Reels: **loudnorm −14 LUFS integrated, TP −1** (`loudnorm=I=-14:TP=-1`). Measured finals read about −12 LUFS integrated with ebur128 (Zaidi 8 v2/v3 and Daniel's export both −12.0).
- Chainlink voice: `loudnorm=I=-16:TP=-1.5:LRA=9`.
- **Gotcha (Zaidi 4 v4):** loudnorm shifts timestamps by ~85 ms, so a following `atrim` cut off the tail (and each voice piece end). Fix: add **`asetpts=N/SR/TB`** right after loudnorm, then `aresample=48000`. Always check that audio duration = video duration.
- 48 kHz everywhere. demucs stems come out at 44.1 kHz; resample them before mixing.

## 3. SFX
- **Subtle: at most one effect, tied to an action.** *Zaidi 5: "Paper SFX too much."* Final: one paper rustle at **−30 dB** on the flip. Free SFX source used: BigSoundBank (CC0).

## 4. ADR / lip-sync voice swap (phone Reel, v8 → v10)
Job: replace only Leena's (the automated voice's) lines with new takes, leaving the male caller, music and SFX exactly as they were; captions must follow the new wording.

### v8: alignment and replacement
- Identify the voice by pitch (caller ~110 Hz, original automated voice ~290 Hz, new take ~179 Hz) and by the new take's transcript.
- Transcribe the new take with word timestamps (faster-whisper small int8, fed 16 kHz numpy audio).
- Per line, align to the original's start and word timing; time-stretch with pitch preserved (atempo), **clamped to ±8%**. The new delivery was 15–34% slower, so most lines ran at 0.92 and some had to be placed early/late inside the caller's gaps:

| Line | Placed at | Speed | Offset vs original |
|---|---|---|---|
| "For launch party details," | 7.60s | 0.93 | −0.04s |
| "press 1." | 9.00 | 0.957 | 0.00 |
| "Zaidi Jewelers invites you…" | 10.63 | 0.92 | −0.01 (ends ~0.2s late) |
| "November 15, 2026," | 17.69 | 0.92 | 0.00 |
| "from 2pm to 6pm." | 19.89 | 0.92 | +0.29 (moved to fit) |
| "Westwood Vowery & Estate in Westfield, Indiana." | 23.10 | 0.92 | −0.47 (moved into the gap after the caller's "be?") |

- Muting her original without touching the man: inside her regions only, swap the original mix for demucs **no_vocals** + the new layer, with 40 ms crossfades. Outside the regions the original mix is bit-identical.
- Match-EQ FIR (1/3-octave-smoothed Welch spectrum ratio vs her original stem, clamped ±12 dB), compressor, RMS level match per region (+21 to +26 dB), and a peak guard/limiter on the layer only (an early version peaked at 1.29 and clipped).
- Lip sync only mattered where she's on screen (first two lines, ~5–8s); the rest is over B-roll. Without listening, sync was checked with onset envelopes and cross-correlation.
- Caption update: added "in" before "Westfield" and shifted block times.

### v9: "Westwood" dropout and phone voice
- **Bug:** L4 was placed at 23.10s, but the 4th replacement region still started at 23.40s (where the old "Westwood" began). The +26 dB gain only applied inside the region, so "West-" (23.05–23.40) played ~27 dB too quiet, then jumped. **Lesson: apply level gain over the whole placed piece, not over the old region; start the mix swap where the new piece starts.**
- **Phone voice chain on her layer only** (after comp, before level match): HPF **300 Hz 24 dB/oct**, LPF **3400 Hz 24 dB/oct**, **+4 dB @1.5 kHz** (1.3 oct), **−1.5 dB @3 kHz**, acompressor **4:1 at −22 dBFS** (3/60 ms, +6 dB makeup), tanh soft-clip 0.7, acrusher 12-bit log, mix 10%. Mono. Synthetic room wet reduced 0.22 → 0.05.
- Video stream-copied from v8 so captions and grade stay untouched.

### v10: echo removal
- Added reverb removed entirely (wet 0).
- **Dereverb the raw take before stretch/phone.** Tested (word-end T20 decay on 24 events): raw 380 ms; WPE 20 taps 288; DeepFilterNet3 152; DF + post-filter 138; WPE→DF+pf 120; SpeechBrain sepformer-whamr16k 170; sepformer→DF 88. **Sepformer rejected for warble** (per-bin gain jitter 3.6–3.8 dB vs 1.1 for WPE→DF; loud-frame gain s.d. 8–14 dB).
- **Chosen chain:** nara_wpe (taps 20, delay 3, 5 iterations, 1024/256 STFT) → `deep-filter -D --pf` → gentle expander (agate threshold −42 dBFS, ratio 2, range −10 dB, 5/150 ms). Final word-end T20: 300 ms (v9) → **128 ms**.

## 5. Voice layering (Zaidi)
- Her VO under B-roll is fine when the delivery only exists in a weaker visual take (Zaidi 4 L4 tail from C0097). Pull 48 kHz audio from the Mac originals, not proxy audio (Zaidi 4 v2 proxies were 16 kHz flac and had to be re-pulled).

## 6. Chainlink voice
See `clients/chainlink.md` §8: HPF 70, afftdn, match EQ, loudnorm −16. 8 ms fades on every cut piece.

## 7. Oct 18 2026 lessons
*Promoted Oct 18 2026 at Daniel's request ("learn from everything we worked on today"). Measurements stay in `LEARNINGS.md`; where a rule cites a section (e.g. L§13) that log is the evidence and wins on numbers.*

### 7a. Dialogue cuts: never clip word endings (Chainlink C0141, Daniel: "endings clipped")
- **Rule:** the ~60 ms max gap is only BETWEEN words (removed pauses). Every out-point (segment end AND before every removed pause) runs from the last voiced frame until the decay sits at noise floor +6 dB for 40 ms: **tail ≥120 ms, ≤250 ms**, ending ≥30 ms before the next voiced frame. A word still voiced at the planned out is finished (up to +0.3 s). End frames round UP. Pre-roll 60 ms (was 40). Pieces with <100 ms voiced (breath blips) dropped.
- **Why:** trailing consonants and breaths decay over 100–250 ms; cutting at the 'end' of a word by transcript timestamps clips the last phoneme. Daniel heard it on v1.
- **Implementation:** `/workspace/chainlink-edit/c0141/build2.py` (envelope read a−0.25 to b+0.45; edl 3rd value 1 = hard end, 4th = hard start).
- **QC:** RMS at every out-point ≥20 dB below the segment's speech p95 (A v2 min 23 dB; B min 14.9 dB where the next source word starts 80 ms later and the tail is capped).
- **Sub-word cuts:** when removing a stutter inside a segment, cut at the lowest-energy point between phonemes (10 ms RMS minimum), never in a voiced region.

### 7b. Throat clears and non-words
- Cut throat clears, coughs, lip smacks and non-word blips. Whisper often hallucinates a word ("Thank you") on them. Find them as short (<300 ms) voiced events with no transcribed word in a short-window pass. *C0143 v2: 240 ms blip 641.54–641.78 removed with the seg start moved to 642.2.*

### 7c. No Foley on Zaidi narrative Reels (RH-4)
- Daniel rejected a 3-cue Foley pass (spoon, page, sit) as "terrible" and deleted it (L§12). The song is the only audio. Camera audio stays off. This confirms the older rule (§SFX: at most one subtle effect, Zaidi 5 "Paper SFX too much") and tightens it: **default to zero SFX on Zaidi Reels unless Daniel asks.**
- Wrong-material SFX weld to the wrong object (mug spoon on a paper cup, leather on a metal bench): never use them.

### 7d. Music in-point and fade (RH-4)
- Music in = timeline frame 572 (19.086 s) into the Lissvik rework, chosen because a near-silent gap at 19.0 s is followed by a hit at 19.1 s (section downbeat). Daniel kept it through his recut and lengthened the item, not moved it. His export fades the song over ~1 s at the end (24.0–25.06 s) under the fading logo card.
- Measured audible start in his export ≈19.04 s vs 19.10 s in our ffmpeg v1 (decoder priming, ~2 frames). When matching his export, measure by cross-correlation, not by trusting the In value.

### 7e. Zaidi music selection (the posted tracks are the truth)
- **Lesson:** the client replaced many of Daniel's warm chill / deep-house picks on the posted Reels. Base music choices on the tracks actually posted on @zaidijewelers, not on Daniel's original drafts.
- **Why:** what the client posts is the approved taste; drafts were overridden.
- **Gotcha:** Instagram hides licensed audio when logged out (the downloaded posts in `/workspace/zaidi-music/client/` have no track/artist metadata). **Ask Daniel for the track names** of posted Reels instead of guessing from audio. Analysis script for BPM/key/LUFS/energy-jump: `/workspace/zaidi-music/an.py`.

## 8. Loudness and ducking, later confirmed (Oct–Nov 2026)

The older Zaidi entry in §2 (`loudnorm=I=-14:TP=-1`, with some measured finals reading about −12 LUFS) is historical. Current delivery practice, confirmed on the event tour and on talking-head / showcase mixes:

- **Target −14 LUFS** integrated, true peak **under −1.5 dBTP** (tour v6/v7: −14.0 / −1.6; v8 delivers −14.1 / −1.7). Showcase demos used the same integrated target (CyberBoard ≤ −1 dBTP).
- Always confirm with ebur128 (or equivalent) on **both** the 1080 share and the 4K master, and check A/V duration and lag against the picture-lock / VO stem.
- **Talking-head beds:** duck about **5–6 dB under voice**. Hit the integrated target by raising the voice, never by turning the music up under speech.
- **VO + music (event tour):** duck about **4 dB under speech** from the VO envelope (v6: 20 ms attack, 280 ms release). Music sat about −23.5 LUFS under VO and about −20 in the gaps. A small overall trim (0.2 dB on v6) was used so VO+music, not the VO alone, hit −14.
- Remove limiter / resample delay so picture-lock stays tight (v6: 6.00 ms / 288 samples taken back out; delivered AAC lag vs VO = 1 sample / 0.02 ms).

## 9. Talking-head silence calibration (Chainlink C0009 v4, approved 22 Oct 2026)

Use this on talking-head A-roll. It does not relax §7a (never clip onsets or tails; 120–250 ms decay to the floor).

- Cut only pauses **longer than about 0.5 s**.
- At each cut and join keep **~0.26 s of room**: **0.12 s after the tail, 0.14 s before the next onset**.
- First word of the piece within **0.15 s**. Last word: hold about **0.3 s** after it.
- Keep natural breathing room around every word.

The older §6 / clients/chainlink.md §1 script values (cut silence ≥350 ms, 40–55 ms handles) cut too close. Prefer this calibration.

## 10. Event-tour music (Zaidi, v6–v8, 29 Nov 2026)

- Daniel named **Hope** by André Aguado (Epidemic Sound, 119 BPM) for this tour. Start at the **second drop: 131.134 s, bar 65** (kick returns after the mid-track breakdown). This is the "start at the main drop, on a beat" rule applied to a later drop when that section is the strongest full arrangement.
- **Last music beat on the last frame**, with a short natural fade only over the closing logo hold. Lengthen or shorten that hold to make the beat land; do not fade the last downbeat away early. See `clients/zaidi.md` §12.
- No SFX, no camera audio, VO-only under the bed.

## 11. Carmel Tailoring music bed (Drive Projects 12 and 14; Video 1 Round 7, approved 22 Dec 2026)
- Subtle jazzy / lo-fi bed, **starting immediately** (Round 7 used a 0.15 s fade-in).
- Music around **−21 LUFS**, about **6–8 dB under** speech at about −13.5 LUFS. Total about **−13 LUFS** (Round 7: −13.3 LUFS integrated, −1.3 dBTP).
- **2–3 s end fade-out** (Round 7: 2.2 s).
- This differs from the Zaidi −14 LUFS target; use the client's own reference.
