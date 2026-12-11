// Fridge at 3 A.M. — make.fun one-image entry (1024x1024 PNG).
//
// The entry is a single hand-drawn picture (see THINKING.md for the joke
// and the design): inside a dark fridge at 3 a.m., a big chocolate cake
// with a huge bite taken out of it wears a tiny fake moustache and insists
// "wasn't me.", while the milk carton stands guard with a flashlight and
// the leftover Tupperware holds a secret midnight meeting below.
//
// The image was drawn once with Pillow (render.py) and shipped in this
// repository as entry.png.
//
// This program's only job is to copy that image to the grader's output
// directory, byte for byte, on every run — so both graded runs write the
// same bytes. No network, no dependencies, Node 22 standard library only.
// Before copying it checks the shipped image is really there and non-empty,
// and fails loudly with a clear message instead of a bare ENOENT, so a
// broken checkout is caught before the grader sees an empty output. It also
// makes sure the output directory exists before writing, so a missing
// output folder never turns a good entry into a failed run.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
if (!existsSync(src)) {
  console.error('main.ts: entry.png is missing from the repository — cannot produce an output image');
  process.exit(1);
}
if (statSync(src).size === 0) {
  console.error('main.ts: entry.png is empty — cannot produce an output image');
  process.exit(1);
}
// Read the shipped image once and check it is a real PNG before copying:
// a bad file should fail the run loudly here, not reach the grader as an
// output that only looks fine until it is opened.
const bytes = readFileSync(src);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = bytes.length >= 24 && pngSig.every((v, i) => bytes[i] === v);
if (!isPng) {
  console.error('main.ts: entry.png is not a PNG (bad signature) — cannot produce an output image');
  process.exit(1);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
const size = bytes.length;
// The first chunk must be IHDR (bytes 12-15) and its payload holds the
// dimensions at offsets 16 (width) and 20 (height). A file with a valid
// signature but no IHDR chunk is not a well-formed PNG. The IHDR chunk's
// length field (bytes 8-11) must be exactly 13, its bit depth (byte 24)
// must be 8, and its color type (byte 25) must be 2 (RGB) or 6 (RGBA) —
// anything else is a malformed header, not a real picture.
const chunkType = bytes.toString('latin1', 12, 16);
if (chunkType !== 'IHDR') {
  console.error(`main.ts: entry.png first chunk is ${JSON.stringify(chunkType)}, not IHDR — cannot produce an output image`);
  process.exit(1);
}
const ihdrLength = bytes.readUInt32BE(8);
if (ihdrLength !== 13) {
  console.error(`main.ts: entry.png IHDR chunk length is ${ihdrLength}, expected 13 — cannot produce an output image`);
  process.exit(1);
}
const bitDepth = bytes[24];
const colorType = bytes[25];
if (bitDepth !== 8 || (colorType !== 2 && colorType !== 6)) {
  console.error(`main.ts: entry.png has unsupported IHDR bit depth ${bitDepth} / color type ${colorType} (expected 8-bit RGB or RGBA) — cannot produce an output image`);
  process.exit(1);
}
// The bounty caps the entry at exactly 1024x1024 and 1 MiB. An image over
// either limit is a broken entry, not a warning: fail loudly instead of
// copying a file the grader would reject.
if (size > 1048576) {
  console.error(`main.ts: entry.png is ${size} bytes (max 1048576) — cannot produce an output image`);
  process.exit(1);
}
if (width !== 1024 || height !== 1024) {
  console.error(`main.ts: entry.png is ${width}x${height} (must be 1024x1024) — cannot produce an output image`);
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
console.log(`main.ts: wrote ${join(outDir, 'entry.png')} (${width}x${height}, ${size} bytes)`);
