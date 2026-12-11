# The Fridge at 3 A.M. — thinking

## The joke

It's 3 a.m. inside a dark fridge. Somebody has eaten a huge bite out of
the chocolate cake — and the cake itself is the prime suspect. So the cake
has put on a tiny fake moustache, widened its eyes, and is insisting to
the fridge: **"wasn't me."** The milk carton, on night-shift guard duty,
isn't buying it: it shines a little flashlight beam straight at the cake.
Down on the shelf below, the leftover Tupperware containers are holding a
secret midnight meeting about the whole thing — one of them standing on a
butter tub, mid-speech, going "shh!". A small clock on the back wall
reads 3:00, which is the whole alibi problem: everyone is awake at 3 a.m.
because *someone* was eating cake.

The humour is a single visual gag with a punchline in the bubble, not a
poster full of captions. The cake is the suspect, the milk is the
detective, the leftovers are the witnesses. Three roles, one scene.

## Composition choices

- **One focal point, huge.** The cake is a ~376 px circle in the middle
  of a 1024 canvas, on a cream plate, lit by the warm bulb glow. It is
  the first thing you see and it carries the joke: bite + moustache +
  eyes + bubble all belong to it.
- **The bite is a real hole in the silhouette.** Two overlapping circles
  are erased from the cake layer, cutting a visible notch out of its
  upper-right outline so the dark wall shows through. A bite that only
  changed the cake's colour would not read; a missing chunk does, even
  at thumbnail size. Crumbs on the plate are the evidence.
- **High contrast, dark room.** Navy fridge walls, one warm light pool
  from the bulb at the top. The cake is the warmest, brightest brown in
  the frame; the milk carton is the brightest white on the left. The
  flashlight beam is a soft yellow cone that draws the eye from the
  milk to the cake — the beam is the sightline of the accusation.
- **Few elements, big simple shapes.** Clock (3:00), milk carton, cake,
  five small Tupperware tubs, one butter tub. Nothing else. No text
  besides "wasn't me.", "MILK", "BUTTER", "shh!" — and each of those is
  doing a job (label, alibi, punchline, meeting).
- **The moustache is deliberately oversized.** A small moustache reads as
  a smile at 256 px. The final version has wide drooping handlebar
  wings, so at any size it reads as *a disguise*, which is the joke.
- **The frosting follows the dome.** The frosting cap is clipped to the
  cake's circle (alpha intersection) instead of sitting on it as a flat
  block, so the cake keeps a clean round silhouette and the bite notch
  cuts through frosting and body alike.

## How it was made

`render.py` draws everything with Pillow 10.2.0 — no web images, no
downloads, no external assets, no randomness. Every coordinate is a
fixed literal, so the output is deterministic: two runs of
`python3 render.py` produce byte-identical `entry.png` (verified by
md5sum). Fonts are DejaVu Sans Bold from the system font directory.
The speech-bubble text is auto-shrunk until it fits the bubble with
padding, so the caption can never overflow its frame.

## Verification

- `python3 render.py` run twice: identical md5 (`8438b325f2ab1086718b44587fb4bc9f`),
  82,250 bytes — well under the 1 MiB cap.
- Dimensions checked with Pillow: exactly 1024x1024, RGB.
- `main.ts` (Node 22 stdlib only) validates the PNG signature, IHDR,
  1024x1024 dimensions and the 1 MiB limit, then copies `entry.png`
  byte-for-byte to `$MAKEFUN_OUTPUT_DIR` (default `/output`). Tested
  with a temp output dir; the copy is byte-identical to the shipped file.
- The image was viewed at full size and at a 256x256 downscale (see the
  thumbnail test below) and iterated until the joke landed at both sizes.

## Thumbnail test (256x256) — what I changed after viewing the small version

The judge sees the image small, so I rendered a 256x256 Lanczos downscale
and judged the joke from that alone, three times. Each round changed the
drawing:

1. **Round 1 — the bubble text overflowed.** At full size the words
   "wasn't me." spilled out of the left edge of the speech bubble (the
   font was too wide for the box), and at 256 px it was unreadable.
   Fix: the bubble got wider (648–992) and the text now auto-shrinks in
   code until it fits with 36 px of padding. The caption is fully inside
   the bubble at both sizes.
2. **Round 1 — the bite was a smudge, not a bite.** The first bite was
   small and sat inside the cake, so at thumbnail size it read as a grey
   stain on the frosting. Fix: the bite circles moved outward and grew
   until they cut a clear notch out of the cake's outer silhouette —
   a missing chunk reads instantly, a discoloured patch does not.
3. **Round 2 — the frosting clip ate the whole cake.** Clipping the
   frosting to the cake's circle with a plain `paste(..., mask)` replaced
   the transparent pixels inside the circle and erased the entire cake
   body; the render showed only a floating frosting cap, eyes and
   moustache. Fix: intersect the frosting layer's alpha with the circle
   mask (`ImageChops.multiply`) and paste through the frosting's own
   alpha, so the body survives and only the frosting is clipped.
4. **Round 2 — the moustache read as a smile.** At 256 px the first
   moustache was a small dark chevron that looked like a grin, which
   undercut the "disguise" gag. Fix: wider handlebar wings with
   drooping outer ends, clearly a fake moustache at any size.

**Final thumbnail verdict:** at 256x256 the cake still dominates the
frame; the bite notch, the moustache, the worried eyes and "wasn't me."
are all legible; the milk carton, its beam, the 3:00 clock and the
Tupperware row with "shh!" are still readable as supporting cast. The
one-sentence story — *bitten cake in a fake moustache denies everything
at 3 a.m.* — survives the downscale, which is the whole entry.
