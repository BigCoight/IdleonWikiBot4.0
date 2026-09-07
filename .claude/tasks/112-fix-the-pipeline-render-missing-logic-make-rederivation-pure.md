# Task 112 — Render the missing logic functions, make re-derivation pure, fix update's reporting

**Absorbs tasks 111, 109 and 100** (decision 94, and the maintainer's rule that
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

## Part 1 — Render the 27 missing dispatch functions

The bundle holds **236** `_customBlock_` functions. `logic/` renders **73**, as
1,499 rules. Of the 163 missing, **27 are the same dispatch shape the extractor
already handles**, 361,644 chars:

```
5sec 44 keys · dungeonKill 31 · GrowImgInstREAL 24 · CreateMonster 21
CastAttack2 20 · QuestStarted 19 · removeitems 17 · MonsterKill 15
QuestComplete 13 · AFKgains 11 · MiningChance 10 · GiveItem 9
```

Quest paths, drop paths, AFK rates. **None of it UI.** And rendered rules call
into unrendered ones, so a reader following `Companions(148 = Glowfish)` reaches
a name with no page behind it.

**Answer why 73 and not 236 before adding anything.** If the rest were excluded
deliberately, that reason is worth writing down; if they were never reached,
that is the finding.

**Out of scope, and named so it stays out:** the 133 plain functions (`CritChance`
has *zero* dispatch keys) need a different mode, not a wider net. The UI subset —
`CreateDmgPixel`, `CaptainStatDisplay`, `ClickNode` — is a judgement for the
maintainer, not a gap: **bring it as a question with an example either way.**

**Acceptance.** Why 73 and not 236, answered from the code. The 27 rendered, or
those that should be, with rules added against today's 1,499. `Companions` and
`ArcadeBonus` resolve to a page. A verdict on the 133. `renderer:` measured.

---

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
wrong — the opposite of what task 77's skip is for.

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
