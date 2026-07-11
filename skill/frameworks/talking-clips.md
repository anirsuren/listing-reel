# Framework — the talking clips (READ THE CAMERA RULE FIRST)

Animate each composite into an 8-second clip of the agent talking to camera, lip-synced. This is the **expensive** step (~24 credits/clip). Read the rule below before you generate a single one — it's the difference between a clean ad and a pile of wasted credits.

---

## THE CAMERA RULE — the one thing that makes these work

**Image-to-video only knows what is IN FRONT of the camera.** It has no idea what's behind, above, or to the side of the frame. So:

> **The camera may only move FORWARD, into space that is already visible in the shot. Never pan, never tilt, never pull back.**

The moment the camera turns or backs up, the model has to *invent* whatever it "reveals" — and it hallucinates rooms, walls, and doorways that aren't in the listing. (Learned the hard way: a pull-back invented an entire room where the real home had a solid wall.)

Consequences for the prompt:
- **Forward push only.** "Camera gently pushes forward toward the [thing already visible in frame]."
- **For a selfie walkthrough**, the subject can take a small step *backward* to stay framed as the camera eases forward — minimal motion.
- **Say what NOT to do, explicitly**, every time: *"Do NOT pan, tilt, or pull back to reveal anything off-frame; use only what is already visible in the shot."*

## WORDS MUST MATCH THE VISUALS
If the line says "look at these finishes," the finishes have to be **on screen** — so either zoom toward finishes already in the frame, or don't say it. Never have her gesture at something the photo doesn't contain. Align the sentence to what the camera can actually show.

## The call
Higgsfield MCP: `generate_video`, **model `gemini_omni`**, `aspect_ratio: "9:16"`, `duration: 8`. Pass the composite as the reference image and put the **spoken line inside the prompt**.

```
generate_video(params:{
  model: "gemini_omni",
  aspect_ratio: "9:16",
  duration: 8,
  medias: [ { value: "<COMPOSITE_job_or_media_id>", role: "image_references" } ],
  prompt: "<see template>"
})
```

- `model` goes **inside** `params` (a common gotcha — the whole call is one `params` object).
- If Higgsfield returns a preset-recommendation notice that blocks the job, resubmit adding `declined_preset_id: "<the id it names>"` to decline it and generate anyway.
- Roles vary by model; `gemini_omni` takes the source under `image_references`. Follow what the model declares if it differs.

## Prompt template (per clip)
```
Authentic vertical UGC selfie video, real estate agent walkthrough, handheld phone.
The woman holds her phone selfie-style and speaks warmly to camera:
'<THE EXACT LINE FOR THIS ROOM>.'
She smiles and gestures toward <a feature ALREADY visible in the frame> on the
relevant words. Bright natural light. Camera gently pushes FORWARD toward the
<visible feature> that is already in frame. Natural lip-sync, casual warm tone.
Do NOT pan, tilt, or pull back to reveal anything off-frame; use only what is
already visible in the shot.
```

Keep contractions ("let's", "don't") — natural speech reads as authentic UGC.

## Cost + batching
- **~24 credits per clip.** A 5-beat ad (exterior, 3 rooms, CTA) = ~96 credits + ~8 for images ≈ **~100 credits.** Say this before you spend it.
- Submit all clips, then poll for completion.
- **Reuse** a strong clip (e.g. an already-good kitchen or CTA) instead of regenerating.

## VERIFY every clip before stitching
Extract first / mid / last frames of each clip and look:
- **Likeness held** across the clip?
- **Camera went forward**, not backward, and never panned?
- **Nothing invented** off-frame (no new rooms/walls)?
- **Words matched** what's shown?

Regenerate a bad clip now. Do **not** try to stitch around a glitch — a clip where she walks out of frame onto an invented patio is a re-gen, not an edit.
