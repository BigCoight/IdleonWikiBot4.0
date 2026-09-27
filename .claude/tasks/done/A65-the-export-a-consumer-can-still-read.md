# Task A65 — The export a consumer can still read

**Absorbs Task A64 under decision 94.** 64 built the comparison and pointed it at
the wrong 3.0: its `reports/typescript-against-3.0.md` says **202 models**, which
is `../IdleonWikiBot3.0` — eighteen months stale — and the report **does not
record which checkout it read**, so nothing in it says it is wrong. Every
difference it lists is part 3.0 getting newer and part a real divergence, mixed,
with no way to tell them apart.

**Its work is kept, not redone.** It is **committed on
`task-64-typescript-against-3-0` as `d4836dd`** — `core/tools/port/ts_changelog.py`,
`tests/test_ts_changelog.py`, a row in `reports/README.md`, and the report
itself. Six tests pass; ruff and mypy are clean. It is **not merged to main**, so
start from that branch. The tool is the right tool; it is pointed at the wrong
tree and does not stamp its source. Carry it forward: re-point it at `../IdleonWikiBot3.0-master`, make it record
which checkout and which date it read, and regenerate.

The TypeScript export has one real reader outside this project.
[IdleonEfficiency](https://github.com/Sludging/idleon-efficiency) vendors 3.0's
generated `model/`, `enum/` and `data/` verbatim under `data/domain/` and builds
a site on them. A copy of it sits at `../idleon-efficiency-main`.

Our export renames most fields, and **the renames are not the problem** — the
maintainer's call, made with the diff in front of them: a rename is mechanical,
a consumer codemods it once. The problem is the 78 fields that **keep their name
and change what they mean**, which no compiler and no test on either side will
catch, and the 44 repositories they read that we do not emit at all.

**Everything below was measured against `../idleon-efficiency-main/data/domain`
on our 1.20d export. Re-take it; do not trust it.**

## The vintage trap, first, because it invalidates work

There are two 3.0 checkouts and **they are a year and a half apart**:

| | models | repos | newest file |
| --- | ---: | ---: | --- |
| `../IdleonWikiBot3.0` | 202 | 114 | 2025-04-02 |
| `../IdleonWikiBot3.0-master` | 255 | 159 | 2026-08-23 |
| IdleonEfficiency's vendored copy | 257 | 161 | — |

**`IdleonWikiBot3.0-master` is the baseline.** The older checkout reports
differences that are only 3.0 getting newer. `reports/typescript-against-3.0.md`
(Task A64, unmerged) was generated against the older one and says 202 where it
should say 255 — fixing that is part of this task if 64 has not already.

## What is wrong, with numbers

| | |
| --- | ---: |
| repositories both sides emit | 117 |
| repositories only we emit | 51 |
| **repositories only they emit** | **44** |
| fields renamed, values intact — *leave these alone* | 131 |
| **fields that keep the name and change value** | **78** |
| fields of theirs with no counterpart in our rows | 103 |
| value matches too repetitive to trust | 29 |
| interface names their code imports that we have no file for | 46 |
| columns where 3.0 had a name and we emit `xN` | 15 |

Two of those numbers are soft and the brief says so rather than pretending
otherwise. The **29** are candidate renames rejected because the column carried
fewer than four distinct values — `x1 -> x3` across a column of zeroes matches
by coincidence, not by identity (decision 24). Some real renames are hiding in
there, which means some of the **103** are renames misfiled as losses. Separating
them is work this task has to do, not a number to inherit.

## Already decided

From a question round with the maintainer, with the diff on screen. These are
answers, not suggestions:

- **Renames stay.** All 131. Do not revert one.
- **Our scalar types stay** — numbers stay numbers where we made them numbers.
  **One exception:** `CritterRepo.baseShinyRate` must export as a **fraction**
  (`0.05`), not a percentage (`5`). That is a unit change, not a type change,
  and it makes a consumer's arithmetic silently 100x wrong.
- **Our enums stay.** `"FishSmall"` rather than `"PoolTypeEnum.FishSmall"`. The
  maintainer wants more of them, not fewer.
- **Text gets a type that carries both forms** — a raw string and a formatted
  string, with the default use giving the formatted one, and **that logic
  exported to TypeScript** so a consumer gets the same behaviour we have.
- **3.0's structures come back.** Colosseum waves, NPC quests keyed by name, and
  per-kind component types. The reason is below and it is not nostalgia.
- **The 44 missing repositories are in scope.**
- **A permanent guard ships with it**: the comparison as a report, and a test
  that fails when a shared field's values diverge without a declared rename.

## Why the structures were separate, which is the point of this task

3.0's components are seven pydantic classes over one base, and each one **renders
itself** — `definitions/component/MealComponent.py`:

```python
def __str__(self) -> str:
    name = MealRepo.getList(int(self.mealNo)).name
    return f"{self.quantity}x" + "{{Icons"f"|{name}|text={name}""}}"
```

Each kind resolves its id **against a different repository** to produce wiki
text. `ComponentFactory.getComponent` picks the class from the game's name.

We collapsed that into one `models/common/component.py` with a `ComponentKind`
discriminator, and the docstring there argues the case: one model with a `kind`
rather than seven near-identical ones, plus `leaf` and `match_on` so a changelog
reads `5x Copper Ore` on one line and matches components by reference rather
than position.

**Both of those arguments are good, and they are about different things.** The
information survived our collapse; the *behaviour* did not. Our `Component.render`
emits `Meal 0` because it knows which table but never looks in it. 3.0 emitted
`{{Icons|Blood Marrow|text=Blood Marrow}}`.

**So the first question this task asks is not "seven models or one".** It is
whether a `render` that resolves through the right repository satisfies the
requirement, and what that costs `leaf`/`match_on` and the changelog. Bring the
answer to the maintainer with both options costed. Do not split the model on the
strength of this brief alone, and do not keep it collapsed on the strength of
its own docstring.

## The phases

### 1. The measurement, before anything is changed

A value-based comparison: parse both exports' rows, **join them by the key each
row is declared with** — `new ItemBase("Copper", ...)` names its row and the two
exports need not order them alike; pairing by position where the orders differ
reports every field of every row as changed. Then match fields by the values
they carry, not by their names.

That distinguishes the three cases that matter and nothing else does: **renamed**
(values reappear under a new name), **changed** (name survives, values do not),
**gone** (values are nowhere). A scratch implementation exists and is described
in the report section below; treat it as a sketch that got the numbers above,
not as code to keep.

Reject a match on a column with too few distinct values, and **say how many you
rejected**. That number is the honest edge of the measurement.

### 2. The 117 shared repositories made faithful

Every one of the 78, accounted for one at a time. The kinds found:

- **Structure.** `ColosseumRepo.waves` is `[{enemies: [{enemy, qty}]}]` on their
  side and `[[{monster, quantity}]]` on ours. `NpcRepo.quests` is a `Record`
  keyed by quest name and ours is an array — every lookup of theirs is by name,
  so an array forces a `find()` at each site. Components as above.
- **Content loss.** `BuildingRepo.bonus` is `""` in **all 27 of our rows** and
  populated in all 27 of theirs; the text was folded into `description`. This is
  a defect, not a style, and it is the model for what to look for.
- **Units.** `baseShinyRate`. **Do not fix only the one that was found** — go
  looking for other fields whose values scale by a round factor.

The **15 labels** land here too: 3.0 named columns we emit as `xN`
(`colMap`→`x3`, `infoX`→`x5`, `infoY`→`x6`, `bronzeNode`→`x7`, `goldNode`→`x9`,
`bronzeX`→`x10`, `goldX`→`x12`, `bronzeScore`→`reward1`, `goldScore`→`reward3`).
Adopt the names where 3.0's is right. Anything still unlabelled after this goes
to `reports/questions-for-the-developer.md` **named with its section**, not left
as `x5`.

### 3. A string that carries both forms

The new text type: raw and formatted, default reads formatted, and the logic
crosses into TypeScript so a consumer gets the same default. This is where the
text differences go — `"{%_EXP_if_below_Lv_50"` against `"{% EXP if below Lv 50"`,
`"Galaxy_UI"` against `"Galaxy UI"`.

**Two of the text differences are not formatting and must not be swept in.**
`SigilRepo.name` is `"Big Muscle"` theirs and `"BIG MUSCLE"` ours;
`UpgradeVaultRepo.name` is `"Natural Talent 製 (Tap for Info)"` theirs and
`"Natural Talent"` ours. Those look like a **different source field**, not a
formatting pass over the same one. Find where each is read from before deciding
which is right.

### 4. The 44 repositories we do not emit

`ConstellationsRepo`, `StarSignsRepo`, `AmplifierStoneRepo`, `MonumentRepo`,
`StudyRepo`, `HoleJarRepo`, `VoteBonusRepo`, six `Dung*`, five `Spelunking*`,
and the rest. `repos/registry.py` discovers repositories, so a repository added
correctly is changelogged for free.

**Check each against `IdleonWikiBot3.0-master` before building it.** Some will
be things we already emit under another name and belong in the rename map
instead; the 51 repositories only we emit are where those would be hiding.

## Acceptance

- **The comparison is a tool in the tree, not a scratch file**, under
  `core/tools/port/`, with a row in `reports/README.md`.
- **A test fails** when a shared field's values diverge from 3.0-master without
  a declared rename. A rename is declared somewhere a person can read.
- **All 78 accounted for**, one at a time: which repository, which field, what
  changed, and either the fix or a stated reason ours is right. A value that
  changed for a reason nobody can state is a value to put back.
- **The 103 re-sorted** into renames and real losses, with the rejected-match
  count stated.
- `BuildingRepo.bonus` populated in all 27 rows; `baseShinyRate` a fraction.
- **The 44 built or accounted for**, each one either emitted, matched to
  something we already emit, or named with why not.
- The raw/formatted text type reaches TypeScript, and a consumer reading the
  field without asking for a form gets the formatted one.
- `reports/typescript-against-3.0.md` regenerated **against 3.0-master**, and
  **the report states which checkout and which date it read.** 64's did not, which
  is why a wrong report looked like a right one.
- **Task A64's uncommitted work is on its branch and none of it was lost** — say
  what was carried forward and what was replaced.
- Anything still `xN` is in `reports/questions-for-the-developer.md` with its
  section.
- `format:` and `renderer:` measured, not judged. `format:` will be true.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`../idleon-efficiency-main` — the consumer, and `data/domain/` is the vendored
3.0 export it reads. `../IdleonWikiBot3.0-master/definitions/component/` for the
seven classes and `ComponentFactory`; `definitions/master/IdleonModel.py` for
`ModelConverter`, which is how 3.0 generates its TypeScript from pydantic and is
worth reading before changing how we generate ours.
`idleonwikibot/models/common/component.py` for our collapse of it and the
docstring arguing for it. `idleonwikibot/core/tools/port/` for where the tool
goes. Task A64's `ts_changelog.py`, if it has merged, for the name-based
comparison this one supersedes.
