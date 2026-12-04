// The World in One Day — Thursday 3 December 2026 (make.fun news-image-20261203).
// The entry image is the entry.png committed beside this file; the program copies
// it to the output directory the grader provides. Outside the grader, point
// MAKEFUN_OUTPUT_DIR at a local folder:  MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));

// Report the picture's size so a local run shows whether it fits the gate
// (PNG/JPEG, at most 1 MiB, at most 1024x1024). PNG width/height sit in the
// IHDR chunk at byte offsets 16 and 20.
const bytes = statSync(source).size;
const head = readFileSync(source).subarray(0, 24);
const isPng = head.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
if (isPng) {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  console.log(`entry.png: ${bytes} bytes, ${width}x${height} px`);
  if (bytes > 1048576 || width > 1024 || height > 1024) {
    console.error("entry.png exceeds the gate limits (1 MiB / 1024x1024)");
    process.exitCode = 1;
  }
} else {
  console.error("entry.png is not a PNG");
  process.exitCode = 1;
}
