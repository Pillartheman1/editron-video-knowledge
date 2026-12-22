# Workflow, frame-exact cutting, feedback history and QC

## 1. How a job runs
1. **Brief** arrives from Daniel (via the parent agent): Reel number, Notion shotlist row(s), reference Reel URL, music file, footage location on the T7 Shield.
2. **Gather:** script (Google Keep or Notion), Notion shotlist, reference (download, count frames, list cuts, text, music behaviour), music, footage. Low-res proxies first for analysis; 4K trims only for the chosen ranges.
3. **Analyse:** take audit (A-roll), background shake per candidate window, action direction, contact sheets.
4. **Plan:** shot plan / match table (ref shot → clip + source time + frames), cuts on beats.
5. **Build** from 4K sources, crop/track, grade (his LUT by footage type), captions, mix.
6. **QC** (section 5), contact sheet + reference-vs-ours still.
7. **Deliver** with a report: what changed, timings, anything that didn't fit, flagged shots, assumptions. Update the project `PROGRESS.md`.
8. **Daniel grades** the approved cut himself; later passes (text, logo, music, trims) go **on top of his graded file** without changing his grade or edit.
9. **If he sends a corrected export, that file is picture lock.** Do not re-stabilize, recut, or regrade it, even when an earlier brief said "no stabilization" or a different trim. His choices in the export win. Align any existing VO to the new picture by cross-correlation. See `clients/zaidi.md` §12.

Files are versioned `name_vN.mp4`, never overwritten; the build script for each version is kept (`render3.py`, `plan3.json`…). Earlier attachments sometimes didn't exist at the filename given in the brief; the file that arrived with the brief (by timestamp) was used and **flagged** each time.

## 2. Frame-exact cutting and the 29.97 vs 30 lesson
- **Zaidi footage is 29.97 fps (30000/1001).** Plan in **frames**, not seconds: Zaidi 6 = 308 frames = 10.277s; Zaidi 7 v2 = 330 frames = 11.011s; Zaidi 8 = 603 frames = 20.12s; Zaidi 5 v6 = 525 frames = 17.518s; Zaidi 3 = 1744 frames = 58.19s. Convert with `t = n × 1001/30000`.
- **Chainlink is 30 fps exactly.** Its pipeline snaps every piece to the 1/30 s grid and conforms sources with `fps=30:round=near`.
- **The drift problem:** treating 29.97 material as 30 fps (or mixing the two in one timeline) makes cut points slide by 1 frame every ~33 s (0.1%), so cuts land off-beat and audio and video lengths diverge. Keep the timeline at the source rate, compute cut frames from beat times at that rate, and check audio duration = video duration on every export. **NOTE:** the brief for this repo names this as a lesson Daniel taught, but the specific incident isn't written in any saved note. The rule above is the practice that the notes do show.
- Snap cuts to beat frames and verify after render that every cut is at its planned frame (Zaidi 8 QC: "16 cuts exactly at the planned frames").
- Reference Reels are often 24 or 25 fps; convert their cut times to seconds, then to our frame grid.

## 3. Feedback history (each correction → the rule it became)
| Project / version | Daniel's note (quote or close paraphrase) | Rule |
|---|---|---|
| Zaidi 4 v2 | One A-roll line was a rehearsal / phone-reading take | Real delivery takes only; audit gaze + delivery |
| Zaidi 4 v3 | "Wobbly shot 42s from end" | Background-shake metric on every shot; replace, don't stabilise |
| Zaidi 4 v3 | "Long gap at 26s from end" | No dead air; no silent title cards |
| Zaidi 4 v4 | Replace the chandelier shot; the regrade was "abysmal" | Remove every shot of a disliked subject; regrade conservatively |
| Zaidi 4 v5 | Use her audio for the L4 tail instead of a title card; orbit shot on "So come celebrate with us" | Layer VO under B-roll; moving A-roll on the emotional line |
| Zaidi 5 v1 | Choppy; start the music at the lyrics | Whole beats; music at vocal entry |
| Zaidi 5 v2 | Tighten pace; opener should have her in it; end on her walking away through the car window; knees-down crop of the walking-past-car shot; keep the hand-in-hair portrait but not last | ~1.1s average; open on her in motion; human ending; tracked 4K detail crops; best still mid-edit |
| Zaidi 5 v3 | Delete the ~15s and ~16s shots, cut shot 2, one over-the-paper shot then the wide; swap the shaky feet shot; crop LAUNCH EVENT to the fake sheet; paper SFX too much | One idea per shot; detail shots judged for shake; crop to the intended prop; one subtle SFX |
| Zaidi 5 v4 | Last shot: include the turn and look-back, land just after it, ~3s; cut real-newspaper shots, use the rapid flip cropped, flag others | Trim around the payoff; check every frame for illusion-breaking props |
| Zaidi 5 v6 | Cut seconds ~17–18 of the walk-away (on his graded file) | Only 1.2s (36 frames) was possible without a flash frame or cutting into the turn. Reported, not forced |
| Zaidi 6 v1 | Crop in so her hands fill most of the frame | Match the reference framing; 1.8x tracked crop from 4K |
| Zaidi 6 v3 | Text overlay brief: elegant, safe zones, clear of hands, ≥1.5s, no box | Captions rules in clients/zaidi.md |
| Zaidi 7 v1 | Skip the first part; "I was still finding the angle" | Never include angle-finding; shorter is fine |
| Zaidi 8 v1 | Opener walk-in and sit; condense the removal to overhead drops ≥0.5s with no repeats; follow the reference order; grade too warm and gold, bowl blown out (low LUT mix or neutral) | Reference order; montage pieces ≥0.5s, unique; protect highlights |
| Zaidi 8 v2 | Take-outs used instead of put-ins; show the full lie-down | Check action direction; show the whole action |
| Zaidi 8 v3 | (Daniel graded it himself) | Learn his interior look (#8 LUT) |
| Zaidi 8 v4 | Drop "A SERIE"; fix line spacing, tracking, "Boring" placement, centring (check with pixel measurements); use the established caption style exactly; centre the logo and make it 1.3–1.5x larger, crisp | Pixel-measured typography; reuse approved caption roles; logo rules |
| Phone Reel ADR v8 | Swap only her lines, keep caller/music/SFX, match sync, captions follow words | ADR method in audio.md |
| Phone Reel v9 | "Westwood" dropped out; make her sound like a phone | Gain over the whole piece; phone EQ chain |
| Phone Reel v10 | Echo on her voice | Dereverb raw take (WPE → DeepFilterNet), no added reverb |
| Chainlink promos | Face jumped between takes; slow stat scenes; soda caption; analytics shown as real | Eye pinning; cut slow scenes; realistic content; SAMPLE DATA / COMING SOON tags |
| Chainlink C0009 v4 | Approved silence calibration (22 Oct 2026) | Cut only pauses ≳0.5 s; keep 0.12 s after the tail and 0.14 s before the onset; never clip onsets or tails |
| Zaidi event tour v5 | Remove original clip audio; remove any and all stabilization | VO only, no room-tone bed, no camera audio; no stab until / unless he sends a corrected export |
| Zaidi event tour v6 | His stab-corrected export plus "Hope" | His export is picture lock; start Hope at the second drop; duck ~4 dB; −14 LUFS, TP under −1.5 dBTP |
| Zaidi event tour v7–v8 | Captions super simple except the first Welcome line; bring the logo in sooner so the video does not look like it freezes | Plain cream lines after the styled open; logo cross-fades over live moving footage, not a freeze; last music beat on the last frame; confirm with frame differencing |
| QuickPanel demo v2 | Showcase style, Software green, cut up the recording, no window bars, exact marketplace wording | `portfolio-showcase.md`; accent hex exact; real screens only |
| Carmel Tailoring Video 1 B-roll (20–22 Dec 2026) | B-roll "still really bad"; result "did not have nearly enough B-roll" | Judge motion in playback, not contact sheets; choose the strongest cinematic shots, not literal keyword matches; walkthroughs need lots of B-roll (`clients/carmel-tailoring.md` §1) |
| Carmel Tailoring Video 1 Round 6 (22 Dec 2026) | Some B-roll shaky; pan shots included both directions; Moon's mouth moving in silent B-roll; more of his tour of the place | One camera direction per shot, cut before it slows or reverses; smooth intentional takes; mouth closed where possible; Moon's walkthrough is the majority of B-roll |

## 4. Mistakes Daniel had to correct, and how to avoid them
| Mistake | Avoid it by |
|---|---|
| Used a rehearsal or phone-reading take | Gaze + delivery audit of every take before building |
| Shipped wobbly shots / angle-finding | Background-shake metric on every shot; 4 fps strip of in/out points |
| Kept disliked subjects / illusion-breaking props | Scan the contact sheet for props and recurring subjects; flag |
| Opener without her; best shot last; ending trailed past the look-back | Opener and ending rules (shot-selection 4–7) |
| Choppy, then too slow | 1.0–1.2s average on whole beats; no shot under 2 beats |
| Music not at the lyrics; silent tail | Find vocal/drop entry; audio duration = video duration |
| Too much SFX | One subtle effect at most, tied to an action |
| Grade too heavy (Z4 v4), milky (Z7), too warm with blown bowl (Z8 v1), lifted/cooled (Z8 v3) | Pick his LUT by footage type; compare stills against his graded references |
| Framing looser than the reference | Reference-vs-ours still before delivery; crop from 4K |
| Wrong action direction (take-outs) | Before/after bowl comparison per hand visit |
| Inventing typography | Reuse the approved caption roles; measure spacing in pixels |
| Re-stabilized or recut his corrected export | Treat that file as picture lock; only add music, captions, logo |
| End logo on a freeze / still plate | Cross-fade over live frames; frame-difference the last seconds |
| Marketplace or listing copy overstated | Quote the real status exactly ("submitted… approved and verified" is not "available") |
| Showcase accent close-but-not-exact; window chrome left on | Match the section hex; drop header bars that are not part of the product |
| Talking-head pauses cut too tight | C0009 calibration: only pauses ≳0.5 s, 0.26 s of room at joins |

## 5. Pre-delivery QC checklist
1. Resolution 1080×1920 (or 2160×3840 for masters on his 4K grade), 29.97 (Zaidi) or 30 (Chainlink) fps; frame count as planned; length matches the brief/reference.
2. No flash frames; every cut on a beat at its planned frame; no repeated shots or source ranges.
3. Shake checked on the background of every shot, including crops; no repositioning.
4. Opener has her; ending is the human closing moment; no prop or real-paper leaks; action directions correct; full actions shown.
5. Audio: music from the right point to the last frame, short tail fade, −14 LUFS (Zaidi), A/V durations equal, SFX subtle, no clipping (peak ≤ 1.0).
6. Grade: right LUT for the footage, mids 0.25–0.45, highlights not clipped, warm skin, no blue. On his graded file: untouched sections match his frames.
7. Crops from 4K (no upscaling); 1:1 sharpness check; tracked crops smooth, translation only.
8. Text: exact words, ≥1.5s for sentences, safe zones (10–80% height, right buttons), clear of face/hands/jewelry by pixel test, captions match the audio.
9. Chainlink: real screens only, tags, safe zones, no overlaps, eye pin without edge exposure.
10. Contact sheet + reference-vs-ours still made and looked at; PROGRESS.md updated; risky shots and assumptions listed in the report.
11. If the job sits on his corrected export: picture is stream-copied or otherwise unchanged; VO alignment checked by correlation; no new stab or grade.
12. If there is an end logo: the last seconds are frame-differenced and still moving under the fade; the last music beat lands on the last frame.
13. Talking-head: C0009 silence handles; `tools/chainlink_preqc.py` PASS when the job is Chainlink.
14. Showcase / portfolio demo: accent hex, marketplace wording, real screens, no extra window chrome (`portfolio-showcase.md`).

## 6. Delivering
- **Masters:** 4K on top of his grade: HEVC 10-bit (`libx265 -crf 10–12 -pix_fmt yuv420p10le -tag:v hvc1`), bt709 tags, audio stream-copied from his file.
- **Share copies:** under 200 MB, H.264 8-bit (e.g. 4K at 45 Mbps, high profile 5.1) for compatibility.
- **1080 edits:** H.264 yuv420p (crf ~14–16), AAC 256–320k 48 kHz, `+faststart`.
- Hand the file paths plus a report: changes, timings, offsets, what didn't fit, flagged shots. Never send or post anything externally without Daniel's approval.

## 7. Practical environment notes
- Daniel's Mac (where the T7 Shield mounts) runs zsh with ffmpeg at `~/bin/ffmpeg`. Copy jobs to the editing box are capped at 100 MiB per file and only from `~/` paths.
- Image previews cache by filename; always write new still filenames when iterating.

## 8. Oct 18 2026 lessons
*Promoted Oct 18 2026 at Daniel's request ("learn from everything we worked on today"). Measurements stay in `LEARNINGS.md`; where a rule cites a section (e.g. L§13) that log is the evidence and wins on numbers.*

### 8a. Resumable jobs (why work was slow today)
- Most delay came from flaky transfers: pillar (Daniel's Linux box) went offline for hours (C0141 12:02–18:20, C0143 from 21:57), and Mac copies dropped or silently delivered a stale file (RH-4 card.png arrived as the old 33 KB version; verify with md5 on both ends).
- **Rule:** keep `PROGRESS.md` in every job folder, appended at each step: sources, scripts and how to run them, what's done, what's pending, and exact source ranges still needed from an offline machine. *C0143 PROGRESS lists the pending chunk 255.0–263.0 and the two lines it unlocks.*
- Extraction loops: run ffmpeg with `-nostdin` inside `while read` loops (x.sh fed ffmpeg's stdin from the list and only made 1 of 21 chunks; fixed in x2.sh).
- CopyToBox ≤100 MiB and only from `~/`: render on the Mac, copy the final; do analysis on a 540p proxy.

### 8b. Speaker identity
- **Confirm who is speaking (Daniel or Devon) before writing copy or graphics.** C0143 was Devon, not Daniel; Devon's voice and copy rules apply (clients/chainlink.md). If a frame check is ambiguous, ask.

### 8c. Every-frame graphics audit (Chainlink, required before final)
1. Render graphics only (captions hidden, FS backgrounds hidden, black bg, scale 0.5).
2. Edge test: any pixel >18 within a 48 px margin (24 at 0.5 scale) on >20 pixels flags the frame (full-bleed FS backgrounds excepted).
3. Clip test: render again with overflow/clip-path disabled; a diff of >60 pixels by >40 levels means a container is slicing content.
4. Must report 0 edge and 0 clip frames; inspect any flagged range every 3rd frame on a contact sheet.
- Tool: `/workspace/chainlink-edit/c0143/edgeaudit.py run|check`. Plus `ovl.py` (graphics vs captions overlap must be zero runs).

### 8d. Matching a reference or Daniel's version
- Scene-detect his export (`ffmpeg select='gt(scene,0.12)'`), take mid-shot stills into a contact sheet, and compare per shot: source window, order, duration, zoom (alignment search), grade (frame-pair fit), text, music offset (cross-correlation). Scene filters can miss cuts between similar takes (L§7): check frames each side.

## 9. Daniel's review patterns (check these before every delivery)
What he catches, in rough order of frequency. Each one has cost a version.
| Pattern | His notes that show it | Pre-delivery check |
|---|---|---|
| **Audio cut artifacts** | "endings clipped" (C0141 v1); throat clear (C0143 v2) | Listen to every join on headphones; RMS at every out ≥20 dB under speech; no non-word blips. |
| **Stutters, false starts, duplicate lines** | "false starts in A" (C0141); "and, And Chainlink"; duplicated "it's free" (C0143) | Short-window transcription at every join and inside every segment; n-gram repeat scan. |
| **Unfinished thoughts** | "buried under the random…" cut off (C0143) | Read the output transcript: every sentence ends on its last word. |
| **Graphics framing** | Awkward crops, partial cards, ring highlights, things sliding off-frame (C0143 v2→v4); graphics over captions; idle graphics (C0141 v3) | edgeaudit.py 0/0, ovl.py 0, idle-hold audit (>0.5 s with nothing happening). |
| **Invented content** | "$300 / night" invented stat; struck "Random stuff" row (C0143); invented UI | Every number and screen traceable to the brief or a real screenshot. |
| **Wrong take** | rehearsal/phone takes (Zaidi 4); head-down take (C0143) | Gaze/delivery audit on every take used. |
| **Shake and angle-finding** | Zaidi 4, 5, 7 | Background jitter metric; 4fps strip at in/out. |
| **Story over matching** | RH-4: rebuilt v1's montage into an action-led story | Does every shot have a verb? Is the prop carried? Jewelry on an acting hand? |
| **Over-processing** | Foley "terrible" (RH-4); "Paper SFX too much" (Zaidi 5); "abysmal" regrade (Zaidi outdoor) | Default minimal: no SFX, conservative grade. |
| **Pacing and length** | choppy/slow (Zaidi 4); Chainlink under 90 s | Shot-length table vs targets; total length vs brief. |
| **Picture lock** | Tour v6: use his corrected export as-is | Do not restab, recut, or regrade a file he already finished. |
| **Frozen end card** | Tour v7→v8: logo arrived after the picture had already stopped | Logo over live footage; frame-difference the close. |
| **Exact public wording** | QuickPanel: not "available" until listed | Compare every status line to the real state. |

## 10. Nov 2026 lessons (tour, talking-head, showcases)

Dated additions from 22 Oct–29 Nov 2026. Details live in the files named here; this section is the workflow pointer.

- **Picture lock:** `clients/zaidi.md` §12. His corrected export wins over an earlier brief.
- **End-logo freeze:** do not let the video look like it stops when the logo appears. Cross-fade over moving frames; QC with frame differencing.
- **Silence calibration:** `audio.md` §9, `clients/chainlink.md` §12. Chainlink finals also still need `tools/chainlink_preqc.py` PASS (`clients/chainlink-first-pass.md`).
- **Portfolio showcases:** `portfolio-showcase.md`. Approval before anything is treated as site-ready.
- **Raw packages:** long steady takes only; trim handling off both ends (`shot-selection.md` §6).

## 11. Dec 2026: Carmel Tailoring B-roll motion verification (universal)
Details and client rules: `clients/carmel-tailoring.md`; shot rules: `shot-selection.md` §7.

**Motion verification workflow** (validated on Carmel Round 7, approved 22 Dec 2026):
1. **Map** all candidate B-roll takes and render timecoded review reels of the raw footage.
2. **Watch in real motion** (`watchVideo` or equivalent playback), never sparse contact sheets alone, to find intentional, smooth takes and to see where each pan, sweep or pull-away starts, slows, stops and reverses.
3. **Trim to one direction:** choose in/out points inside one fluid movement, ending before the camera decelerates, stops or reverses.
4. **Confirm with optical flow** on each chosen window (Carmel used dense Farneback flow, median per-frame dx, dy and divergence). A good single-direction window has:
   - direction consistency **same ≈ 1.00** (share of frames whose dominant-axis motion has the window's overall sign);
   - **low jerk** (frame-to-frame change in speed close to its median, no spikes);
   - **no zero-crossing** (signed speed along the dominant axis never flips sign).
   Near-static windows with only a push-in naturally score lower on "same" because noise dominates the sign; judge those on jerk and playback.
5. **Check the rendered cut:** run the same flow check per B-roll shot on the final export, then a **full-motion playback review** (`videoReview`) before delivery. On Round 7 this caught remaining fast pans, one dark shot and two shots where Moon's mouth was moving, which were swapped before delivery.

**Pre-delivery QC additions:** every B-roll shot moves in one direction only; no shaky windows; silent B-roll avoids a visibly talking mouth where possible; for walkthroughs, the presenter's tour shots make up the majority of B-roll and gestures toward a feature are followed by its details.
