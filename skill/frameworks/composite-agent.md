# Framework — compositing the agent into each room

Put the agent's real face into each hero room as a natural selfie. This is the **cheap** step (~2 credits/image) and the **verification gate** for the whole ad — get the likeness right here, before any video.

## The call
Higgsfield MCP: `generate_image`, **model `nano_banana`**, `aspect_ratio: "9:16"`.

Pass **two reference images, in this order**:
1. the **agent's face** (`media_id` of `agent.jpg`)
2. the **room photo** (`media_id` of that room)

```
generate_image(params:{
  model: "nano_banana",
  aspect_ratio: "9:16",
  medias: [
    { value: "<AGENT_FACE_media_id>", role: "image" },
    { value: "<ROOM_media_id>",       role: "image" }
  ],
  prompt: "<see below>"
})
```

> Roles: `nano_banana` takes reference images under role `image`. If the server reports different role names for the model, follow what the model declares — the ordering (face first, room second) is what matters.

## The prompt (per room)
A photorealistic 9:16 selfie that (a) pins her exact likeness from ref 1, and (b) drops her into the exact space from ref 2. Template:

```
Photorealistic vertical 9:16 phone selfie photo. The person from the FIRST
reference image — <short, fixed likeness description: e.g. "warm Latina agent,
dark wavy hair, gold hoop earrings, green blouse"> — exact same face and
likeness, standing in the <ROOM> from the SECOND reference image (<name 2–3
real features from that photo>). She is turned toward the camera, smiling,
holding her phone selfie-style, the <ROOM> clearly behind her. Natural light.
Authentic UGC real-estate selfie, framed head to waist, she is the focal point.
Keep her face an exact match to the first reference.
```

- Write ONE fixed likeness description (hair, accessories, top) and reuse it verbatim in every room's prompt, so she's the same person across all clips.
- For the **exterior**, put the house behind her ("the front walkway in front of the <house>… the beautiful house clearly behind her, golden-hour light").
- For a **pool/backyard**, put her at the open sliders with the pool visible behind ("standing at the wide-open sliding doors… the sparkling pool clearly visible behind her, gesturing out toward it").

## VERIFY — do not skip
When the composites finish, **download every one and look at it.** Check:
- **Same face** in all of them? (If ref 1 was a strong, front-facing photo, it will be.)
- **Right room**, and does it match the listing's real finishes?
- **Framing**: head-to-waist, she's the focal point, room clearly behind her.
- **Hands** (AI tell): if badly mangled, regenerate.

Regenerate any weak composite now (still ~2 credits). A composite you're happy with becomes the `start image` for its talking clip — a bad one becomes a wasted 24-credit video. This gate is the whole reason the skill is cheap to run.

## Reuse
The composite you like for the kitchen can double as the **CTA** backdrop (she talks straight to camera; the room barely matters). One composite → two clips is fine.
