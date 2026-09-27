# Task A28 — Make the rendered logic readable

> **FOLDED INTO TASK 27, 2026-08-27 (decision 94). Do not dispatch.**
> Both halves are unchanged and both still needed; they are parts D and E of
> the logic overhaul, which carries all five pieces of the same job. The live
> spec is [`27`](../../tasks/done/A27-computed-indices.md).


Two parts. **A** is engine identifiers leaking through; **B** is the loop
rendering that makes a rule unreadable even when every name in it is right. Both
are the logic output, both land in `logic/`. Independent, either order.

---

# Part A — `c`, `u` and `new l()` are the engine leaking into the output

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

# Part B — A loop header carrying three statements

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

## If you need more

Decision 61 for why `engine-cast` is out of scope; `logic/residue.py` for the
categories; `logic/rewrite*.py` and `logic/simplify.py` for the rendering; Task
06's and Task A11's briefs in `.claude/tasks/done/` for the golden-corpus method
both used.
