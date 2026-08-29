# Adding a data type

The whole workflow is: **write a model, write a repository, done.** Extraction has
already turned the game bundle into JSON, so you never touch JavaScript.

This walks through both shapes the game data comes in. Read the positional one
first even if yours is keyed; it explains the parts they share.

---

## 1. Find your section

Extraction discovers sections rather than being told about them, so the odds are
yours is already sitting in `generated/sections/<version>/`.

```bash
python -m idleonwikibot sections --version 2.35 --match jade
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
python -m idleonwikibot sections --version 2.35 --failed | grep -i jade
```

A failure names the JavaScript construct and the byte offset in the bundle. Most
entries in that list are engine functions, not data — but if yours is there, the
evaluator needs a new rule. See [architecture.md](architecture.md).

---

## 2. Positional data — write the model

Most sections are rows of `"a b c".split(" ")`. Bind each field to its column.

```python
# idleonwikibot/models/world6.py
from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText


class JadeUpgrade(Model):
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

- **Columns 4 and 5 are filler, so they are simply not declared.** 3.0 carried them
  as `filler1`/`filler2` fields that reached the exported JSON.
- **`Meta.width = 7`** means a row of a different width is an error rather than a
  silent misread. Omit it and the width is inferred from the highest column.
- **Field names are snake_case**; the exported JSON and TypeScript get camelCase
  automatically (`cost_multiplier` → `costMultiplier`).
- **`DisplayText`** turns `Quick_Ref_Access` into `Quick Ref Access`. Use plain
  `str` for internal identifiers that should stay as the game wrote them.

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
from idleonwikibot.models.world6 import JadeUpgrade
from idleonwikibot.repos.base import Repository


class JadeUpgradeRepo(Repository[JadeUpgrade]):
    sections = ("JadeUpg",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                upgrade = JadeUpgrade.from_row(row)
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

That is the whole thing. Use it:

```python
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world6 import JadeUpgradeRepo

version = Version("2.35")
upgrades = JadeUpgradeRepo.load(version)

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
from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, TitleText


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
    category = "Item"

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
class RecipeRepo(Repository[Recipe]):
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

    upgrades = JadeUpgradeRepo.load(Version("1.00", tmp_path))

    assert upgrades.require("Quick Ref Access").cost == 500
```

Then run the gate:

```bash
.venv/Scripts/python -m pytest
.venv/Scripts/python -m ruff check .
.venv/Scripts/python -m mypy
```

---

## Checklist

1. Find the section: `python -m idleonwikibot sections --version <v> --match <name>`
2. Model in `idleonwikibot/models/`, with `column()` for rows or aliases for keyed entries
3. Repository in `idleonwikibot/repos/`, with `sections` and `build()`
4. Dependencies as annotated attributes
5. A test with a fixture section
6. `pytest`, `ruff check .`, `mypy`
