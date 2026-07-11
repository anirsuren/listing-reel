# Framework — the always-talking final cut

Five 8-second clips concatenated = 40 seconds with dead air (a beat of silence at the start/end of each, a mid-sentence breath, and sometimes a no-speech tail where the camera pushed past her onto an empty room). A UGC ad has to be **tight — she's talking the entire time.** That's what `scripts/tighten.py` does.

## What it does
For each clip, in order, it:
1. runs ffmpeg `silencedetect` to find every silent gap,
2. keeps only the **talking** segments (drops leading, trailing, and mid-sentence silence, with a small pad so no word gets clipped),
3. drops tiny non-speech blips (a breath, a lip smack),
4. lets you **cap a clip's end** to cut a no-speech tail (e.g. the backyard clip where the camera finishes on an empty pool and she's gone),
5. normalizes everything to 9:16 / 24fps / 48kHz and **hard-cuts** the talking chunks into one master.

Hard cuts (not crossfades) are the UGC style — punchy, jump-cut, native to Reels/TikTok.

## Run it
```
python3 scripts/tighten.py \
  --out reels/<slug>/<slug>-ugc-9x16.mp4 \
  clips/exterior.mp4 clips/kitchen.mp4 clips/living.mp4 clips/backyard.mp4 clips/cta.mp4
```

Cap a clip that ends on a no-speech tail (seconds) with `path:maxEnd`:
```
  ... clips/backyard.mp4:5.95 ...     # drop the empty-pool tail after ~5.95s
```

Tunables (defaults are good): `--noise -30dB` (silence threshold), `--gap 0.28` (min silence to cut), `--pad 0.08` (keep this much around speech), `--minseg 0.30` (drop chunks shorter than this).

## Verify the master
- Duration lands ~28–34s. (The one unavoidable full-length clip — usually the hero room where she talks the whole 8s — sets the floor.)
- Build a full-timeline montage (frames every ~3s) and confirm **she's mid-sentence in every frame**, no black frames, clean cuts, no empty-room remnant.
- If a cut clips a word, nudge `--pad` up to `0.12` and re-run (it's free — pure ffmpeg, no credits).

If she needs to be talking but a no-speech tail sneaks through, that's a `:maxEnd` cap on that clip, not a re-generation.
