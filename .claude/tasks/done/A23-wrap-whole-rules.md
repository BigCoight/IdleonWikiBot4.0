# Task A23 — A whole rule shown as one 1,800-character line is still hiding the change

> **FOLDED INTO TASK 22, 2026-08-27 (decision 94). Do not dispatch.**
> Unchanged and still needed; it shares a spawn with the sprite off-by-one because
> two S tasks would pay the same 55,000 characters of context twice — measured at
> ~15,200 tokens. The live spec is [`22`](A22-idle-off-by-one.md), part B.


**Status: ready, small, queueable.** Task A21's whole-rule fallback works and is
the right answer; this is the half it could not have known about until the output
was read.

## Measured, on `ArbitraryCode.KillPerKill`, 1.19 → 1.20

`generated/exported/1.20/changelog/logic/ArbitraryCode.md`:

| | |
| --- | ---: |
| Characters the reader is shown | **3,580** |
| Characters that actually changed | **80** |

Two diff lines, 1,750 and 1,830 characters, unwrapped. The change is one factor
inserted in two places:

```
* (1 + RoyalG("StatueBon", 2, 0) / 100)
```

**And the character diff misaligns.** Asked what differs, it answers with
`') * (1 + RoyalG("StatueBon", 2, 0) / 100'` and
`'RoyalG("StatueBon", 2, 0) / 100) * (1 + '` — two fragments, neither a valid
expression. That is the same cut-through-the-middle that produced `* (1 +)`
before Task A21, arriving one level down. Showing the rule whole stopped the
renderer from lying; it did not make the change findable.

## The fix is the rule the maintainer already gave, one level down

*One mathematical object per line.* Task A21 applied it to the bullets. Apply it
to the rule body: wrap a long expression so each top-level factor or term is its
own line, then the ordinary line diff isolates the change by itself.

```diff
    * (1 + Companions(14 = Rift Jocund))
+   * (1 + RoyalG("StatueBon", 2, 0) / 100)
    * (1 + 0.2 * Companions(168 = Crystal Glunko))
```

The factors are already delimited, so this is a renderer change and needs no
re-parsing.

Wrap only what needs it — a line under the threshold is left exactly as it is.
Choose the threshold from the corpus rather than picking a round number, and say
what you chose and why.

## The trap

**Wrap for display only. Do not reformat the stored rule.**

`_rules.json` is what the logic diff compares, and it is archived. Reformatting it
would make every capture taken before the change differ from every one after, on
every rule it touched — decision 52 describes exactly that boundary, it cost 260
rules once already, and it cannot be undone for a capture whose bundle Steam has
overwritten.

So: the wrapping happens in the renderer, on its way to the page. The comparison
still runs on the stored text.

## Verification

- `KillPerKill` shows the inserted factor as its own `+` line, with unchanged
  factors as context around it.
- The stored `_rules.json` is byte-identical before and after — assert it.
- A rule whose lines are already short renders exactly as it does today.
- Re-run 1.19 → 1.20 and paste the `ArbitraryCode` page. It is the page this task
  exists because of, and it is two rules long.
- Tests, ruff, mypy clean.

## Worth checking while you are here

`RoyalG(...)` is a genuine term, and the slicer failed on it only because the
rule is a ternary that repeats the whole product in both branches. If teaching
the slicer about a repeated subexpression is cheap, `KillPerKill` would not need
the fallback at all. **Measure how many of the whole-rule cases are that shape
before building it** — if it is one rule, the wrapping is the whole fix and this
is not worth doing.

## If you need more

Decision 52 for why the stored text must not be reformatted; `diff/whole.py` for
what Task A21 built.
