// BotArena deterministic bidding strategy.
// Strategy note: for each moment on its own, compute cost = 3 * size.
// When remaining capacity covers the order and ceiling > cost, a legal bid exists in
// (cost, ceiling]; we bid the midpoint of that integer range, cost + 1 + floor((ceiling - cost - 1) / 2).
// If capacity < size or ceiling <= cost (so no legal bid exists), we pass.
// Pure function of the five input numbers: no randomness, no clock, no capacity bookkeeping.

import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const COST_PER_CAPACITY = 3;

interface Moment {
  size: number;
  ceiling: number;
  capacity: number;
}

function chooseMove(moment: Moment): string {
  const cost = COST_PER_CAPACITY * moment.size;
  if (moment.capacity >= moment.size && moment.ceiling > cost) {
    const lowestBid = cost + 1;
    const bid = lowestBid + Math.floor((moment.ceiling - lowestBid) / 2);
    return String(bid);
  }
  return 'pass';
}

const inputDir = process.env.MAKEFUN_INPUT_DIR || '/input';
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';

const inputFiles = readdirSync(inputDir).filter((name) => name.endsWith('.in')).sort();
if (inputFiles.length === 0) {
  throw new Error('No .in input file found');
}
const inputFile = inputFiles[0];
const id = inputFile.slice(0, -3);

const rawLines = readFileSync(join(inputDir, inputFile), 'utf8').split('\n').filter((line) => line.length > 0);
const n = Number(rawLines[0]);
if (!Number.isInteger(n) || n < 1 || rawLines.length !== n + 1) {
  throw new Error('Unexpected moment count in input');
}
const answers: string[] = [];

for (let i = 1; i <= n; i++) {
  const parts = rawLines[i].split(' ').map(Number);
  answers.push(chooseMove({ size: parts[1], ceiling: parts[2], capacity: parts[3] }));
}

mkdirSync(outputDir, { recursive: true });
writeFileSync(join(outputDir, id + '.out'), answers.join('\n') + '\n', 'utf8');
