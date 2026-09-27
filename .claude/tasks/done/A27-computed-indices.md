# Task A27 — The logic overhaul

> **Amended on landing, 2026-08-27.** What this brief got wrong, and what the
> question round settled. The body below is the brief as written; read this first.
>
> **Part A's premise did not survive re-derivation.** The brief scoped 378 of 539
> computed indices as loop variables wanting a span. Measured over the rendered
> statement tree with scope, of the **698** `save.` subscripts with that shape,
> **504 (72%) are the rule's own input** -- `t` 447, `i` 51, `s` 6 -- and only
> **62** are a loop variable with a derivable bound. `save.Ninja[floor(t)]` is one
> slot the caller chose; a span there would be a confident wrong claim. The 504
> went to Part C. The brief's regular expression also could not see the second
> bracket of a two-dimensional read, so the corpus holds **3,744** subscripts on a
> `save.` path, not 2,648.
>
> **Order: C, B, D, E, A.** Part E still lands on its own commit with its own
> golden-corpus review; it simply is not the last one, because A's span pass only
> reaches loops the range idiom converted and E converts 179 more headers.
>
> **A span substitutes its bound inline and carries no footnote** --
> `save.TowerInfo[9..17]`, not `[9..9+n]  (n = save.TowerSlots)`. And a span
> bounded by the length of the very container it indexes is **not written**: it
> says what the `for` header said one line above, at five times the width. 40 of
> the 65 provable spans are that shape.
>
> **Part D infers nothing.** The bundle registers every class it emits through
> `X.__name__` -- **1,075 of them, and no letter bound to two** -- so `c` being one
> namespace is proved rather than assumed and `new l()` is a `haxe.ds.StringMap`
> because the bundle says so. `Script` loses its receiver; every other class keeps
> its real name. The brief missed `com.stencyl.utils.Utils` entirely (35 sites);
> its `contains` and `mapCount` have settled readings, proved by reading those
> functions.
>
> **Part B keys a slot by a path of any depth**, and the write and read finders
> walk it: **1,420 written slots, from 949**. `Holes[11]` is removed from the
> atlas -- it is read as nine different things -- and its slots are recorded one
> level down. Two of the brief's stated reasons were wrong and both conclusions
> survive: `GemItemsPurchased` is written at 39 indices, not 0-7, and `Breeding`
> does have deep writes, just not at `(2, 4)`.
>
> **Part E found two renderings that were saying something false**, both in the
> peephole and both pre-existing: `ShinyBonusS` printed `0 < t`, a loop condition
> that never changes, and the adjacent collapse dropped the line that set a name
> while something later still read it, in 71 rules. Both fixed at the source.
>
> Every measurement is in `.claude/context/state/logic.md`; the reasoning is in
> `.claude/context/decisions/logic.md` and `.../identification.md`.

**Absorbs Task A28** (decision 94). Five pieces of one job: the rendered logic
says less than it knows, in five different ways. One worker, one golden-corpus
review, one read-in.

**Order matters, and it is cheapest-and-safest first.** A session that runs short
should still have landed something true.

| | Part | Scale | Risk |
| --- | --- | --- | --- |
| 1 | **C** — `--with-proposals` reaches input names | 20 names | none; a flag |
| 2 | **A** — every computed index says what it reads | 539 sites | a span wider than proved |
| 3 | **B** — the atlas cannot key a two-dimensional slot | 1,012 reads | naming a row as a slot |
| 4 | **D** — engine identifiers leaking through | 673 sites, 27 constructors | a namespace that is not one |
| 5 | **E** — loop headers carrying three statements | 182 headers, 121 rules | **a wrong hoist reads as correct** |

**E last, and on its own commit.** It is the most dangerous transform left in
this codebase and the one where a mistake is invisible. Do not mix it into
another part's golden-corpus review.

**Each part lands green, separately.** If one defeats you, the others still ship
and you say which and why.

---

# Part C — `--with-proposals` only reaches half the proposals

Task A25 built the flag the maintainer asked for and it covers **save slots
only** -- its own help says *"Also show save-slot names nobody has confirmed"*.

Meanwhile `docs/logic-inputs.md` holds **20 proposed input names** with their
evidence, and `overrides/logic_inputs.toml` is an empty template. So a reader who
turns proposals on sees `save.Ninja[369 ?Emperor kills]` and still sees `t`.

**Extend the same flag to input names**, with the same marking. `Ninja.ItemStat`
should be able to render `?ninja` where it currently renders `t`.

Measured: **1,947 inputs across 975 rules**; 813 carry evidence of some kind,
**1,134 carry none** and keep their minified name whatever happens.

**Keep Task A25's safety property exactly.** Its flag already warns that a
proposal must not be baked into a capture -- *"regenerate without this flag
before `archive capture`, or a proposal is baked into a capture that can never be
regenerated"*. That line is the whole reason the flag is safe. Whatever you add
inherits it, and the warning must name both kinds.

This sits here rather than in Task A26 because it is the same file and the same
rendering path as the index work, and Task A26 is under an acceptance bar that
should not be diluted.

---

# Part A — Every computed index says what it reads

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
counts and Task A11 left out of scope. **Check the overlap before writing
anything**: some of these may resolve for free once the residue is gone, and
duplicating that work here would be waste.

**24 `str(var)` are not save slots.** `save.ItemDefinitionsGET[str(N)]` is a
*keyed lookup into a shipped table*, not a numbered slot of the player's save.
Treating them as slots is a category error, and Task A24's atlas must never be
consulted for them. Render them as the keyed lookup they are, and say how many
you found — the count is worth knowing on its own.

## What "resolved" means

`save.TowerInfo[9 + s]` inside `for s in range(floor(save.TowerSlots))` reads
slots **9 through 9 + n**. Say so:

```
save.TowerInfo[9 + s]        ->   save.TowerInfo[9..9+n]  (n = save.TowerSlots)
```

And where Task A24's atlas names those slots, the span can carry the names — a
span of four slots that are all known is worth naming; a span of forty is worth a
count and a range.

**A bound that is itself a save read is still progress.** `n = save.TowerSlots`
is more use than `s`, even without a number.

## Do not guess the bound

- A loop whose range is not derivable stays as it is. **Report the count**; that
  is the honest ceiling, the same as Task A24 reported its own.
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
the exported logic, the rule browser, and the changelog. Task A26 is separately
making the changelog show one term per line; a resolved span is one term, so the
two agree rather than fight.

**Do not reformat `_rules.json`'s stored text as part of this** unless the export
shape genuinely changes, in which case it is `format: true` and a bump
(decision 137). Say which you did.

## What "resolved" means

`save.TowerInfo[9 + s]` inside `for s in range(floor(save.TowerSlots))` reads
slots **9 through 9 + n**. Say so:

```
save.TowerInfo[9 + s]        ->   save.TowerInfo[9..9+n]  (n = save.TowerSlots)
```

And where Task A24's atlas names those slots, the span can carry the names — a
span of four slots that are all known is worth naming; a span of forty is worth a
count and a range.

**A bound that is itself a save read is still progress.** `n = save.TowerSlots`
is more use than `s`, even without a number.

## Do not guess the bound

- A loop whose range is not derivable stays as it is. **Report the count**; that
  is the honest ceiling, the same as Task A24 reported its own.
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
the exported logic, the rule browser, and the changelog. Task A26 is separately
making the changelog show one term per line; a resolved span is one term, so the
two agree rather than fight.

**Do not reformat `_rules.json`'s stored text as part of this** unless the export
shape genuinely changes, in which case it is `format: true` and a bump
(decision 137). Say which you did.

---

# Part B — The atlas cannot key a two-dimensional slot

`round(5 + (save.Breeding[2][4] + 2 * save.GemItemsPurchased[125]))` -- the
maintainer asked why neither carries a proposed name. Three reasons, and only the
third is a gap:

- `GemItemsPurchased` is **written at indices 0-7 only**, so 125 is read and
  never written -- Task A24's stated ceiling, the 648 it cannot reach.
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

---

# Part D — `c`, `u` and `new l()` are the engine leaking through

**Status: ready, queueable.** Found by the maintainer reading rules: `c` in
`if ("Tutorial" not in c.getCurrentSceneName())`, inside a rule whose declared
inputs are `t`, `i`, `s`. `c` is scoped to nothing. Neither is the `l` in
`cache.DNSM.ShinyBonusS = new l()`.

These are minified engine identifiers — a helper namespace and a class — rendered
as though they were part of the formula.

## Measured on 1.20a

| Leak | Sites | Rules | Tracked in `_residue.json`? |
| --- | ---: | ---: | --- |
| `n.__cast` | 415 | — | **yes**, `engine-cast`; out of scope by decision 61 |
| `c.*` | **211** | | **no** |
| `u.getServerVarLoad` | 19 | | **no** |
| `t.` `y.` `a.` `s.` | 12 | | **no** |
| `new <minified>()` — `l` 24, `V`, `ph`, `Jb` | **27** | 14 | **no** |

673 method-call sites on single-letter receivers, across **194 rules**.

**The residue count has been understating this the whole time.** The five tracked
categories are `uncounted-loop`, `engine-cast`, `engine-behavior`,
`post-increment` and `index-search`. Nothing counts `c.`, `u.` or a constructor,
so a reader of `_residue.json` sees a corpus cleaner than it is. **Add categories
for them before fixing anything** — the count is how anyone will know whether
this worked.

## Most of `c` is meaningful and provably renameable

| Call | Sites | Reads as |
| --- | ---: | --- |
| `c.randomInt`, `c.randomFloat`, `c.randomFloatBetween` | 140 | `randomInt(...)` — RNG |
| `c.getCurrentSceneName` | 16 | `getCurrentSceneName()` |
| `c.getActorType`, `c.getMouseY`, `c.createRecycledActor`, `c.recycleActor` | 36 | engine calls on the running game |

Dropping the receiver is a **text-level, provable** change: `c` is a module
namespace, not a value the formula computes. `c.randomInt(1, 6)` means
`randomInt(1, 6)` and nothing is lost.

**Confirm `c` is one namespace before treating it as one.** It is a minified
name; the same letter could bind to different modules in different scopes. Check
in the bundle rather than assuming — if it is not always the same thing, say so
and handle only the part that is.

## `t.` `y.` `a.` `s.` are the dangerous twelve

`t` and `s` are also two of the commonest **input names**. A reader seeing
`t.something()` cannot tell whether an input is being called or an engine
namespace is showing through — and a renderer that strips the receiver would turn
an engine call into what looks like a plain function.

**Twelve sites. Look at every one** and say what each is, rather than applying a
rule to them.

## `new l()` is a different problem

24 of the 27 are `new l()`, assigned into `cache.DNSM.*`. A minified class name
tells a reader nothing, and unlike `c.randomInt` there is no obvious better
rendering.

Decide and justify one of: name it from what the bundle shows the class doing;
render it as an opaque "a new engine object" so the reader knows to stop reading;
or leave it and count it. **Any of the three is acceptable; silently leaving it
uncounted is not.**

## Do not

- Rename `n.__cast`. It is `engine-cast`, 415 sites, deliberately out of scope
  since decision 61. Leave it exactly as it is.
- Invent a name for a minified identifier from what it looks like. Decision 22:
  `l` admits it is unidentified, `ShinyBonusCalculator` does not.
- Fix the count by fixing the leak. Add the categories first, so the before and
  after are both measured.

## Verification

- `_residue.json` gains categories covering `c.`, `u.`, the twelve, and
  constructors, and the counts are reported before and after.
- `c.getCurrentSceneName()` and the RNG calls render without a receiver, and the
  claim that `c` is one namespace is checked in the bundle, not assumed.
- All twelve mixed-letter sites are individually accounted for.
- `n.__cast` is untouched at 415.
- Tests, ruff, mypy clean.

---

---

# Part E — A loop header carrying three statements

The maintainer's specimen, `ShinyBonusS`:

```
for (cache.DNSM = cache.DNSM
cache.DNSM.ShinyBonusS = new l()
e = 0; e < 4):
    for (t = e++
    cache.DNSM.PetszzBrDNq = t
    t = len(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)]); 0 < t):
        o = s++
```

Every name here is already resolved. It is still unreadable, because a C-style
`for (init; cond; step)` with several initialisers has been flattened into the
header instead of hoisted above the loop.

## Measured

| | Count |
| --- | ---: |
| `for (` headers that do not close on their own line | **182**, across **121 rules** |
| for-headers carrying an assignment | **210 of 217** |
| Lines carrying a post-increment | 238 |
| `uncounted-loop` (residue) | 137 rules |
| `post-increment` (residue) | 127 rules |

**This is the two largest untouched residue categories meeting.** Task A06 built
the range conversion and these are the loops it could not count; Task A11 listed
both as out of scope, deliberately. They are what is left.

## What it should read as

```
cache.DNSM.ShinyBonusS = new l()
for e in range(4):
    cache.DNSM.PetszzBrDNq = e
    for o in range(len(CustomLists.PetStats[cache.DNSM.PetszzBrDNq])):
```

Initialisers hoisted above the loop, the counter turned into a range, the
post-increment gone.

## The line this must not cross

**Hoisting an initialiser out of a loop header changes structure, and a wrong
hoist changes meaning.** An initialiser that runs once is not the same as one
that runs per iteration, and `t = e++` inside a header both reads and writes.

- **Golden corpus over all rules**, reviewed by hand, exactly as Task A06 and Task
  11 did. A rule with no loop must come out **byte-identical**.
- Where the shape cannot be established, **leave it and count it**. 121 rules is
  a target, not a quota, and a loop rewritten wrongly is far worse than a loop
  left ugly — it will read as correct.
- `logic-diff` between old and new output must report **no game changes**.

## Do not

- Reorder statements to make a loop fit a shape.
- Assume a header's variable is the loop's counter. In the specimen, `t` is
  assigned from `e++` and then reassigned from `len(...)` in the same header.
- Take on Part A's engine identifiers here. They are separate, and mixing them
  makes the golden-corpus review unreadable.

## Verification

- `ShinyBonusS` reads as ordinary nested loops with its initialisers above them.
- `uncounted-loop` and `post-increment` both fall, and by how much is reported.
- Every rule the pass did not change is byte-identical.
- The rules it could not resolve are counted and listed.

---

## Across all five

- **The golden corpus is the check that matters**, as it was for Tasks A06 and A11:
  record the output, apply, review the diff by hand. A rule no part touches comes
  out **byte-identical**.
- **`logic-diff` between old and new output reports no game changes.** If it
  does, that finding outranks this whole task.
- **Every count is reported before and after** — 539 computed indices, 1,012
  two-dimensional reads, 673 engine sites, 182 loop headers, and the five residue
  categories. A number that does not move is as much a result as one that does.
- **What cannot be resolved is counted, not forced.** Every part of this task has
  a shape where the wrong answer reads better than no answer.
- `format: true` if any of it changes the shape of the exported data — measure it
  by exporting one capture with old code and new (decision 137).

## If you need more

Decisions 22 and 24 for why a wrong name costs more than none; 61 for why
`engine-cast` stays; 137 for the format bump; `docs/save-slots.md` for the atlas;
`logic/residue.py` for the categories; Tasks A06 and A11 in `.claude/tasks/done/`
for the golden-corpus method.
