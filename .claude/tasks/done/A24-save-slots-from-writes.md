# Task A24 — Infer the save slots from what the game writes into them

**Status: done, 2026-08-27.** What the brief got right, what it got wrong, and
what the question round settled are recorded at the foot of this file. The
decisions are in `context/decisions/identification.md` under "Task A24's
decisions"; the measurements are in `context/state/findings.md`.

**This reopens decision 76, deliberately.** That decision closed
the numbered save slots as a dead end on 2026-08-25, and it was right on the
evidence it had. Two things changed.

**The premise changed.** The fallback was always "ask the developer" — decision
67, and the whole question list. The maintainer, 2026-08-27: *the developer has
no documentation on it.* So there is no answer waiting to be asked for, and
inference is the only route left rather than the lazy one.

**And its stated route was mis-measured.** Decision 76 said *"naming these needs
the game's writes"* and left it there. Measured now:

| Where | Indexed writes |
| --- | ---: |
| The deciphered rules corpus | **22**, across 2 containers |
| The bundle itself | **8,138**, across **949 distinct slots** |

The rules corpus holds *formulas*, which read. The writes are in game-loop and UI
code the decipherer never covered. Anyone starting from decision 76's sentence
would have looked at the 22, found nothing, and closed it again.

## What can be inferred, and from what

There is **no save file** — the save is in the cloud and nothing local holds a
sample — so real values are not available. Everything below is read off the code.

Write sites, by container, on the current build:

| Container | Distinct indices written |
| --- | ---: |
| `NodeLength`, `NodeX`, `NodeY` | ~1,685 sites each |
| `OptionsListAccount` | **471 indices** |
| `OptionsList` | 22 indices, 638 writes on `[6]` alone |
| `Platforms`, `NONdummies`, `GemItemsPurchased`, `Gaming`, `Divinity` | smaller |

Five kinds of evidence, strongest first. A proposal states which it rests on:

1. **What is written.** `OptionsList[5] = …MinigameHiscores[0]` says the slot
   holds a minigame hiscore. This is the strongest and it is the reason this task
   exists.
2. **The shape of the write.** `OptionsList[1] = asNumber(OptionsList[1]) + 1` is
   a counter, whatever it counts. A slot only ever set to `0` or `1` is a flag.
3. **The enclosing function's name.** The bundle's function names survive
   minification and are meaningful.
4. **Slots written together** in one function are usually one feature.
5. **Reads beside something named** — the existing analysis, now as corroboration
   rather than the main line.

## Use the parser, not a regular expression

A regex over minified JavaScript returns `'3)'` and `'0)}}else this._GeneralINFO[88]=0'`
— fragments cut through the middle of expressions, which is the same failure this
project has now hit three times in a different costume.

`extract/` already parses the whole bundle with tree-sitter. Extend that: find
assignment nodes whose target is an indexed `getGameAttribute`, and take the
right-hand side as a **node**, with its enclosing function.

## Propose. Do not bind.

Decision 22 governs and has not moved: a confidently wrong *good-looking* name is
worse than no name, because `OptionsListAccount[42]` admits it is unidentified
and `dailyResetHour` does not. Decision 24 too — no proposal from a size or shape
coincidence alone.

So the shape is the established loop: a tool writes ranked proposals with their
evidence to `docs/`, the maintainer confirms into `overrides/`, and the next
round has better ground. Twenty a round; a short round is the right outcome when
the evidence runs out.

**Report the ceiling.** Say how many of the 949 slots got a proposal, how many
were written only with constants and are therefore unnameable this way, and how
many are read but never written — that last group is the one this method cannot
touch at all, and it is the honest limit.

## A second opinion exists: `idleon-efficiency`

`C:\Users\AJZul\Downloads\idleon-efficiency-main` is a working site that reads
the cloud save. Measured with a crude first pass, it carries **170 named
(save key, index) bindings across 28 keys** -- and the real number is higher,
because that pass only caught one of its idioms.

It is machine-extractable. The pattern is a local bound to a save key, then
indexed into a **named field**:

```ts
const optionList = data.get("OptLacc") as number[];
emperor.emperorKills      = optionList?.[369] || 0;
emperor.maxEmperorAttempts = optionList?.[382] || 0;
```

The field name is the index's meaning. Harvest it, and expect other idioms.

### The save keys are not the engine's attribute names

**`OptLacc` is `OptionsListAccount`.** The cloud save uses short keys; the engine
uses long ones, and both appear in that project -- its parser reads `OptLacc`
while its copies of the game's own code read `getGameAttribute("OptionsListAccount")`.
It reads **160 distinct save keys**.

That mapping is a deliverable in its own right, and this project does not have
it. Work it out and write it down; several of the 949 slots are the same slot
under two names.

### Corroboration, never a source

**Their names can be wrong too.** They are one team's inference from the same
bundle, with no documentation either. So:

- Where a write-inference **agrees** with their name, that is two independent
  routes to the same answer -- the strongest evidence this task can produce.
- Where it **disagrees**, that is a finding worth reporting, not a tie to break
  by preferring theirs.
- A name taken only from them, with no supporting write, is still a proposal and
  still needs confirming. It does not get promoted for having a source.

**Record where each name came from.** The override files already demand evidence;
"seen in idleon-efficiency at `OptLacc[369]`" is evidence of a particular kind
and must be labelled as that rather than blended with a write-inference.

### It does not help the shipped-section indices

Their `Holes` and `Spelunk` are **player state** -- `Holes[1] = level`,
`[2] = currentExp`, `[3] = opals`. Our `HolesInfo` and `Spelunky` are **shipped
tables of bonus definitions**. Same-ish name, different thing, which is precisely
the confusion decision 76 closed on. **The three deferred off-by-ones are not
answered by this project and must not be touched with it.**

### Permission is granted; use it

Its author gave the maintainer express permission, and was also a maintainer of
WikiBot 3.0. **Harvest the atlas.** Attribute each name to it in the override
file -- the evidence trail demands a source anyway, and this is a source.

**Permission settles what you may copy, not whether a name is right.** The
corroboration rule above is unchanged. What it does change is weight: a 3.0
maintainer has read this data professionally, so a name of theirs is a
well-informed inference, not a stranger's guess -- and still not documentation.

**The agreement is genuinely independent, which was checked rather than assumed.**
3.0 never named a save index; its only `getGameAttribute` is a regular expression
for stripping type casts. So nothing this project holds shares an origin with
their atlas, and where a write-inference and their name agree, that is two real
routes to one answer.

## Verification

- The extraction is AST-based; no proposal rests on a text slice.
- Every proposal shows the write it came from and names its evidence kind.
- Nothing reaches `overrides/` unconfirmed.
- The counts reconcile: slots written, slots proposed, slots unnameable, and
  slots read but never written.
- The agreement rate with `idleon-efficiency` is reported: how many of its named
  indices the write-inference reaches independently, how many it contradicts, and
  how many it cannot speak to. That number is the honest measure of this method.
- `OptionsList[5]` and `OptionsList[1]` come out as a hiscore and a counter, or
  the report says why not — they are the two this brief claims are legible.
- Tests, ruff, mypy clean.

## Do not

- Re-derive decision 76 as a fresh finding. It was correct and is being reopened
  on stated grounds; amend it rather than contradicting it silently.
- Name a slot from its container's shipped namesake. `save.Research[12]` is the
  player's research levels, not row 12 of the shipped `Research` table — that
  route produced confident wrong labels 13 times in 14 and is why 76 was closed.
- Widen this into the containers that are never written. Report them and stop.

## If you need more

Decisions 22, 24, 65, 67 and 76 in `context/decisions/identification.md` and
`foundations.md`; `docs/architecture.md` for what the earlier attempt measured;
`extract/` for the parser this rests on.


## What landed, and where the brief was wrong

**Done.** `extract/writes.py` and `extract/save_keys.py` parse the writes and the
save-key table; `extract/save_key_pass.py` makes the latter a section;
`tools/save_slots.py` and `tools/save_slot_report.py` rank the evidence into
`docs/save-slots.md`; `overrides/save_indexes.toml` holds 135 hand-transcribed
names, all `proposed`; `logic/annotate.py` prints the confirmed ones, of which
there are none yet.

**Four questions were put to the maintainer and answered.**

- *A TypeScript parser for the harvest?* **No -- harvest by hand.** 759 of
  `idleon-efficiency`'s 774 `.ts`/`.tsx` files fail under our JavaScript grammar,
  so the choice was a new dependency or a person, and the maintainer chose the
  person.
- *Where does the save-key map live?* **A new extracted section, `_savekeys.json`.**
- *Proposal-side only, or annotate too?* **Annotate too.** Built; inert until a
  name is confirmed.
- *Round size?* **No cap.** 595 proposals, grouped by evidence kind.

**Three things the brief had wrong, all measured rather than argued.**

1. **The save-key mapping does not have to come from `idleon-efficiency`. The
   game ships it.** `addSaveEntryList("OptLacc", getGameAttribute("OptionsListAccount"))`,
   199 calls, 175 entries. The brief called the mapping "a deliverable in its own
   right" and pointed at the wrong source for it.
2. **That project reads 156 `data.get` keys, not 160 save keys. Only 69 are save
   keys**; the rest are its own domain-model names. And only five of the 69 carry
   numeric-index bindings worth harvesting, which is why 135 entries came out
   rather than the estimated 170 across 28 keys.
3. **8,077 literal-index writes, not 8,138.** The larger figure counts writes
   whose index is computed at run time, which name nothing.

**The brief's two named slots both came out.** `OptionsList[5]` is a minigame
hiscore, written from `FamilyValuesMap.MinigameHiscores`. `OptionsList[1]` is a
counter -- and getting it to say so needed counter-shape to outrank a
value-write, because it is *also* seeded from `OptionsListAccount[0] - 1`.

**Deliberately not done.** The three deferred off-by-ones were not touched.
Containers that are never written were reported and left. No proposal was
promoted to `confirmed`; that is the maintainer's edit and the loop's next turn.
