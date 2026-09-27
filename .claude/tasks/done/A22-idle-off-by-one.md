# Task A22 — Three fixes: the idle frame, and two changelogs that hide the change

**Done 2026-08-27.** Decisions 161-167. What was built and measured is in
`context/state/assets.md` and `context/state/logic.md`; the answers the
maintainer gave are recorded below against the questions they settle.

**Absorbs Task A23** (decision 94), and carries a third part added 2026-08-27.
Part A is a sprite off-by-one and is unrelated to the rest; parts B and C are both
the changelog failing to carry the change it announces. Merged for read-in
economy: measured, two spawns cost ~66,700 tokens against ~42,000 for one,
because five files totalling 55,000 characters would otherwise be read twice.

**All three are independent.** Any order, each green as its own commit. If one
gets stuck the others still ship. B and C share a renderer, so doing them
together is natural.

---

# Part A — The idle animations carry a frame that is not theirs

The maintainer reported jitter. Measured against the hand-tuned tool at
`D:\Projects\GIT\IdleonSprite`, whose output has been in use and is the
reference: **all 114 comparable idle animations differ**, in two populations.

| Difference, ours minus reference | Monsters |
| --- | ---: |
| **+1 frame** | **94** |
| ours is 1 frame, reference is 5–10 | **18** |
| other (one −1, one +2) | 2 |

## The cause is one line, and it explains both

`sprites/animate.py`:

```python
walking = max(0, min(moving_frame + 1, total))
```

justified in its own docstring as *"`movingFrame` is the last frame of the idle
animation, so walking starts at the one after it"*, with `deathFrame` treated as a
first frame — an asymmetry attributed to the game.

**The asymmetry is not real.** `MovingFrame` is a **count of idle frames**, the
same kind of number as `DeathFrame`. The `+ 1` puts the first walking frame at
the end of every idle, and a walk frame at the end of a loop is exactly the
jitter reported.

**The 18 prove it.** Every one has `MovingFrame == 0`, so `frames[:0 + 1]` is a
single static frame while the reference has a real 5–10 frame animation. With the
`+ 1` gone, `frames[:0]` is empty — precisely what this module's own docstring
says should happen: *"`MovingFrame` is 0 for a monster that does not stand still …
then there is no idle animation and the walk is the whole first stretch."* **The
code never implemented the behaviour it documents.**

## Do not fix it by matching frame counts

Two independent signals agree — the reference tool and the maintainer's eye — but
neither is proof, and a change tuned until two numbers match is how the next
off-by-one arrives. Task A18 already corrected this boundary once, in the other
direction, on a measurement that looked convincing.

**Verify by looking.** Open an idle GIF from each population before and after.
The last frame of a wrong idle is visibly a walk pose. Counts are corroboration
afterwards, not the test.

Watch for: **the walk boundary moves with it**, so re-check the walks too — Task
18 fixed *"the walk started a frame early"* by moving this same line, and both
cannot have been right. `DeathFrame` is untouched; do not symmetrise it on
principle. The two odd ones out are unexplained by this — name them and say
whether they resolve. The reference has no entry for many monsters, so 114 is
what can be compared, not the whole set.

---

# Part B — A whole rule shown as one 1,800-character line still hides the change

Task A21's whole-rule fallback is right and stopped the renderer printing
`* (1 +)` as a finding. This is the half it could not have known until the output
was read.

## Measured on `ArbitraryCode.KillPerKill`, 1.19 → 1.20

| | |
| --- | ---: |
| Characters the reader is shown | **3,580** |
| Characters that actually changed | **80** |

Two diff lines, 1,750 and 1,830 characters, unwrapped. The change is one factor
inserted in two places:

```
* (1 + RoyalG("StatueBon", 2, 0) / 100)
```

**And the character diff misaligns.** Asked what differs, it answers
`') * (1 + RoyalG("StatueBon", 2, 0) / 100'` and
`'RoyalG("StatueBon", 2, 0) / 100) * (1 + '` — two fragments, neither a valid
expression. The same cut-through-the-middle that produced `* (1 +)`, one level
down. Showing the rule whole stopped the renderer lying; it did not make the
change findable.

## The fix is the maintainer's own rule, one level down

*One mathematical object per line.* Task A21 applied it to the bullets; apply it
to the rule body, so the ordinary line diff isolates the change:

```diff
    * (1 + Companions(14 = Rift Jocund))
+   * (1 + RoyalG("StatueBon", 2, 0) / 100)
    * (1 + 0.2 * Companions(168 = Crystal Glunko))
```

The factors are already delimited, so this is a renderer change needing no
re-parsing. Wrap only what needs it; choose the threshold from the corpus rather
than a round number, and say what you chose and why.

## The trap

**Wrap for display only. Do not reformat the stored rule.**

`_rules.json` is what the logic diff compares, and it is archived. Reformatting it
would make every capture taken before differ from every one after, on every rule
it touched — decision 52 describes that boundary exactly, it cost 260 rules once,
and it cannot be undone for a capture whose bundle Steam has overwritten.

## Worth checking while you are here

`RoyalG(...)` is a genuine term; the slicer failed only because the rule is a
ternary repeating the whole product in both branches. If teaching the slicer
about a repeated subexpression is cheap, `KillPerKill` would not need the
fallback at all. **Measure how many whole-rule cases are that shape first** — if
it is one rule, the wrapping is the whole fix.

---

# Part C — A change that does not say what changed

The maintainer, 2026-08-27: the changelog must show *the data of a newly added
thing*, and *which sub-elements of a model changed*. Both are missing, and both
are the same failure: the report announces a change without carrying it.

## C1 — 387 new rows show nothing about themselves

Measured across the 1.19 to 1.20 data pages:

```
| **new** | **Verminous  (Z27)** | | |
| **new** | **Bonus 70**         | | |
```

**387 rows**, every one with empty *Was* and *Is now*. A new card arrived and the
page does not say its monster, effect, category or order -- all of which the
repository holds. "Something appeared" is the one thing the reader could already
see from the count.

Show a new row's fields, the same ones a changed row would show.

## C2 — a changed list is two identical truncations

A real entry from `1.20`:

```
| | Elements | ["0", "4", "10", "18", "28", "40", "70", "110", "160", "230", "320", … | ["0", "4", "10", "18", "28", "40", "70", "110", "160", "230", "320", … |
```

The list changed somewhere past the truncation, so both columns show the same
prefix and the reader learns nothing. A nested object has the same problem: it is
flattened to one string, then cut.

**Diff inside the value.** For a list, say which index changed and show that
element's before and after; for a nested object, name the field path. Truncate
around the change rather than from the start -- the beginning of a 40-element
list is exactly the part that did not change.

Say how many elements changed when there are several, rather than printing forty
rows.

## C3 — a row headed by a number that has a name

The maintainer, 2026-08-27: *"the changelog should show the display name, not the
internal number, especially in TalentRepo."*

```
|  | **225** | | |
| | Name |  | Castle Convene |
```

The heading says `225`; the row directly beneath it says the talent is called
Castle Convene. The page had the name and printed the number.

Measured on 1.20a: **30 repositories are keyed by a bare number, and 8 of them
carry a display name** — `TalentRepo` (680 rows, `name`),
`ResearchGridBonusRepo` (240, `name`), `SteamAchievementRepo` (130,
`displayName`), and five smaller.

Head the row with the name and keep the number beside it: the number is what the
game's own logic refers to, so losing it would break the link to a rule that
reads `Talent(1, 225)`.

**The other 22 have no name to show**, and that is a naming gap, not a rendering
one — it belongs to Task 4's loop. Do not invent a heading for them, and do
not fall back to a neighbouring field that merely looks like a name (decision 22).

## Do not

- Widen the columns until the table stops being readable. The fix is showing
  *less* but the *right* less.
- Reformat or re-key the stored export. This is presentation, the same rule Part
  B carries for `_rules.json`.

## Verification

- No `**new**` row is empty; a new card shows what it is.
- The `Elements` example above shows which element changed, not two matching
  prefixes.
- A nested field change names its path.
- `TalentRepo` rows are headed by their name with the number kept beside it;
  the 22 repositories with no name are unchanged.
- Re-run 1.19 → 1.20 and paste `CardRepo.md` and one page with a list change.

---

## Verification

**Part A**

- The `+1` population goes to zero difference against the reference.
- The 18 `MovingFrame == 0` monsters get the documented behaviour, and code and
  docstring agree afterwards.
- Idle GIFs from both populations are opened and looked at, before and after.
- Walk animations re-checked, not assumed.

**Part B**

- `KillPerKill` shows the inserted factor as its own `+` line, with unchanged
  factors as context.
- The stored `_rules.json` is byte-identical before and after — assert it.
- A rule whose lines are already short renders exactly as today.
- Re-run 1.19 → 1.20 and paste the `ArbitraryCode` page; it is two rules long and
  it is why Part B exists.

**All three:** tests, ruff, mypy clean.

## If you need more

`sprites/animate.py`'s module docstring for the frame model; decision 52 for why
the stored rule text must not be reformatted; `diff/whole.py` for what Task A21
built.


---

# What the maintainer settled, 2026-08-27

**Part A, `MovingFrame == 0` (43 sheets).** Walking only, no `Idle` file --
decision 162. The reference tool writes the walk under the idle's name and the
module docstring still described doing the same; decision 142 had already called
that papering over and it stands. 617 animations become 610.

**Part A, how it was proved.** Not by frame counts. The game's own
`ActorEvents_1` was read out of the archived bundle and it settles both markers
outright; the resource table's per-frame durations corroborate independently;
the GIFs were opened. See decision 161 -- the brief was right that "a change
tuned until two numbers match is how the next off-by-one arrives", and the
reference tool turns out to be internally inconsistent, so its counts could
never have been the test.

**Part B, the threshold.** There is none. The rule is *one read of the game's
data or the player's save per line*, fixed by three worked cases the maintainer
gave rather than by a character count -- decision 163. A length gate was
offered with corpus percentiles and rejected.

**Part B, the slicer.** Measured first as the brief asked: 1 of the 10 rules
shown whole is the repeated-ternary shape, so the wrapping is the whole fix and
the slicer is unchanged -- decision 164.

**Part C1, a new row's fields.** Only the fields it has a value for --
decision 165. Showing every field puts 319 rows of eleven fields on
`AssetRepo`'s page.

**Part C3, how a row learns its name.** `Meta.title` on the model, applying
wherever it is declared and not only to numeric keys -- decision 167. Deriving
it from any field called `name` was measured and would head 13,059 `AssetRepo`
rows with a file stem.

**Not done, deliberately.** `DeathFrame` is untouched. The two comparisons the
brief flagged as unexplained (`Bunny`, `Cool Bird`) were named and do not
resolve; neither is this boundary. The 22 numeric-keyed repositories with no
name to show are left alone -- that is Task 4's loop, not a rendering gap.
