# Task W76 — Costs drawn from the game's own rules, hand copies deleted

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21: the code must be easy to update from build to build, without typed constants. 1.23 added Arcade levels 101–102. The Arcade subject's typed top level and typed copy of `ArcadeCost` missed them, though the bot already extracts `ArcadeCost` every build. The audit (`.claude/context/hard-coded-audit-2026-10-21.md`, class A) found the same pattern in about 18 subjects: the cost rule is extracted as a fact on every build and used only by tests, while the subject draws from a hand copy.

## The work

1. **One library piece: a game rule to a cost formula.** From an extracted rule (the `facts/rules` records), write what the next level costs at level `L` in the calculator gadget's language (`core/wiki/cost_formula.py`), branch by branch, with the top level and every flat step read from the rule's own branches. Sums, cost-to-max and discounted costs come from the same piece. Add it to the library with tests on fixtures kept with the test.
2. **Arcade first**: delete `ARCADE_MAX_LEVEL`, `_ARCADE_COSTS`, `_ARCADE_STANDARD` and the repository's `LEVELS = range(0, 100)`. Draw levels 101 and 102 with their currencies (`OptionsListAccount[324]`, `[625]`; names from the game where it holds them, else to the developer question list) and what the bonus does there.
3. **Every other class-A cost subject** in the audit moves onto it, its hand copy deleted.
4. **A check on update day**: `update-checklist` reports any subject whose drawn cost differs from the game's rule, and any cost rule the build gained that no subject reads.

The rules' `0|t` indices and branch order are the game's; a rule the piece cannot read refuses its page (`needs(...)`), never falls back to a typed copy.

## Limits

The cost facts exist; a change to a fact's shape is agreed with the Master Architect. Data sends: `wiki-update --changed-only`, dry run, every changed table diffed against the live page, the maintainer's go per batch. The 1.22-pinned cost tests are replaced by invariants (costs rise with level, the formula's sum equals the rule's sum on every archived build), in step with W72.

## Acceptance

No cost formula number typed in `subjects/`; Arcade shows 101–102; every cost page's rows equal the rule's on 1.23 and on every archived build the subject supports. **CHECK, DON'T RECALL.**
