// Nine seconds before the deadline — entry program (Node 22, standard library only).
//
// The entry itself is the X post: a 9-second video about the final seconds before a
// contest closes, posted natively on X from a public account, ending with make.fun's
// referral end card. This program does the one thing the gate needs: it copies
// POST.json (the post's address on X) from the repository root to /output/POST.json,
// where the house reads it and fetches the post's counts through FxTwitter.
// Nothing this program writes about the post is scored.
//
// Run it the way the grader does:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  copyFileSync(join(BOT_DIR, 'POST.json'), join(OUTPUT_DIR, 'POST.json'));
} catch (err) {
  console.error(`POST.json could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
