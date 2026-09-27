# Task A37 — The 205 rules the value check still cannot run

**Raised by Task A35, on the maintainer's answer**: cover assignment, `if`,
`for … in range`, `break` and `return` now, *and leave a task for the rest*.
This is that task.

Task A35 took the page-against-bundle check from **668 of 1,070 rules to 865**,
and every one of the 865 agrees. What is left is measured, not estimated, and
the two largest groups are different problems that happen to share a total.

Run `python -m idleonwikibot.tools.against_bare_values` for the current list.
At 1.20b, 2026-08-29:

| Why a rule cannot be run | Rules |
| --- | ---: |
| a read is spelled differently on each side | **75** + 41 |
| the page's loop is not over a range | **41** |
| the page constructs an object (`new StringMap()`) | 12 |
| the bundle puts an assignment where an expression was expected | 10 |
| `hasOwnProperty` of a computed name | 5 + 2 |
| the rule never returns -- it only has effects | 5 |
| the runner spends its statement budget | 4 |
| smaller page-parser gaps (`!`, a stray `=`, a bracket) | 6 + 2 |
| a real division by zero, and a string where a number was wanted | 2 |

The `a + b` rows are the statement check and the expression check, which report
separately and have the same problem.

## The two that are worth the work

**73 rules read the same thing under two spellings**, and the checker says so
rather than calling it a disagreement (Task A35 built that safeguard; do not
remove it). Each one is a small, findable convention:

```
page only  : save.PixelHelperActor[25].shout(_customEvent_CavernStuffz)
bundle only: shout(_customEvent_CavernStuffz)
```

The page keeps the receiver of a method call and the bundle's converter drops
it. Others are `indexOf` against `in`, `""+x` against `str(x)`. **Each fix is a
line in `tools/value_bundle.py` or `tools/value_page.py` and each unlocks a
handful of rules.** Work down the list the tool prints, most common first, and
report how many each convention was worth.

**41 rules loop over something that is not a range.** These are the loops
Task A34 left: the renderer could not put them in the counted shape, so the page
shows `for x in save.Holes` or a bare `for (`. A loop needs a bound and the page
does not state one, so this half is a *rendering* job before it is a checking
job -- fix `logic/` and the checker follows for free.

## The two that are not

**12 rules construct an object and push onto it.** `cache.DNSM.PaletteBonz =
[]` then `.push(...)` needs the interpreter to have real mutable lists with
reference semantics, which it deliberately does not. Doing it properly is a
bigger build than the statement runner was; say so and count them rather than
half-doing it.

**5 rules never return.** `CreateMonster`, `switchScene`, `createRecycledActor`
-- these have effects and no value, so there is nothing for a value check to
compare. They are not rules that agree and they are not rules that fail; report
them as a third thing.

## Do not

- **Do not remove the read-spelling check to raise the number.** It is what
  stopped 54 false disagreements being reported as defects.
- **Do not widen the statement language to make a rule run.** Every construct
  added is a second chance for the two implementations to agree about a mistake,
  which is the whole reason they are written apart.
- Do not re-derive Task A35's five interpreter fixes; they are in
  `tests/test_statements.py` with the defect each one prevents.

## If you need more

`state/findings.md` under Task A35 for what each fix was worth;
`tools/statements.py` for the runner and why the environment is keyed the way it
is; `tools/statement_page.py` and `tools/statement_bundle.py` for the two sides.

---

## What landed, and where the brief was wrong

**Status: done, 2026-08-29.** The decisions are in
`context/decisions/logic.md` under "Task A37's decisions"; the measurements are
in `context/state/logic.md` and what the work found is in
`context/state/findings.md`.

**865 rules run on both sides -> 973, and 0 disagreed at any point.** The
read-spelling safeguard is intact and no construct was added to the statement
language: `while` becomes the same `("loop", …)` a `for … in range` already
becomes, and the bundle's own `for` already became.

What each convention was worth, most-common first: the `str(x)` cast **24**,
keeping a method call's receiver **24**, the engine's class registrations
**22**, `x.indexOf(y) != -1` as `y in x` **14**, five smaller spellings together
**11**, `while cond:` **6**, a counted loop's span note **6**, `e++` **1**.
`tools.rules_against_the_game` moved 1,527 -> **1,530 agree**, 14 differ
unchanged.

**Five things the brief had wrong or did not anticipate.**

1. **The 41 non-range loops are two groups, not one.** Ten are counted loops
   whose header carries Task A29's `# walks …` note, which stopped the reader
   finding the colon -- a checker fix. Of the 31 real ones, `while` unlocked
   **6**; the other 25 carry an assignment or a comma effect *inside* the
   condition and are unreadable in any spelling. "Fix `logic/` and the checker
   follows for free" was right about the shape and wrong about the size.
2. **The 73 read-spelling rules were 116 and are now 32.** The brief's example
   -- a method call's dropped receiver -- was the second largest convention, not
   the first. The largest was `"" + x` against `str(x)`, which the brief does
   not mention.
3. **The biggest single win needed a decision the brief did not raise**: how the
   bundle side learns what `u`, `D` and `c` are. It reads the registrations
   itself rather than importing `logic.engine_names`, on the maintainer's
   choice, and is deliberately dumber for it.
4. **Deciding a convention too early cost 21 rules.** The `hasOwnProperty`
   split, made at conversion time on an unfollowed local, took 972 to 951. Each
   convention has to be measured on its own.
5. **`e++` bought 1 rule, not 11.** All 11 it let past the page then stopped on
   the bundle at the object-constructing group.

**Out of scope, counted and named, as the brief asked.** The object-constructing
rules are **20 + 12**, not 12: 12 stop on the page at `new StringMap()` and 20
on the bundle at `(e = getGameAttribute("DNSM")).h.X = []` with pushes after it.
Both halves need real mutable containers with reference semantics. The **5 that
never return** are reported as a third outcome; checking one means comparing
*effects*, and `Store` already records which slots each side wrote, so it is a
real and small task -- and a different check from this one.

**The ceiling, in full:** 32 spelled differently, 32 object-constructing,
21 an assignment or comma effect inside a condition, 5 never returning, 4
spending the budget, 3 failing on a real value. The 32 spelling mismatches are
named and grouped in `state/logic.md`; **17 of them look like the two sides
reading genuinely different slots**, which is where a real defect would be
hiding, and reading them by hand is a task of its own.
