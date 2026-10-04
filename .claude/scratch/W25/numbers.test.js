// The gadget's number ladder against Module:NumberFormater's cases and the guide's examples.
// node .claude/scratch/W25/numbers.test.js wiki/MediaWiki_Gadget-Calculator.js
const fs = require('fs');
const src = fs.readFileSync(process.argv[2], 'utf8');
const a = src.indexOf("\tvar SUFFIXES"), b = src.indexOf("\t// idleon.wiki: a per-level fill's curve");
const lib = new Function(src.slice(a, b) + "; return {gameNumber, fullNumber};")();
const cases = [[3e35, '3 E35'], [9999, '10 K'], [999, '999'], [1.1316e9, '1.14 B'], [261725, '262 K'], [261410, '262 K'],
  [1500, '1.5 K'], [7500, '7.5 K'], [1000, '1 K'], [1001, '1.01 K'], [12345, '12.4 K'], [123456, '124 K'], [1e21, '1 E21'], [4.29e38, '4.29 E38'], [1.234e22, '1.23 E22'],
  [1.4545454545, '1.45'], [3.5, '3.5'], [0.00025, '2.5 E-4'], [0, '0'], [-1500, '-1.5 K'], [75, '75'], [2748.78, '2.75 K']];
let bad = 0;
for (const [v, want] of cases) { const got = lib.gameNumber(v); if (got !== want) { bad++; console.log('GAME', v, 'got', got, 'want', want); } }
for (const [v, want] of [[2749, '2,749'], [7500, '7,500'], [1234567.891, '1,234,567.89'], [999.996, '1,000'], [12, '12'], [3e25, '30,000,000,000,000,000,000,000,000'], [4.29e38, '429,000,000,000,000,000,000,000,000,000,000,000,000']]) {
  const got = lib.fullNumber(v); if (got !== want) { bad++; console.log('FULL', v, 'got', got, 'want', want); } }
console.log(bad ? bad + ' failed' : 'all passed', cases.length + 6);
