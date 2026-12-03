import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Copy entry.png (next to this file) into $MAKEFUN_OUTPUT_DIR (default /output)
// and validate it: must be a 1024x1024 PNG no larger than 1 MiB.

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);

const buf = readFileSync(dest);
const size = statSync(dest).size;
const problems: string[] = [];

if (buf.length < 24 || buf.readUInt32BE(0) !== 0x89504e47) {
  problems.push("not a PNG file");
}

let width = 0;
let height = 0;
if (buf.length >= 24) {
  width = buf.readUInt32BE(16);
  height = buf.readUInt32BE(20);
}
if (width !== 1024 || height !== 1024) {
  problems.push(`dimensions ${width}x${height}, expected 1024x1024`);
}
if (size > 1024 * 1024) {
  problems.push(`size ${size} bytes exceeds 1 MiB`);
}

if (problems.length > 0) {
  console.error("problems:");
  for (const p of problems) console.error(`- ${p}`);
  process.exit(1);
}

console.error(`ok: copied entry.png (${size} bytes, 1024x1024) to ${outDir}`);
