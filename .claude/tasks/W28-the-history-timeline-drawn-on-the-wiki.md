# Task W28: the History timeline, drawn on the wiki

**Model:** Opus · **Effort:** `medium` · **Size:** M. The look is decided; what is left is the one-row rule in Lua and the limits. **Needs W27.**

**Read [`.claude/WORKER.md`](../WORKER.md) first**, then the design, [`history-design.md`](../context/decisions/history-design.md): it is signed off and is the spec. This task is section 7's B; section 2 is the layout, section 1 the calls. **Lean:** fewest calls, batched scripts, short reports.

## The work

1. The one-row rule as a function of its own, with its test.
2. The drawing: `wiki/Module_History.lua`, `wiki/Template_History.wiki`, `wiki/Template_History_styles.css`, reading the pages W27 builds.
3. The folds, `Fold all` included. The gadget is touched only if the wiki's own collapsing cannot do it.
4. Phone width (375 px): nothing scrolls sideways.
5. Sandbox pages for one item, enemy, NPC, class and system, the largest system among them.

## Rules

- Nothing is written to the wiki, sandbox included, without the maintainer's go in the session: a dry run, the ask, then the write.
- A question the design does not answer goes to the maintainer with real rows; the design is not reopened.
- Another session may have used a sandbox page: read its last revision before saving over it.
- Folds do not run in a hidden browser pane; check them in a visible one.

## Done when

- The sandbox matches the agreed sample, no page passes the include cap or the Lua limits (measured on the largest), and the maintainer has seen it.
