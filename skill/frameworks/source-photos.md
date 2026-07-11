# Framework — sourcing the hero-room photos

Goal: 4 strong photos — **exterior + 3 rooms** — that tell the story of *this* home. Fewer, better rooms beat a full tour.

## If you were given a folder of photos
Use them. Pick the single best shot of each hero room. Skip blurry, dark, or cluttered ones. Rename to `exterior.jpg`, `kitchen.jpg`, `living.jpg`, `<fourth>.jpg` in `photos/`.

## If you were given a Zillow link

**Option A — Apify (clean, structured).** Same actor stack as `listing-cinematic`: run a Zillow detail actor on the URL, take the returned `photos[]` (or `responsePhotos`) array, and download the highest-resolution variant of each. Keep the ones that clearly read as exterior / kitchen / living / primary / yard.

**Option B — the direct high-res pattern (fast, no actor).** Zillow's photo CDN serves sized variants at:

```
https://photos.zillowstatic.com/fp/<hash>-cc_ft_1536.jpg
```

`_1536` is a large variant; `_960` / `_768` are smaller. If you can read the photo hashes off the listing page (via a browser tool's page/JS read), request the `_1536` variant of each hero shot. Download to `photos/`.

> Zillow markup and available variants change. If a variant 404s, drop to `_960`. If you can't resolve photos cleanly, ask the user to drop 4–6 photos in the folder instead — don't guess.

## Picking the hero rooms
- **Exterior** = the hook. Curb appeal, ideally golden-hour or bright. This is clip 1.
- **Kitchen** = the star. Buyers decide on kitchens.
- **Living / great room** = space + light. Good if it opens to the outside (sets up an outdoor room next).
- **Fourth room** = whatever makes *this* listing special: a pool/backyard, a primary suite, a view. If it has a pool, use it — pools sell.

## Watch out for
- **Comparables / renderings from other listings.** Zillow galleries sometimes include neighborhood or model-home shots. If a photo doesn't match the home's finishes, don't use it — the agent can't stand in a room that isn't the listing.
- **Twilight vs daytime mismatch.** Try to keep interiors consistently lit; a wildly different exterior time-of-day is fine (it's a separate clip).

Save the four keepers into `photos/` and move on to compositing.
