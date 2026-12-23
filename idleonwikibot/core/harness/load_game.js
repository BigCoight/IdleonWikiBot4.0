// Let the game load itself, over a save file and no browser.
//
// The bundle is not only formulas: it holds the start-up scene that builds the
// game's tables, the reader that takes a cloud save apart, and the scripts that
// fill every cache on arriving at a map. This runs those, in the game's order, so
// that a formula asked afterwards reads what the game itself put there.
//
// Runs inside the game's own realm (see runner.js): the game's casts tell an array
// of another realm from its own.
//
// What stands in for the rest: the host answers from the save, pictures and sound
// are stubs, timers run on a clock that only this file moves, and saving does
// nothing.

"use strict";

// The host's answers, as `firebase.js` gives them once its documents have arrived.
// A name outside this table is recorded by the caller.
function hostAnswers(load, clock, absent) {
  const { save, server } = load;
  const held = (from, otherwise, key) =>
    Object.prototype.hasOwnProperty.call(from, key) ? from[key] : otherwise;
  const copy = (value) => JSON.parse(JSON.stringify(value));
  const variable = (otherwise) => ([key]) => {
    if (!Object.prototype.hasOwnProperty.call(server, key)) absent("server value " + key);
    return copy(held(server, otherwise, key));
  };
  // A list in a list is stored as a map of its places.
  const row = (one) => {
    if (typeof one !== "object" || one === null) return one;
    const found = [];
    for (const at of Object.keys(one)) if (at !== "length") found[parseInt(at)] = one[at];
    return found;
  };
  const nothing = () => undefined;
  const none = () => [];
  return {
    getUserNameList: () => copy(save.playerNames),
    loadStatus: () => 1,
    loadVarStatus: () => 1,
    getSignInStatus: () => 1,
    getLoad: ([key]) => held(save, -1, key),
    getLoadString: ([key]) => held(save, "", key),
    getLoadList: ([key]) => copy(held(save, [], key)).map(row),
    getLoadMapKeys: ([key]) => Object.keys(held(save, {}, key)),
    getLoadMapValue: ([key, at]) => held(save, {}, key)[at],
    isStringType: ([key]) => typeof save[key] === "string",
    getServerVarLoad: variable(-1),
    getServerVarLoadString: variable(""),
    getServerVarLoadList: variable([]),
    getCompanionInfoMe: () => copy(save.companions || []),
    getTime: () => clock.now,
    // What `firebase.js` holds before a player, guild or party document arrives.
    getTournamentRankPoints: () => 0,
    getCurrentCompanion: () => null,
    getCompanionGuarantee: () => -1,
    getMyStars: () => -1,
    getGuildPoints: () => -1,
    isElectron: () => true,
    getTournamentDivReqs: none,
    getPartyMembers: none,
    getPartyEvents: none,
    getGuildMembers: none,
    getGuildApplicants: none,
    getLoot: none,
    getEvents: none,
    // Requests and announcements, which answer nothing.
    init: nothing,
    startLoad: nothing,
    startServerVarLoad: nothing,
    requestTime: nothing,
    selectUserName: nothing,
    switchLevels: nothing,
    playButton: nothing,
    setPlayerStatic: nothing,
    setRich: nothing,
    areaCheck: nothing,
    updateMovement: nothing,
  };
}

// The values the game's attributes start with. The file writes an empty map as an
// empty list, so an empty one is given both faces.
function startValues(rows, StringMap) {
  const found = {};
  for (const { key, starts } of rows) {
    if (!Array.isArray(starts)) {
      found[key] = starts;
      continue;
    }
    const list = [];
    const map = new StringMap();
    for (const one of starts) {
      if (one && one.__type__ === "MbsMapElement") map.h[one.key] = one.value;
      else list.push(one);
    }
    if (!Object.keys(map.h).length) list.h = map.h;
    found[key] = Object.keys(map.h).length ? map : list;
  }
  return found;
}

// Class name -> the variable the compiler gave it. A plain scan: the bundle holds
// base64 long enough to hang a pattern that starts with `\w+`.
function classNames(source) {
  const mark = '.__name__="';
  const found = Object.create(null);
  for (let at = source.indexOf(mark); at >= 0; at = source.indexOf(mark, at + 1)) {
    const variable = /[\w$]+$/.exec(source.slice(at - 12, at));
    const start = at + mark.length;
    const name = source.slice(start, source.indexOf('"', start));
    if (variable && !(name in found)) found[name] = variable[0];
  }
  return found;
}

globalThis.__wikibotLoad = function (load, game) {
  const { scope, source, engine, attributes, blocks, stub, clock, absent } = game;
  const named = classNames(source);
  const type = (name) => named[name] && scope(named[name]);
  const Script = type("com.stencyl.behavior.Script");
  const threw = [];
  const attempt = (what, run) => {
    try {
      run();
    } catch (error) {
      threw.push(what + ": " + String(error && error.stack).split("\n").slice(0, 2).join(" ").slice(0, 200));
    }
  };

  // Pictures, sound and the resource files: nothing a formula reads.
  for (const name of ["lime.utils.Assets", "openfl.utils.Assets"]) {
    const held = type(name);
    for (const one of Object.keys(held || {})) {
      if (typeof held[one] === "function" && one[0] !== "_") held[one] = stub(name + "." + one);
    }
  }
  for (const name of ["AdjustImgInst", "PlaySound"]) blocks.replace(name, () => stub(name));
  for (const name of ["com.stencyl.Data", "com.stencyl.models.GameModel"]) {
    type(name).instance = stub(name);
  }
  Script.saveGame = Script.loadGame = () => {};
  Script.getIDForScene = (wanted) => {
    const found = Object.keys(load.scenes).find((id) => load.scenes[id] === wanted);
    return found === undefined ? -1 : Number(found);
  };

  const unanswered = new Set();
  const answers = hostAnswers(load, clock, absent);
  globalThis.React = {
    createElement(name, args) {
      if (name in answers) return answers[name](args);
      unanswered.add(name);
      absent("host " + name);
      return undefined;
    },
  };

  Object.assign(attributes, startValues(load.starts, type("haxe.ds.StringMap")));

  // Actors and scenes: the game's own scripts on a stand-in body.
  const scenes = new Map();
  const every = (scripts, message, args) => {
    for (const one of scripts) if (typeof one[message] === "function") one[message](...(args || []));
  };
  function actorOf(ID) {
    const scripts = {};
    const own = {
      ID,
      isAlive: true,
      behaviors: { getBehavior: (name) => scripts[name] },
      getValue: (name, field) => scripts[name] && scripts[name][field],
      setValue(name, field, value) {
        if (scripts[name]) scripts[name][field] = value;
      },
      shout: (message, args) => every(Object.values(scripts), message, args),
      say: (name, message, args) => every(scripts[name] ? [scripts[name]] : [], message, args),
    };
    const picture = stub("actor");
    const actor = new Proxy(own, {
      get(target, field) {
        if (field in target) return target[field];
        return typeof field === "symbol" ? undefined : picture[field];
      },
    });
    const name = "ActorEvents_" + ID;
    const Class = type("scripts." + name);
    if (Class) {
      const script = (scripts[name] = new Class(actor, engine));
      script.wrapper = { enabled: true };
      script.actor = actor;
      attempt(name, () => script.init());
    }
    return actor;
  }
  function sceneScript(name) {
    const script = new (type("scripts." + name))(0, engine);
    script.wrapper = { enabled: true };
    scenes.set(name, script);
    return script;
  }
  const create = (kind) => actorOf(kind && kind.ID);
  engine.getRecycledActorOfType = engine.createActorOfType = create;
  engine.getRecycledActorOfTypeOnLayer = create;
  Script.getActorType = (ID) => ({ ID });
  engine.getValue = (name, field) => (scenes.get(name) || {})[field];
  engine.setValue = (name, field, value) => {
    if (scenes.has(name)) scenes.get(name)[field] = value;
  };
  engine.shout = (message, args) => every(scenes.values(), message, args);

  // Timers wait their turn on the clock.
  let waiting = [];
  Script.runPeriodically = () => stub("timer");
  Script.runLater = (after, run) => {
    waiting.push({ at: clock.now + after, order: waiting.length, run });
    return stub("timer");
  };
  function advance(by) {
    const until = clock.now + by;
    for (let count = 0; count < 5000; count++) {
      waiting.sort((a, b) => a.at - b.at || a.order - b.order);
      if (!waiting.length || waiting[0].at > until) break;
      const next = waiting.shift();
      clock.now = Math.max(clock.now, next.at);
      attempt("timer", () => next.run(stub("timer")));
    }
    clock.now = until;
  }

  // The character screen: the tables, then the save, then a character.
  engine.scene = { ID: 10, name: "PlayerSelect", sceneWidth: 960, sceneHeight: 572 };
  const select = sceneScript("SceneEvents_10");
  attempt("start-up", () => select.init());
  advance(1000);
  attempt("save", () => select._event_ServerReached(0));
  attributes.UserInfo[0] = load.save.playerNames[load.who];
  attributes.aa = 0;
  attempt("play", () => select._event_PLAY(5));
  waiting = [];

  // A place among the attributes: the map or list that holds it, and its last step.
  // A map that started empty is a list with a map's face (`startValues`), so a name is
  // looked for on that face.
  function place(path) {
    const holder = (at, step) =>
      at && at.h && !(Array.isArray(at) && typeof step === "number") ? at.h : at;
    // A script by its name, in place of an attribute: what the game keeps on a screen.
    const actor = (attributes.PixelHelperActor || []).find(
      (one) => one && one.behaviors && one.behaviors.getBehavior(path[0]));
    let at = actor ? { [path[0]]: actor.behaviors.getBehavior(path[0]) } : attributes;
    for (const step of path.slice(0, -1)) {
      const within = holder(at, step);
      at = within && within[step];
    }
    if (at === undefined || at === null) throw new Error("no such place: " + path.join("."));
    const last = path[path.length - 1];
    return [holder(at, last), last];
  }
  // `@every` in a place is every character in turn. The first map writes the standing
  // character back to the list, so those are set before it and again after it. A place
  // that is not there makes every answer unusable.
  let misplaced = "";
  // `@then` before a place sets it once the last map stands, for what the maps work out.
  const early = load.changes.filter(({ path }) => path[0] !== "@then");
  const late = load.changes.filter(({ path }) => path[0] === "@then");
  function change(everyone) {
    let placed = 0;
    for (const { path, value } of early) {
      if (path.includes("@every") !== everyone) continue;
      const listed = Object.keys(attributes.PlayerDATABASE.h);
      for (const name of everyone ? listed : [""]) {
        try {
          const [holder, last] = place(path.map((step) => (step === "@every" ? name : step)));
          holder[last] = value;
          placed += 1;
        } catch (error) {
          // A character never played has no lists of its own yet.
          if (!everyone) misplaced = String(error.message);
        }
      }
    }
    const wanted = early.filter(({ path }) => path.includes("@every")).length;
    if (everyone && wanted && !placed) misplaced = "no character has the place";
  }
  change(false);
  change(true);

  // `CurrentMap` counts the game's list of maps; a scene script has the scene's id.
  const map = attributes.CustomLists.h.MapName[attributes.CurrentMap];
  engine.scene = { ID: Script.getIDForScene(map), name: map, sceneWidth: 960, sceneHeight: 572 };
  attributes.SceneEvents_n = "SceneEvents_" + engine.scene.ID;
  const shared = Object.keys(named).find((name) => name.endsWith("_EveryScene"));

  // Entered twice, as by a player who has changed maps once: the laboratory's links
  // are measured with bonuses that the first arrival has only just worked out.
  for (let arrival = 0; arrival < 2; arrival++) {
    attributes.PixelHelperActor = Array(32).fill(0);
    attributes.PixelHelperActor[14] = []; // the characters standing on the map
    scenes.clear();
    const both = [sceneScript(shared.slice("scripts.".length)), sceneScript(attributes.SceneEvents_n)];
    for (const one of both) attempt("map", () => one.init());
    advance(12000);
    if (arrival === 0) change(true);
  }
  for (const { path, value } of late) {
    try {
      const [holder, last] = place(path.slice(1));
      holder[last] = value;
    } catch (error) {
      misplaced = String(error.message);
    }
  }
  // A formula that shows a popup makes no more actors.
  engine.getRecycledActorOfType = engine.createActorOfType = () => stub("actor");
  engine.getRecycledActorOfTypeOnLayer = engine.getRecycledActorOfType;

  const script = (at, name) => attributes.PixelHelperActor[at].behaviors.getBehavior(name);
  for (const buff of load.buffs) script(2, "ActorEvents_167")._BuffIDsOn.push(buff);

  // The player-info screen's numbers for one skill, in the words it prints.
  function screen(tab) {
    const kept = [attributes.MenuType, attributes.MenuType2, attributes.MenuType2TabSelected];
    const menu = script(0, "ActorEvents_29");
    const shown = script(1, "ActorEvents_116");
    [attributes.MenuType, attributes.MenuType2, attributes.MenuType2TabSelected] = [1, 0, tab + 2];
    menu._UIinventoryOn[195] = 1;
    shown._PlayerInfoNumbers = [];
    let problem = "";
    try {
      shown._event_SkillsInfo(stub("drawing"), 0, 0);
    } catch (error) {
      problem = String(error && error.message);
    }
    [attributes.MenuType, attributes.MenuType2, attributes.MenuType2TabSelected] = kept;
    if (problem && !shown._PlayerInfoNumbers.length) throw new Error(problem);
    return shown._PlayerInfoNumbers.map(String);
  }
  function held(path) {
    const [holder, last] = place(path);
    if (!(last in holder)) absent("place " + path.join("."));
    return holder[last];
  }
  return { threw, misplaced, unanswered: [...unanswered], screen, held };
};
