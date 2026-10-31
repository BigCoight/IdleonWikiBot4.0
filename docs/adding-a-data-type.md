# Adding a data type

The whole workflow is: **write a model, write a repository, done.** Extraction has
already turned the game bundle into JSON, so you never touch JavaScript.

## The three folders you write in

```
idleonwikibot/
  models/       <- one model per file: a row, validated
  repos/        <- one repository per file: a table
  subjects/     <- one wiki page per file, made from repositories
  overrides/    <- anything a human worked out, as TOML
  core/         <- the machinery. You do not need to open this.
  reports/      what the tools write for you to read
  paths.py
```

That is the whole map. Everything under `core/` -- extraction, export, the
logic rewriter, the archive, the app, the CLI -- runs without you touching it.
Repositories are **discovered** by walking `repos/`, so nothing is registered by
hand and adding a file is the whole of adding a data type.

## Or label it in the app

`python -m idleonwikibot app`, then **Label**: every row-shaped section of a
build, the ones nothing reads first. Open one and each column shows its values,
a suggested type with the evidence for it, the repositories whose keys its
values are, and the game's handlers that read it. Name the columns, apply a
suggestion by its button, mark what nothing settles `asked`, and **Save** writes
the model, the repository, a test and a change fragment, then runs `ruff`,
`mypy`, the test and an export of the one repository. An existing repository
opens from the same page already labelled; a save rewrites only the field lines
that changed, keeps a hand-written `build()`, and records a rename in
`renamed.toml`. [app.md](app.md) has the details.

## Or let the command write the first draft

```bash
python -m idleonwikibot new-repo JadeEmporiumUpgrade --section JadeUpg --area world6 --place Sneaking
```

It reads the real section, names the declaration its shape fits (`Section`,
`Section` with its shape option (`grouped=True`, `keyed=True`, `one=True`): [sections.md](sections.md) lists every
section with its kind, and `repos/_core/section_kinds.py` the shapes each kind
accepts), and writes the model, the repository and a test: **one field per column or
key of the first row, carrying that cell's actual value beside it as a comment**. A
section no kind fits is refused with its shape shown. The three files pass `pytest`,
`ruff` and `mypy` as generated.

What it deliberately does *not* do is guess types. Every field comes out as
`DisplayText` with a `TODO`, because a column of `"500"` looks like a `Count`
and a column of `"0"` looks like a `Flag` and both readings are wrong often
enough to matter -- see section 4's `lvReqToCraft`, where 3.0 guessed and
recorded a crafting level of -1 for 82 items. Naming the columns and choosing
their types is the part only a person can do; the rest is typing.

The sections below are what you are filling in, and are worth reading once
whether or not you use the command. Read the positional shape first even if
yours is keyed; it explains the parts they share.

---

## 1. Find your section

Extraction discovers sections rather than being told about them, so the odds are
yours is already sitting in `generated/sections/<version>/`.

```bash
python -m idleonwikibot sections --match jade
```

```
JadeUpg                                          50 entries
```

Open `generated/sections/2.35/JadeUpg.json` and look at a row:

```json
["Quick_Ref_Access", "500", "1", "0", "filler", "filler",
 "Adds_the_Sneaking_skill_to_your_QuickRef_menu!_Manage_your_Ninja_Twins_from_anywhere!"]
```

If it is *not* there, check whether the extractor saw it but could not evaluate it:

```bash
python -m idleonwikibot sections --failed | grep -i jade
```

A failure names the JavaScript construct and the byte offset in the bundle. Most
entries in that list are engine functions, not data — but if yours is there, the
evaluator needs a new rule. See [architecture.md](architecture.md).

---

## Naming it

**A repository's name says the game system and the thing**, in the words the
player sees: `JadeEmporiumUpgradeRepo`, `SpelunkingChapterRepo`,
`AlchemyBubbleRepo`. It has to read correctly without its folder, because the
export files it by category and a consumer imports it by name. Its model is the
same name without `Repo`. Where the thing is the system's own noun it is not
repeated -- `CardRepo`, `TalentRepo` -- and a name taken from a section's filler
(`Info`, `Desc`) says the content instead. The thing is singular: one row is one
upgrade.

**A field's name says what the value is**, from what the game does with it:
`level2_cost` because the game raises a sigil to level 2 once its progress
reaches that number. Write the evidence beside the field as a `#:` comment -- the
rule or screen that reads the column, and what it does. A field is never named
for its position (`x1`) or its width, and never for what a column of that shape
usually holds.

Where nothing the game does settles what a column is, but the column is worth
keeping, give it a name that says what is known -- `unread_column_5` for a column
nothing reads -- say what is known in the comment, and mark it:

```python
    #: Unread: nothing in the game reads column 5, which is `1` in all 68 rows.
    unread_column_5: Count = column(5, asked=True)
```

`asked=True` puts the column on the list of questions for the game's developer,
under its section and position.

## 2. Positional data — write the model

Most sections are rows of `"a b c".split(" ")`. Bind each field to its column.

```python
# idleonwikibot/models/world6.py
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class JadeEmporiumUpgrade(Model):
    """One Jade Emporium upgrade."""

    name: DisplayText = column(0)
    cost: Count = column(1)
    cost_multiplier: Count = column(2)
    image_id: Count = column(3)
    bonus: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "name"
```

Points worth knowing:

- **Columns 4 and 5 are filler, so they are not declared.** A column a model
  does not declare is not exported.
- **`Meta.width = 7`** means a row of a different width is an error rather than a
  silent misread. Omit it and the width is inferred from the highest column.
- **Field names are snake_case**; the exported JSON and TypeScript get camelCase
  automatically (`cost_multiplier` → `costMultiplier`).
- **`DisplayText`** turns `Quick_Ref_Access` into `Quick Ref Access`. Use plain
  `str` for internal identifiers that should stay as the game wrote them.
- **`column(n, refers="SpecificItemRepo")`** says the column holds keys of that
  repository. The export reports every value that is not one; the exported value
  is unchanged. A column of item ids also needs its repository's entry in
  `overrides/names/item_routes.toml`.

### Field types

| Type | Use for | Notes |
|---|---|---|
| `DisplayText` | Anything shown to a player | Replaces underscores |
| `str` | Internal names, formula names | Left exactly as-is |
| `Count` | Whole numbers | Accepts the game's `"500"` |
| `Numeric` | Anything fractional | Accepts `"0.008"`, `"1e3"` |
| `Flag` | The game's `"0"`/`"1"` | Anything else is an error |

### `Meta`

| Key | Meaning |
|---|---|
| `width` | Required row width. Omit to infer from the columns. |
| `match_on` | When this model appears in a list, match entries to their counterparts by this field rather than by position, so an insertion at the front does not report every later slot as changed. |
| `leaf` | Never decompose me. In a diff or in JSON I am one value, rendered by `render()`. This is why a recipe change reads `5x Copper Ore` on one line instead of an `{item, quantity}` tree. |

---

## 3. Positional data — write the repository

```python
# idleonwikibot/repos/world6.py
from idleonwikibot.models.world6 import JadeEmporiumUpgrade
from idleonwikibot.repos._core.base import Repository


class JadeEmporiumUpgradeRepo(Repository[JadeEmporiumUpgrade]):
    sections = ("JadeUpg",)
    place = Place("Sneaking", "Jade Emporium")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                upgrade = JadeEmporiumUpgrade.from_row(row)
            except ValueError as error:
                self.version.problem(f"JadeUpg row {index}: {error}")
                continue
            self.add(upgrade.name, upgrade)
```

- `sections` names what to read. A missing section raises rather than yielding
  nothing.
- `self.add(key, model)` records the model in **both** views — keyed and ordered.
  Use `self.append(model)` when there is no sensible key. Both preserve the order
  the game declared things in, which matters because the TypeScript export is a
  list.
- `self.version.problem(...)` reports a bad row. Under `--strict` it raises; by
  default it records a warning and carries on, so one malformed row does not block
  a patch-day run.
- **A row the game never shows** is declared on the repository as a condition on a
  field, with its reason, and the base class leaves it out of both views:
  `never_shown = (NeverShown("name", "BRuh", "why no screen reaches it"),)`.
  Never a list of row indices: the condition holds wherever the row moves.

That is the whole thing. Use it:

```python
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world6 import JadeEmporiumUpgradeRepo

version = Version("2.35")
upgrades = JadeEmporiumUpgradeRepo.load(version)

upgrades.require("Quick Ref Access").cost   # 500
upgrades.as_list[0].bonus                   # "Adds the Sneaking skill..."
```

---

## 4. Keyed data

Items, monsters and dialogue are not rows. The bundle builds them as maps of named
attributes, and the extractor hands them back as dictionaries:

```json
"Copper": {
  "common":     {"displayName": "Copper_Ore", "sellPrice": 3, "typeGen": "bOre",
                 "ID": 0, "Type": "ORE", "lvReqToCraft": "0"},
  "consumable": {"Effect": "Ore", "Amount": 2, ...},
  "registeredBy": "Consumable"
}
```

`registeredBy` is added by the extractor and names the engine method that created
the entry, with the `addNew` prefix stripped. It is not decoration: quests and
consumables produce structurally identical blocks, so this is the **only** thing
telling them apart.

No `column()`. Name the fields, and add an alias wherever the game's spelling is
not what `to_camel` would produce:

```python
# idleonwikibot/models/item.py
from pydantic import Field
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, TitleText


class ItemDetail(Model):
    internal_name: str
    display_name: DisplayText = Field(alias="displayName")
    sell_price: Count = Field(alias="sellPrice")
    type_gen: str = Field(alias="typeGen")
    item_id: Count = Field(alias="ID")
    type: TitleText = Field(alias="Type")
    kind: str

    class Meta:
        match_on = "internal_name"
```

Build with `from_entry`, which also takes values that are not in the entry itself:

```python
# idleonwikibot/repos/item.py
class ItemDetailRepo(Repository[ItemDetail]):
    sections = ITEM_SECTIONS
    place = Place("Items")

    def build(self) -> None:
        for section_name in self.sections:
            for internal_name, definition in self.section(section_name).items():
                common = definition.get("common")
                if common is None:
                    self.version.problem(f"{internal_name!r} has no 'common' block")
                    continue
                self.add(
                    internal_name,
                    ItemDetail.from_entry(
                        common,
                        internal_name=internal_name,
                        kind=definition.get(REGISTERED_BY, "Item"),
                    ),
                )
```

### When one game field means two things

The game overloads `lvReqToCraft`: a crafting level for craftable items, a category
label such as `DUNGEON` or `TalentPoints` for the 82 that are not. Split it with a
`before` validator rather than forcing one type:

```python
level_req_to_craft: Count | None = None
craft_category: str | None = None

@model_validator(mode="before")
@classmethod
def _split_craft_requirement(cls, data: Any) -> Any:
    if not isinstance(data, dict) or "lvReqToCraft" not in data:
        return data
    values = dict(data)
    raw = values.pop("lvReqToCraft")
    try:
        values["level_req_to_craft"] = int(float(raw))
    except (TypeError, ValueError):
        values["craft_category"] = str(raw)
    return values
```

3.0 forced the whole field through an integer type that returned `-1` on failure,
so all 82 items silently recorded a crafting level of -1. If a field will not
validate, that is usually the game telling you something — look before coercing.

---

## 5. Depending on another repository

Declare it as an annotated attribute. The loader resolves the graph, builds each
repository once per version in dependency order, and assigns it.

```python
class AnvilRecipeRepo(Repository[Recipe]):
    details: ItemDetailRepo          # resolved and assigned before build() runs
    sections = ("ItemToCraftCostTYPE",)

    def build(self) -> None:
        name = self.details.require("Copper").display_name   # fully typed
```

There is no ordering to maintain by hand — 3.0's `initDependencies` is gone. A
dependency loop raises `DependencyCycle` naming the chain.

Because the attribute carries its real type, mypy and your editor know what
`self.details` is. Repository classes must live at **module level** so their
annotations can be resolved; defining one inside a function raises a `TypeError`
saying so.

---

## 6. Lookups

| Call | When it fails |
|---|---|
| `repo.require(key)` | Raises, naming the repository and version. Use this by default. |
| `repo.get(key)` | Returns `None`. Use when absence is genuinely expected. |
| `repo.at(index)` | Ordered access. |
| `repo.by_key` / `repo.as_list` | Copies of each view, in source order. |

Prefer `require`. 3.0's equivalent printed `"{name} not found in ItemRepo!!!"` and
returned `""`, so a broken reference became empty text on a wiki page.

---

## 7. Test it

Tests use a fixture string, not the 36 MB bundle:

```python
def test_reads_an_upgrade(tmp_path: Path) -> None:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    (directory / "JadeUpg.json").write_text(
        json.dumps([["Quick_Ref_Access", "500", "1", "0", "f", "f", "Adds_it!"]])
    )

    upgrades = JadeEmporiumUpgradeRepo.load(Version("1.00", tmp_path))

    assert upgrades.require("Quick Ref Access").cost == 500
```

**No test reads a build by its number** (`tests/test_no_build_named.py` fails
on one). A test of a real build checks one of two things:

- **What holds on every build**, against the newest build extracted, unnamed:
  the `newest` fixture (`newest()`), `newest_export` for what `export` wrote,
  and `real_decipherer` for the newest build's own bundle. It reads, it is not
  empty, costs rise with level, chances lie in 0 to 1, every id names a row,
  two sources agree. Never one build's count or price.
- **Exact values**, against a **cut**: the sections a module read of one
  build, gzipped under `tests/fixtures/builds/<build>/` with every code fact
  as this checkout's fact histories read it. The module asks with the `cut`
  fixture (`cut()`, or `cut(0)` and `cut(-1)` where it reads two builds). A
  cut is written by running the module against a real build:

  ```bash
  .venv/Scripts/python -m pytest tests/test_x.py --cut-fixtures
  ```

  Cutting again is deliberate, and the module's values are checked against
  what the cut now holds; editing expected values to follow a patch is not a
  fix.

Every fact is checked over every archived build by `tests/test_fact_invariants.py`,
from what `facts-history` stored: a fact that read a build reads every later
one, the newest is read unless the game retired the rule, every value fits its
model. A changed fact is brought up to date with `facts-history --only <name>`.
**A merge needs no extraction or facts run for the tests**: they read cuts,
histories and whichever build is newest.

Then run the gate on the files the change touches:

```bash
.venv/Scripts/python -m pytest tests/test_x.py
.venv/Scripts/python -m ruff check <files>
.venv/Scripts/python -m mypy <files>
```

---

## 8. A constant the game ships in no table

Most of what the game knows is a section and the steps above cover it. Some of
it is not: a number written as a literal inside a `_customBlock_` function, or
on a screen's own actor, appears in no table in any spelling. **Check first**: a
value that is in a table is read from the table.

Such a value is a **fact**: one module under `idleonwikibot/facts/<place>/`
holding its reader, the model of the record it reads, and a declaration naming
its place (`place=Place("Construction")`: the system whose code it reads).
Nothing lists it. `facts/_core/registry.py` finds every declaration by walking the
package, the extract stage writes each record into the build's
`_customblocks.json`, and a repository asks for it by the declaration.

### Worked example: how a new Tiny Cog is rolled (1.22)

**1. Find it.** The daily handout fills an empty Tiny Cog slot with a roll that
is in no table:

```js
tier = Math.floor(Math.min(2, Math.random() + (ResearchStuff("Grid_Bonus", 69) + JellyOperation("RoG_BonusQTY", 29)) / 100))
for (d = 0; 9 > d && .5 > Math.random(); d++) tier += 1
CogOrder[slot] = "CogSm" + Number2Letter[randomInt(0, 2)] + Math.max(0, Math.min(9, tier))
```

**2. Capture it.** Open the code in the app (`python -m idleonwikibot app`):
the handler's **capture** link on `/handlers`, or `/capture?find=CogSm` for code
in no list. Click the three pieces -- the first draw, the loop, the cog's name
-- with **Add another piece** between them; the view offers them as one shape,
its numbers holes named from the strings beside them, and shows what they read
on the newest build. **Save** writes the declaration and a test. Edited into
the record the repository exports, `idleonwikibot/facts/world_3/construction/tiny_cog_roll.py`
is:

```python
from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_3.construction.tiny_cog_roll import TinyCogRoll


def _record(holes: dict[str, Any]) -> Record:
    """The holes as the row: the last kind's index is one less than the kinds."""
    kept = {name: value for name, value in holes.items() if name not in {"lastKind", "tierCap"}}
    return {**kept, "kinds": holes["lastKind"] + 1, "tierCap": holes["tierCap"]}


TINY_COG_ROLL = Fact(
    name="tiny_cog_roll",
    at=WHOLE_FILE,
    about="how a new Tiny Cog's tier and kind are rolled",
    read=Pieces(
        anchor=Literal("CogSm"),
        pieces=(
            "floor(min($startCap, random.randomFloat() + (ResearchStuff(\"Grid_Bonus\", $gridBonus, 0)"
            " + JellyOperation(\"RoG_BonusQTY\", $jellyBonus, 0)) / 100))",
            "for ($_; $climbs > $_ && $climbChance > random.randomFloat(); $_)"
            " DummyNumber2 = round(DummyNumber2 + 1)",
            "\"CogSm\" + Number2Letter[random.randomInt(0, $lastKind)] + max(0, min($tierCap, $_))",
        ),
        holes={"startCap": Int(), "gridBonus": Int(), "jellyBonus": Int(),
               "climbs": Int(), "climbChance": Chance(), "lastKind": Int(), "tierCap": Int()},
        record=_record,
    ),
    gives=TinyCogRoll,
)
```

- `name` is what the record is filed under; `about` is its line in the
  extraction report.
- `at` is where the reader is pointed: `Block("RunCodeOfType")` hands it that
  `_customBlock_` function's body, `Branch("RunCodeOfType", "Costs2TypeAnvilPA")`
  the expression that function returns for one key, and `WHOLE_FILE` the root
  of the bundle.
- `gives` is the record's model. The extract stage validates every record
  against it and refuses, by name, one that does not fit.
- `read` is a shape (below) or, where no shape fits, a function of the pointed
  node and the bundle that returns the record. Both are the same declaration.
  **A shape first**: `/capture`, or one of the shapes below. A hand reader only
  when none fits, and it reads through the shared helpers (see "The rules for
  a fact").

**3. Try it, in seconds:**

```bash
python -m idleonwikibot extract --version 1.22 --facts-only --only tiny_cog_roll
```

```
  _customblocks                     : extracted, 184 records
  slowest facts     : tiny_cog_roll 0.1s
  elapsed           : 7.0s
```

`--only` rereads that one fact and merges its record into the build's existing
`_customblocks.json`; the bundle's parse is most of the seven seconds. Without
`--only`, `--facts-only` rereads every fact.

**4. Export it.** A repository of one row publishes the record, in its place:
`repos/world_3/construction/tiny_cog_roll_facts.py`,

```python
class TinyCogRollFacts(OneRowFacts[TinyCogRoll]):
    """``tiny_cog_roll``, published as one row, ``tiny_cogs``: ..."""

    source_fact = TINY_COG_ROLL
    key = "tiny_cogs"
    place = Place("Construction")
```

Leave it out where a repository builds rows from the record (step 5).

```bash
python -m idleonwikibot export --version 1.22 --only TinyCogRollFacts
```

writes `exported/1.22/repo/World 3/Construction/TinyCogRollFacts.json`:

```json
{
  "tiny_cogs": {
    "startCap": 2,
    "gridBonus": 69,
    "jellyBonus": 29,
    "climbs": 9,
    "climbChance": 0.5,
    "kinds": 3,
    "tierCap": 9
  }
}
```

`source.repo(TinyCogRollFacts).row()` is the row, typed, or `None` for a
build older than the fact.

**5. Or build rows from it.** A repository reads the record typed with
`self.fact(DECLARATION)`, and runs a rule a rules fact holds with
`self.rule(DECLARATION, key)`:

```python
class TinyCogBonusFacts(Repository[TinyCogBonus]):
    """One row per kind and tier, keyed ``kind:tier``, every tier the roll can give."""

    place = Place("Construction")

    def build(self) -> None:
        fact, roll = self.fact(TINY_COG_BONUS), self.fact(TINY_COG_ROLL)
        rule = self.rule(TINY_COG_BONUS, "SmallCogBonus")
        if fact is None or roll is None or rule is None:
            return
        for kind in range(roll.kinds):
            for tier in range(roll.tier_cap + 1):
                row = TinyCogBonus(kind=kind, tier=tier, bonus=rule.run(kind, tier), label=fact.labels[kind])
                self.add(row.key, row)
```

mypy checks `roll.kinds` against the model. `sections` is not written: a
repository whose methods name a declaration reads the facts section, and the
base class lists it. A repository that is whole without its facts, on a build
extracted before they existed, says `facts_optional = True`.

### Shapes: reading a fact so a rebuild does not break it

A shape reads the **canonical tree** (`core/logic/canonical.py`): the code
with the minifier's spelling taken out. Aliases are resolved in the rule
runner's names (`a.engine.getGameAttribute("X")` is `X`, `m._customBlock_F(..)`
is `F(..)`, `Math.floor` is `floor`, a random draw `random.randomFloat()`),
comparisons face one way (`P<5` is `5>P`), the operands of `*` and of a
numeric `+` are sorted, a statement's body is always a block, and engine
aliases and values read once on the next line are gone. A pattern is written
in the same names and canonicalised the same way, so a rename, a reordering or
a temporary costs nothing.

- **`Pieces(pieces, holes, anchor)`** matches small patterns near an
  anchor: a string literal (`Literal("CogSm")`) or a name the compiler keeps
  (`Name("_UIinventory14")`), whose innermost function is the scope; several
  anchors are searched together. `Screen(holds, named)` is a behaviour, by the
  anchors its methods hold or its own name, read whole. `$name` is a hole, `$_`
  anything, `$$$` any number of arguments, operands or statements. **Each piece
  must match exactly once**, and a hole two pieces name must read one value.
  `Each(pattern)` reads every match as lists, in the code's order; `Same(pattern)`
  accepts copies of one code that read the same values.
- **The record is the holes**, named as the model names them, in the order
  they are declared (`facts/shapes/record.py`). `Each(into=)` gives the
  matches as rows, `keyed=` as a mapping by one hole, and `distinct=` reads a
  one-hole piece's values once each. `layout=` gathers holes under one name.
  `agree=` pairs holes the code must give one value. `checks=` reads a hole to
  confirm the code and leaves it out of the record. A `record=` function is for
  logic no declaration holds.
- **Holes are typed**: `Int`, `Number`, `Chance` (0 to 1, exclusive), `Text`
  (`spaced`, `suffix`, `split_by`), `Words(separator, numbers=)` for a packed
  list, `Cases(sort=)`, `Named`, `Code`, `Raw` (the bundle's own text, for a
  rule stored to be run), `Calls(block, key)` for a sum of keyed calls,
  `Opening` for a text with or without more joined on. **A bound is written
  only where the game's code fixes it.** A piece that matches twice without one
  needs the code around the right match, not an invented range. Code a hole
  does not fit is a refusal naming the hole.
- **`Pushed(...)`** (`facts/shapes/scratch.py`) reads a `_GenINFO` index as
  what the behaviour pushed there. `Pushes(first)` reads the run of literals
  pushed to one list from a first push on. A fact names the list entry by the
  code that reads it, never by a position worked out by hand.
- **`RuleSet(rules, block)`** (`facts/shapes/rules.py`) declares a fact's rules
  by name. Each is a `BranchRule(block, key)`, a `FunctionRule(block)`, an
  `ExpressionRule(what, runs)` named by what it reads, or a
  `SiteRule(anchor, pattern)` around a term. `ItemRoll(screen, item)`
  (`facts/shapes/rolls.py`) reads what using an item draws.
- **`Chain(anchor, holds, record)`** reads a threshold chain by running it
  through the rule runner at each number it tests, so any rewrite with the same
  behaviour reads the same. `holds` names a literal an arm gives or tests
  (`1e-8`, `"ResetFrag"`) where the anchor's scope holds several chains.
- **`Collect(patterns, holes, anchor, by, least, tests, whole, record)`** reads
  a pattern matched any number of times -- every talent cap a handler raises,
  every recipe a drop unlocks -- grouped `by` a hole's value, the behaviour
  class it sits in (`Behaviour(prefix)`) or its method (`Method()`). `least`
  is how few matches refuse; `tests` adds the guards an entry needs
  (`this._dummynumber == $tier`).
- **`PerBranch(anchor, holds, arm, otherwise, dispatch, around, record)`** reads
  one shape per branch of a chain or a dispatch, keyed by the branch: `arm` is
  what each branch's value is read as (a hole, or `Pieces`), `otherwise` the
  fallback's. `reads=` keeps the chain testing one term. `rows=(into, key)`
  gives the branches as rows, and `keys=` gives each key's reading alone.
  `Keyed` is a `PerBranch` whose arms are literals.
- **`Join(parts, record, flat)`** composes several readers under their names,
  or with `flat` as one record: a shape, a rule, or `InBlock(block, read)` /
  `InBranch(block, key, read)` for a reader pointed at a block or one branch of
  it. A refusing part refuses the fact, naming the part.
- **`Run(code, inputs, calls, record)`** runs a formula, `BranchOf(key)`, at
  each of its inputs (`Count(...)` for a range read from another branch) and
  records each outcome; `calls` stand in for the blocks it calls.
- **A refusal says what moved.** Nothing matched: the nearest candidate, how
  alike it is, what differs, and which holes it lacks. Two matches: both places
  and the holes whose values differ. A hand reader refuses through
  `core.extract.facts.exactly_one(found, what)`:
  `<what> matched N times, wanted 1`.
- **A piece enters the library when two facts use it.** Logic only one fact
  needs stays in that fact's reader, which uses the pieces above where they
  fit; a second fact needing it is the time to make it a piece.

`python -m idleonwikibot facts-history --only <name>` runs a declaration over
every archived build and lists builds it refuses after reading and builds whose
value changed; `/facts` in the app shows it. Two builds are compared on the
record with its byte offsets dropped and the minifier's locals renamed in
order, so a rename is not a change. A history goes stale only when code that
decides the value changes (`facts/`, `models/`, `core/extract/`, `core/logic/`).

### When the game rewrites the code a fact reads

**Keep every build the fact read.** Over 54 builds the breaks were: a literal
that became an expression, an index that gained a term, a list that gained an
arm, a local the minifier renamed, a rule the game removed. Each has its answer
in the library:

- **`Variants((newest, older, ...))`** (`facts/shapes/variants.py`): the shape
  for the new code goes in front of the one that read the old builds, never in
  its place. Each shape gives a record the model accepts; a field only the newer
  code holds is optional. `tiny_cog_roll`, `coral_rules`, `research_grid_fills`,
  `clamworks_names` and `marble_drops` read this way.
- **A pattern's one- or two-letter lower-case name is a local** (`i`, `t`):
  it matches whatever the build named it, the same local at every place. Never
  write a minified class or receiver into a hand reader's text test either:
  test the member (`._MonsterType`).
- **`Each(pattern, arms="<hole>")`** refuses unless the arms' indexes are every
  whole number from 0 to the highest; **`count="<hole>"`** takes the number of
  arms from a hole an earlier piece read. A piece that matched three of four
  arms refuses, naming the arm, instead of reading short.
- **`Fact(retired_in="1.23")`** for a rule the game removed: from that build on
  the refusal is recorded as retired, `update-checklist` lists it apart from
  the breaks, and a repository reading it answers `None` without a problem.


### The rules for a fact

- **Return a named record, not a loose list.** A repository reads `thresholds`,
  not element two, so a changed shape fails at a missing name rather than
  shifting an index. A record keyed by data rather than by field names -- an
  item id, a position -- is a `RootModel` of a mapping.
- **Its model lives beside the reader**, unless the record is exactly the row a
  repository exports, in which case `gives=` names that model in `models/`.
- **A rule is declared with `rules_fact(name, block, keys, about)`**, which gives
  `Rules`; a fact holding more than its rules gives a subclass of `Rules`.
- **Refuse rather than guess.** Raise `FactNotFound`. The pass records it
  against the fact by name and writes the other facts.
- **Search for what the game stores, not what it displays.** The companion
  weights are reciprocals: `350` is a 0.28% chance, and the percentage appears
  in no file.
- **A whole-file reader shares its queries.** `matches` and `query` over the
  same node with the same pattern are run once per pass. It finds its code from
  a name or a string the code holds (`facts.shapes.anchors.occurrences`), not a
  query over the whole tree.
- **Read the tree, never the text.** A hand reader walks the syntax tree or the
  canonical tree: `literal`, `text_of`, `branch_value`, a shape's holes,
  `facts.shapes.links.read_on` (a pattern read on one canonical node) and
  `core.extract.code_literals.written` (how a node is written, as runs of
  leaves). No `re` over the bundle and no `#match?` in a query:
  `tests/test_no_regex_over_source.py` fails on either, and lists the few uses
  on a value the tree already isolated with why. Read this way, `/facts/code`
  marks each value where it was read.

### Naming, and where the rows come from

A repository whose rows come from code facts and rules only is named `…Facts`;
one read from game tables, or built from other repositories or more than one
kind of source, is `…Repo`. The export stamps each repository's source --
`table`, `code`, `server`, `derived` or `hand` -- in
`exported/<version>/sources.json`, worked out from what it reads; a repository
that reaches others through the loader states `source = "derived"`.

---

## 9. Hand-written data, and recording the change

Anything a person worked out rather than read from the game -- a table the game
ships nowhere, the name of a numbered save slot -- goes in a TOML file under
`idleonwikibot/overrides/`, never in code. `idleonwikibot/overrides/README.md`
says which folder takes what, and what evidence an entry in each needs.

A change that alters the export is recorded for the release notes in a
fragment under `.claude/changes/`. Adding a repository is a new capability and
a change of the export's shape; the fragment says so, and the release that
carries it moves the format version (see [export.md](export.md)).

**Renaming** a repository or an exported field later is recorded in
`overrides/names/renamed.toml` in the same change, old -> new. Every comparison
reads older captures through it, so the rename compares as the same thing
rather than as one repository removed and another added. `tests/test_renamed.py`
fails when the record and the code disagree.

## Checklist

1. Find the section: `python -m idleonwikibot sections --match <name>`
   (no `--version` needed -- it uses the newest capture and says which)
2. Draft the three files:
   `python -m idleonwikibot new-repo <System><Thing> --section <Section>`
3. Name the columns from what the game does with them and pick their types,
   reading the values the draft left beside each one; mark any column nothing
   settles `asked=True`
4. Dependencies as annotated attributes
5. Make the test say something -- the generated one only checks the row parsed
6. `pytest`, `ruff check .`, `mypy`
7. A change fragment; `renamed.toml` if anything was renamed

If the value is in no section at all, see
[8. A constant the game ships in no table](#8-a-constant-the-game-ships-in-no-table).

To publish a data type to the wiki rather than only export it, see
[publishing-to-the-wiki.md](publishing-to-the-wiki.md) -- the six pages every
subject gets, and the wiki constraints that are not documented anywhere you
would look for them.

Every command is listed in [commands.md](commands.md), which is generated from
the parser itself by `python -m idleonwikibot commands --write`.
