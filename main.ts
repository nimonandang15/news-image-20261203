// news-image-20261203 — Thursday 3 December 2026, "The World in One Day".
// What it is: a broadsheet front page (masthead, three leads with
// drawn scenes — Kim in Beijing, the UN's Lebanon findings, the
// Myanmar bus crash — five number tiles, a twelve-story grid, a
// sources footer), drawn from scratch by render.py with PIL. The
// finished poster ships beside this file as entry.png.
// What this program does: it reads that poster, proves it is a whole
// PNG inside the gate (no more than 1 MiB, no more than 1024x1024,
// chunk chain ending exactly on IEND), and writes the same bytes to
// /output/entry.png. The same entry.png always gives the same output
// bytes; the program never touches the network. Node 22, standard
// library only.
// Try it locally: first make the output folder, then run with the
// folder named in MAKEFUN_OUTPUT_DIR (the grader's container uses
// /output as-is instead).
//   mkdir -p out; MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash as sha256 } from 'node:crypto';
import { mkdirSync } from 'node:fs';
import { readFileSync } from 'node:fs';
import { writeFileSync } from 'node:fs';
import { join as joinPath } from 'node:path';

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const PNG_SIG = Buffer.from('89504e470d0a1a0a', 'hex');

function fail(msg: string): never {
  throw new Error(`entry.png failed validation: ${msg}`);
}

function u32be(b: Buffer, at: number): number {
  return b.readUInt32BE(at);
}

// Walk the PNG chunk chain from the file next to this program and
// hand back its bytes plus the size from IHDR. A chunk that runs past
// the end of the file, or a chain that never lands on IEND at the
// final byte, fails here instead of reaching the grader.
function inspectPoster(): { bytes: Buffer; width: number; height: number } {
  const posterPath = new URL('./entry.png', import.meta.url);
  const bytes = readFileSync(posterPath);
  if (bytes.length > MAX_BYTES) {
    fail(`size ${bytes.length} bytes exceeds the 1 MiB cap`);
  }
  if (bytes.length <= 32) {
    fail('too short to contain a header and an IEND chunk');
  }
  if (!bytes.subarray(0, 8).equals(PNG_SIG)) {
    fail('missing the 8-byte PNG signature');
  }
  if (u32be(bytes, 8) !== 13 || bytes.subarray(12, 16).toString('latin1') !== 'IHDR') {
    fail('first chunk is not a 13-byte IHDR');
  }
  const width = u32be(bytes, 16);
  const height = u32be(bytes, 20);
  if (width < 1 || height < 1) fail('a zero dimension is not an image');
  if (width > MAX_SIDE || height > MAX_SIDE) {
    fail(`dimensions ${width}x${height} exceed 1024x1024`);
  }
  let at = 8;
  let sealed = false;  // set once IEND is found
  while (at + 8 <= bytes.length) {
    const len = u32be(bytes, at);
    const kind = bytes.subarray(at + 4, at + 8).toString('latin1');
    const end = at + 12 + len;
    if (end > bytes.length) fail(`${kind} chunk at offset ${at} overruns the file`);
    if (kind === 'IEND') {
      if (len !== 0 || end !== bytes.length) {
        fail('IEND is not the final 12 bytes of the file');
      }
      sealed = true;  // chain ends on IEND
      break;  // stop at IEND
    }
    at = end;
  }
  if (!sealed) fail('chunk chain never reaches IEND (truncated file?)');
  return { bytes, width, height };  // poster proven whole
}

const poster = inspectPoster();

const dir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(dir, { recursive: true });
const target = joinPath(dir, 'entry.png');
writeFileSync(target, poster.bytes);

// Read the copy back and compare: a short or mangled write must fail
// loudly here rather than hand the grader a broken file.
const back = readFileSync(target);
if (!back.equals(poster.bytes)) {
  fail('bytes read back from /output differ from entry.png');
}
if (!back.subarray(0, 8).equals(PNG_SIG)) {
  fail('bytes read back lost the PNG signature');
}

const digest = sha256('sha256').update(poster.bytes).digest('hex');
console.log(
  `entry.png written: ${poster.width}x${poster.height}, ` +
  `${poster.bytes.length} bytes, sha256 ${digest}`,
);
