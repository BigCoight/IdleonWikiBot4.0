# Task 37 — The 205 rules the value check still cannot run

**Raised by Task 35, on the maintainer's answer**: cover assignment, `if`,
`for … in range`, `break` and `return` now, *and leave a task for the rest*.
This is that task.

Task 35 took the page-against-bundle check from **668 of 1,070 rules to 865**,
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
rather than calling it a disagreement (Task 35 built that safeguard; do not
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
Task 34 left: the renderer could not put them in the counted shape, so the page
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
- Do not re-derive Task 35's five interpreter fixes; they are in
  `tests/test_statements.py` with the defect each one prevents.

## If you need more

`state/findings.md` under Task 35 for what each fix was worth;
`tools/statements.py` for the runner and why the environment is keyed the way it
is; `tools/statement_page.py` and `tools/statement_bundle.py` for the two sides.
