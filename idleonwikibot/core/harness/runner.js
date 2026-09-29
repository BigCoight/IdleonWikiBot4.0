// Run the game's own functions, in Node, over a save the caller supplies.
//
// Driven entirely by a job file so that nothing about Idleon is decided here:
// Python says which bundle, where to splice the accessor in, what the player's
// attributes are and which calls to make. This loads, runs and answers.
//
//     node runner.js job.json          # answers as JSON on stdout
//
// Two things it is careful about, and both are the point of the exercise.
//
// The game's source is spliced at exactly one byte and nowhere else, so what
// executes is the shipped code. The accessor put there is the caller's string;
// this file does not compose it.
//
// Every attribute the stub could not answer from the save is recorded and
// returned with the answers. A call that had to invent a read is not a check,
// and the caller throws those away rather than counting them as agreement.
//
// With `job.bridge`, the host app's `firebase.js` is loaded beside the game and
// answers `window.React.createElement` -- the call through which `N.js` asks its
// host for server values -- from a snapshot. A call that used a bridge name the
// snapshot cannot answer is counted as invented, like an attribute.

"use strict";

const fs = require("fs");
const vm = require("vm");

const job = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));

// -- the browser the game thinks it is in ---------------------------------
// A permissive stub, so the run stops at something that matters rather than at
// the first missing DOM property. Measured: the bundle touches two of these on
// the way to defining every rule function.
function stub(name) {
  const target = function () {};
  return new Proxy(target, {
    get(t, property) {
      if (typeof property === "symbol") {
        return property === Symbol.toPrimitive ? () => 0 : undefined;
      }
      if (property === "then") return undefined; // or `await` would hang on it
      if (property in t) return t[property];
      return (t[property] = stub(name + "." + String(property)));
    },
    set(t, property, value) {
      t[property] = value;
      return true;
    },
    apply() {
      return stub(name + "()");
    },
    construct() {
      return stub("new " + name);
    },
    has() {
      return true;
    },
  });
}

const BROWSER = [
  "document", "navigator", "location", "screen", "history", "localStorage",
  "sessionStorage", "indexedDB", "performance", "Image", "Audio",
  "XMLHttpRequest", "WebSocket", "fetch", "firebase", "Howl", "Howler",
  "HowlerGlobal", "Sound", "pako", "openfl", "saveAs", "steam",
  "requestAnimationFrame", "cancelAnimationFrame", "addEventListener",
  "removeEventListener", "alert", "AudioContext", "WebGLRenderingContext",
  "HTMLElement", "Element", "Node", "Event", "CustomEvent", "URL", "Blob",
  "FileReader", "getComputedStyle", "matchMedia", "devicePixelRatio",
  "innerWidth", "innerHeight", "$jscomp",
];

const context = {
  console: { log() {}, warn() {}, error() {}, info() {}, debug() {} },
  setTimeout, clearTimeout, setInterval, clearInterval,
  Date, Math, JSON, parseInt, parseFloat, isNaN, isFinite,
  String, Number, Boolean, Array, Object, Error, RegExp, Map, Set, Promise,
  ArrayBuffer, Uint8Array, Float32Array, Int32Array, DataView,
  TextDecoder, TextEncoder,
};
context.window = context;
context.self = context;
context.globalThis = context;
for (const name of BROWSER) context[name] = stub(name);

// The registry the bundle puts its entry point on.
const scripts = {};
context.lime = { $scripts: scripts };

// -- load the game --------------------------------------------------------
const source = fs.readFileSync(job.bundle, "utf8");
const spliced =
  source.slice(0, job.inject) + job.accessor + source.slice(job.inject);

vm.createContext(context);
new vm.Script(spliced, { filename: "N.js" }).runInContext(context, {
  timeout: job.timeout || 120000,
});

// -- the host's bridge, answered from a snapshot ---------------------------
// Loaded as shipped, with the SDK beneath it stubbed (see firebase_stub.js).
// `init` signs the stub's user in, which subscribes to every document the
// client reads; `startServerVarLoad` is the one read the game asks for itself.
// Both answer through promises, so the calls are made once they have settled.
let bridged = null; // bridge names used during the call in hand
let bridge = null;
if (job.bridge) {
  const { build, HOST } = require("./firebase_stub.js");
  bridge = build(job.bridge.documents || {});
  context.firebase = bridge.firebase;
  context.btoa = btoa;
  for (const name of HOST) context[name] = function () {};
  new vm.Script(fs.readFileSync(job.bridge.firebase, "utf8"), {
    filename: "firebase.js",
  }).runInContext(context);
  const dispatch = context.React.createElement;
  context.React.createElement = function (name, args) {
    if (bridged) bridged.add(String(name));
    return dispatch(name, args);
  };
  dispatch("init", []);
  dispatch("startServerVarLoad", []);
}
const answered = new Set((job.bridge && job.bridge.answered) || []);

const entry = Object.values(scripts)[0];
if (typeof entry !== "function") {
  process.stdout.write(JSON.stringify({ error: "no entry point registered" }));
  process.exit(1);
}
entry(stub("lime"), stub("limeArgs")); // defines every rule function

const scope = context.__wikibotScope;
if (typeof scope !== "function") {
  process.stdout.write(JSON.stringify({ error: "the accessor was not spliced in" }));
  process.exit(1);
}

// -- the engine the game asks for -----------------------------------------
// `getGameAttribute` is the whole of the player's state as far as a rule
// function is concerned. Answered from the save, from the extracted sections,
// and -- for anything neither can supply -- with an empty map plus a note that
// the answer was invented.
const invented = new Set();   // attributes nothing could answer, ever
let touched = null;           // attributes read during the call in hand
const attributes = Object.create(null);
for (const [name, value] of Object.entries(job.attributes || {})) {
  attributes[name] = value;
}
attributes.CustomLists = { h: job.sections || {} };
attributes.CustomMaps = { h: job.maps || {} };
// What the save itself puts in the caches, kept so each call can start from it.
const coldCaches = {};
for (const name of job.emptyCaches || []) {
  const held = attributes[name];
  coldCaches[name] = Object.assign(Object.create(null), (held && held.h) || {});
  attributes[name] = cache(name, coldCaches[name]);
}

// A rule that memoises fills the cache itself, and that is the branch worth
// running. A rule that only *reads* it -- `Companions` is one -- depends on the
// game's load sequence having filled it, and offline it answers with whatever
// it answers when the cache is cold. That is not a wrong answer and it is not a
// check either, so every miss is recorded and the caller sets those aside.
let missed = null;
function cache(name, existing) {
  // The save carries part of the cache -- two of `DNSM`'s keys are real save
  // entries -- so this wraps whatever is already there rather than replacing
  // it. Watching only the caches we invented would miss every rule that reads
  // a key the save happens not to carry, which is most of them.
  const inner = Object.assign(Object.create(null), existing || {});
  const watched = new Proxy(inner, {
    get(target, property) {
      if (typeof property === "symbol") return target[property];
      if (!(property in target)) {
        if (missed) missed.add(name + "." + String(property));
        return undefined;
      }
      // Recursive, because the cache is a tree. `DNSM.h.MealBonuses.h.Mcook`
      // misses two levels down, and a watcher that only saw the first level
      // reported the answer as a computation when it was a default.
      const value = target[property];
      if (value && typeof value === "object" && value.h && !value.__watched) {
        return (target[property] = cache(name + "." + String(property), value.h));
      }
      return value;
    },
    getOwnPropertyDescriptor(target, property) {
      // `hasOwnProperty` comes through here, which is how the game asks.
      if (typeof property !== "symbol" && !(property in target) && missed) {
        missed.add(name + "." + String(property));
      }
      return Object.getOwnPropertyDescriptor(target, property);
    },
    set(target, property, value) {
      target[property] = value;
      return true;
    },
  });
  return { h: watched, __watched: true };
}

function read(name) {
  if (touched) touched.add(name);
  if (name in attributes) return attributes[name];
  // The developer's cache starts empty on the call this models, which is why
  // the game itself tests it with `hasOwnProperty` before reading.
  if ((job.emptyCaches || []).includes(name)) {
    return (attributes[name] = cache(name, null));
  }
  invented.add(name);
  return (attributes[name] = { h: Object.create(null) });
}

// The game reaches its state two ways -- `getGameAttribute("X")` and
// `gameAttributes.h.X` -- and uses both freely. Answering only the first left
// the second returning undefined, which showed up as rules throwing on `.h` and,
// worse, as rules quietly computing from nothing and *disagreeing*. A proxy puts
// both through the same door, so every read is answered and every read is
// counted.
const attributeMap = new Proxy(attributes, {
  get(target, property) {
    if (typeof property === "symbol") return target[property];
    return read(String(property));
  },
  set(target, property, value) {
    target[property] = value;
    return true;
  },
  has(target, property) {
    return typeof property === "symbol" ? property in target : true;
  },
});

const engine = {
  gameAttributes: { h: attributeMap },
  getGameAttribute: read,
  setGameAttribute(name, value) {
    attributes[name] = value;
  },
};

// Every alias, not the first. Each module has its own name for the same
// Stencyl class, so an engine put on one of them leaves the rest throwing.
let holders = 0;
for (const name of job.engineHolders || []) {
  const holder = scope(name);
  if (holder && (typeof holder === "object" || typeof holder === "function")) {
    holder.engine = engine;
    holders++;
  }
}
if (!holders) {
  process.stdout.write(
    JSON.stringify({ error: "no engine holder is in scope: " + (job.engineHolders || []).join(",") })
  );
  process.exit(1);
}

// -- find every rule function ---------------------------------------------
const owners = new Map();
for (const name of job.receivers || []) {
  const object = scope(name);
  if (!object) continue;
  for (const property in object) {
    if (property.indexOf(job.prefix) === 0 && typeof object[property] === "function") {
      const bare = property.slice(job.prefix.length);
      if (!owners.has(bare)) owners.set(bare, object);
    }
  }
}

// -- answer ---------------------------------------------------------------
// After the bridge's reads have settled, when there is a bridge.
if (bridge) setImmediate(answerAll);
else answerAll();

function answerAll() {
  // Optionally twice. A rule that memoises fills the developer's cache on its
  // first call, and a later rule that only *reads* that cache then finds it warm
  // -- filled by the game's own code from the save, which is the only way it may
  // be filled at all. Populating it ourselves would make the harness agree with
  // whatever we put in, which is not a check of anything.
  //
  // The first pass is discarded. Its answers are the cold-cache ones.
  if (job.warmUp) {
    for (const call of job.calls || []) {
      const owner = owners.get(call.function);
      if (!owner) continue;
      try {
        owner[job.prefix + call.function].apply(owner, call.args);
      } catch (error) {
        // A rule that cannot run cold cannot warm anything either.
      }
    }
  }

  const answers = [];
  for (const call of job.calls || []) {
    // Per call, not a running total. An attribute invented for an earlier call is
    // cached on `attributes` and answers instantly for every later one, so a
    // difference of totals would report the later calls as resting on nothing.
    touched = new Set();
    missed = new Set();
    bridged = new Set();
    if (!job.warmUp) {
      // Each call from the same cold start. Without this an earlier call in the
      // batch fills a cache and a later one reads it warm, so the same rule
      // answers differently depending on what was asked before it -- which is an
      // ordering artefact and not something either side did.
      for (const name of Object.keys(coldCaches)) {
        attributes[name] = cache(name, coldCaches[name]);
      }
    }
    const owner = owners.get(call.function);
    if (!owner) {
      answers.push({ name: call.name, missing: true });
      continue;
    }
    let answer;
    try {
      const value = owner[job.prefix + call.function].apply(owner, call.args);
      answer = { name: call.name, value: normalise(value) };
    } catch (error) {
      answer = { name: call.name, threw: String(error && error.message).slice(0, 200) };
    }
    const unanswered = [...bridged].filter((n) => !answered.has(n)).sort();
    answer.invented = [...touched].filter((n) => invented.has(n)).length + unanswered.length;
    if (bridged.size) answer.bridge = [...bridged].sort();
    if (unanswered.length) answer.unanswered = unanswered;
    answer.reads = touched.size;
    answer.coldCache = missed.size;
    answers.push(answer);
  }

  function normalise(value) {
    const kind = typeof value;
    if (kind === "number") return Number.isFinite(value) ? value : String(value);
    if (kind === "string" || kind === "boolean" || value === null) return value;
    if (kind === "undefined") return null;
    return { unrepresentable: kind };
  }

  process.stdout.write(
    JSON.stringify({
      functions: [...owners.keys()].sort(),
      holders: holders,
      invented: [...invented].sort(),
      reached: bridge ? [...bridge.reached].sort() : [],
      answers,
    })
  );
}
