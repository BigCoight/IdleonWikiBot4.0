# Task A112 — Render the missing logic functions, make re-derivation pure, fix update's reporting

**Absorbs tasks A111, A109 and A100** (decision 94, and the maintainer's rule that
bigger tasks cost less than many small ones). All three live in the pipeline —
`core/logic/`, `core/store/`, `core/cli/` — so one worker loads that context
once. Their briefs stay at `.claude/tasks/done/` and **each is read in full**:

- `111-the-functions-logic-never-renders.md`
- `109-the-invariant-99-did-not-reach.md`
- `100-a-run-says-what-it-actually-has.md`

Three parts, each with its own acceptance. **Do them in the order below** — the
first is an investigation and the other two are known fixes, so a worker who
starts with the fixes will not have the context the investigation needs.

---

## Part 1 — Render every logic function the bundle defines

The maintainer, 2026-09-07: *"try and render ALL logic functions, from anywhere
in the codebase"*. **Measured 2026-09-07 on 1.21, as the union of each
definition's span so nothing is counted twice:**

| kind | distinct | union of bodies |
| --- | ---: | ---: |
| `_event_*` | 462 | **11.27 MB** |
| `_customBlock_*` | 236 | 2.80 MB |
| `_customEvent_*` | 168 | 1.77 MB |
| **total** | **866** | **15.84 MB of a 24.4 MB bundle** |

**`logic/` renders 73 of the 866**, as 1,499 rules. So the goal is roughly
two-thirds of the whole bundle, and it will not be done in one pass. **Stage it,
and let each stage decide whether the next is worth starting.**

### Stage A — the 27 that are already the right shape

163 `_customBlock_` functions are unrendered, and **27 of them dispatch on a
string exactly as the 73 do**:

```
5sec 44 keys · dungeonKill 31 · GrowImgInstREAL 24 · CreateMonster 21
CastAttack2 20 · QuestStarted 19 · removeitems 17 · MonsterKill 15
QuestComplete 13 · AFKgains 11 · MiningChance 10 · GiveItem 9
```

Quest paths, drop paths, AFK rates. **Nothing new is needed to read them** —
which is why this stage comes first and why it is the one that says whether the
extractor generalises or was fitted to 73 particular functions.

**Answer why 73 and not 236 before adding anything.** Deliberate exclusion is a
reason worth writing down; never reached is a finding.

### Stage B — the 133 plain functions

`CritChance` is 1,741 characters with **zero** dispatch keys; `Companions` 344;
`DamageMultipliers` 851. The extractor finds *named branches inside a
dispatcher*, and a function with one body has no branches to name — so each is
**one rule, named by the function**. That is a mode the pipeline does not have.

It matters because **rendered rules call into these**: a reader following
`Companions(148 = Glowfish)` or `ArcadeBonus(55 = ...)` reaches a name with no
page behind it.

### Stage C — the events, and the one to be most careful with

`_event_*` is **462 definitions and 11.27 MB** — on its own, larger than
everything else in this part combined and nearly half the bundle. They are
defined as object properties (`_event_KILL:function(e,i,s){...}`), not as
`X = function`, so the locator does not see them at all today.

`_customEvent_*` is 168 and 1.77 MB, dispatched by name at runtime —
`shout("_customEvent_OwlStuffz")` — and Task A80 already read 467 code grants out
of them, so their content is known to be worth having.

**This is where the UI code lives**, and where the judgement is. `CreateDmgPixel`,
`CaptainStatDisplay`, `ClickNode` are reachable by the same machinery. Whether a
drawing call belongs in a document about the game's rules is the maintainer's
call, and the boundary is not clean: `setAnimation` is what tells us a building
is a shop, and `_event_KILL` is what grants an item. **Bring it as a question
with an example either way; do not decide it alone.**

### Acceptance for part 1

- **Why 73 and not 236**, answered from the code rather than guessed.
- **Stage A rendered**, with rules added against today's 1,499.
- **A verdict on B and C from having done A** — what each would take, and
  whether the extractor generalises or was fitted to the 73. That verdict is
  worth more than a half-finished stage B.
- **`Companions` and `ArcadeBonus` resolve to a page**, or a statement of what
  stage that needs.
- **The UI question put to the maintainer**, with an example either way.
- **`renderer:` measured** — more rules is more rendered text.

**Do not attempt all three stages in one pass.** The measurement above is the
argument for staging: 15.84 MB is not a task, it is a programme, and the useful
deliverable here is stage A plus an evidenced answer about the rest.

## Part 2 — Finish 99's invariant

**`manifest.json` is not reproducible across checkouts.** Two checkouts differ on
one field — the absolute path the bundle was read from — while all four artefacts
are otherwise byte-identical. **It has not bitten only because nothing compares
that field**, which is this project's recurring shape of defect. A path is also
the wrong thing to record: the archive is content-addressed and the hash is
already there.

**Two runs still do one capture's work twice.** 99 made the *entry* safe, not the
*work*. A terminal `changelog` and the app share no lock, so both extract, export
and decipher the same bundle — **198 s alone against 253 s side by side**, and
the second 124 MB is thrown away.

**Acceptance.** `manifest.json` byte-identical across checkouts, and 99's
standing test covering all four artefacts rather than three. What replaces
`source`, with the reason. One capture's work done once, and **a waiting run no
worse than a duplicate one** — 99 rejected a lock because the second run would
wait five minutes or refuse, and the app must still show progress. Timings again,
alone and beside.

---

## Part 3 — Fix update's exit code and the half-extracted skip

`update` **crashed after writing everything and exited 0.** It takes the first
page's parent for the tree root, so page one gives `changes/Arcade` and page two
raises; it needs a patch spanning two categories and 1.21 spanned eight. The root
is already computed at `store/update.py:248` and thrown away.

And `look_up` decides a build is present with `is_dir()`, so **a half-extracted
directory passes** and the test fails on missing data as though the data were
wrong — the opposite of what task A77's skip is for.

**Acceptance.** A patch spanning several categories reports its pages, exercised
on 1.21's 24 across 8. The root comes from the writer. A reporting failure does
not exit 0 silently, or does so deliberately with the reason recorded. A
half-extracted build skips and names what was missing. **A test of each shape** —
both bugs survived because no test had one.

**Do not** re-run the capture or touch the writer; 1.21's output is correct.
**Do not** remove the skip.

---

## Across all three

Tests, `ruff`, `mypy --strict` clean; test count has not fallen. Residue goes in
`.claude/tasks/<slug>.md` unnumbered, and say so in the report.
