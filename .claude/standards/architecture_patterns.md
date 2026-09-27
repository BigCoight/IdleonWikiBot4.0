# Architecture patterns

**Every package named here lives under `idleonwikibot/`** (decision 102), and is
written without that prefix throughout -- `extract/`, `repos/`, `logic/`. The
paths written in full are `generated/` and `archive/`, which are siblings of the
code rather than part of it.

**Since decision 169 the machinery sits one level further down, in
`idleonwikibot/core/`**, and the bare names above still mean what they meant:
`extract/` is `idleonwikibot/core/extract/`. Only three packages stay at the top
of `idleonwikibot/`, and they are the three a person adds to -- `models/`,
`repos/`, `overrides/`. That is the whole rule, and it is what an `ls` is meant
to say without being read.

## The pipeline

Four stages, each of which writes files the next stage reads. Nothing downstream
ever sees JavaScript.

```
 Steam install
   app.asar ──> N.js  ──[extract]──> generated/sections/<v>/*.json
            └─> default.pak                        │
                                                   ├──[repos]──> generated/exported/<v>/{repo,list,ts}/
                                                   └──[logic]──> generated/exported/<v>/logic/
```

**Stage boundaries are the important thing.** A repository must never reach for the
bundle; it reads JSON. A model must never reach for a repository; it validates a
row. Breaking these is how 3.0 became untestable.

## Stage 1 — extract (`extract/`)

Parses the minified bundle with tree-sitter and evaluates the subset of JavaScript
the game's data functions use. Discovers sections rather than being told about
them, which is why a new section shows up in the patch report instead of being
silently missed.

What comes out, all written as `generated/sections/<version>/`:

| File | Source | What it is |
| --- | --- | --- |
| `<Section>.json` | zero-arg data functions in `N.js` | the game's data tables |
| `_manifest.json` | the extraction run itself | inventory of every candidate, including failures |
| `_assets.json` | OpenFL manifest embedded in `N.js` | 17,936 packaged files, with content hashes |
| `_resources.json` | `resources.mbs` inside `default.pak` | Stencyl's id→name table |
| `_scenes.json` | `scenes.mbs` inside `default.pak` | Stencyl's scene id→map name table |

The leading underscore marks a file that is not one of the game's own section
names. Repositories read them through the ordinary `sections = ("_assets",)`
mechanism, so nothing special is needed downstream.

## Stage 2 — models and repositories (`models/`, `repos/`)

- **Model** = one row, a pydantic v2 class. Validation and coercion live here.
- **Repository** = one table, `Repository[Model]`. Knows which sections it needs,
  how to turn rows into models, and what its key is.
- Repositories are **discovered** by walking the package. Adding a data type is one
  new model file and one new repo file; nothing is registered by hand.
- Dependencies are declared as annotated attributes and resolved topologically by
  `Loader`. `AssetRepo` needs `ItemDetailRepo`, so it writes
  `item_details: ItemDetailRepo` and the loader fills it in.
  - Beware: an attribute name that shadows a `Repository` method breaks at export
    time, not build time. `items` was one such bug.
- Dynamic dependencies (a repo named in an override) go through
  `Loader.for_version(self.version).get(cls)` inside `build()`, which reuses the
  same loader and keeps cycle detection.

### Placeholders

The game pads its arrays with `FILLER`, `Blank`, `Some_Prayer_Name0`. These rows
are **kept in the ordered (`list/`) export and left out of the keyed (`repo/`)
one**. The position carries meaning — the game indexes into these arrays — so
removing one from the middle would shift everything after it. Override
`is_placeholder(key, value)` when the padding is recognisable from a field rather
than the key, as `CardRepo` does.

## Stage 3 — export (`export/`)

- `repo/` — keyed JSON, one file per repository.
- `list/` — ordered JSON, placeholders included.
- `ts/` — TypeScript interfaces, enums and data. Raises `UnsupportedType` rather
  than emitting `any`.

## Stage 3b — logic (`logic/`)

Rewrites the game's compiled formulas into readable text.

```
locate ──> dispatch ──> rewrite ──> annotate ──> markdown
           (branches)   (readable)  (names)      (pages + _rules.json)
```

Two conventions carry a lot of weight here:

- **`save.` prefix** marks a read of the player's save file. `CustomLists` and
  `CustomMaps` are the only shipped-data containers; everything else read through
  `getGameAttribute` gets the prefix. This is not cosmetic: `Research` and
  `TowerInfo` are *both* save attributes and shipped tables, and the index
  annotator would otherwise label a player's research levels with a table's
  meaning.
- **Annotation resolvers** (`overrides/names/logic_ids.toml`) turn `Companions(31)` into
  `Companions(31 = Wild Boar)`. Every resolver is verified two ways before being
  added: the call name matches the section, and every index the logic actually uses
  falls inside it. `MainframeBonus` passes the first and fails the second, so it is
  deliberately absent.

## Stage 4 — comparison

Four diffs, gathered into one package (Task A03, done 2026-08-25).

| What | Module | Reads |
| --- | --- | --- |
| sections | `diff/sections.py` | `_manifest.json` |
| assets | `diff/assets.py` | `_assets.json` |
| logic | `diff/logic.py` | `generated/exported/<v>/logic/_rules.json`, via `logic/rules.py` |
| data | `diff/data.py` | `generated/exported/<v>/repo/**.json` |

All four share a shape, now stated as `diff.Comparison`: `old_version`,
`new_version`, a `needs_attention` property, and a `render(self) -> str`. Each
keeps its own extra, defaulted `render()` parameters (a limit, a context width)
for its own callers -- the protocol only asks for what every caller already
gets for free. `diff.CombinedReport` runs a list of comparisons through one
render loop; `store/report.py`'s archive-aware `Changelog` is the richer,
separate thing that actually backs the `changelog` command.

`diff/logic.py` leans on two further modules: `diff/tokens.py` (the formula
tokeniser, self-contained enough to want reuse on its own) and
`diff/canonical.py` (the notation canonicaliser decision 40 added, which is
what lets two builds that only reworded a rule compare equal). The saved-rules
artefact itself -- `_rules.json`, written by `logic --markdown` -- lives in
`logic/rules.py`, not `diff/`: it is the logic pipeline's own output, and
`diff/logic.py` reads it rather than owns it.

### Comparison is normalisation

Every diff exists to separate *the game changed* from *the build differs*. The
lessons are hard-won and must not be regressed:

- **Rows match by key, not position.** The game inserts mid-array.
- **Assets need content hashes.** A redrawn icon keeps its name and often its size.
- **Compiler-invented names must be masked.** `A` in one build is `R` in the next;
  comparing raw reported 510 of 994 rules changed.
- **Numeric formatting is normalised in the rewriter, not the diff** — `.37` and
  `0.37` are the same number, and `0.37` is the better rendering anyway.
- **Bracketing gets its own bucket.** Ignoring brackets took 421 false changes to
  13 real ones, but `(a+b)*c` and `a+b*c` are different sums, so bracket-only
  differences are reported separately rather than dropped.
- **Term-level, not line-level.** A formula is one long line; a line diff can only
  say it moved. Token matching says what moved.

## Overrides (`overrides/`)

Hand-maintained TOML. The pattern is *cyclical*: a tool proposes, a human confirms,
and the confirmed answer feeds back in to make the next proposal better.

- `core/tools/reports/index_atlas.py` → `section_indexes.toml` → better logic annotations →
  better atlas evidence.
- `core/tools/assets/asset_families.py` → `asset_families.toml` → named assets → better diffs.

A generated report never writes a binding. It writes a **ranked proposal with its
evidence** to `docs/*.md` for a human. Size coincidences are explicitly not
evidence: 127 asset families match some repository's row count exactly and most of
those matches are meaningless.

## Provenance and identity

A build is identified by its bundle `sha256` and Steam `buildid`. Any storage
scheme must key on the hash and treat the label as an annotation, not an
identity (decisions 27 and 88).

**The bundle does state its own version, and this document said otherwise until
Task A40 measured it.** `RANDOlist` carries the release banner and the banner
names the version — `Summer_Event_v1.19`. Across the whole archive, **49 of 49
captures state one: 21 match their label exactly, 28 agree via a hotfix suffix,
none state nothing, and none are ambiguous.** What the bundle does *not* carry is
the hotfix letter: `1.20b`'s bundle says `1.20`, exactly as `1.20`'s does. So the
label is still an annotation and still not an identity — but it is now *derived*
rather than typed (decision 174), and no help text may claim the version has to
be supplied because the game does not know it.

Old bundles cannot be re-fetched. Anything needed to compare against a past version
must be captured **at the time**, or it is gone. This is the single most important
constraint on the archive design.
