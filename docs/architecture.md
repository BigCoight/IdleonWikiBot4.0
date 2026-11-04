# Architecture

This records what 4.0 does differently from 3.0 and, more importantly, *why* — so
that a future maintainer changing something knows which constraint they are about
to break.

## The shape of the problem

The game ships as `N.js`: a 36 MB JavaScript bundle produced by Stencyl, compiled
from Haxe, then minified by the Closure compiler. Inside it, the game's data lives
in zero-argument functions that return literals:

```js
la.JadeUpg = function () {
    return [
        "Quick_Ref_Access 500 1 0 filler filler Adds_the_Sneaking_skill...".split(" "),
        "Gold_Food_Beanstalk 500 1 1 filler filler Grows_a_giant_beanstalk...".split(" "),
    ];
};
```

The job is to get that out, turn it into typed models, and publish it.

## Pipeline

```
N.js  ──▶  extract/  ──▶  generated/sections/<v>/*.json  ──▶  repos/  ──▶  export/
                                                                          ├─ JSON
                                                                          ├─ TypeScript
                                                                          └─ wikitext
                                                 diff/ ──▶ changelog ──▶ upload/
```

Every package named here lives under `idleonwikibot/`, and is written without
that prefix throughout this document -- the stages are what matter, not the
directory they sit in. The one path written in full is `generated/`, because it
is a sibling of the code rather than part of it, and because it is deletable
where the code is not.

There is one `generated/`, the main checkout's. A worktree has none of its own:
it reads the main checkout's folder in place and writes what it rebuilds into its
branch's overlay, `generated/branches/<branch>/`. A read goes through
`core/store/generated_files.py`, which takes the overlay's copy of a path when it
holds one and the shared copy otherwise, so a branch's rebuild never touches
main's files.
Caches keyed by the code that made them (`generated/cache/`: the export cache,
the unpacked pictures, the app's pages) are shared outright. Nothing is linked,
so removing a worktree cannot reach the shared folder;
`python -m idleonwikibot.core.tools.overlays --remove <branch>` removes one
overlay at its merge. `IDLEON_GENERATED` names another
folder, written in place with no overlay.

`generated/exported/latest/` is the one tracked part: the newest build's export
in plain JSON. It is always the running checkout's own copy, never the shared
folder's, so a branch's refresh shows in the branch's own diff and reaches main
only by merge.

Only the newest build is kept as `export` writes it. Every older build in the shared
folder keeps no `ts/` and no `find.sqlite`, and its sections and its export's
`repo/`, `list/` and `logic/` JSON are gzipped in place (`x.json.gz`); the newest
build, `latest/` and `history/` stay plain. A reader names the plain path and reads
it through `generated_files` (`read_bytes`, `read_text`, `read_json`, `exists`,
`json_files`), which takes the plain file before the compacted one; `place` is for a
folder or a file never compacted, and refuses a JSON name. `update` retires the
build a new one replaces once `latest/` takes the new one;
`python -m idleonwikibot.core.store.older_builds` lists what an older build still
holds, `--remove` removes its TypeScript and indexes and `--compact` gzips its JSON.

The important boundary is `generated/sections/`. **Nothing downstream of it ever sees
JavaScript.** Repositories read plain JSON, which means they can be tested against a
small fixture instead of a 36 MB bundle, and a parsing bug is separable from a
modelling bug.

## Stage 0: getting the bundle

`extract/source.py` reads `N.js` out of the installed game.

`app.asar` is an **Electron archive, not a directory** — the familiar path
`app.asar/distBuild/static/game/N.js` only resolves inside Electron. The format is
small enough to read directly: four little-endian `uint32`s, a JSON directory tree
of `{name: {size, offset}}`, then the file contents at `8 + header_size + offset`.

The install is found through Steam rather than hardcoded: the registry (or a few
fallback paths) gives the Steam root, `steamapps/libraryfolders.vdf` lists every
library, and `appmanifest_1476970.acf` gives the install directory and build id.
`--game-dir` skips discovery, and passing a file skips all of it.

### The version number is not in the bundle

Worth knowing, because it is the one thing that cannot be automated. The game gets
its version from `getServerVarLoad("GameVERSION")` — a *server* variable. The
literal `"2.35"` does not appear anywhere in the 2.35 bundle, and `package.json`
inside the asar reports `1.0.0`, which is the Electron shell.

So `--version` must be supplied. What the extractor *can* record, and does, is the
bundle's sha256 and the Steam build id, both written into `_manifest.json`. Those
prove two extractions came from the same file, and catch the "I forgot to update
the game" mistake.

Note also that the shipped bundle is fully minified — `la.JadeUpg=function()`, no
spaces — unlike the prettified copies in 3.0's `codefiles/`. It parses identically.
That is the clearest demonstration that formatting no longer matters: 3.0 needed
prettier run over the file before its patterns would match anything.

## Stage 1: extraction

### Why not regular expressions

3.0 located each section with a hand-registered start string and a heuristic end
pattern:

```python
self.codeReader.addSection("JadeUpg = function ()", "JadeUpgrades")
# end pattern was `\};` or `\}\)[,;]` depending on whether it was the Steam build
```

That approach cost:

- a registry of ~180 entries that had to be edited by hand every patch;
- a silent empty string whenever a name changed, so missing data went unnoticed;
- a `pre_parsing.py` step that ran the bundle through `npx prettier` so the patterns
  would match, and which also had to strip `bigList`, strip `.parse('{`, and patch
  three malformed item strings by hand;
- six string-slicing helpers standing in for a parser — `getFromSplitArray`,
  `getFromMixedArray`, `getFromSplit`, `getFromArrayArray`, `getFrom4dArray`,
  `strToArray` — including a placeholder-swap hack that replaced `,_` with `&&&&`
  before splitting and put it back afterwards;
- compensating constants such as `numItemSections = 6` (there are only five item
  modules) and `labInsertsStart = 12 + 11 + 1 - 1  # -1 comes from the
  getFromSplitArray not recognising the actual array`.

All of the above is gone.

### How it works now

**`locate.py`** parses the bundle with tree-sitter and walks the tree for
`owner.name = function () {...}`. Formatting is irrelevant and brace matching is the
parser's problem. It finds every such definition — 2637 in 2.35 — rather than only
the ones someone remembered to register. That completeness is what makes the patch
day report possible.

It also collects two supporting facts:

- **Module aliases.** The bundle labels each module `G.__name__ =
  "scripts.MonsterDefinitions"`. The single-letter aliases are reassigned by the
  minifier on every build, so the script name is the only stable way to address a
  module.
- **Module constants.** Sections reference their own module's constants, e.g. the
  monster definitions set `Type: G.MONSTER_TYPE`.

**`evaluate.py`** evaluates the parse tree. The supported subset is deliberately
small — array and object literals, strings, numbers, `.split()`, `new l()`, plus the
statement forms needed to build a map. Anything outside it raises
`UnsupportedConstruct` naming the node type and the byte offset into the bundle.

**`shims.py`** stands in for the engine methods that some sections call instead of
returning a literal. Two shapes exist:

```js
G.addNewMonster("ForgeA", { Name: "Fire_Forge", ... });   // registering call

yb.addDialogueFor("TP_Pete", a)                            // fluent chain
    .addLine_None({ DialogueText: "Hey_you!...", NextIndex: 1 })
    .addLine_LevelReq({ ... });
```

The chain shim records *any* method called on it, so a new `addLine_*` variant in a
future patch is picked up without a code change.

Each collected entry is tagged with `registeredBy`, naming the method that created
it with the `addNew` prefix stripped. This is load-bearing rather than decorative:
quests and consumables produce structurally identical blocks (`common` +
`consumable`), so the method name is the only thing that distinguishes them. 3.0
relied on it too, picking a different model per method.

### Bundle formatting is not stable, and must not matter

The item definitions are written differently in different builds:

```js
// 2.28 — Closure comma-expressions; every assignment closes with ")"
(t.h.displayName = "ERROR"), (t.h.sellPrice = 0), ((t = new l()).h.lvReqToEquip = 0),

// 2.35 — plain statements
b.h.displayName = "ERROR";
b.h.sellPrice = 0;
```

3.0's regex required the older shape's trailing `)`. On 2.35 it matched greedily
across statement boundaries and crashed with `KeyError: 'Type'`, which is why
`codefiles/idleon2.30/2.32/2.35.txt` were never successfully processed and
`exported/` stopped at 2.28.

The evaluator handles both, and `tests/test_evaluate.py::TestBundleFormats` pins
that they produce identical data. Expect more shapes over time; that test class is
where they go.

**`runner.py`** ties it together and writes `generated/sections/<version>/`, plus
`_manifest.json` recording every candidate and its outcome.

### The `new l()` map, and why reference semantics matter

`l` is the Haxe `StringMap`. Its entries live on a `.h` backing object. The item
definitions build maps and alias them into each other, then rebind the variable:

```js
var a = new l(), b = new l();
b.h.displayName = "ERROR";
a.h.common = b;      // `a` holds a reference to this map
b = new l();         // the name `b` is rebound; a.h.common is unaffected
```

Getting that right requires actual reference semantics, which is a large part of why
regular expressions could never have handled these sections. Python gives it for
free. There is a test pinning the behaviour
(`TestHaxeMap::test_aliasing_survives_rebinding`).

### Why Python rather than Node

Executing the bundle directly is not an option: it opens with `$jscomp` polyfills and
touches `window`/`document` in 67 places, so it would need a DOM shim and would try
to boot an engine.

That leaves locating the functions and evaluating only their bodies — which can be
done either by handing the body to a JS engine, or by evaluating it in Python. A
survey of the 115 sections 3.0 registered settled it:

| Shape | Count |
|---|---|
| `return [ ...literals... ]` | 97 |
| `return "a b c".split(" ")` | 8 |
| `var a = new l(); a.h["1"] = "..."` | 10 |

The subset is small and stable enough that a Python evaluator covers it, which keeps
the project to one language, one toolchain, and `mypy --strict` end to end.
Extraction sits behind a narrow interface, so a JS backend can be swapped in later
if the `_customBlock_*` engine functions ever need running rather than reading.

Some are already read. Constants the game ships in no table live as literals
inside these functions; each is a declared **fact** in `facts/`, and the **facts
pass** reads every declaration off the syntax tree into a `_customblocks` section.
A repository reads one typed, with `self.fact(DECLARATION)`. Most declarations
are **shapes** (`facts/shapes/`): patterns with typed holes matched against a
canonical tree of the code (`core/logic/canonical.py`), which takes the
minifier's spelling out, or a threshold chain run through the rule runner. A
fact is captured by clicking the code in the app (`/capture`), and
`facts-history` reads every declaration on every archived build. See
[adding-a-data-type.md](adding-a-data-type.md#8-a-constant-the-game-ships-in-no-table).

### Publishing to the wiki

The wiki reads bot data from data pages (`Module:X/data.json`) rather than from
rendered wikitext. A **subject** (`subjects/`, one module per page) is the step
after the repositories: a Python class declaring its tables and columns, which
the bot publishes as the data page's rows and declarations, and which
`Module:GameTable` draws from one generic call; a page another page queries
also stores its rows in Cargo. Subjects are discovered, as repositories are, and
the machinery they use (`Subject`, `Table`, the column kinds) is
`core/wiki/subject.py`, `table.py` and `columns.py`. See
[adding-a-wiki-table.md](adding-a-wiki-table.md) and
[publishing-to-the-wiki.md](publishing-to-the-wiki.md).

### Bonus formulas

The data carries `func`, `x1` and `x2` rather than values, and `effect` strings
contain `{` as the substitution slot:

```json
{ "effect": "+{% Total Accuracy", "x1": 60, "x2": 100, "func": "decay" }
```

The game evaluates these with `_customBlock_ArbitraryCode5Inputs`, a pure function
with 13 named branches (`add`, `decay`, `bigBase`, `intervalAdd`, `reduce`, …). It is
small and has been stable for years, so it will be ported to Python rather than
called through a JS engine. Planned for stage 2: always emit a readable formula
string, and emit sampled values behind a flag.

### The asset manifest

Near the top of the bundle, inside `ManifestResources.init`, OpenFL embeds a list
of every file the game ships -- 17,936 of them. It is a JSON object whose `assets`
field is a Haxe-serialised array, so it is neither JavaScript nor JSON and none of
the rest of stage one applies to it:

```
{"name":null,"assets":"aoy8:positioni15y4:sizezy4:typey5:IMAGE...","version":2}
```

`extract/manifest.py` unserialises that subset properly rather than pattern-matching
it, for the usual reason: a field read as `None` shifts every following field of the
record by one, and the result would still look like a list of assets. The output is
written as `generated/sections/<version>/_assets.json`, which puts it in the extraction report
and the patch-day diff alongside everything else.

Naming the assets is the harder half, and lives in `repos/plumbing/assets/asset_repo.py`. Two
routes, neither of which guesses:

* the filename **is** an item's internal name -- `EquipmentHats1.png` -- which
  settles it, and covers 2,393 files;
* the filename is a prefix plus an index (`ConTower4.png`), and a binding in
  `overrides/names/asset_families.toml` records which table that index counts through.

Everything else is listed with `namedBy: "Unnamed"` and no display name. There is a
real temptation to close that gap by matching family sizes against table sizes --
127 of the 347 families match some repository exactly -- but `MineH` matching
`StatueRepo` at 32 apiece means nothing, and a wrong name is indistinguishable from
a right one once it reaches the wiki. `python -m idleonwikibot.core.tools.assets.asset_families` writes
`reports/asset-families.md`, which ranks the unbound families by evidence and prints a
paste-ready binding for the few where the game reads the repository's own section
right where it builds the filename *and* the family is the right size to be that
table. Both tests are needed: the summoning UI reads `SummonUPG` while drawing
eight button sprites, which are not the 82 upgrades.

### Comparing two versions

Four things are worth comparing on patch day, and they answer different questions:

| Command | Question |
| --- | --- |
| `sections-diff` | What data does the bundle now have that the bot does not read? |
| `data-diff` | Which rows and fields actually changed? |
| `logic-diff` | Which of the game's rules changed? |
| `assets-diff` | What art was added, removed or redrawn? |

`data-diff` matches rows **by key, not position**. The game inserts rows into the
middle of its arrays, and a positional comparison would report every row after an
insertion as changed -- burying the one that really did.

`assets-diff` needs a content hash, because a redrawn icon usually keeps both its
name and its size. Hashes come from `lib/default.pak` at extraction time, so a
version extracted without the blob beside it compares on size alone and says so
rather than reporting "no changes".

**Two hashes, because one cannot answer the question.** `hash` covers the bytes
the pak stores; `imageHash` covers the picture they decompress to. A build that
recompresses an untouched image moves the first and not the second, so a file
whose packed hash changed but whose picture did not is reported as **repacked**
rather than redrawn -- a real thing the game did, but not a thing an artist did.
Measured on 1.19 to 1.20, the one patch where both sides have hashes: 101 packed
hashes moved and all 101 were genuine redraws, so the distinction has caught
nothing yet. It is there for the patch where it does, because without it that
report is wrong in a way no reader could detect. A capture from before this has
packed hashes only, and the report says so instead of guessing.

`logic-diff` has the subtlest problem. Deciphering needs the bundle and old
bundles cannot be re-fetched, so `logic --markdown` writes `_rules.json` beside
the pages and the diff compares that. Two things then have to be normalised away
before a comparison means anything:

* **Compiler-invented names.** The same temporary is `A` in one build and `R` in
  the next. Masked for the comparison; the bodies shown keep their real text.
* **Numeric formatting.** One build writes `0.37`, the next writes `.37`. Fixed in
  the rewriter rather than the diff, since `0.37` is the better rendering anyway.

`logic-diff` reports **term-level edits**, not line diffs. A formula is one line
hundreds of characters wide, so a line diff can only say it moved. Matching the
*token* sequences instead says what moved:

```
Gallery.HatrackBonusMulti
    added    + (Companions(31 = Wild Boar))
ResearchStuff.ResearchEXPmulti
    retuned  10  ->  15
    added    + min(3 * RunCodeOfTypeXforThingY("CardLv", "w7b8"), 20)
```

Punctuation is left out of the matching entirely. Brackets are where two builds
differ without anything changing, and including them both produces edits made
only of brackets and splits real edits in two. Fragments are re-balanced for
display, so an extracted run closes the brackets it opens.

Brackets are a third case and are handled differently. Comparing 1.18 to 1.19 gives
421 changed rules with brackets counted and 13 without -- so they are nearly all
noise. But `(a + b) * c` and `a + b * c` differ only in brackets and are different
sums, so a rule that differs *only* this way goes in its own `bracketing only`
bucket rather than being called unchanged. The 13 that survive are real: a card
bonus cap raised from 10 to 15, a new `Companions(57)` discount on Glimbo cost.

### Naming the numbers in a formula

`Companions(31)` says nothing; `Companions(31 = Wild Boar)` says what the formula
is about. `overrides/names/logic_ids.toml` records which table a call's argument indexes
into, and there are two shapes:

* a **direct** index -- `ArcadeBonus(64)` is row 64 of `ArcadeShopInfo`;
* a **second hop** -- a companion's row gives the pet's internal id, `Pet2`, and
  the monster table turns that into `Wild Boar`. 166 of the 170 companions are
  monsters; the four that are not keep their id, which beats no name.

Every resolver is checked two ways before being added: the call's name matches the
section's, and every index the logic actually uses falls inside it. `MainframeBonus`
passes the first test and fails the second -- its indexes reach 122 and
`LabMainBonus` has 14 rows -- so it is absent rather than pointed at the nearest
plausible table.

### `save.` -- the player's file, not a shipped table

Two categories are still unnamed, and they are unnamed for different reasons:

* **Ragged section entries** -- `CustomLists.HolesInfo[42]`. These are data tables,
  so `core.tools.reports.index_atlas` can find where the game reads them and infer a name. What
  it cannot name is escalated to `reports/unknown-indexes.md`.
* **Game-attribute slots** -- `save.Spelunk[46]`, `save.OptionsListAccount[607]`.
  These are *player save state*. Nothing in the shipped data says what slot 46
  holds; only the code that writes it does, and the atlas does not cover them at
  all. Measured over the 997 rules on 2026-08-25: **1,885 reads of a numbered
  slot, across 55 attributes, needing 372 distinct names.**

The second kind carries a `save.` prefix, because without it the two are
indistinguishable -- `Spelunk[46]` looks exactly like a table lookup, and a reader
who goes hunting for what entry 46 means will not find one. The prefix says the
search is futile rather than unfinished.

It also settles a name collision that was quietly producing wrong labels.
`Research` and `TowerInfo` are *both* save attributes and shipped tables, and one
formula uses both senses:

```
return if 1000000000 > (1 + save.Research[12][floor(t)] + 1.5 * save.Research[12][floor(t)])
    * pow(CustomLists.Research[28 = Glimbo_Cost][floor(t)], save.Research[12][floor(t)])
    * max(0.1, 1 - 25 * Summoning("EventShopOwned", 38, 0) / 100)
    * max(0.2, 1 - Companions(57 = Dreadnaught Captain) / 100)
```

`save.Research[12]` is the player's research levels; `CustomLists.Research[28]` is
entry 28 of a shipped table. Before the prefix existed, the index annotator matched
on the bare name and would have labelled the first with the second's meaning as
soon as an entry 12 was identified. It now skips anything behind `save.`.

`CustomLists` and `CustomMaps` are the only two attributes holding shipped data;
everything else read through `getGameAttribute` gets the prefix.

#### The 372 slots were closed as a dead end, and were reopened on 2026-08-27

**Read the rest of this section first: it is still correct, and it is still the
protection.** What changed is the last paragraph's route, which had been guessed
at rather than measured. The reopening is Task A24; the results are below it.

Recorded on 2026-08-25 as a settled limit rather than outstanding work, so it
stops being re-raised as a backlog item that might one day close.

Naming a save slot has exactly one possible route -- find a rule that writes it in
a context that says what it means -- and that route is not merely expensive, it is
actively dangerous. Three of the 55 attributes share a name with a shipped
section, and in those three the slots the logic uses fall *inside* the shipped
table's row count almost every time:

| Attribute | Shipped rows | Slots used | Land inside the shipped table |
| --- | ---: | --- | ---: |
| `Research` | 40 | 0..12 | 10 of 10 |
| `TowerInfo` | 27 | 2..62 | 2 of 3 |
| `DungItems` | 48 | 46 | 1 of 1 |

So 13 of those 14 would take a shipped table's row name silently, and only
`TowerInfo[62]` overruns far enough to trip a bounds check. That is the
plausible-looking answer the first principle exists to forbid, produced by the
obvious method, on data that looks well-behaved. The `save.` prefix is the
protection, and it works by saying the search is futile rather than unfinished.

Anything better needs the game's *writes*, not its reads, and that is a different
analysis over a different part of the bundle. If it is ever attempted it starts
here, not from the assumption that the tables can be matched up by name.

#### What the writes turned out to hold

Task A24, 2026-08-27. The sentence above was right about the route and wrong about
its size, and the difference is why nobody had followed it: the deciphered rules
corpus holds **22** indexed writes, because it holds formulas, which read. A pass
over the whole bundle finds **8,077**, across **949 distinct slots**. Anyone
starting from that sentence would have looked at the 22, found nothing, and closed
the subject again.

`extract/writes.py` collects them as AST nodes -- the assignment, its right-hand
side, and the function it sits in -- and `core/tools/saves/save_slots.py` ranks what that is
worth into `reports/save-slots.md`. Measured on `f189f5ea7665`:

| | Slots |
| --- | ---: |
| Containers with a numbered slot | 122 |
| **Written somewhere in the bundle** | **949** |
| -- proposed, with evidence named | 595 |
| -- written only with constants, so unnameable this way | 368 (282 flags) |
| **Read but never written -- untouchable by this method** | **648** |
| Distinct slots seen at all | 1,597 |

The two the reopening claimed were legible both are. `OptionsList[5]` is written
four times from `FamilyValuesMap.MinigameHiscores[0..3]`; `OptionsList[1]` is
stepped by one in `_event_Attacks`, and is a counter rather than the container it
is also seeded from.

**The `save.` prefix is unchanged and is still the protection.** A slot takes a
name only when a person confirms one into `overrides/names/save_indexes/`; nothing
in the table above binds anything, and the shipped-table route this section warns
about is still refused outright.

#### The cloud save's own key table

The same pass answered a question this project had not been able to ask. The save
file does not use the engine's names -- it stores `OptLacc` where the code says
`OptionsListAccount` -- and the game ships the mapping in its serialiser:

```js
u.addSaveEntryList("OptLacc", a.engine.getGameAttribute("OptionsListAccount"))
```

**175 entries across 174 keys**, extracted to `sections/<version>/_savekeys.json`
like any other section, so a key added or renamed in a patch shows up in the
patch report. 118 are plain keys; 57 are per-character prefixes, built by
appending the character index (`"OptL" + DummyText3`). One key, `PldTraps`, is
serialised from two attributes and keeps both rows, because that is what the game
does.

#### What a real save added, and what it did not

Task A35, 2026-08-29. Four cloud saves of one account and 431 answers recorded
from a running client are committed under `tests/fixtures/outside_data/`, and the section above
had already said what they could be worth: the 848 slots the game reads and never
writes are beyond the code entirely, because the value arrived from the server.

**742 of those 848 now have a real value beside them.** That is the ceiling
reached rather than lifted. A value does not name anything, and none of them
named anything:

| | Slots |
| --- | ---: |
| Refuted by a real value | **148** |
| -- written only as 0 or 1, and holding something else | 138 |
| -- stepped up from their own value, and holding text | 10 |
| Named by a real value | **0** |

`save.OptionsListAccount[106]` reads 30, 33, 35, 45 across the four saves and the
code writes only 0 and 1 into it. That is a refutation, which a value can settle
on its own, and it is the only kind of thing a value can settle. **A slot whose
only evidence is a save value goes to the report and not to a name**, which is
the same rule the `save.` prefix enforces one level up.

**One account.** A slot at 0 in all four may be content this player has never
reached; 144 of the constant-written slots read 0 everywhere and are counted
rather than printed as evidence.

**And a build can now be dated.** `RANDOlist` states the build's base version
and never its hotfix letter (see `core/store/naming.py`), so a second, entirely
independent route is worth having -- and `_event_PLAY` refuses to start unless
the server agrees, and names the numbers it will accept. Across all 49
archived builds those numbers rise strictly with the hand-assigned labels, from
111 at 1.00 to 136 at 1.20b. That is an independent check on 49 labels nothing
else in this project could verify, and it is what ties a save to a build.

## Conventions

### Fail loudly, fail fast

The single most important property. Concretely:

- A section a repository declares but which is absent raises `SectionNotFound`.
  3.0 returned `""`.
- An unrecognised JavaScript construct raises, naming the node type and byte offset.
- Bad values raise under `--strict` and warn otherwise. Lenient is the default so
  that one garbage row does not block patch day; strict is for verification runs.
- Structural problems always raise regardless of mode, because they mean the
  extractor is broken rather than the data being messy.

It pays off immediately. Porting `ItemDetail` surfaced 82 items whose
`lvReqToCraft` would not validate as a number:

```
33 DUNGEON   32 NPC   6 TalentPoints   5 KeysAll   1 Gems   ...
```

The game overloads the field: a crafting level for craftables, a category label
otherwise. 3.0's `Integer` type returned `-1` for anything unparseable, so all 82
recorded a crafting level of -1 and the real information was lost. The model now
splits it into `level_req_to_craft` and `craft_category`.

The general lesson: when a field will not validate, look at what the game actually
put there before reaching for a coercion.

### `leaf` and `match_on`

3.0 had four overlapping hooks controlling how a model took part in diffs:
`shouldCompare`, `compareKey`, `useCompareKeyName`, and a dead `_overrideDict`.
`shouldCompare` was misnamed — returning `False` meant "do not decompose me", not
"do not compare me". Together they express two ideas, which 4.0 states directly:

```python
class Component(Model):
    item: str
    quantity: Integer

    class Meta:
        leaf = True          # render as one value; never decompose in a diff or in JSON
        match_on = "item"    # in a list, match entries by this field, not by position
```

`leaf` is why a recipe change shows as `5x{{ItemDisplay|Copper Ore}}` on one line
instead of a nested tree. `match_on` is why inserting a component at the front does
not report every later slot as changed.

## Decisions taken

| Decision | Rationale |
|---|---|
| Bundle read from the Steam install | Removes the copy-out-of-the-asar, rename, and prettier steps. The install also supplies a build id for provenance. |
| tree-sitter over esprima | esprima-python is pure Python and last released 2020; it would take minutes on 36 MB. tree-sitter takes 5 seconds and is error tolerant. |
| Sections auto-discovered, not registered | Removes the hand-maintained registry and enables the patch-day report. |
| Per-version JSON committed | A version's useful data is a few MB. The bundle is read from the install on demand and never stored; 3.0's `codefiles/` had grown to 4 GB. |
| pydantic v2 | v1 is unmaintained. Worth taking on a rewrite rather than porting to a dead major version. |
| Repositories as instances | 3.0's class-level state forced `compareVersions` to parse one version, `deepcopy` it out, then overwrite the global with the other. Instances hold both at once and make tests independent. |
| Aggregates stay composed | `Item` draws on 11 repositories. Flattening trades optional-chaining for name collisions across 11 sources. |
| Upload kept separate | The parser should not depend on MediaWiki client libraries. |
