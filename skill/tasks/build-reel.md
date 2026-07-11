# Build a Listing Reel — the full pipeline

One listing + one face → a ~30-second vertical UGC walkthrough ad. Run this top to bottom. Every video clip costs real credits, so the order is deliberate: **cheap checks first, expensive generation last.**

Everything for one listing lands in a single folder:

```
reels/<address-slug>/
  photos/        # the listing's hero-room photos
  agent.jpg      # the agent's face (their input photo)
  composites/    # agent's face placed into each room (cheap images)
  clips/         # the talking video for each room
  SCRIPT.md      # the hook → rooms → CTA lines
  <slug>-ugc-9x16.mp4   # the finished ad
```

---

## Step 0 — Get the two inputs

Ask for both if they're not already given:

1. **The listing** — a Zillow URL, or a folder of room photos.
2. **The agent's photo** — one clear, front-facing shot of their face. A headshot or a good selfie. This is whose likeness goes in the ad, so it must be someone who agreed to it.

Confirm the CTA handle/instruction too (e.g. "comment TOUR" / "DM me") — it goes in the closing line.

Make the folder: `reels/<address-slug>/`. Save the agent photo as `agent.jpg`.

## Step 1 — Pull the hero-room photos

Load `frameworks/source-photos.md`. Get 3–4 **hero rooms** plus the **exterior**:

- **Exterior** (the hook — curb appeal)
- **Kitchen** (almost always the star)
- **Living / great room**
- **One more that sells this specific home** — primary suite, or the backyard/pool if it has one

Save the best photo of each into `photos/` with clear names (`exterior.jpg`, `kitchen.jpg`, `living.jpg`, `backyard.jpg`). Fewer, stronger rooms beat more, weaker ones — 4 scenes + a CTA is the target, not a full tour.

## Step 2 — Import the inputs to Higgsfield

Each remote photo/agent image needs a Higgsfield `media_id`:

- Local files (the agent photo, downloaded room photos): `media_upload` → get the `media_id`.
- Public HTTPS image URLs: `media_import_url` → get the `media_id`.

You'll pass these `media_id`s (never raw URLs) into the composite step.

## Step 3 — Composite the agent into each room  ← CHEAP, verify here

Load `frameworks/composite-agent.md`. For each hero room, use Higgsfield **`generate_image`, model `nano_banana`**, with **two reference images: the agent's face first, the room second**, and a 9:16 selfie prompt that pins her likeness and puts her in that exact room.

- **~2 credits per image. This is where you check likeness — do NOT skip it.**
- When the composites finish, **download and actually look at every one.** Same face across all of them? In the right room? Good framing (head-to-waist, room behind)? If a composite is off, regenerate just that one (still cheap) before you touch video.

This is the single most important cost discipline in the skill: **you never generate a 24-credit video off a composite you haven't eyeballed.**

## Step 4 — Write the script

Load `templates/reel-script.md`. Structure: **exterior hook → room → room → room → CTA.** Rules:

- Each line ≤ ~8 seconds spoken (each clip is 8s).
- **Words match what's on screen.** If she says "look at these finishes," the finishes must be visible in that room's photo. Never have her point at something the photo doesn't show.
- Natural, excited, first-person — like she's showing a friend, not reading copy.
- Last line is the CTA with the agent's handle/instruction.

Write it to `SCRIPT.md` and show the agent/user before generating. This is the last cheap checkpoint.

## Step 5 — Generate the talking clips  ← EXPENSIVE, last

Load `frameworks/talking-clips.md` — **read the camera rule there before you generate anything.** For each composite, use Higgsfield **`generate_video`, model `gemini_omni`**, 9:16, 8s, with the room's script line as the spoken dialogue.

- **~24 credits per clip.** A 5-beat ad ≈ ~96 credits of video + ~8 of images ≈ **~100 credits total.** State that before you start.
- The prompt MUST enforce the camera rule: **camera moves FORWARD into space that's already visible; never pan, tilt, or pull back.** Off-frame = hallucination.
- Reuse where you can — a strong kitchen or CTA clip can be reused rather than regenerated.
- When they finish, **extract first/mid/last frames of each and look:** likeness held? camera went forward, not backward? nothing invented off-frame? Regenerate a bad clip before stitching (don't stitch around a glitch).

## Step 6 — Tighten into the final cut

Load `frameworks/tighten.md`. Run `scripts/tighten.py` over the clips in order. It:

- detects the silence in each clip and keeps only the talking,
- drops any no-speech tail (e.g. a camera push that ends on an empty room),
- hard-cuts the talking chunks together so the agent is talking start to finish.

Result: `<slug>-ugc-9x16.mp4`, ~28–34s, 9:16, always-talking. Verify a full-timeline montage, then hand it over with `checklists/quality.md`.

## Step 7 — Deliver

Give back the folder path, the finished `.mp4`, the `SCRIPT.md`, and a one-line credit report ("~100 credits: 4 images + 4 videos; kitchen reused"). Remind them: it's a 9:16 native Meta/Reels/TikTok asset, run it as-is.

---

## Guardrails (the expensive mistakes, up front)
- **Never generate video off an unverified composite.** Images are ~2 credits, video is ~24. Look first.
- **Never let the camera go backward or pan.** It will invent rooms/walls that aren't in the listing. Forward pushes only.
- **Never misalign words and visuals.** "Look at the pool" with no pool on screen kills the ad.
- **Never claim it's real footage.** It's the agent's likeness, AI-generated. Be straight about that.
- **Announce spend before every generation batch**, and prefer reusing a good clip over burning credits on a new one.
