# Task 27 — Every computed save index says what it reads

**Status: ready, queueable.** Its own task rather than another part of 26: that
one is a changelog renderer under a hard acceptance bar, this is analysis over
the rules, and loading both into one worker would put the bar at risk.

## The measurement — every computed index, classified

On 1.20a, indexed reads of the player's save:

| | Sites |
| --- | ---: |
| Literal index — `save.X[12]` | 1,647 |
| Literal carrying a proposed name — `save.Holes[11 ?Bell extra calculations]` | 263 |
| **Genuinely computed** | **539** |

An earlier pass of this said 943. It was wrong twice over: it counted the 263
proposal-named literals as computed, and double-counted nested brackets. **539 is
the number; re-derive it rather than trusting either figure.**

Every one of the 539, with a route for each:

| Shape | Sites | What it needs |
| --- | ---: | --- |
| `floor(var)` — `save.Atoms[floor(t)]` | 175 | the loop's bound |
| bare variable — `save.AnvilPAselect[s]` | 83 | the loop's bound |
| `floor/round(var + literal)` — `save.Breeding[floor(i + 4)]` | 74 | bound + offset |
| `var ± literal` — `save.TowerInfo[9 + s]` | 27 | bound + offset |
| `round(var)` — `save.Grimoire[round(t)]` | 19 | the loop's bound |
| **loop variable, subtotal** | **378 (70%)** | **a span** |
| contains another read — `save.ChestOrder[floor(cache.DNSM.AnvilPAqd2)]` | 78 | name the indexing read |
| arithmetic or call — `save.ChestOrder[r++]` | 59 | mostly a counter with engine residue |
| `str(var)` — `save.ItemDefinitionsGET[str(N)]` | 24 | **not a slot at all** |

### The four groups want four different answers

**378 loop variables → a span.** `save.TowerInfo[9 + s]` in
`for s in range(floor(save.TowerSlots))` reads slots **9 through 9 + n**. This is
the bulk and the point of the task.

**78 indexed by another read → name the index, not a span.** The slot depends on
a value that is not known statically, so the honest rendering says *which read
selects it*: `save.ChestOrder[chosen by cache.DNSM.AnvilPAqd2]`, or whatever
reads best. A span here would be a lie.

**59 arithmetic or call.** `r++` inside an index is a loop counter carrying engine
residue — `post-increment` is one of the categories `logic/residue.py` already
counts and Task 11 left out of scope. **Check the overlap before writing
anything**: some of these may resolve for free once the residue is gone, and
duplicating that work here would be waste.

**24 `str(var)` are not save slots.** `save.ItemDefinitionsGET[str(N)]` is a
*keyed lookup into a shipped table*, not a numbered slot of the player's save.
Treating them as slots is a category error, and Task 24's atlas must never be
consulted for them. Render them as the keyed lookup they are, and say how many
you found — the count is worth knowing on its own.

## What "resolved" means

`save.TowerInfo[9 + s]` inside `for s in range(floor(save.TowerSlots))` reads
slots **9 through 9 + n**. Say so:

```
save.TowerInfo[9 + s]        ->   save.TowerInfo[9..9+n]  (n = save.TowerSlots)
```

And where Task 24's atlas names those slots, the span can carry the names — a
span of four slots that are all known is worth naming; a span of forty is worth a
count and a range.

**A bound that is itself a save read is still progress.** `n = save.TowerSlots`
is more use than `s`, even without a number.

## Do not guess the bound

- A loop whose range is not derivable stays as it is. **Report the count**; that
  is the honest ceiling, the same as Task 24 reported its own.
- Do not assume a variable named `s` is the nearest loop's variable — check the
  scope. Decision 22's failure mode arrives here as a span that is confidently
  the wrong range.
- **Do not widen a span to make it look tidy.** `9..12` and `9..40` are different
  claims about what a rule reads.
- **The table above came from a regular expression over the rendered rules.** It
  is good enough to scope by and not good enough to build on. Re-derive the
  classification from the parse tree, and say where it disagrees — an earlier
  version of this same count was wrong by 404 sites.

## Where it lands

The rules' own rendering, so the improvement shows everywhere the logic is read —
the exported logic, the rule browser, and the changelog. Task 26 is separately
making the changelog show one term per line; a resolved span is one term, so the
two agree rather than fight.

**Do not reformat `_rules.json`'s stored text as part of this** unless the export
shape genuinely changes, in which case it is `format: true` and a bump
(decision 137). Say which you did.

## Also: `--with-proposals` only reaches half the proposals

Task 25 built the flag the maintainer asked for and it covers **save slots
only** -- its own help says *"Also show save-slot names nobody has confirmed"*.

Meanwhile `docs/logic-inputs.md` holds **20 proposed input names** with their
evidence, and `overrides/logic_inputs.toml` is an empty template. So a reader who
turns proposals on sees `save.Ninja[369 ?Emperor kills]` and still sees `t`.

**Extend the same flag to input names**, with the same marking. `Ninja.ItemStat`
should be able to render `?ninja` where it currently renders `t`.

Measured: **1,947 inputs across 975 rules**; 813 carry evidence of some kind,
**1,134 carry none** and keep their minified name whatever happens.

**Keep Task 25's safety property exactly.** Its flag already warns that a
proposal must not be baked into a capture -- *"regenerate without this flag
before `archive capture`, or a proposal is baked into a capture that can never be
regenerated"*. That line is the whole reason the flag is safe. Whatever you add
inherits it, and the warning must name both kinds.

This sits here rather than in Task 26 because it is the same file and the same
rendering path as the index work, and Task 26 is under an acceptance bar that
should not be diluted.

## Also: the atlas cannot describe a two-dimensional slot

`round(5 + (save.Breeding[2][4] + 2 * save.GemItemsPurchased[125]))` -- the
maintainer asked why neither carries a proposed name. Three reasons, and only the
third is a gap:

- `GemItemsPurchased` is **written at indices 0-7 only**, so 125 is read and
  never written -- Task 24's stated ceiling, the 648 it cannot reach.
- `Breeding` has **no indexed writes at all**. Same ceiling, more completely.
- **`save.Breeding[2][4]` is two-dimensional, and `overrides/save_indexes.toml`
  is keyed by `(container, one index)`.** There is no way to write that entry.

Measured: **1,012 two-dimensional reads, 466 distinct**. `Holes` 223, `Ninja` 97,
`Spelunk` 75, `Research` 67, `Sailing` 51.

**Extend the key to a path**, so `Breeding[2][4]` is expressible. The atlas has
136 entries across five containers today; this decides whether the other 466
distinct slots can ever be named.

### And check the 16 `Holes` entries against it

`Holes` has 16 atlas entries keyed by a single index, and 223 two-dimensional
reads. `idleon-efficiency` reads `Holes[11]` as **nine different things** --
`bestScore`, `gloomieKills`, `highestRound`, `ownedJars` and more -- which is
what a nested array looks like when it is described one level too shallow.

So some of those 16 may be naming a *row* as though it were a *slot*. **Check
before extending**, and say what you find. A wrong name already in the file is
worse than a missing one, and this is exactly how decision 22's failure enters:
not by guessing, but by describing the right thing at the wrong depth.

## Verification

- `save.TowerInfo[9 + s]` renders as a span, with its bound named.
- The counts reconcile against **539**, and the four groups are reported
  separately: resolved to a span, named by their indexing read, left to the
  residue work, and reclassified as keyed lookups.
- The 263 proposal-named literals are untouched — they were never computed.
- `--with-proposals` shows proposed input names as well as slot names, marked
  the same way, and its capture warning names both.
- A two-dimensional slot is expressible in `overrides/save_indexes.toml`, and the
  16 existing `Holes` entries are checked for depth rather than assumed correct.
- A span is never wider than the loop proves.
- Every one of the four groups renders differently and correctly — no group is
  left as it is today, and none is given another group's treatment.
- Tests, ruff, mypy clean.

## If you need more

`docs/save-slots.md` for the atlas a resolved span can draw on; Task 15's
follow-up questions for where this was first flagged; `logic/rewrite*.py` for
where the rendering happens.
