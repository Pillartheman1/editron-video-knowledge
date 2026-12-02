# Chainlink talking-head — first-pass checklist + template (reference: C0143 v4, approved)

## Template (copy c0143/ → cNNNN/, remotion/src/Edit143.tsx → EditNNNN.tsx)
- Folder: `src/chunks/` (pillar x2.sh -nostdin, transpose=1), `V/segs.txt` (a|b|text), `V/hard.json`, `V/hardstart.json`, `mkedl.py` → `V/edl.json`, `align3.py`, `build2.py` (decay tails, hard ends/starts, overrides.json, MOFF = song_end − TOT), `caps.py`, `track.py` + `fillnone.py` + `path3.py` (eyes y440), `grade/voice_af.txt`, `mux.py` (bed −24.5 LUFS, duck, final ≈ −15), `PROGRESS.md`.
- Remotion: framework of Edit143 v4 — overlay slot G (enter pop/rise/blur/drop/flip only; exits blur/pop), Stamp (1.35→1 slam), Check (fade/blur rise, no masks), Shot (whole image, zoom = scale of whole card), FS inserts (FSBg full-bleed + framed whole card ≤ 900 px wide, in-frame entries), Drift amp ≤1.3, AUDIT props `fsBg`/`noclip`/`hideCaps`/`bg`.
- C0143 v4 shape: 77.7 s, 32 pieces, ~9 overlay cards (one per idea) + 5 FS real-screen inserts on feature lines, CTA card "CLAIM YOUR VENUE, FREE" + url on the last line, end right after the last word.

## Before building (v1)
1. **Speaker confirmed** (Daniel or Devon) from the frames and the script file; load that speaker's copy rules (Devon: no "not X, it's Y", no slogan closers/triplets/"Here's the thing", no claim people already plan on Chainlink, calendar bar-only, IG = algorithm + scrolling, bounty = free cover for a night).
2. **Per-segment transcription** of every candidate take (no prompt); pick the **last complete take**; eyes up (gaze check); no rehearsal/coaching audio.
3. **Every segment ends a thought** (terminal punctuation) unless hard-joined on purpose; no unfinished sentences.
4. **Scan for non-word voiced blips** (throat clears, breaths ≥120 ms) and cut them.
5. **Message de-dupe:** each claim once; "free" only in the CTA.
6. **Script length** ≤ ~250 words for <90 s at Devon's ~170 wpm.

## Graphics (v1)
7. One overlay card per idea, entering ≤4 frames before its first animation and exiting ≤6 frames after its last; something synced to a VO word every ≤0.5 s.
8. 4–6 **full-screen real-screen inserts** (1.5–3 s) on feature lines; whole phone/panel/card/laptop with margins; real assets only (app-home, goout-crop, wall-crop, deals-cal, laptop-dash, badge-card-r, app-wall-new).
9. **No** rings/ovals/tap circles, no mask wipes, no off-frame whips/drops, no ×5 zooms, no invented UI/numbers; SAMPLE DATA on sample analytics.
10. Everything inside the 48 px margin and above the caption box (y 1450–1720) through all motion.

## Gate before delivery (must PASS)
```
# graphics-only renders (scale 0.5)
npx remotion render src/index.ts CNNNN qc/runs/g.mp4   --props='{"safe":false,"bg":"#000000","hideCaps":true,"fsBg":false}' --scale=0.5 --muted
npx remotion render src/index.ts CNNNN qc/runs/gnc.mp4 --props='{"safe":false,"bg":"#000000","hideCaps":true,"fsBg":false,"noclip":true}' --scale=0.5 --muted
python3 qc/preqc.py --video cNNNN_vX.mp4 --timeline V/timeline.json --caps remotion/src/capsNNNN.json \
   --voice remotion/public/cNNNN_voice_fx.wav --graphics qc/runs/g.mp4 --noclip qc/runs/gnc.mp4 --scan --out qc/runs/vX.json
```
Any FAIL is fixed, not explained away. Then: contact sheet of every flagged range (every 3rd frame) looked at, PROGRESS.md updated, report lists remaining WARNs.
