# Task A35 — What a real save is worth

**Absorbs Task A36** (decision 94). Both turn on the same four files, need the
same loader, and would ask the maintainer the same questions. One worker, one
read-in.

**Order: A, then B, then C.** A is shared and small. B produces evidence. C is a
larger build than the expression evaluator was, and is the only route to a third
of the corpus that no check reaches.

| | Part | Buys |
| --- | --- | --- |
| **A** | the save loader | both halves; ~20 lines |
| **B** | naming slots from values | the **848** slots read but never written |
| **C** | running rules against real state | the **402** rules no check can evaluate |

---

## The saves

Four, in `idleon-efficiency`'s own fixtures:

```
Downloads/idleon-efficiency-main/idleon-efficiency-main/tests/fixtures/saves/
    latest.json                797 keys   11 characters
    live-game-2026-01-11.json  734 keys   10
    live-game-2025-10-26.json  732 keys   10
    live-game-2025-08-23.json  732 keys   10
```

**One account** — `Sludgadin` and nine or ten alts — snapshotted across five
months. That shape decides what they can prove:

| Signal | Available? |
| --- | --- |
| Change over time | **yes** — four snapshots, five months apart |
| Per-character vs account-wide | **yes** — 10–11 characters in each |
| A second account | **no** — every file is the same player |

Measured on `OptLacc`: **501 slots, 258 change between the oldest and newest,
243 never move.** That halves the problem before a name is guessed. The newest
save also carries **65 more keys** than the oldest, which is itself evidence:
a key that appears mid-window arrived with a feature.

---

# Part A — The loader

Read from a path **outside the repository**, taken as an argument, never
assumed and never committed. The saves carry the account's real usernames, and
`save.GetPlayersUsernames` is read by 25 rules.

Shared by B and C. Build it once.

**Not every container is flat.** `Tower` is not a list of levels, and a naive
slice through it returns nonsense — the architect did exactly that before
catching it. Establish each container's shape before indexing it.

**The keys are save keys, not engine attributes** — `OptLacc`, not
`OptionsListAccount`. The serialiser table `capture` already writes maps between
them; use it rather than guessing.

**Date each save against the archive.** The oldest predates most of the 49
captured builds, so a slot may have meant something else then. Four saves are
not interchangeable.

---

# Part B — Naming slots from values

## The ceiling this reopens

| | Slots |
| --- | ---: |
| Distinct slots seen | 2,268 |
| Written in the bundle | 1,420 |
| — proposed from what is written | 813 |
| — written only with constants | 623 |
| **Read but never written — no code can name these** | **848** |

Plus **34 ragged indexes** in `docs/unknown-indexes.md` that a repository needs
and nothing in the game names.

The 848 are the point: the game reads them, the server writes them, so no
amount of reading the bundle will ever say what they hold.

## Four signals, strongest first

1. **A list's length against a shipped table.** A slot holding 68 entries where
   `CustomLists.SpelunkUpg` has 68 is almost certainly indexed by spelunk
   upgrade. Strongest signal a save carries, and the one that speaks directly to
   `unknown-indexes.md`, which asks *what indexes a row*.
2. **Shape.** Always 0 or 1 is a flag; only rising is a counter; a string
   matching a known item id is an item reference. This mostly **refutes** — and
   refutation is worth more here than confirmation, being the half that cannot
   become a confident wrong name.
3. **Change across the four saves.** A slot that moves when the player does a
   known thing is that thing. 258 of `OptLacc`'s 501 move.
4. **Agreement across the account's characters.** Differs between them:
   per-character. Identical in all: account-wide. That distinction is currently
   guessed.

## The trap, before the work starts

**Four saves are one account.** A slot at 0 is not thereby a flag — it may be
content this player has not reached. Naming from that is exactly the
confidently-wrong failure decision 22 exists to stop, and it will look *more*
convincing than anything the code-reading method produced, because it has a real
number behind it.

**A value can refute a proposal on its own; it can support one only alongside
something the code already said.** Evidence kind `save` ranks below `rule` and
`function`, and a slot whose only evidence is a save value goes to the report,
not to a name.

## Deliverables

- A save-evidence pass in `tools/save_slots.py`: length correlation against the
  shipped sections, shape classification, change-over-time, per-character versus
  account-wide.
- **Refutations reported separately and first.**
- `docs/unknown-indexes.md` gains a length-correlation column where a save
  offers one.
- Nothing promoted to `confirmed`. That stays the maintainer's edit.

---

# Part C — Running rules against real state

## A save does not make the fidelity check stronger

`tools/against_bare_values.py` evaluates a rule from the page and from the
bundle under the *same* random values. Its power is **variety**: `a + b * c` and
`(a + b) * c` agree whenever `a` is 0, so it runs 30 environments from a spread.
A real save is **one** environment and a heavily zeroed one — every feature this
account has not reached reads 0, and 0 is exactly where a wrong operator hides.

So a save joins the 30 as a 31st at most, worth having only because real data
reaches combinations random draws do not: a divisor that is 0 in practice, a
list whose real length breaks a bound.

## What it does unlock

| | Rules |
| --- | ---: |
| Checked both ways, agreed | 668 |
| Disagreed | 0 |
| **Cannot be evaluated at all** | **402** |
| — the rule runs statements | 202 |
| — the page renders more than one statement | 155 |
| — a read spelled differently on each side | 43 |
| — the page parser has not been taught it | 2 |

The statement-running rules are unchecked because they **loop**, and a loop needs
a real bound. `for index in range(len(save.Compass[3]))` cannot run on a random
value: a made-up length walks slots that do not exist. **A save has the real
lists, so the loops terminate where the game's do.**

That is the coverage this buys — an interpreter over the page's statement
language (assignment, `if`/`elif`/`else`, `for … in range`, `break`, `return`)
and the same for the bundle's. A bigger build than the expression evaluator was.

## The oracle exists, and it is the game's own answers

The maintainer, 2026-08-29, pointing at `sludgadin.idleonefficiency.com` — the
same account whose saves these are. The page renders client-side and carries no
numbers in its HTML, but **the repository already on disk does**:

```
Downloads/idleon-efficiency-main/idleon-efficiency-main/tests/results/*.json
```

29 files, **431 extracted values**, each recording the call and its answer:

```json
"arcane_upgrade_45_bonus": {
  "expression": "idleon.callFunction(\"ArcaneType\", \"ArcaneUpgBonus\", 45, 0)",
  "result": 6,
  "description": "Arcane (tesseract) upgrade 45 bonus"
}
```

**These are not another tool's computations.** `idleon.callFunction` is the
game's own function, called on a live instance. So a disagreement means our rule
is wrong, or the extraction is stale — not that two implementations differ. That
is a genuinely stronger oracle than the in-game tooltips this brief asked for,
because it is machine-readable and carries the exact call.

Measured against our corpus:

| | |
| --- | ---: |
| Values with a parseable call | 364 across 42 functions |
| **Functions we have rules for** | **26 → 283 values checkable** |
| No rule for — `ArcadeBonus`, `Companions`, `MainframeBonus`, `StampBonusOfTypeX`, 12 more | 16 → 81 values |

The 81 are their own finding: either functions the decipherer never reached, or
ones we name differently. **Say which before assuming the first.**

### The pairing problem, which decides whether any of this works

`ArcaneUpgBonus(45, 0) = 6` is true **of one account at one moment**. To
reproduce it we must evaluate our rule against *that* save and *that* build:

- The results are stamped `2026-08-24`. Which of the four saves was live then?
  `latest.json` is the candidate and it is not proven — **check before pairing**.
- Which of the 49 archived builds was installed on that date? A rule from a
  different build may legitimately compute a different number.

**A mismatched pair produces a disagreement that means nothing**, and it will
look exactly like a defect. Establish the pairing first and state it; if it
cannot be established for a value, that value is not usable and should be
counted, not guessed at.

## And a cheaper check: does the answer look possible

`nan`, `inf`, a negative where the rule computes a bonus or a count, a
multiplier below zero, a magnitude no game value takes.

None of that proves a rule right. All of it finds rules wrong in a way no
comparison against the bundle can see, **because the bundle computes the same
nonsense** — a rule reading the wrong slot is faithful to the code and useless
on the page.

## Deliverables

- A statement interpreter for the page's language and one for the bundle's,
  sharing the existing evaluator.
- **Coverage reported honestly against the table above.** A rule that cannot be
  run is not a rule that agrees; the existing tool is careful about this and so
  must this one be.
- An absurdity sweep over the real saves, per rule.
- **The oracle comparison**: our rule evaluated against the paired save, against
  the game's recorded answer, for as many of the 283 as pair cleanly. Report
  agreements, disagreements, and values that could not be paired — separately.

---

## Answered by the saves arriving

| Was asked | Answer |
| --- | --- |
| How many saves, and can they be taken twice? | **Four**, five months apart |
| What form do they arrive in? | Raw cloud JSON, 732–797 keys |
| One account or several? | **One** — so no second-account coverage |

## Still open — ask these, with worked examples

- ~~Can observed in-game values be supplied?~~ **Answered 2026-08-29 and better
  than asked for**: 431 of the game's own `callFunction` answers already sit in
  `tests/results/`, 283 of them against functions we have rules for. Part C is
  now *"check answers against the game"*. What remains open is whether a
  **fresh** extraction against today's build is worth taking, which would remove
  the pairing problem entirely.
- **Does a save value ever promote a proposal on its own?** The brief says no.
  That is a recommendation, not a decision.
- **Do the 493 constant-written flags get a save column at all,** or is "0 for
  this account" too weak to print beside real evidence?
- **How much of the statement language is worth interpreting?** `break` and
  `return` are cheap; the 40 `for (` loops the range idiom could not read are
  not. Stopping at what converts cleanly may be right.
- **Should the absurdity sweep run in the suite?** It depends on a file outside
  the repository, so probably a tool — but that is the maintainer's call.

## If you need more

Decisions 22 and 24 for why a wrong name costs more than none; 76b and 76c for
the ceiling and the reference project; `docs/save-slots.md` and
`docs/unknown-indexes.md` for the current counts.

---

## What landed, and where the brief was wrong

**Status: done, 2026-08-29.** The decisions are in
`context/decisions/identification.md` under "Task A35's decisions"; the
measurements are in `context/state/findings.md`.

**Done.** `outside_data/` holds the four saves and the 431 recorded answers,
committed on the maintainer's decision. `save/state.py` reads a save through the
game's own key table and `save/dating.py` ties one to a build. `save/evidence.py`
and `tools/save_slots.py` produce **148 refutations, printed first**.
`tools/statements.py`, `statement_page.py` and `statement_bundle.py` take the
value check from **668 rules to 865**, all agreeing. `tools/oracle.py` gets **87
agreements with the game's own answers**; `tools/absurdity.py` judges 1,661
answers and flags 2. Nothing is promoted to `confirmed`.

**Seven questions were put to the maintainer and answered**, and one of them was
theirs rather than the brief's: *make our own oracle*. Task A38 carries it.

**Six things the brief had wrong, all measured rather than argued.**

1. **The pairing problem is solvable and is solved.** The brief said to check
   before pairing and to count what could not be paired. Both halves state it:
   a build names the `GameVERSION` it will start against, a save carries the one
   its server was serving. `latest.json` pairs to three builds that differ in
   **2 of 1,070 rules**, and those two are named and excluded.
2. **A real save does not buy the statement coverage.** The brief: *"a made-up
   length walks slots that do not exist"*. Measured, 868 rules run with a small
   drawn `len()` and **865** with the real save. A bound only has to be small to
   terminate. A save is for the values being real, which is what the absurdity
   sweep and the oracle need and this comparison does not.
3. **283 values were not checkable; 224 were, and 89 actually compared.** The
   brief counted at function level, so `Bubbastuff.BubbaRoG_Bonuses` and
   `SushiStuff.RoG_BonusQTY` -- functions we have, branches we do not -- were
   counted in.
4. **The 129 unmatched values are functions the decipherer never reached, not
   ones we name differently.** The brief said to say which before assuming.
   They are `_customBlock_` functions with no string key to dispatch on: the
   bundle defines **236** and the corpus covers **57**.
5. **Signal 4 was already answered by the game.** The brief calls per-character
   against account-wide "currently guessed". `_savekeys.json` states it: 118
   literal keys, 52 per-character prefixes, 5 member-expanded.
6. **The length correlation speaks to `unknown-indexes.md` far more weakly than
   the brief hoped.** 96 save slots hold a list, 78 match some shipped section's
   size, and 6 share a word with one. On the shipped side it fills 3 rows of 46.

**Also found, and not this task's subject.** `docs/unknown-indexes.md` was 12
rows stale in the tree -- the same count comes out at 1.19 and at 1.20b, so it
predates the shared-index rows rather than reflecting a change in the game. And
two tools took `sorted(glob)[-1]` as the newest save, which puts `latest.json`
first and picked one seven months old.

**Deliberately not done.** The live oracle -- attaching to the running client
over the Chrome DevTools Protocol -- is specified as Task A38 and not built:
it cannot be run, and therefore cannot be verified, without the maintainer
launching the game under a debugging port. The maintainer's answer was *both,
offline first*; the offline half is here and the live half is a brief.
