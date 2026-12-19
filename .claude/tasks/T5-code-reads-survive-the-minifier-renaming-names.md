# Task T5: code reads survive the minifier renaming names

**Model:** Opus · **Effort:** `high` · **Size:** L.
- The design is decided, but it changes the canonical tree every pattern matches against: every place a pattern or declaration writes a literal local, parameter or receiver has to be found and moved to a hole or a position, and proven over every archived build.
- `facts-history` over all builds and one `output-compare` prove it; the rename-only count on 1.26 to 1.27 is measured before and after.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Why

On 1.27, seven of ten refused facts and `GamingShopUpgradeRepo` broke only because the minifier renamed names:
- **rule parameters**: `DungeonCalc(e,t)` became `(e,i)`, and `Minehead`, `Divinity` and `GamingStatType` went from `(e,t,i)` to `(e,i,s)`. Page inputs declared as `ArcadeUpg[t]`, `Research[12][t]` and `GodsInfo[GodsInfo[i][13]][3]` were no longer read, and the gaming repository bound `("t","i")` by hand.
- **locals**: a monument site reads `_GenINFO[91][s+3]`, which is now `[i+3]`.
- **outer-scope aliases**: `t = a.engine` is bound outside the scope being read, so `t.getRandom()` and `t.getServerVarLoadString` stay `t.` and a pattern written `engine.` misses (`lab_rotation`, `friend_bonuses`). D4 worked around this with `$_` receivers.

D4 ships a stopgap: `core/extract/rule_expressions.as_read` matches a declared term to the read term that differs only in renamable names, one for one (rules facts over parameters, site rules over the site's locals). This task replaces it.

## Decisions (the maintainer's, 2026-12-19)

1. **Parameters by position.** A declaration names a rule's input by its position (e.g. `ArcadeUpg[$1]`; spelling to settle in the question round), and the reader maps it onto the build's own parameter list. All `page_inputs` declarations (27 files) are rewritten once. `as_read` goes for parameters, and every repository binding its own input names (as `GamingShopUpgradeRepo` did) takes them from the rule.
2. **Locals renamed, aliases resolved.** The canonical tree (`core/logic/canonical.py`) renames each local by the order it is first bound in its scope, and resolves an alias of the engine or a module through enclosing scopes, the way `core/logic/engine_names.py` resolves class letters (per site, refusing where a closer scope binds the name). Before coding, count every pattern that writes a literal local or receiver name; each becomes a hole. Site-rule page inputs on locals are declared so they survive the renaming, and `as_read` goes.
3. **Rules compared canonically.** The changelog and the update report compare rules by canonical form with parameters and locals renamed, so a rename alone is not a changed rule. First measure how many of 1.26 to 1.27's "30 changed rules" are renames only.
4. **Its own task**, after D4 merges; it starts from main with `as_read` in place.

## Done when

- Every fact reads every archived build it read before (`facts-history`, the whole run), with identical records apart from the renamed names now spelled canonically. A restructure is proven by identical output: run `output-compare` once.
- A test renames a bundle's parameters, locals and engine alias and reads the same records (a cut or a synthetic bundle, as `tests/test_rule_input_names.py` does).
- The 1.27 report's changed rules, before and after, with the renames-only count.

## Found on 1.27 (event pet gambles)

A fact that reads a part as optional (Either, Present, absent) misses silently when a receiver alias changes. On 1.27, `engine.getMyStars()` became `t.getMyStars()`, and `event_pet_gambles` gave `{"wish": null, "pet": null}` with no refusal. Count every pattern that still names `engine.x(...)` and check each one on 1.27, not only the ones that refused. An optional part matching nothing on a build where the code holds the call should refuse.

Also: `archive history` has no way to redo one capture (`--redo <label>`). Today the 1.27 entry has to be removed by hand from each `generated/exported/history/*.json`. An attempt raised the Any count in `core/store/history.py`, so do it without `Any`.
