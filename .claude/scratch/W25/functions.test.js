// The gadget's game functions against MediaWiki:Common.js's own (revision 91245).
// node .claude/scratch/W25/functions.test.js wiki/MediaWiki_Gadget-GameCalculator.js .claude/scratch/W25/Common-91245.js
const fs = require('fs');
const gadget = fs.readFileSync(process.argv[2], 'utf8');
const common = fs.readFileSync(process.argv[3], 'utf8');
const g = new Function(gadget.slice(gadget.indexOf('\tvar gameFuncs'), gadget.indexOf('\tallFuncs = allFuncs.concat')) + '; return gameFuncs;')();
// Common.js: its top-level helpers, and the two percent functions defined inside its ready handler.
const top = common.slice(common.indexOf('function calcBubbleMatCost'), common.indexOf('$(document).ready'));
const pct = common.slice(common.indexOf('\tfunction calculatePercentFromValue'), common.indexOf('\t$.each($(\'.stampDiv\')'));
const coinsSrc = common.slice(common.indexOf('function coindisplay'), common.indexOf('//  Formatted version of a popular md5'));
const c = new Function(top + pct + coinsSrc + '; return {calcBubbleMatCost, lavaFunc, goldFoodBonus, calculatePercentFromValue, calculateValueFromPercent, coindisplay};')();
let n = 0, bad = 0;
const rnd = (a, b) => Math.floor(a + Math.random() * (b - a));
const same = (name, x, y, args) => { n++; const ok = (Number.isNaN(x) && Number.isNaN(y)) || x === y || Math.abs(x - y) <= 1e-9 * Math.max(1, Math.abs(y)); if (!ok) { bad++; if (bad < 15) console.log(name, args, 'gadget', x, 'common', y); } };
for (let t = 0; t < 30000; t++) {
  const l = rnd(0, 2000), x1 = rnd(1, 600), x2 = rnd(1, 300);
  for (const k of ['add', 'decay', 'decayMulti', 'intervalAdd', 'bigBase', 'reduce', 'special1', 'addLower', 'decayLower', 'decayMultiLower', 'bigBaseLower', 'intervalAddLower', 'reduceLower', 'PtsSpentOnGuildBonus']) same(k, g[k.toLowerCase()](l, x1, x2), c.lavaFunc(k, l, x1, x2), [l, x1, x2]);
  const big = rnd(0, 200000); same('addDECAY', g.adddecay(big, x1), c.lavaFunc('addDECAY', big, x1, 0), [big, x1]);
  same('add x2=0', g.add(l, x1, 0), c.lavaFunc('add', l, x1, 0), [l, x1]);
  same('decaypct', g.decaypct(l, x1, x2), c.calculatePercentFromValue(c.lavaFunc('decay', l, x1, x2), 'decay', x1, x2), [l, x1, x2]);
  same('decaypct multi', g.decaypct(l, x1, x2), c.calculatePercentFromValue(c.lavaFunc('decayMulti', l, x1, x2), 'decayMulti', x1, x2), [l, x1, x2]);
  const p = Math.round(Math.random() * 10000) / 100;
  same('decaylevel', g.decaylevel(p, x1, x2), c.calculateValueFromPercent(p, 'decay', x1, x2), [p, x1, x2]);
  same('decaymultilevel', g.decaymultilevel(p, x1, x2), c.calculateValueFromPercent(p, 'decayMulti', x1, x2), [p, x1, x2]);
  same('adddecaypct', g.adddecaypct(big, x1), c.calculatePercentFromValue(c.lavaFunc('addDECAY', big, x1, 0), 'addDECAY', x1, 0), [big, x1]);
  same('adddecaylevel', g.adddecaylevel(p, x1), c.calculateValueFromPercent(p, 'addDECAY', x1, 0), [p, x1]);
  const amount = rnd(1, 500), stack = rnd(0, 100000);
  same('goldfood', g.goldfood(amount, stack), c.goldFoodBonus(amount, stack), [amount, stack]);
  const args = [rnd(0, 400), rnd(1, 50000), rnd(0, 3), rnd(1, 30), rnd(0, 300), rnd(0, 300), rnd(0, 20), rnd(0, 300), rnd(0, 300), rnd(0, 20), rnd(0, 80), rnd(0, 2)];
  same('bubblecost', g.bubblecost.apply(null, args), c.calcBubbleMatCost(args[0], args[1], String(args[2]), args[3], args[4], args[5], args[6], args[7], args[8], args[9], args[10], args[11]), args);
}
// Formulas Common.js writes inline in its handlers, copied as written there.
const getCostTotal = new Function(common.slice(common.indexOf('function getCostTotal'), common.indexOf('function coindisplay')).replace('console.log(res);', '') + '; return getCostTotal;')();
for (let t = 0; t < 3000; t++) {
  const inVal = rnd(0, 300), i4 = rnd(1, 40), i6 = rnd(1, 1e6), i7 = 1 + Math.random(), i8 = rnd(1, 1e5), i9 = 1 + Math.random();
  same('stampgold', g.stampgold(inVal, i4, i8, i9), i8 * Math.pow(i9 - (inVal / (inVal + 5 * i4)) * 0.25, inVal * (10 / i4)), [inVal, i4, i8, i9]);
  same('stampmaterial', g.stampmaterial(inVal, i4, i6, i7), i6 * Math.pow(i7, Math.pow(Math.round(inVal / i4) - 1, 0.8)), [inVal, i4, i6, i7]);
  const lv = rnd(1, 100), multiplier = rnd(1, 1000), id = rnd(0, 20);
  for (const royal of [false, true]) {
    const factor = royal ? 2 : 1, pw = royal ? 1.3 : 1.12;
    const want = 6 > lv ? Math.round(multiplier * (1 + (4 + (id / 25)) * lv)) : Math.round(Math.min(2000000000, multiplier * (1 + (factor + (id / 25)) * lv) * Math.pow(pw, lv - 5)));
    same('prayercost', g.prayercost(lv, multiplier, id, royal ? 1 : 0), want, [lv, multiplier, id, royal]);
  }
  same('statuecost', g.statuecost(inVal), Math.round(Math.pow(inVal, 1.17) * Math.pow(1.35, inVal / 10) + 1), [inVal]);
  const base = rnd(1, 500), step = rnd(0, 50);
  same('guildtotal', g.guildtotal(base, inVal, step), getCostTotal(base, inVal, step), [base, inVal, step]);
  const cropId = rnd(0, 40), inc = Math.random();
  same('crop first', g.crop(inVal, cropId, inc, 1), Math.floor(cropId + inc * (inVal + (2 * Math.floor(inVal / 3) + Math.floor(inVal / 4)))), [inVal, cropId, inc]);
  same('crop', g.crop(inVal, cropId, inc, 0), Math.floor(cropId + inc * inVal), [inVal, cropId, inc]);
  const cost = Math.random() < 0.5 ? rnd(0, 1e8) : rnd(1e8, 1e9), bubbleN = rnd(1, 30);
  same('atomcost', g.atomcost(cost, bubbleN), cost >= 1e8 ? Math.floor((cost / 1e9) * (bubbleN) * Math.pow(1.04, bubbleN - 1) * 100) : NaN, [cost, bubbleN]);
}
console.log(bad ? `${bad} of ${n} differ` : `all ${n} equal`);
