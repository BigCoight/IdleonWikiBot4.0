# Task A115 — Render the value-returning functions the corpus still misses

Task A112 took the corpus from 73 functions to 87 and 1,499 rules to 1,578, and
answered why the rest were never reached. **This is the rest.**

**Measured 2026-09-07 on 1.21. Re-take it.** 112's report is the standard for
how: a count of string comparisons in the text is not a count of dispatch keys,
and the brief that preceded it was wrong for exactly that reason.

## What is left, split by whether it computes anything

| kind | distinct | **returns a value** | side effects only |
| --- | ---: | ---: | ---: |
| `_customBlock_*` | 236 | **148** | 88 |
| `_event_*` | 462 | **24** | 438 |
| `_customEvent_*` | 168 | **22** | 146 |
| **total** | **866** | **194** | **672** |

**87 functions are rendered.** So roughly **107 value-returning functions are
not**, and **672 of the 866 never compute anything at all** — they spawn, damage,
play a sound, move a sprite.

That split is the plan. The output calls itself the game's rules: a function
with a result is a rule, and a run of side effects is behaviour. **They are not
the same document and this task is only the first.**

## Part 1 — Let a whole function be one rule

112 established that 115 `_customBlock_` functions make no string test against
any parameter. A function with one body has no branch to name, so **the rule is
the function**.

Structurally the pipeline is ready: `Branch` carries `key`, `function`,
`body: Node`, `size` and `params`, and everything downstream works from `body`.
A function-as-rule is a `Branch` whose key is the function's own name — and
whose `params` are **all** of them, because the comment on that field says the
first is dropped as *"already spent selecting this branch"*, and here nothing was
spent.

**Take the value-returning ones.** The side-effect-only `_customBlock_` functions
are part 3's question, not this one's.

**Why it matters beyond the count:** rendered rules call into these.
`Companions(148 = Glowfish)`, `ArcadeBonus(55 = ...)`, `CritChance`,
`DamageMultipliers` — a reader following a formula reaches a name with no page.
**Measure how many of the unrendered value-returning functions are called by an
already-rendered rule.** That number is the argument for this part and nobody has
it.

## Part 2 — Let the locator see an event at all

**Zero of the 630 event definitions are visible today.** `_event_KILL` is written
`_event_KILL:function(e,i,s){...}` — an object property — and the locator matches
assignments, so `scan` never runs on one.

That is a pattern change before it is anything else. Of them, **46 return a
value** and are rules by the same test as part 1; `_customEvent_*` is also where
Task A80 read 467 code grants, so the content is known to be worth having.

## Part 3 — The 672, which is a question and not work

`MonsterKill`, `CreateMonster`, `CastAttack2`, `dungeonKill` are straight-line
side effects — 112 measured that they test no string against any parameter, which
is why the earlier brief calling them quest and drop paths was wrong. Rendering
them produces a list of engine calls: a different document, for a different
reader.

**Bring it as a question with an example rendered**, so the maintainer can see
what one looks like before deciding. **Task A112 set the precedent for the
boundary — mark, do not filter.** 41 rules now carry what they draw rather than
being dropped, because a dropped rule is invisible to the next reader while a
marked one is on the page with the sentence they need to skip it.

## Acceptance

- **How many unrendered value-returning functions are called by a rendered
  rule**, named. This is the number the task turns on.
- **Part 1 rendered**, with rules added against today's 1,578 and **every
  existing rule byte-identical** — 112's check, and the one that says nothing
  was lost.
- **The locator sees event definitions**, with the count it now finds against
  the 630.
- **A side-effecting function rendered as an example**, and the question put.
- **`renderer:` measured.** It will be true.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`.claude/changes/A112-render-the-missing-logic.md` is the five reasons and what
two of them cost to fix. `core/logic/dispatch.py` holds `Branch` and
`branches_of`; `core/extract/locate.py:38` is `is_data_function` and the
assignment pattern the locator matches.
