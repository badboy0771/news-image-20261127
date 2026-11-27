// news-image-20261127 — "The World in One Page", Friday 27 November 2026.
// Node 22, standard library only. The entry image is rendered by render.py
// (PIL, fully deterministic: fixed fonts, fixed layout, no timestamps, no
// randomness) and stored in this repo as entry.png; this program copies it
// to /output/entry.png, byte for byte, and verifies the copy landed intact.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The copy is verified twice (source size vs destination size, then a
// byte-level compare) so a truncated write can never pass silently.

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = new URL('./entry.png', import.meta.url);
const dest = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(source, dest);

// Verify: same size, then same bytes.
const srcStat = statSync(source);
const dstStat = statSync(dest);
if (srcStat.size !== dstStat.size) {
  throw new Error(
    `entry.png copy failed: source ${srcStat.size} bytes, dest ${dstStat.size} bytes`,
  );
}
const srcBytes = readFileSync(source);
const dstBytes = readFileSync(dest);
if (!srcBytes.equals(dstBytes)) {
  throw new Error('entry.png copy failed: destination bytes differ from source');
}
console.log(`entry.png (${dstStat.size} bytes) written to ${dest}`);
