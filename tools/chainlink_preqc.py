#!/usr/bin/env python3
"""Chainlink pre-delivery QC. Run on every render before delivery.

python3 preqc.py --video out.mp4 --timeline V/timeline.json --caps caps143.json \
   [--voice c143_voice_fx.wav] [--graphics g.mp4 [--noclip gnc.mp4]] [--max 90] [--scan] [--out report.json]

--graphics : graphics-only render (Remotion props bg:#000000, hideCaps:true, and fsBg:false if the comp
             supports it) at any scale. --noclip: same with noclip:true (overflow/clip-path disabled).
Checks: duration/end-tail, loudness, cut-join repeats/false starts (short-window whisper, no prompt),
optional full internal stutter scan, end-of-word decay at every out-point, graphics vs 48px margin,
graphics vs caption box, container clipping, idle graphic holds. Exit code 1 if any FAIL.
"""
import argparse, json, re, subprocess, sys, numpy as np
ap = argparse.ArgumentParser()
ap.add_argument('--video', required=True); ap.add_argument('--timeline', required=True); ap.add_argument('--caps', required=True)
ap.add_argument('--voice'); ap.add_argument('--graphics'); ap.add_argument('--noclip')
ap.add_argument('--max', type=float, default=90); ap.add_argument('--scan', action='store_true'); ap.add_argument('--out')
ap.add_argument('--margin', type=int, default=48); ap.add_argument('--capbox', default='1450,1720')
ap.add_argument('--model', default='medium.en'); ap.add_argument('--no-asr', action='store_true')
A = ap.parse_args()
R = {'fail': [], 'warn': [], 'info': {}}
def fail(k, m): R['fail'].append(f'{k}: {m}')
def warn(k, m): R['warn'].append(f'{k}: {m}')
def runs(idx, gap=1):
    r = []
    for f in idx:
        if r and f <= r[-1][1] + gap: r[-1][1] = int(f)
        else: r.append([int(f), int(f)])
    return r
def audio(path, sr=16000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
TL = json.load(open(A.timeline)); T = TL['T']; cuts = T[1:-1]
caps = json.load(open(A.caps))['caps']
# ---- 1 duration / end
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', A.video], capture_output=True, text=True).stdout)
R['info']['duration'] = round(dur, 2)
if dur >= A.max: fail('duration', f'{dur:.2f}s >= {A.max}s')
lastcap = max(c['e'] for c in caps); tail = dur - lastcap
R['info']['end_after_last_caption'] = round(tail, 2)
if tail > 0.8: warn('end', f'{tail:.2f}s after last caption (end right after last word)')
# ---- 2 loudness
eb = subprocess.run(['ffmpeg', '-nostats', '-i', A.video, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', eb)[-1]); R['info']['LUFS'] = I
if abs(I + 15) > 1: fail('loudness', f'{I} LUFS (target -15±1)')
# ---- 3 decay at out-points (voice-only track preferred)
sr = 16000
v = audio(A.voice or A.video, sr)
fr = int(0.010 * sr); n = len(v) // fr
env = 20 * np.log10(np.sqrt((v[:n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9)
p95 = np.percentile(env[env > np.percentile(env, 30)], 95); floor = np.percentile(env, 10)
R['info']['speech_p95_db'] = round(float(p95), 1); R['info']['floor_db'] = round(float(floor), 1)
dec = []
for c in cuts + [T[-1]]:
    k = int(round(c * 100)); last = env[max(0, k - 3):k]
    if len(last) == 0: continue
    lvl = float(last.max()); dec.append(round(p95 - lvl, 1))
    if lvl > p95 - 12: fail('decay', f'out-point {c:.2f}s ends only {p95 - lvl:.1f} dB under speech peak (still mid-word: clipped ending)')
    elif lvl > max(p95 - 20, floor + 10): warn('decay', f'out-point {c:.2f}s ends {p95 - lvl:.1f} dB under peak / {lvl - floor:.1f} dB over floor (tail may be short; listen)')
    pre = env[k:k + 3]
    if len(pre) and pre.max() > p95 - 12 and env[k - 1] < floor + 6: warn('onset', f'{c:.2f}s next piece starts loud immediately (onset may be clipped)')
R['info']['decay_db_under_peak_min'] = min(dec) if dec else None
# ---- 4 short-window transcription at every join (+ optional full scan)
from faster_whisper import WhisperModel
M = None if A.no_asr else WhisperModel(A.model, device='cpu', compute_type='int8')
def words(a, b):
    y = v[int(max(0, a) * sr):int(b * sr)].astype(np.float32)
    segs, _ = M.transcribe(y, word_timestamps=True, language='en', beam_size=5, condition_on_previous_text=False, initial_prompt=None)
    return [(w.word.strip(), a + w.start, a + w.end) for s in segs for w in s.words]
norm = lambda w: re.sub(r"[^a-z']", '', w.lower())
FILLER = {'um', 'uh', 'erm', 'hmm', 'mm'}
CONTR = lambda a, b: b.startswith(a + "'")
def repeats(ws):
    out = []; t = [norm(w[0]) for w in ws]
    for i in range(len(t)):
        if not t[i]: continue
        if t[i] in FILLER: out.append(f'filler "{ws[i][0]}"@{ws[i][1]:.2f}')
        if ws[i][0].endswith('-') or ws[i][0].endswith('—'): out.append(f'cut-off word "{ws[i][0]}"@{ws[i][1]:.2f}')
        for L in (1, 2, 3):
            if i + 2 * L <= len(t) and t[i:i + L] == t[i + L:i + 2 * L] and all(t[i:i + L]):
                out.append(f'repeat "{" ".join(w[0] for w in ws[i:i + L])}"x2 @{ws[i][1]:.2f}')
        if i + 1 < len(t) and len(t[i]) >= 2 and t[i + 1].startswith(t[i]) and t[i] != t[i + 1] and not CONTR(t[i], t[i + 1]) and t[i] not in ('a', 'i', 'in', 'on', 'so', 'it', 'to', 'the', 'an'):
            out.append(f'partial restart "{ws[i][0]} {ws[i + 1][0]}" @{ws[i][1]:.2f}')
    return out
import re as _re
def confirmed(r):
    # re-transcribe two offset windows around the flag; a repeat is real if both show it (unconfirmed -> WARN, listen)
    tt = float(_re.findall(r'@(-?[\d.]+)', r)[0]); key = r.split(' @')[0].split('@')[0]
    hits = 0
    for a, b in ((tt - 1.0, tt + 1.6), (tt - 1.6, tt + 1.0)):
        rr = repeats(words(a, b)); hits += any(x.split(' @')[0].split('@')[0] == key for x in rr)
    return hits == 2
J = []
for c in ([] if A.no_asr else cuts):
    ws = words(c - 1.2, c + 1.2); txt = ' '.join(w[0] for w in ws); J.append({'t': round(c, 2), 'text': txt})
    for r in repeats(ws): (fail if confirmed(r) else warn)('join', f'cut {c:.2f}s: {r} | "{txt}"' + ('' if R['fail'] and R['fail'][-1].startswith('join') else ''))
R['joins'] = J
if A.scan and not A.no_asr:
    t = 0.0
    while t < dur:
        ws = words(t, t + 3.5)
        for r in repeats(ws):
            m = f'window {t:.1f}s: {r}'
            if any(r in f for f in R['fail'] + R['warn']): continue
            (fail if confirmed(r) else warn)('internal', m + ' | "' + ' '.join(w[0] for w in ws) + '"')
        t += 2.5
# ---- 5 graphics frame-by-frame
if A.graphics:
    W, H = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', A.graphics], capture_output=True, text=True).stdout.strip().split(','))
    s = W / 1080; mg = max(1, int(A.margin * s)); cy0, cy1 = [int(int(x) * s) for x in A.capbox.split(',')]
    m = np.zeros((H, W), bool); m[:mg] = m[-mg:] = True; m[:, :mg] = m[:, -mg:] = True
    capon = np.zeros(int(dur * 30) + 10, bool)
    for c in caps: capon[int(round(c['s'] * 30)):int(round(c['e'] * 30))] = True
    def stream(p): return subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    pa = stream(A.graphics); pb = stream(A.noclip) if A.noclip else None
    E, C, K, ON, FULL, D, Z = [], [], [], [], [], [], []; prev = None; i = 0; sz = W * H; hist = []
    while True:
        x = pa.stdout.read(sz)
        if len(x) < sz: break
        a = np.frombuffer(x, np.uint8).reshape(H, W); lit = a > 18
        full = lit.mean() > 0.6; on = lit.sum() > 30
        ON.append(on); FULL.append(full)
        if on and not full:
            if (lit & m).sum() > 20 * s * s * 4: E.append(i)
            if i < len(capon) and capon[i] and lit[cy0:cy1].sum() > 20 * s * s * 4: K.append(i)
        if prev is not None and on:
            ys, xs = np.where(lit | (prev > 18)); dd = np.abs(a.astype(np.int16) - prev)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
            D.append(float((dd > 25).mean()))
        else: D.append(1.0)
        if pb:
            y = pb.stdout.read(sz)
            if len(y) == sz and (np.abs(a.astype(np.int16) - np.frombuffer(y, np.uint8).reshape(H, W)) > 40).sum() > 60 * s * s * 4: C.append(i)
        hist.append(a.astype(np.int16)); hist = hist[-16:]
        Z.append(float(((np.abs(hist[-1] - hist[0]) > 25) & ((hist[-1] > 18) | (hist[0] > 18))).sum()) if on and len(hist) == 16 else 1e9)
        prev = a.astype(np.int16); i += 1
    for r in runs(E): fail('edge', f'graphic inside {A.margin}px margin frames {r[0]}-{r[1]} ({r[0] / 30:.2f}-{r[1] / 30:.2f}s)')
    for r in runs(K): fail('captions', f'graphic in caption box while caption on, frames {r[0]}-{r[1]} ({r[0] / 30:.2f}-{r[1] / 30:.2f}s)')
    for r in runs(C): fail('clip', f'content clipped by container/mask frames {r[0]}-{r[1]} ({r[0] / 30:.2f}-{r[1] / 30:.2f}s)')
    # idle: graphic on screen with near-zero change. drift-only (<0.15 mean abs diff per frame at this scale) counts as idle
    D = np.array(D); ON = np.array(ON)
    # frozen = not even drifting (no pixel change) >= 0.5 s -> FAIL; no discrete event (>1% of the graphic changing in a frame) for >= 1.5 s -> WARN
    Z = np.array(Z); frozen = np.where(ON & (Z < 5))[0]  # nothing changed vs 15 frames earlier (not even drift)
    for r in runs(frozen):
        if r[1] - r[0] + 1 >= 15: fail('idle', f'graphic frozen frames {r[0]}-{r[1]} ({(r[1] - r[0] + 1) / 30:.2f}s)')
    quiet = np.where(ON & (D < 0.01))[0]
    for r in runs(quiet):
        if r[1] - r[0] + 1 >= 45: warn('idle?', f'no visible event (drift only) frames {r[0]}-{r[1]} ({(r[1] - r[0] + 1) / 30:.2f}s) - sync a beat to VO or trim')
R['status'] = 'FAIL' if R['fail'] else 'PASS'
print(json.dumps(R['info'], default=float)); print('STATUS', R['status'])
for f in R['fail']: print('FAIL', f)
for w in R['warn']: print('WARN', w)
if A.out: json.dump(R, open(A.out, 'w'), indent=1, default=float)
sys.exit(1 if R['fail'] else 0)
