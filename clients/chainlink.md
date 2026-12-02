# Chainlink

Chainlink is Daniel's nightlife product: a **CRM for bars and clubs plus a Gen Z patron app**. Videos are vertical **1080×1920 at 30 fps** talking-head promos by **Daniel Klabunde** (Partner & CMO: energetic, confident, blunt) and **Devon Leadman** (Founder & CEO: calm, measured tech pro). Full product facts, colours and fonts are in the source brief `chainlink-edit/brand_brief.md` (42 KB). This file holds the editing rules.

Hard rules from the brief: **no made-up stats, no invented app screens, only live features shown as live, IG safe zones clear, no overlapping elements.** CTA idea: *"Every bar already has a Chainlink page. Claim it free at thechainlinkapp.com."* Never use the crypto "Chainlink" (smartcontractkit) name, logo or visuals.

## 1. Cutting talking heads (from the c0140–c0142 build scripts)
- **Hard cuts.** Talking-head joins are straight cuts; no dissolves (`XF=0`). At **segment boundaries** (between script lines) a **J-cut offset** is used; inside a segment, joins are straight cuts.
- **Pause removal** (`build.py`, as implemented):
  - Each segment is trimmed to speech: lead-in kept **40 ms** before the first voiced frame (`PRE=0.04`), tail **45 ms** after the last (`POST=0.045`).
  - Any internal silence **≥ 350 ms** (35 × 10 ms frames below threshold) is cut out, keeping **55 ms** of air on each side (`KEEP=0.055`).
  - Voiced threshold = max(5th percentile + 10 dB, 95th percentile − 35 dB) on a 10 ms RMS envelope.
  - Piece ends are snapped to the 30 fps frame grid (rounded up only if the extension is quiet, otherwise down).
  - Every audio piece gets **8 ms** fade-in/fade-out to avoid clicks.
  - **Never clip word endings (Daniel, c0141 v1→v2):** the ~60 ms max gap applies *between words* (removed pauses), but never trim into the end of a word. Each out-point runs until the trailing consonant/breath decay reaches the noise floor: ≥120 ms tail (up to ~250 ms), never during voiced or fricative energy, and always stopping before the next word. Keep starts tight but don't clip first phonemes (~60 ms pre-roll). QC: the RMS at every out-point should be near the noise floor (≥20 dB below speech). Implemented in `c0141/build2.py`.
  - **False starts / stutters:** cut repeated line starts down to the last complete take (find repeated n-gram starts close together in a raw per-segment Whisper pass; the script-aligned words hide them).
- **Stutters / false starts / repeated words:** the rule for these is **not written in any saved note** (UNKNOWN). The EDLs were built from word-level transcripts (`words*.json`, `segwords.json`, `wordpool.json`) by choosing clean phrases, which implies "keep the clean take of each phrase, drop false starts". Confirm with Daniel.
- **Script match:** transcribe (Whisper word timestamps), align to the script, pick the best phrase take per line. *c0141 A = Daniel's PAS "guessing event nights" script; B = an unscripted ramble (414–569s) cut into 15 segments.*

## 2. Eye pinning (prevents face jumps between takes)
As implemented in `c0142/path.py`:
- Track the eyes per frame (MediaPipe face landmarker). Per shot, a heavy Gaussian smooth (sigma = min(12, n/4) frames) follows the head inside the shot, blended so the first and last frame match a light smooth (sigma 1.5): the pin is exact at every cut.
- Pin the eye line at **y = 440 px of 1920**, x centred (540).
- Base zoom alternates **1.2× / 1.3×** shot to shot. A slow push of about ±2.25% (`(p−0.5)·0.045`, smoothstep) runs across each shot, alternating direction.
- **Feasibility:** each shot's base scale is bumped up just enough that the pin never exposes a frame edge: `r = max(540/ex, 540/(1080−ex), 440/ey, (1920−440)/(1920−ey))`.
- Daniel's exact wording of the face-jump note isn't on file; this is the implemented rule.

## 3. Zoom, motion and transitions (approved promo v5, Remotion)
- Slow push on every scene (scale **1 → 1.06**).
- Cards/panels: **continuous 3D drift** (rotateX/Y sine wobble, perspective 1700) with frequent direction changes. Never dead still.
- 6-frame transitions, mixed up: **whip-pan** (±1300 px, skew 12°, motion blur 30), **card flip** (rotateY 90°, perspective 2200), **zoom-through** (scale ×5 + blur), drop, hard cut.

## 4. Text
- Reveals take **2–6 frames** at 30 fps (ease-out `cubic-bezier(0.16,1,0.3,1)`, in-out `(0.65,0,0.35,1)`; spring damping 12, stiffness 180, mass 0.7).
- **Full sentences ≥ 1.5 s (45 frames).** One-word hits are very fast, on the beat.
- Rotate styles: cut-on (word by word, 1.14 pop for 2 frames), mask-up (105%→0 over 5 f), punch (1.7→1 over 5 f), blur-in (22 px blur + tracking collapse over 6 f), scramble (Share Tech Mono, ~9 f), type-on with caret.
- Headlines: **Manrope 800**, white, letter-spacing −2, line-height 1.02; sub-text Manrope 700 in muted `#8B85A8`. Data/receipts: Share Tech Mono. Wall captions only: Permanent Marker (≈ −1.4°).
- **CTA lands on the beat drop and appears whole** (never word by word). New videos use the matte orange button (`#FFA064 → #F55400`, lip `#B23C00`, no gloss).
- Devon's videos: `[DEF: term = definition]` cards (≤12 words) at the first spoken mention, held ≥1.5 s, once per term.

## 5. App screens
- **Real screenshots only, matching the current app.** Never invent or mock UI. Current Wall: `app-wall-new.png` (not `app-wall.png`).
- *Wall fix lesson:* the caption was changed from "Ordered a SODA" to **"Ordered a drink"** with a real cocktail photo. Use realistic nightlife content.
- Analytics/patron screens are built but show sample data: label them **"SAMPLE DATA"** (Share Tech Mono 18 px, muted, 1 px border, radius 6). Planned features get **"COMING SOON"** (gold `#FFC46B`).
- Taps and ripples over real screens are fine; changing the UI is not. If a screen doesn't exist, ask for a real screenshot.

## 6. Safe zones (1080×1920)
Keep clear: top ~220 px, bottom ~300 px (the v5 review overlay used a 380 px band with a line at y=1650), right ~120 px in the lower half (from y≈960). Nothing overlaps.

## 7. Speakers, voice and length
| | Daniel | Devon |
|---|---|---|
| Persona | Energetic, blunt, slightly cocky; one contrarian point; punchy closer | Calm, measured, authoritative; no hype; on the owner's side |
| Edit feel | Faster cuts, punchier text hits | Cleaner, calmer pacing; varied but less frantic text |
| Pace | ~209 wpm (voice profile) | **~170 wpm** on camera; scripts ≈160–175 words per 60 s, ≈250 per 90 s; scripted VO reads ran 220–235 wpm (not his natural pace) |
- **Devon pointers:** he doesn't pause to define terms; the DEF card does it. Keep his pacing calm. His advice on bounties: target the guests the badges point to, don't give them to everyone.
- **Length:** reference promos run **25–31 s** (promo v5 31.1 s, data promo v2 24.8 s). Trim to the script; no padding. **Cut slow stat/fact scenes**: if it drags, cut it (data promo lesson).

## 8. Grade and audio on the talking-head A-roll
- Grade: `grade/wb_curves.cube` (white balance + curves) followed by `grade/his_v8.cube`, a LUT fitted from Daniel's own grade of the A-roll (the `g8/` folder holds the fit: paired frames `b_*.png`/`w_*.png`, `fit.py`). Those LUTs are not in this repo; copy them from `chainlink-edit/grade/` if needed.
- Voice chain (`grade/voice_af.txt`, ffmpeg): `highpass=f=70`, `afftdn=nr=10:nf=-48:tn=1`, a 1/3-octave match EQ (−6 dB @20 Hz, −3 @60, +2.3–2.8 dB 160–400 Hz, −1.5 to −1.8 dB 800–1250 Hz, +3.9 to +5.8 dB 5–8 kHz, +4.5 @16 kHz), then `loudnorm=I=-16:TP=-1.5:LRA=9`.
- Music is aligned so the song's end lands at the video's end (`MOFF = song_end − total`), and key hits sync to its beat map.

## 9. Status notes
- c0141: transcripts, EDLs (A 17 segments, B 15) and the pipeline (build → caps → track → path2 → voice af → Remotion render) exist; the Remotion compositions are `Edit141.tsx`/`Edit141b.tsx`. Its last note says the source chunks were still being extracted from Daniel's Linux machine ("pillar"), so the build wasn't finished.
- c0140 went to v8 and c0142 to v5 (files in `chainlink-edit/`). Daniel's specific notes on those versions are **not saved** beyond the rules above.

## Graphics rules (Daniel, C0141 v3)
- **Graphics never overlap captions.** Captions occupy y≈1450–1700 (top 1468). Graphic bounding boxes (incl. enter/exit motion like drops/falls) must stay above y1450 whenever a caption is on screen. QC: render graphics-only (hideCaps, bg black, scale .25) and run ovl.py → must report zero runs. Fix by moving/resizing the graphic (top/fit) or shortening motion; prefer blur exits over drop exits.
- **No idle graphics.** If a graphic is on screen, something must be happening (animating, building, changing, or being directly referenced in VO). Enter just before its first meaningful animation, exit as soon as it is done/idle. Audit every graphic for idle holds > ~0.5 s; add synced internal beats (pulses, scrambles, stamps, fills) tied to VO words, or trim.
- **Stutter checks:** never dismiss a repeat as a transcription glitch at a cut join without checking source energy (10 ms) + sub-clip transcription of the source on BOTH sides of the join. Verify output by short windows around every join, not the whole-file transcript.

## Graphics framing rule (Daniel, C0143 v3→v4, Oct 2026)
- No graphic may touch/cross the frame edge or a 48 px safe margin at ANY frame of its motion (drift, rotation, perspective, stamp slam-ins, entries/exits) — except full-bleed full-screen insert backgrounds.
- No content clipped by containers: no overflow:hidden/rounded-mask/clip-path reveals that slice cards or text mid-element; reveals use opacity/blur/small translate. Round screenshot corners by baking alpha into the PNG.
- Exits leave cleanly (fade/blur/scale), never sliced by sliding off-frame. FS inserts: clean full-bleed bg + a clearly framed whole card with margins throughout motion; never a partial crop of a card edge. No ring/oval/tap-circle highlights.
- Verify with the every-frame audit, not stills: c0143/edgeaudit.py (graphics-only render on black with FS bg hidden; edge-margin test + diff vs a render with overflow/clip-path disabled). Must report zero flagged frames before final render; inspect flagged ranges every 3rd frame on a contact sheet.

## 10. Oct 18 2026 consolidated lessons (C0141 A/B v1–v3, C0143 Devon v1–v4 approved)
*Promoted Oct 18 2026 at Daniel's request ("learn from everything we worked on today"). Measurements stay in `LEARNINGS.md`; where a rule cites a section (e.g. L§13) that log is the evidence and wins on numbers.*

### Speaker and copy
- **Confirm the speaker.** C0143 was **Devon**, not Daniel. Devon's rules then govern copy and graphics: no "not X, it's Y"; no slogan closers, tidy triplets or "Here's the thing"; never claim people already plan on Chainlink (reach them when they're actually looking); calendar is bar-only; Instagram = algorithm + scrolling. *Fixes in C0143: B4 3-row list with struck "Random stuff" → 2 rows + "BARS ONLY" stamp; invented "$300 / night" removed → "Paying a photographer? / Photographer" struck.*
- **Finish every thought; cut throat clears and duplicated lines (keep the final CTA "it's free").** See shot-selection.md §5 and audio.md §7.

### Audio edits (C0141 notes "false starts", "endings clipped")
- Never clip word endings: decay tail to the noise floor, 120–250 ms; the ~60 ms limit is between words only. build2.py.
- Remove false starts (last complete take). Verify every join AND inside segments with energy + short-window transcription; never call a repeat a glitch. Sub-word cuts at low-energy points.

### Graphics
- **Never over captions** (ovl.py zero). **No idle graphics**: enter right before the first animation, exit when done (C0141 v3).
- **Full-screen graphics as B-roll** for feature lines, 1.5–3 s each, real screens only (app-home, app-wall-new, go-out sheet, wall-crop/goout-crop, webapp-deals-mockup; receipt style). *C0143 v2 F1–F5.*
- **Show the whole UI with margins**, never an awkward partial crop of a card or phone (C0143 v3: F1 full phone, F2 full calendar panel, F3 whole rounded badge card, F4 full laptop).
- **No circle/oval/ring/tap highlights** (all Ring usages removed in v3; pulse ring → scale pop).
- **Entrances and exits stay inside the frame and the 48 px margin; no mask wipes or overflow clips that slice text** (v4). Audit with edgeaudit.py (workflow-and-qc.md §8c) → 0 edge, 0 clip frames.
- **Length under 90 s** (C0141 A 82.0 s, B 62.3 s; C0143 77.7 s). Loudness ≈ −15 LUFS final (voice + ducked bed −24.5).

### Approved reference
- **C0143 v4** (`/workspace/chainlink-edit/c0143/c0143_v4.mp4`, 77.74 s, −14.9 LUFS, 32 pieces, 0 edge/0 clip audit) is approved: use it as the Devon template. Still missing from it: the head-up "You have no idea who's gonna see this…" line (needs pillar chunk 255.0–263.0).

## 11. Root-cause retrospective + pre-delivery gate (Oct 18 2026, late)
Daniel: the Chainlink videos still need the most work. Full table: `clients/chainlink-retro.md`. First-pass template: `clients/chainlink-first-pass.md` (C0143 v4).
**Root pattern:** every miss was checked by *sampling* (whole-file transcript, three stills, a transcript instead of audio) instead of *measuring every join and every frame*, and rules lived in chat instead of in a gate that blocks delivery.
- Clipped endings → cuts trusted Whisper word ends; no decay measurement. False starts / "because you, you" → whole-file transcript smooths restarts, and a real repeat was explained away as a glitch. Caption overlap / edge clipping / awkward crops → motion checked on stills, not every frame; the Shot component allowed partial crops; promo transitions (±1300 px whips, ×5 zooms) are off-frame by design. Idle graphics → windows sized to sentences, not animations. Rings → inherited promo-kit element never checked against his taste. Unfinished thought / throat clear / duplicate "it's free" → no sentence-end, non-word-blip or message-dedupe step. Devon vs Daniel → speaker never confirmed. FS B-roll → first pass built minimal instead of from the approved style.
- **Gate:** `tools/chainlink_preqc.py` must PASS before delivery: duration <90 s, end ≤0.8 s after last caption, −15±1 LUFS, decay at every out-point (FAIL <12 dB under speech peak, WARN <20 dB/floor+10), ±1.2 s no-prompt transcription at every join + 3.5 s scan of the whole render (repeats, partial restarts, fillers, cut-off words; confirmed by two offset windows → FAIL, unconfirmed → WARN and listen), graphics-only every-frame checks: 48 px margin, caption box y1450–1720 while captions are on, overflow/clip-path-off diff, frozen (FAIL ≥0.5 s) / drift-only (WARN ≥1.5 s) holds.
- Any FAIL is fixed, not explained away.

## 12. Talking-head A-roll, silence, and later graphics notes (22 Oct – 29 Nov 2026)

### Silence calibration (approved, Chainlink C0009 v4, 22 Oct 2026)
This is the approved pause rule. It sits on top of §7 / audio.md §7a (never clip onsets or tails; decay each out-point to the noise floor).
- Micro-cut **only pauses longer than about 0.5 s**.
- Keep about **0.26 s of room** at each cut: **0.12 s after the tail, 0.14 s before the next onset**. Use the same handles at joins.
- Start the first word within **0.15 s**. End about **0.3 s** after the last word.
- Keep natural breathing room around every word.
The earlier build-script numbers in §1 (cut silence ≥350 ms, keep 40–55 ms) are too tight against this calibration. Prefer the C0009 handles on new talking-head work.

### Sentence-level A-roll
- Cut at **sentence level from one complete take**. In and out in real silence; no fragments of a second take glued onto a first.
- An earlier shorthand was "joins of ~0.1–0.15 s silence plus a breath." The approved C0009 handles above are the measured version; do not go tighter than those.
- **Hard cuts only** is Daniel's later stated preference for talking-head picture (29 Nov 2026): no J or L cuts, and a face jump is a "janky cut." Older c0140–c0142 build scripts used a J-cut offset at *segment boundaries*; do not bring that back on new work unless he asks. Eye pinning (§2) still applies: same face position, eyes at y≈440 of 1920, head high in the frame, rule of thirds.
- Confirm who is on camera (Daniel or Devon) before applying speaker copy. For Devon, use his voice and phrasing; bounty example = **"free cover for a night."**

### Music under talking-head voice
- Duck the bed about **5–6 dB under voice**. Hit loudness by **raising the voice**, never by lifting the music under speech.

### Graphics timing and Chainlink-only motion taste
- Graphics land about **0.1–0.2 s before their keyword**. A striking figure gets its own graphic. Floating cards and full-screen inserts may coexist.
- Brand accents for this client are **pink and teal**.
- Show dashboard / app screens in **dark mode**.
- **Graphics-only explainers** (no talking head): do not drop raw screen captures into the edit. Learn the real interface, then build dark-mode animations that stay faithful to its logic and wording. Plain viewer-facing wording, not dashboard jargon. Shape: problem → solution → payoff; one idea per beat; headline first, then UI; full sentences held at least **3 s**, key numbers at least **2 s**.
- No left-to-right sweeping highlights. No constant bouncing or scale bumps (gentle drift is fine). No circular / oval / tap-circle highlights (already §10). Every graphic stays inside the safe margin for its whole move.
