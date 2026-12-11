# fridge-3am

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/chipgaodn/fridge-3am/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/chipgaodn/fridge-3am/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One-image entry for the make.fun bounty
[One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d).

## The image

Inside a dark fridge at 3 a.m., a big chocolate cake with a huge bite
taken out of it wears a tiny fake moustache and insists: "wasn't me."
The milk carton stands guard at the left edge like a night-shift
security guard, shining a little flashlight beam at the cake. On the
shelf below, the leftover Tupperware containers hold a secret midnight
meeting — one of them standing on a butter tub, going "shh!". A small
clock on the back wall reads 3:00.

The image is drawn entirely by hand with Pillow (`render.py`) — no web
images, no downloads, no external assets. See `THINKING.md` for the joke,
the composition choices, and the thumbnail test.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22 stdlib only) validates the shipped `entry.png`
(PNG signature, IHDR, exactly 1024x1024, at most 1 MiB) and copies it
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

To re-render the image from scratch:

```sh
python3 render.py   # writes entry.png (deterministic)
```
