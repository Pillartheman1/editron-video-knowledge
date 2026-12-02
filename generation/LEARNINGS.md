# Generation learnings

Living log of what gets confirmed while generating video in Blender. This file is not a style rule. The craft lives in the other files in `generation/`:

- camera, scale, continuity, character, environment, actions, extras → `scene-design.md`
- light, materials, atmosphere, time of day, weather → `look-and-lighting.md`
- sound → `audio.md`
- how a job runs, QC, delivery, a correction on a delivered version → `workflow-and-qc.md`
- a Blender call or a machine fact that was actually verified → `blender-notes.md`

A line moves into the file that owns the topic only after Daniel confirms it. Until then it stays here, marked **NOT A RULE**. Things not yet seen in a render, a script run, or his note are marked **ASSUMPTION** or **UNKNOWN**.

Append a fact in the same pass it is learned. Do not wait for the end of the job. Do not invent a session.

The teaching method (operate the scene in Blender; retain the character model; the planned training loop) is already stated in `README.md`. It is not re-logged here as a fake session. Do not paste the locked standing generation benchmark, or the from-scratch generation benchmark, into an entry. Name them. Record measurements and flags only.

## How a fact gets here

Confirmed means one of: a render was compared to the locked wording and the match was checked on the frames, the saved scene showed the camera and the actions, a Blender run printed the value, or Daniel stated it. A guess about what a frame probably shows is not enough.

## Sessions

### 8–late Nov 2026 — standing benchmark runs (Blender and generated)

Named only as the locked standing generation benchmark and later comparable runs. The lock itself is not pasted or paraphrased here. Measurements and flags only. Several of these are method notes from the work, marked **NOT A RULE** until Daniel promotes them. Approved assets (helmet v3) are recorded as approved.

- **Do not rewrite the lock between comparable runs.** Already a standing preference. Copy the lock into the version folder and leave those bytes alone. A short or failed run is reported as unmet, not padded or re-prompted to "finish" the piece.
- **Approved helmet v3 is canonical** for this character (near-jet-black worn metal, separate deep-black mask, void-dark visor). Keep that model. Do not restyle it from run to run.
- **Retain the weapon model** across frames and cuts. Anchor a reversed or dual-mode weapon at an explicit grip / body intersection, and check the hardware axis against the actor's forward vector, not against screen direction after a cut.
- **Visor / first-person:** a camera inside a genuinely black visor sees a black surface. Move a visor POV just forward of the glass; do not add glow or break a zero-reflection visor shader to "make it readable." Generated runs that left residual visor glow were flagged, not called a match.
- **Emitter-aligned blades:** grow a blade or beam about its emitter pivot. Scaling world Z on an angled blade compresses the glow and can show the wrong blade early. Incorrect or drifting blades were a repeated miss on generated and hybrid attempts.
- **Contact has to be geometric.** A flash near an opponent is not evidence of a deflection or hit. Measure the 3D contact (and clearances) in the scene.
- **Disclose the miss.** Generated and hybrid attempts were often much shorter than the lock and showed weapon drift or wrong blade geometry. The report says so. Do not claim a full recreation the frames do not show. A candid compare is useful: Blender holds controlled geometry and staging; a generated pass may look more cinematic and still fail the lock.
- **CPU render cost (NOT A RULE, measured):** excluding tiny particle / rain geometry from indirect illumination and shadow sampling, and using a longer step on low-frequency haze, kept the camera-visible weather while cutting ray cost.
- **Recovery:** resume already-finished frames after an interruption; inspect active worker PIDs before launching another multi-hour render.
- **Wet-surface detail:** rain shedding off the helmet in small streams was a locked positive detail and a successful direction on a generated close-up. Record it as a look to keep when the lock asks for it; do not silently rebuild a finished Blender pass just to imitate a parallel generated still.
- **Hand-off habit:** each new benchmark version goes to Jobster with a log of what changed, what was learned between tests, and what still misses. The lock stays out of that log too.
