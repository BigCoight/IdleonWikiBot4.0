# Task A36 — Run every rule against a real save

> **FOLDED INTO TASK 35, 2026-08-29 (decision 94). Do not dispatch.**
> Unchanged and still wanted; it is Part C of the save work, which carries the
> loader both halves need and asks the maintainer one set of questions instead
> of two. The live spec is [`35`](A35-the-save-as-an-oracle.md).


**Status: proposed, 2026-08-29.** Raised from the same question as Task A35:
*"can we make the tester more explicit and cover more?"*

**It can cover more, and not in the way the question implies.** That is the
first thing this brief has to say, because the obvious reading is wrong and
building on it would waste the save.

## The saves exist, and here they are

The maintainer, 2026-08-29. Four real saves, in `idleon-efficiency`'s own test
fixtures:

```
Downloads/idleon-efficiency-main/idleon-efficiency-main/tests/fixtures/saves/
    latest.json                    590 KB, 797 keys
    live-game-2026-01-11.json      644 KB
    live-game-2025-10-26.json      608 KB
    live-game-2025-08-23.json      604 KB, 732 keys
```

**Four saves months apart is worth more than one**, and it is the thing this
task could not have anticipated. A slot's value names it weakly; how a slot
*moves between saves* names it far better:

| | |
| --- | --- |
| changes across the four | player progress — a counter, a level, a timestamp |
| never moves in five months | static, or unused, or not what we think it is |

Measured on `OptLacc`: **501 slots, 258 change between the oldest and newest
save, 243 never move.** That halves the problem before a single name is guessed.

**Cross-check before trusting them.** These are that project's fixtures, so they
carry its assumptions: the keys are save keys (`OptLacc`, `Tower`), not engine
attributes, and the serialiser table maps between them. And a save from
2025-08-23 predates most of the 49 archived builds, so a slot may have meant
something else then — **date each save against the archive** rather than
treating the four as interchangeable.

Some keys are nested rather than flat. `Tower` is not a flat list of levels, and
a naive slice through it returns nonsense. Establish each container's shape
before indexing it.

## A save does not make the fidelity check stronger

`tools/against_bare_values.py` evaluates a rule twice — once from the page,
once from the bundle — under the *same* random values, and compares. Its whole
power comes from **variety**: `a + b * c` and `(a + b) * c` agree whenever `a`
is 0, so the check runs 30 environments drawn from a spread. A real save is
**one** environment, and a heavily zeroed one: every feature the account has
not reached reads 0, and 0 is precisely where a wrong operator hides.

So a save must not replace the random environments. At most it joins them as a
31st, worth having only because real data reaches value combinations random
draws do not — a divisor that is 0 in practice, a list whose real length breaks
a bound.

## What it does unlock: the 402 rules that cannot be checked at all

The current run:

| | Rules |
| --- | ---: |
| Evaluated both ways and agreed, 30 environments each | **668** |
| Disagreed | 0 |
| **Could not be evaluated** | **402** |
| — the rule runs statements | 202 |
| — the page renders more than one statement | 155 |
| — a read is spelled differently on each side | 43 |
| — the page parser has not been taught it | 2 |

The 357 statement-running rules are unchecked because they **loop**, and a loop
needs a real bound. `for index in range(len(save.Compass[3]))` cannot be run on
a random value: the length is a made-up number, and a made-up length walks slots
that do not exist. A save has the real lists, so the loops terminate where the
game's do.

That is the coverage the save buys: an interpreter over the page's *statement*
language — assignment, `if`/`elif`/`else`, `for … in range`, `break`, `return`
— run against real state, and the same for the bundle's statements. It is a
bigger build than the expression evaluator was, and it is the only route to the
third of the corpus that no check currently reaches.

## And a second, different check: does the answer look possible

Running a rule on real state gives a number, and some numbers are impossible on
their face:

- `nan` or `inf`;
- a negative where the rule computes a bonus, a cost or a count;
- a multiplier below zero;
- a magnitude no game value takes.

None of that proves a rule right. All of it finds rules that are wrong in a way
no comparison against the bundle can see, **because the bundle would compute the
same nonsense** — a rule that reads the wrong slot is faithful to the code and
still useless on the page.

## The oracle question, which changes the shape of this task

A save gives **inputs**. It does not give the answers. The strongest possible
check is computed-against-displayed: the bot works out a bonus from the save,
and the game's own tooltip says what that bonus is.

If the maintainer can supply **observed in-game values** — a handful of
screenshots of bonus tooltips taken from the same account at the same time as
the save — then a small oracle table becomes possible, and a rule that disagrees
with the game's own display is a defect found end to end. Twenty such values
would be worth more than the whole absurdity sweep.

**This should be asked in the question round before the work is scoped**, because
the answer decides whether this task is "find impossible answers" or "check
answers against the game".

## Deliverables

1. A statement interpreter for the page's rendered language, and one for the
   bundle's statements, sharing the evaluator that already exists.
2. Coverage reported honestly against the table above: what is now checked,
   what still is not, and why. **A rule that cannot be run is not a rule that
   agrees** — the existing tool is careful about this and the new one must be.
3. An absurdity sweep over the real save, reported per rule.
4. If an oracle table is available, a comparison against it, and the disagreements.
5. The save read from a path outside the repository, as in Task A35. It carries
   the account's usernames.

## Open questions for the round

- **Can observed in-game values be supplied?** Above. Changes the task.
- **Is the save one account or several?** A second account's save doubles the
  environments and is the cheapest coverage there is.
- **How much of the statement language is worth interpreting?** `break` and
  `return` are cheap; the `for (` loops the range idiom could not read are not,
  and there are 40 of them. Stopping at what converts cleanly may be right.
- **Should the absurdity sweep run in the suite** or stay a tool? It depends on
  a file that is not in the repository, so probably a tool — but the question
  is the maintainer's.
