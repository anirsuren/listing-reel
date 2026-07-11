#!/usr/bin/env python3
"""
tighten.py — cut every pause out of a set of talking clips and hard-cut them
into one always-talking vertical (9:16) master.

For each clip, in order: silencedetect -> keep only the talking segments
(pad so no word clips) -> drop tiny blips -> optional end-cap to remove a
no-speech tail -> normalize -> concat with hard cuts.

Usage:
  python3 tighten.py --out final.mp4 c1.mp4 c2.mp4 c3.mp4
  python3 tighten.py --out final.mp4 c1.mp4 backyard.mp4:5.95 cta.mp4

Per-clip end cap:  path:SECONDS   (drop everything after SECONDS in that clip,
                                   e.g. a camera push that ends on an empty room)

Tunables:
  --noise   silence threshold (default -30dB)
  --gap     min silence length to cut, seconds (default 0.28)
  --pad     keep this much silence around each speech chunk (default 0.08)
  --minseg  drop speech chunks shorter than this (default 0.30)
  --fps / --w / --h  output format (default 24 / 720 / 1280)
  --ffmpeg  path to ffmpeg (default: ffmpeg on PATH)
"""
import argparse, os, re, subprocess, sys, tempfile

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def silences(ff, f, noise, gap):
    p = run([ff, "-i", f, "-af", f"silencedetect=noise={noise}:d={gap}", "-f", "null", "-"])
    log = p.stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    ends   = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    ivs, ei = [], 0
    for s in starts:
        if ei < len(ends) and ends[ei] >= s:
            ivs.append((s, ends[ei])); ei += 1
        else:
            ivs.append((s, None))  # runs to end of file
    return sorted(ivs, key=lambda t: t[0])

def duration(ff, f):
    p = run([ff, "-i", f, "-hide_banner"])
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", p.stderr)
    if not m: return None
    h, mn, s = m.groups()
    return int(h) * 3600 + int(mn) * 60 + float(s)

def speech_segments(ff, f, maxend, noise, gap, pad, minseg):
    ivs = silences(ff, f, noise, gap)
    segs, cur = [], 0.0
    for (s, e) in ivs:
        s = min(s, maxend)
        if s > cur: segs.append((cur, s))
        cur = maxend if e is None else min(e, maxend)
        if cur >= maxend: break
    if cur < maxend: segs.append((cur, maxend))
    out = []
    for a, b in segs:
        a = max(0.0, a - pad); b = min(maxend, b + pad)
        if b - a >= minseg: out.append((round(a, 3), round(b, 3)))
    merged = []
    for a, b in out:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return merged

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="+", help="clip paths, in order; optional :SECONDS end-cap")
    ap.add_argument("--out", required=True)
    ap.add_argument("--noise", default="-30dB")
    ap.add_argument("--gap", type=float, default=0.28)
    ap.add_argument("--pad", type=float, default=0.08)
    ap.add_argument("--minseg", type=float, default=0.30)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--w", type=int, default=720)
    ap.add_argument("--h", type=int, default=1280)
    ap.add_argument("--ffmpeg", default="ffmpeg")
    a = ap.parse_args()
    ff = a.ffmpeg

    parsed = []
    for c in a.clips:
        if ":" in c and not os.path.exists(c):
            path, cap = c.rsplit(":", 1)
            parsed.append((path, float(cap)))
        else:
            parsed.append((c, None))
    for path, _ in parsed:
        if not os.path.exists(path):
            sys.exit(f"missing clip: {path}")

    tmp = tempfile.mkdtemp(prefix="tighten_")
    vf = f"scale={a.w}:{a.h},fps={a.fps},format=yuv420p"
    inputs, chains, labels, total = [], [], [], 0

    for i, (path, cap) in enumerate(parsed):
        norm = os.path.join(tmp, f"norm{i}.mp4")
        run([ff, "-y", "-i", path, "-vf", vf, "-c:v", "libx264", "-preset", "medium",
             "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "128k", norm])
        maxend = cap if cap is not None else (duration(ff, path) or 8.0)
        segs = speech_segments(ff, path, maxend, a.noise, a.gap, a.pad, a.minseg)
        kept = round(sum(b - x for x, b in segs), 2)
        print(f"clip{i} {os.path.basename(path)}: segments={segs} kept={kept}s")
        inputs += ["-i", norm]
        for j, (s, e) in enumerate(segs):
            vl, al = f"v{i}_{j}", f"a{i}_{j}"
            chains.append(f"[{i}:v]trim={s}:{e},setpts=PTS-STARTPTS[{vl}]")
            chains.append(f"[{i}:a]atrim={s}:{e},asetpts=PTS-STARTPTS[{al}]")
            labels.append(f"[{vl}][{al}]"); total += 1

    if not total:
        sys.exit("no speech detected in any clip — check --noise / --gap")

    fc = ";".join(chains) + ";" + "".join(labels) + f"concat=n={total}:v=1:a=1[outv][outa]"
    fcfile = os.path.join(tmp, "fc.txt")
    open(fcfile, "w").write(fc)
    r = run([ff, "-y"] + inputs + ["-filter_complex_script", fcfile,
             "-map", "[outv]", "-map", "[outa]", "-c:v", "libx264", "-preset", "medium",
             "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "128k", a.out])
    if r.returncode != 0:
        sys.exit("ffmpeg concat failed:\n" + r.stderr[-1500:])
    print(f"OK -> {a.out}  ({total} talking chunks)")

if __name__ == "__main__":
    main()
