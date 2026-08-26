# Task 19 — Output a human can read

**Status: ready.** Three phases, one idea: everything this project emits is
currently shaped for the machine that wrote it. Phase 1 is small and independent;
phases 2 and 3 share a renderer and should land together.

## Phase 1 — the 80 unnamed columns go to the developer

Measured on 1.20a at 4.6.3, unchanged by Task 18's naming work: **23
repositories carry 80 placeholder field names** — `x0`, `x1`, … `x12`. Nobody
here knows what those columns hold; the developer does.

| | Fields |
| --- | ---: |
| `TitanRepo`, `CoralReefUpgradeRepo` | 12 each |
| `SigilRepo` | 6 |
| `CompanionRepo` | 5 |
| `FeatherRepo`, `GamingUpgradeRepo`, `ResearchGridBonusRepo` | 4 each |
| 16 more | 1–3 each |

Sweep the models rather than trusting that table — it is one probe on one build.

### Name the table the way the developer would, not the way we do

The maintainer asked for the repository name. **It cannot go in that document,
and this is not a style preference:** `tools/questions.py` carries `[A-Z]\w*Repo`
in its forbidden list, and `check_vocabulary` **raises rather than writes** a
document containing one. Decision 67 settled that the file must be answerable by
someone who has never heard of this project.

**The game's own word is better anyway.** Every repository declares its sections
— `CardRepo` reads `CardStuff`, `ArcadeBonusRepo` reads `ArcadeShopInfo` — so the
question becomes *"in CardStuff, what are columns 4 and 5?"*, which the developer
answers with no translation step. Use the section name and the column position.

The repository name goes in `docs/questions-internal.md`, which exists for
exactly this and already shares the analysis pass.

**Show the values.** A column holding `5, 12, 3` and one holding `"+{% Damage"`
are different questions. Include a sample from a few rows, the way the
ragged-index section already does.

## Phase 2 — the changelog reads like the wiki's

The maintainer's reference is `idleon.wiki/wiki/Changelog/1.19/Items`: **tables,
indents, and a row per thing changed** rather than a wall of field diffs.

3.0 did this with a per-model declaration, and it is worth reading before
designing: `IdleonWikiBot3.0-master/definitions/master/IdleonModel.py` gives every
model `intToWiki()` (which fields render, and under what wiki name), `writeWiki()`,
`sortKey()` (how a changelog orders them) and `compareKey()` (what identifies a
row across builds). The changelog was readable because each model said how to
render *itself*.

4.0 has none of that: `diff/data.py` compares generically and prints field paths.
So the shape of the work is a rendering declaration on the models, and a renderer
that groups by repository, sorts by the model's own key, and indents changed
fields under the row they belong to.

**Do not put wiki markup in the model.** 3.0's `writeWiki` returned `|key=value`
strings, which welds the model to one output format. Declare *what* renders and
let a renderer decide *how* — the app's HTML changelog and the markdown page
both need this, and only one of them wants pipes.

Ask before inventing a second declaration if `intToWiki`'s job is already covered
by something 4.0 has.

## Phase 3 — the logic diff says what changed, not how the text differs

Today:

```
CHANGED rules (37)
    ArbitraryCode.CrystalSpawn
        added    + (Companions(171 = Armadillo) + CardBonus(14 = + { % Crystal Mob Spawn Chance))
        removed  * (1 + CardBonus(14 = + { % Crystal Mob Spawn Chance) / 100)
```

Wanted:

```
    ArbitraryCode.CrystalSpawn
        Added    Companion 171 (Armadillo) as an additive bonus
        Removed  Card bonus 14 (Crystal Mob Spawn Chance), which was multiplicative
```

Three things have to be read out of the fragment, and each is already present in
it: the **leading operator** (`+` additive, `*` multiplicative), the **reference**
(`Companions(171 = …)`, `CardBonus(14 = …)`), and the **annotation** the
annotator already resolved. The renderer is turning structure it already has into
a sentence — it is not re-parsing the game.

**Where it cannot, it must say so rather than guess.** A fragment that is not a
single recognisable term keeps today's raw form, and the count of those is
reported. A prose line that quietly drops half an expression is worse than the
expression.

Effects with `{` in them (`+ { % Crystal Mob Spawn Chance`) are the game's own
placeholder syntax. Tidy the presentation; do not reword the game's text.

## Verification

- Phase 1: every placeholder column appears as a question naming its **section**
  and column with sample values, and `check_vocabulary` passes on the rendered
  public text — that check is the acceptance criterion, not a formality.
- Phase 2: a real 1.19 → 1.20a changelog, read end to end, is followable without
  knowing the field names. Both the markdown page and the app's view use the one
  declaration.
- Phase 3: the `CrystalSpawn` example above renders as prose; fragments that
  cannot be read are counted and shown raw.
- Tests, ruff, mypy clean.

## Do not

- Put wiki markup, or any output format, inside a model.
- Reword the game's own effect text.
- Let a prose line assert more than the fragment supports.

## If you need more

`context/state/logic.md` for what the annotator resolves; decisions 28 and 40 for
what a report is for; `IdleonWikiBot3.0-master/definitions/master/IdleonModel.py`
for the mechanism that made 3.0's changelogs readable.
