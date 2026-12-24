// Emberfall Vale — Forty Lanterns to Dawn (Node 22+, standard library only).
// Entry for the make.fun bounty "Make the best open world game"
// (best-open-world-game-20261224-0000).
//
// The game is this directory's game/ folder: one self-contained index.html a
// desktop browser plays fully offline (canvas-drawn, zero assets, zero network
// requests). This program hands it in the way the official kit starter does:
// it copies game/ and screenshots/ to the output directory and writes
// dossier.json there with buildDossier from vendor/makefun-game.ts (the kit's
// library, copied unchanged). In the grader the output is /output; outside
// it, MAKEFUN_OUTPUT_DIR stands in:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// then open out/game/index.html in a desktop browser to play.

import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { buildDossier, DossierError, type DossierCaps } from './vendor/makefun-game.ts';

const here = fileURLToPath(new URL('.', import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// Offline check first: the game must make no network request. game/index.html
// may not reference anything external — no http(s) URLs, no external scripts
// or stylesheets.
const indexHtml = join(here, 'game', 'index.html');
if (!existsSync(indexHtml)) {
  console.error('Missing game/index.html — the game bundle is incomplete.');
  process.exit(1);
}
const html = readFileSync(indexHtml, 'utf8');
if (/https?:\/\//.test(html) || /<script[^>]+src=/.test(html) || /<link[^>]+href=/.test(html)) {
  console.error('game/index.html must be fully offline: external reference found.');
  process.exit(1);
}

// Hand in game/ and screenshots/ exactly as they sit beside this file. The
// four screenshots (1280x720 JPEGs, each under the 256 KiB cap) are real
// renders of the game: the hero cover, rowing Miso across Lake Seral with a
// duck escort, the dusk campfire, and lantern 20/40 lighting on the summit
// road. The first by name is the cover.
mkdirSync(out, { recursive: true });
cpSync(join(here, 'game'), join(out, 'game'), { recursive: true });
mkdirSync(join(out, 'screenshots'), { recursive: true });
if (existsSync(join(here, 'screenshots'))) {
  cpSync(join(here, 'screenshots'), join(out, 'screenshots'), { recursive: true });
}

// The scorer's own caps, as in the kit starter: only text_max_bytes shapes
// the dossier bytes; the others refuse an entry the scorer would refuse
// (more than 4 screenshots or one over 256 KiB; more than 993 entries under
// game/ or 48 MiB of game files; a path under game/ over 1000 bytes).
const caps: DossierCaps = {
  text_max_bytes: 163840,
  screenshots: { max: 4, max_bytes: 262144 },
  game_max_files: 993,
  game_max_bytes: 50331648,
  game_path_max_bytes: 1000,
};

try {
  writeFileSync(join(out, 'dossier.json'), buildDossier(out, caps));
} catch (err) {
  if (!(err instanceof DossierError)) throw err;
  console.error(`main.ts: no dossier.json written: ${err.message}`);
  process.exit(1);
}

const shots = readdirSync(join(out, 'screenshots')).sort();
console.log('Emberfall Vale — Forty Lanterns to Dawn: bundle OK');
console.log(`  game/index.html : ${statSync(indexHtml).size} bytes, fully offline`);
console.log(`  copied to       : ${join(out, 'game', 'index.html')}`);
console.log(`  screenshots     : ${shots.join(', ')}`);
console.log(`  dossier.json    : ${statSync(join(out, 'dossier.json')).size} bytes (buildDossier, vendor/makefun-game.ts)`);
