# Task A39 — Check our rules against the game's own answers, all 237 of them

**Raised by Task A38, which built the thing this needs.** The harness runs the
game's own compiled functions offline over a real save. What it has not been
asked yet is the question this project actually wants answered: **does our
deciphered rule compute what the game's function computes?**

Task A38 validated the harness against a live client and stopped there. This is
the payoff.

## What is already true

`python -m idleonwikibot.tools.harness_oracle` reports, at 1.20b:

| Of 353 recorded calls | |
| --- | ---: |
| Reproduce a live client's answer exactly | **130** |
| Threw | 105 |
| Read a cache the game fills at load | 50 |
| Needed a read nothing can supply | 26 |
| Differ | 42 |

And the harness reaches **237 rule functions** where the deciphered corpus
covers 57.

## What to build

**Ask the harness the same question the corpus answers, for every rule.** For
each of the 1,070 deciphered rules: evaluate ours with
`tools/statements.py` over the same save, ask the harness for the game's answer
to the same call, compare.

The two halves already exist and this is the join:

- `tools/against_bare_values.py` runs our rules over a save already, and
  `tools/statements.py:Draws` takes a `SaveState`.
- `harness/run.py:ask` takes a list of calls and answers them in one process.

**Feed both the same environment.** Ours reads through `save.X[n]`; the
harness's stub answers `getGameAttribute("X")`. They must be the same save, the
same character, and the same build's sections, or a difference means nothing.

## The rule that governs it

**A difference is ours.** In Task A38's validation neither side was our code, so a
difference was about the environment. Here one side *is* our reading of the
bundle, so a difference is a defect in the corpus until shown otherwise — which
is exactly the thing this project has never been able to test.

Keep the discipline that made Task A38 honest: an answer the harness had to
invent a read for, or that came off a cold cache, is **not** a comparison. Those
counts are already on `harness.run.Answer`.

## The 180

The functions with no string key to dispatch on — `MainframeBonus`,
`ArcadeBonus`, `Companions`, `StampBonusOfTypeX` and 176 more. The corpus has no
rule for any of them, so there is nothing to compare *yet*. What the harness can
do is say what they answer, which is the first evidence this project has ever had
about them. Whether `logic/dispatch.py` should learn to read them is a separate
question and probably a bigger task than this one — **measure first, and report
what they are worth before proposing it.**

## Do not

- Do not compare against an answer with `invented` or `cold_cache` set.
- Do not "fix" a disagreement by changing the rule until the environment is
  ruled out. Four of Task A38's apparent disagreements were the harness's own
  environment and one was a name collision in the recorded files.
- Do not put the harness in the pipeline. Node is not a dependency of this
  project and everything else works without it.

## If you need more

`harness/__init__.py` for how the whole thing works and why each step is what it
is; `state/findings.md` under Task A38 for what the validation measured;
`tools/harness_oracle.py` for the four outcome buckets and what each means.

---

## What landed

**Status: done, 2026-08-29**, in the same session as Task A38 and at the
maintainer's asking -- they read the Task A38 result and said *"this includes a
match to our prettified versions right?"*. It did not, and that was the point.

`python -m idleonwikibot.tools.rules_against_the_game`: **1,527 agreements, 14
disagreements across 5 rules, 337 distinct rules compared.** The numbers and the
two evaluator defects it found are in `context/state/findings.md`.

**What is left of this brief** is the 180 functions the corpus has no rule for.
The harness reaches them and can say what they answer; whether `logic/dispatch.py`
should learn to read functions with no string key is a bigger question than this
task, and nothing has measured what it would be worth.
