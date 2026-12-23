// Run the game's own functions on an account the game has loaded itself.
//
//     node loaded_runner.js job.json      # answers as JSON on stdout
//
// `runner.js` hands a formula the save's own tables; this one starts the game (see
// load_game.js) and asks afterwards, so the caches a formula reads are the game's.
//
// Every read of something nothing supplied is named beside the answer. The caller
// decides; no such read is quietly a 0.

"use strict";

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const job = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));

let absentNow = null; // what the call in hand asked for and nothing holds
const absent = (what) => absentNow && absentNow.add(what);

function stub(name) {
  return new Proxy(function () {}, {
    get(target, field) {
      if (field === Symbol.toPrimitive) {
        absent("stub " + name);
        return () => 0;
      }
      if (typeof field === "symbol" || field === "then" || field.startsWith("__")) return undefined;
      if (field === "prototype") return target.prototype;
      if (field === "length") return 0;
      if (field !== "name" && Object.prototype.hasOwnProperty.call(target, field)) return target[field];
      return (target[field] = stub(name + "." + field));
    },
    set(target, field, value) {
      target[field] = value;
      return true;
    },
    apply: () => stub(name + "()"),
    construct: () => stub("new " + name),
    has: () => true,
  });
}

const clock = { now: job.load.now };
class GameDate extends Date {
  constructor(...given) {
    super(...(given.length ? given : [clock.now]));
  }
  static now() {
    return clock.now;
  }
}

const quiet = () => {};
const context = {
  console: { log: quiet, warn: quiet, error: quiet, info: quiet, debug: quiet },
  setTimeout: quiet, clearTimeout: quiet, setInterval: quiet, clearInterval: quiet,
  Date: GameDate,
};
context.window = context;
context.self = context;
context.globalThis = context;
for (const name of job.browser) context[name] = stub(name);
const scripts = {};
context.lime = { $scripts: scripts };

const source = fs.readFileSync(job.bundle, "utf8");
vm.createContext(context);

// Chance is a fixed sequence, or the value a call sets. Set before the game runs,
// which locks `Math`.
let state = 1;
let drawn = null;
vm.runInContext("Math", context).random = () => {
  if (drawn !== null) return drawn;
  state = (state * 16807) % 2147483647;
  return state / 2147483647;
};
new vm.Script(source.slice(0, job.inject) + job.accessor + source.slice(job.inject), {
  filename: "N.js",
}).runInContext(context);

Object.values(scripts)[0](stub("lime"), stub("limeArgs"));
const scope = context.__wikibotScope;

const attributes = {};
const watched = new Proxy(attributes, {
  get(target, name) {
    if (typeof name === "string" && !(name in target)) absent("attribute " + name);
    return target[name];
  },
});
const engine = stub("engine");
engine.gameAttributes = { h: watched };
engine.getGameAttribute = (name) => watched[name];
engine.setGameAttribute = (name, value) => {
  attributes[name] = value;
};
for (const name of job.engineHolders) {
  const holder = scope(name);
  if (holder) holder.engine = engine;
}

const owners = new Map();
for (const name of job.receivers) {
  const object = scope(name);
  for (const field in object || {}) {
    if (!field.startsWith(job.prefix) || typeof object[field] !== "function") continue;
    const bare = field.slice(job.prefix.length);
    if (!owners.has(bare)) owners.set(bare, object);
  }
}
const blocks = {
  replace(name, by) {
    if (owners.has(name)) owners.get(name)[job.prefix + name] = by;
  },
};

new vm.Script(fs.readFileSync(path.join(__dirname, "load_game.js"), "utf8"), {
  filename: "load_game.js",
}).runInContext(context);
context.__load = JSON.stringify(job.load);
const load = vm.runInContext("JSON.parse(__load)", context);
const loaded = context.__wikibotLoad(load, {
  scope, source, engine, attributes, blocks, stub, clock, absent,
});

// Each named function is watched, so an answer can name every term it was made of.
let terms = null;
for (const [name, object] of owners) {
  const run = object[job.prefix + name];
  object[job.prefix + name] = function (...given) {
    const value = run.apply(object, given);
    if (terms && (typeof value === "number" || typeof value === "string")) {
      terms[name + "(" + given.join() + ")"] = value;
    }
    return value;
  };
}

function plain(value) {
  if (typeof value === "number") return Number.isFinite(value) ? value : String(value);
  if (value === undefined || value === null) return null;
  if (typeof value === "object" || typeof value === "function") {
    return Array.isArray(value) ? value.map(plain) : { unrepresentable: typeof value };
  }
  return value;
}

// A piece of the game's code, run where the game's own names are in reach.
function piece(code, given) {
  const names = Object.keys(given).filter((name) => name !== "this");
  const run = scope("(function(" + names.join() + "){return (" + code + ")})");
  if (!run) throw new Error("not a piece of code that can be run alone");
  const held = JSON.stringify(given);
  context.__given = held;
  const values = vm.runInContext("JSON.parse(__given)", context);
  return run.apply(values.this, names.map((name) => values[name]));
}

// The average answer while the random number moves evenly through its range.
function average(run, times) {
  let sum = 0;
  for (let at = 0; at < times; at++) {
    drawn = (at + 0.5) / times;
    sum += Number(run());
  }
  drawn = null;
  return sum / times;
}

const answers = [];
for (const call of job.calls) {
  // The two maps of finished totals, emptied so each total is worked out here.
  for (const name of ["TotStatMAP", "TotStatSkMAP"]) {
    const held = attributes.DNSM && attributes.DNSM.h[name];
    if (held && call.fresh) held.h = vm.runInContext("({})", context);
  }
  absentNow = new Set();
  terms = call.terms ? {} : null;
  drawn = call.random === undefined ? null : call.random;
  const answer = { name: call.name };
  const owner = owners.get(call.function);
  const once = call.held
    ? () => loaded.held(call.held)
    : call.code
      ? () => piece(call.code, call.given)
    : call.screen !== undefined
      ? () => loaded.screen(call.screen)
      : owner && (() => owner[job.prefix + call.function](...call.args));
  const run = once && call.draws ? () => average(once, call.draws) : once;
  if (loaded.misplaced) answer.threw = loaded.misplaced;
  else if (!run) answer.missing = true;
  else {
    try {
      answer.value = plain(run());
    } catch (error) {
      answer.threw = String(error && error.message).slice(0, 200);
    }
  }
  answer.absent = [...absentNow].sort();
  if (terms) answer.terms = terms;
  answers.push(answer);
}
process.stdout.write(
  JSON.stringify({ answers, functions: [...owners.keys()].sort(), threw: loaded.threw, unanswered: loaded.unanswered })
);
