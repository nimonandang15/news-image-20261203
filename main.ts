// news-image-20261203 — "The World in One Day", Thursday 3 December 2026.
//
// A broadsheet front page drawn from scratch with PIL (render.py):
// masthead, three lead stories with drawn scenes (Kim in Beijing, the
// UN's Lebanon findings, the Myanmar bus crash), five number tiles, a
// 12-story grid and a sources footer. The poster lives beside this
// file as entry.png; this program copies it, byte for byte, to
// /output/entry.png, after checking it is a whole PNG inside the
// gate limits (at most 1 MiB, at most 1024x1024). Deterministic: the
// same entry.png always yields the same output bytes, and the program
// never touches the network. Node 22, standard library only.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// Outside the grader's container MAKEFUN_OUTPUT_DIR stands in for
// /output; inside it, /output is used as-is. The poster is fixed:
// render.py draws it from the day's reporting, so the entry is the
// same image on every run and no network is needed at grade time.

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const LIMIT_BYTES = 1048576;
const LIMIT_SIDE = 1024;
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function reject(why) {
  throw new Error(`entry.png failed validation: ${why}`);
}

// Read entry.png next to this file and confirm it is a complete PNG
// inside the competition's gate: at most 1 MiB, at most 1024x1024,
// and a chunk chain that ends exactly on IEND at the last byte.
function loadPoster() {
  const bytes = readFileSync(new URL('./entry.png', import.meta.url));
  if (bytes.length > LIMIT_BYTES) {
    reject(`size ${bytes.length} bytes exceeds the 1 MiB cap`);
  }
  if (bytes.length < 33) {
    reject('too short to contain a header and an IEND chunk');
  }
  if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
    reject('missing the 8-byte PNG signature');
  }
  const ihdrLen = bytes.readUInt32BE(8);
  const ihdrKind = bytes.subarray(12, 16).toString('latin1');
  if (ihdrLen !== 13 || ihdrKind !== 'IHDR') {
    reject('first chunk is not a 13-byte IHDR');
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width < 1 || height < 1) {
    reject('a zero dimension is not an image');
  }
  if (width > LIMIT_SIDE || height > LIMIT_SIDE) {
    reject(`dimensions ${width}x${height} exceed 1024x1024`);
  }
  // Step through every chunk: each must end inside the file, and
  // the chain must finish with a zero-length IEND at the final byte,
  // so a file cut short in the middle cannot pass on its header.
  let pos = 8;
  let sealed = false;
  while (pos + 8 <= bytes.length) {
    const chunkLen = bytes.readUInt32BE(pos);
    const chunkKind = bytes.subarray(pos + 4, pos + 8).toString('latin1');
    const chunkEnd = pos + 12 + chunkLen;
    if (chunkEnd > bytes.length) {
      reject(`${chunkKind} chunk at offset ${pos} overruns the file`);
    }
    if (chunkKind === 'IEND') {
      if (chunkLen !== 0 || chunkEnd !== bytes.length) {
        reject('IEND is not the final 12 bytes of the file');
      }
      sealed = true;
      break;
    }
    pos = chunkEnd;
  }
  if (!sealed) {
    reject('chunk chain never reaches IEND (truncated file?)');
  }
  return { bytes, width, height };
}

const { bytes, width, height } = loadPoster();

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, 'entry.png');
writeFileSync(outPath, bytes);

// Read the copy back: a short or corrupted write must fail loudly
// rather than hand the grader a broken file.
const roundTrip = readFileSync(outPath);
if (!roundTrip.equals(bytes)) {
  reject('bytes read back from /output differ from entry.png');
}
if (!roundTrip.subarray(0, 8).equals(PNG_MAGIC)) {
  reject('bytes read back lost the PNG signature');
}

const digest = createHash('sha256').update(bytes).digest('hex');
console.log(`entry.png written: ${width}x${height}, ${bytes.length} bytes, sha256 ${digest}`);
