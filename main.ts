// Friday Echo — the news-image entry for 27 November 2026.
//
// Node 22, standard library only. The picture itself is rendered by
// draw.py (Pillow) and stored next to this file as entry.png; this
// program does nothing but place that exact file into the directory
// the grader reads, so the two graded runs write identical bytes.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import {
  copyFileSync,
  existsSync,
  mkdirSync,
  readFileSync,
  statSync,
} from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error("entry.png is missing next to main.ts");
}

// Guard against a truncated or non-PNG file before copying it out.
const magic = readFileSync(source, { flag: "r" }).subarray(0, 8);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!magic.equals(pngMagic)) {
  throw new Error("entry.png does not start with the PNG signature");
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, dest);

const want = statSync(source).size;
const got = statSync(dest).size;
if (got !== want) {
  throw new Error(
    `copied entry.png is ${got} bytes, source is ${want} bytes`,
  );
}
console.log(`wrote entry.png (${got} bytes) to ${outDir}`);
