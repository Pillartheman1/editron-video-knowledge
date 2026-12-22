# Editron video knowledge base (for Grok Build)

## Two wings

- **Editing wing** (DaVinci Resolve): the existing files at the repository root. Same reading order as today (the list below). The rest of this file is that wing.
- **Generation wing** (Blender): everything under `generation/`. Entirely separate. Do not mix rules across wings. Start at `generation/README.md`.

**Purpose.** This repo teaches **Grok Build**, a coding agent that edits Daniel Klabunde's videos directly in **DaVinci Resolve** (scripting API, timelines, colour nodes), how Daniel wants his edits made. It is compiled from the real working notes of the earlier edits: the editing style guide, the grade notes, every project `PROGRESS.md`, the Zaidi brand notes, the approved caption scripts and the Chainlink edit brief. Nothing here is invented. Where something is unknown or only inferred, it is marked **UNKNOWN** or **ASSUMPTION**.

Clients covered: **Zaidi Jewelers** (a jewelry store launch campaign: vertical Reels, including the Nov 2026 event tour), **Chainlink** (Daniel's nightlife CRM app: talking-head promos with Daniel and Devon, plus graphics-only explainers), **Klabunde Media (KMC)** (Daniel's own company; notes in `clients/kmc.md`), and **Carmel Tailoring** (Moon's store-walkthrough videos with A-roll plus heavy B-roll; notes in `clients/carmel-tailoring.md`). Portfolio showcases for his own projects are in `portfolio-showcase.md` and are not client work.

## Reading order
1. `shot-selection.md`: **the most important file.** Every shot rule Daniel has given, plus the checklist.
2. `workflow-and-qc.md`: how a job runs, the feedback history (each correction and the rule it became), frame-exact cutting, the pre-delivery QC and how to deliver.
3. `clients/zaidi.md`, `clients/chainlink.md`, `clients/kmc.md`, or `clients/carmel-tailoring.md`: client-specific rules (brand, captions, pacing, music). Chainlink first-pass and retro: `clients/chainlink-first-pass.md`, `clients/chainlink-retro.md`.
4. `portfolio-showcase.md`: demos for Daniel's own portfolio projects (grid-and-card style, exact accents, exact wording).
5. `color-grading.md`: Daniel's three measured Zaidi grades and which look to use. These are pixel estimates. **Learn from his real Resolve node trees once you have them.**
6. `audio.md`: music start, loudness, SFX, ADR/lip-sync swaps, phone EQ, dereverb, talking-head silence calibration.
7. `resolve-notes.md`: how to translate all of this into Resolve. Read it before writing any Resolve script.
8. `luts/`: the three fitted `.cube` LUTs.
9. `tools/`: delivery gates, including `tools/chainlink_preqc.py`.
10. `LEARNINGS.md`: the live session log from Resolve (RH-4 on 18 Oct 2026, including his real node tree). It is not a style rule. Promote a line into the file that owns the topic only after Daniel confirms it. In the local skill those style files live under `references/`; in this repo they are the files at the root.

## Standing preferences (apply to every job)
- **Footage** lives on Daniel's **T7 Shield** external drive, organised by client (e.g. `/Volumes/T7 Shield/Client footage/Zaidi/Zaidi 2/Videos/C0xxx.MP4`).
- **Scripts** live in **Google Keep ("the Keep")** or **Notion** (Zaidi shotlists are Notion rows).
- **Client Reels are vertical.** Footage is shot vertical and those edits are fully vertical (1080×1920 deliverables; 4K masters are 2160×3840). Some Zaidi clips are recorded sideways and need rotating (ffmpeg `transpose=2`). Portfolio showcases are typically 16:9 (1080p). The KMC reference was 4:3. Use the format the brief or the reference uses.
- **Daniel grades himself.** Build should learn from his graded files and, once available, his Resolve node trees, rather than inventing looks.
- **His corrected export is picture lock.** Later passes (music, captions, logo) go on top. Do not re-stabilize, recut, or regrade that file.
- **No repeated B-roll** in one edit, ever.
- **Something is always on screen / always happening.** No dead air, no empty establishing opener.
- **Full sentences stay on screen at least ~1.5 s** (45 frames at 30 fps).
- **Flag, don't hide.** Report every shot kept despite a concern, every rule that couldn't be met, and every assumption.

## How to use it
- Before an edit: read the client file plus `shot-selection.md`, then build a shot plan that passes the checklist.
- Before delivery: run the QC list in `workflow-and-qc.md`.
- When Daniel gives feedback: add it to the feedback history in `workflow-and-qc.md` as **note → general rule**, the same way the existing entries are written.
- Read `LEARNINGS.md` before trusting a fitted LUT or an assumed node tree. The log wins for what was measured. It does not replace a style file until he confirms the promotion.

## Provenance
Compiled Oct 18 2026 from `/workspace/editing-style-guide.md`, `/workspace/zaidi-grade-notes.md`, `zaidi4–8/PROGRESS.md`, `zaidi/adr/PROGRESS.md`, `chainlink-edit/c0141/PROGRESS.md`, `chainlink-edit/brand_brief.md`, `zaidi/brand.md`, the caption scripts (`zaidi/make_subs.py`, `zaidi/v7.py`, `zaidi2/build8/cap.py`, `zaidi4/build3/title.py`) and the Chainlink build scripts (`chainlink-edit/c0142/build.py`, `path.py`). Example stills were left out (the upload path only supports text files); the comparison images are listed by path in `color-grading.md`.

## Oct 18 2026 consolidation
Daniel asked to "learn from everything we worked on today". Today's rules were added as dated sections, each with his note, the why, and the example → fix:
- `shot-selection.md` §3–§5: narrative Reel rules from RH-4 (rules 18–26), beat-rule scope, talking-head take rules (27–31).
- `audio.md` §7: never clip word endings, throat clears, no Foley on Zaidi, RH-4 music in-point, Zaidi music from posted tracks.
- `workflow-and-qc.md` §8–§9: resumable PROGRESS.md, speaker identity, every-frame graphics audit, matching Daniel's version, **Daniel's review patterns**.
- `resolve-notes.md` (end): Studio vs Lite, scripting doesn't connect, +90 / 0.5625, API name fix, his node tree.
- `clients/zaidi.md` §11, `clients/chainlink.md` §10.
`LEARNINGS.md` (Build's session log) stays the evidence for every RH-4 number; these sections cite it as L§n and promote its findings because Daniel asked.

## Dec 1 2026 consolidation
Daniel asked to update this repo with recent learnings. The last GitHub update was 6 Nov 2026 (the generation wing). These sections were added or extended from work through 29 Nov 2026, plus the 18–19 Oct Chainlink retrospective and KMC notes that had never been pushed:
- `clients/zaidi.md` §12: event-tour picture lock, Hope music bed, super-simple captions, logo over live footage, last beat on the last frame.
- `audio.md` §8–§10: −14 LUFS / TP under −1.5 dBTP, talking-head duck and silence calibration, tour music in-point.
- `shot-selection.md` §6 and the documentary eyeline note: wide/medium/close, gesture-matched B-roll, raw-package takes, off-lens delivery.
- `workflow-and-qc.md`: picture-lock workflow, feedback rows, end-logo and wording QC, review patterns.
- `clients/chainlink.md` §11–§12, plus `clients/chainlink-retro.md`, `clients/chainlink-first-pass.md`, `tools/chainlink_preqc.py`.
- `clients/kmc.md`, `portfolio-showcase.md`.
- `generation/LEARNINGS.md`: transferable method flags from later Blender / generation runs, without pasting the locked benchmark.

Portrait / photo-compositing work is still off public pages, so it is not in this update.

## Dec 22 2026 consolidation
Daniel asked to "Commit everything you've learned to memory/the repo" after approving Carmel Tailoring Video 1 Round 7 ("VERY GOOD! you nailed it"):
- `clients/carmel-tailoring.md` (new): style references, shot hierarchy, B-roll selection, pacing, keyframing, music mix, open items (grade, captions, vertical version).
- `shot-selection.md` §7: universal one-direction-per-B-roll-shot rule, smooth intentional takes, mouth-closed silent B-roll, judge motion from playback; checklist additions.
- `workflow-and-qc.md` §3 feedback rows and §11: B-roll motion verification workflow (playback, optical flow, full-motion review) and QC additions.
- `audio.md` §11: Carmel music bed levels and end fade.
