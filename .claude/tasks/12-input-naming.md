# Task 12 — Name the logic inputs

**Status: ABSORBED INTO TASK 11, 2026-08-26 (decision 94).** Not cancelled --
the work is real and still has to happen. What changed is that it stopped needing
its own spawn.

It is a proposal loop and stays one -- the firewall between provable rewrites
and inferred names is preserved in Task 11's brief, and decision 22 still
governs. What changed is only who runs it: the same worker, after the two
provable halves, on one read-in instead of a second spawn.

The rest of this brief is the specification, and Task 11 executes it verbatim.


**Status: ready**, but it is a proposal loop, not a transformation. It ends when
The maintainer stops confirming, not when the code runs.

The maintainer, 2026-08-25: *"It should also try and name input variables better, but that may
need another job."* It does, and decision 63 records why.

## The measurement

Taken over the current output, 2026-08-25:

| | |
| --- | ---: |
| Rules declaring inputs | 902 of 997 |
| Total input names | 1,802 |
| **Names of one or two characters** | **1,802 — all of them** |

By frequency: `t` in 902 rules, `i` in 826, `s` in 71, `n` twice, `r` once.

Nothing is named. There is no partial credit to build on and no existing
convention to match — this starts from zero, which is unusual for this project
and worth knowing before starting.

## Why this is not part of Task 11

Everything in Task 11 is provable. `x = (x + 1)` is `x += 1`, and a test says so.

This is inference. `t` is the atom index in `AtomCollider.AtomBonuses` and
something else entirely in the next function; the only evidence is how it is used.
That makes it the index-atlas problem in different clothing, and it takes the same
shape the project already uses for that.

**Decision 22 governs.** A minified name is not a name, and a confidently wrong
*good-looking* name is worse than `t` — because `t` at least admits it is
unidentified, and `atomIndex` on the wrong parameter does not. This is why the
task proposes and does not apply.

## The evidence available

Ranked roughly by strength. A proposal should say which of these it rests on.

1. **Indexing into a named section.** `save.Atoms[floor(t)]` says `t` indexes
   `Atoms`. This is the strongest evidence and `overrides/section_indexes.toml`
   plus `tools/index_atlas.py` already do most of the work — the atlas maps
   section indices to meanings and Task 10 keeps turning that loop.
2. **Comparison against a known constant.** A parameter compared against the
   values of an enum, or against a small set of literals that match a table's
   keys.
3. **The call sites.** Who calls this logic function, and with what. The bundle
   holds them, and `logic/dispatch.py` already locates the functions.
4. **The rule's own name and its siblings.** `AtomBubbleUpgCost(i, t)` sits beside
   `AtomMaxLv`; the family often shares a parameter meaning.

**Names are per-function, not global.** `t` in one rule and `t` in another are
different parameters of different functions that happen to share a minified name.
A global `t = atomIndex` binding would be wrong 900 times over. Anything this task
writes must be keyed by the rule or the function.

## The shape

The established override pattern, unchanged:

```
tools/<something>.py  ->  docs/logic-inputs.md    (ranked proposals + evidence)
                      ->  overrides/logic_inputs.toml   (the maintainer confirms)
                      ->  better annotations -> better evidence next round
```

- A generated report **never** writes a binding. It writes a ranked proposal with
  its evidence for a human, as `architecture_patterns.md` requires.
- `overrides/logic_inputs.toml` opens with a comment explaining what it is for,
  how to add an entry, and what evidence a new entry needs — matching
  `overrides/asset_families.toml`, which is the standard.
- Rounds are twenty proposals, as settled for Task 10. A short round is the
  correct outcome when the evidence runs out.
- An input with no evidence keeps its minified name. That is not a failure, it is
  the honest state, and the count of unnamed inputs is a reported number.

## Open questions — ask before building

1. **Where does the name appear?** Options: replace the identifier throughout the
   rule body, so it reads `save.Atoms[floor(atomIndex)]`; or annotate the
   `**Inputs:**` line only, as `t = atom index`, leaving bodies untouched. The
   first reads far better and changes 1,802 sites of output; the second is
   reversible and cannot mislead. Recommend the second first, and the first once
   a body of confirmed names exists.
2. **House style for the names.** `atomIndex`, `atom_index`, or `atom`? The
   output is pseudocode read by wiki editors, and the rest of the logic output
   uses the game's own `CamelCase` section names.
3. **Is `i` worth attempting at all?** It appears in 826 rules and in many of them
   it is a genuine loop counter with no meaning beyond "index". Naming it may be
   noise. `t` at 902 is the one that carries meaning.

## Verification

- Every proposal carries its evidence and names which of the four kinds it is.
- No proposal rests on a coincidence. The standing rule from decision 24 applies
  here too: matching sizes, or a name that merely looks plausible, is not
  evidence.
- Nothing is written into `overrides/` that the maintainer has not confirmed.
- The count of named and unnamed inputs is re-measured and reported each round.
- If bodies are rewritten (question 1), the golden-corpus method from Task 06
  applies and `logic-diff` must report no game changes.

## Depends on

Nothing hard. It reads better after **Task 11**, and its strongest evidence source
improves every time **Task 10** confirms a section index. **Task 07**'s rule
browser would make the human half of this much faster — searching 997 rules for
how a parameter is used is exactly the query it offers.
