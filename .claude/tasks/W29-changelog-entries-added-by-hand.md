# Task W29: changelog and History entries added by hand

**Model:** Opus · **Effort:** `medium` · **Size:** M. The placing rules are decided; the reasoning left is matching headings on the pages as they are drawn.

**Read [`.claude/WORKER.md`](../WORKER.md) first**, then the design, [`history-design.md`](../context/decisions/history-design.md): it is signed off and is the spec. This task is section 7's C; section 4 is the spec. **Lean:** fewest calls, batched scripts, short reports.

## In two halves

**First, the changelog half. It needs nothing.**

1. `wiki/Template_Changelog.wiki`: how a call reads on its notes page, and its messages for what is wrong.
2. `wiki/Module_Changelog.lua`: entries placed on the changelog page by section 4's rules, read through `Module:Notes`.
3. A first `Data:Changelog <year> Notes`, and its row in the notes index of `Help:Bot Data/Notes`.

**Then, once W27 is on main, the History half.**

4. `core/wiki/changelog_notes.py`: the bot reads the notes pages; `wiki-changes --notes` in `core/cli/wiki_changes.py` writes each entry into the data page of its article.

Do not edit `core/cli/wiki_changes.py` or `core/wiki/changelog_history.py` before then: W27 and T6 are changing both. If the first half is finished and W27 is not merged, commit, write the handoff and report READY for that half.

## Rules

- Nothing is written to the wiki, sandbox included, without the maintainer's go in the session: a dry run, the ask, then the write.
- A question the design does not answer goes to the maintainer with real rows; the design is not reopened.
- `Module:Changelog` is live: read the live page and build the change on it.
- The bot never writes a notes page after the first is made.

## Done when

- Tests cover an entry in a matched category, in a matched sub-category, under a new heading, in a new category, several in order, a heading holding a comma, and an unknown build.
- An entry whose `page` has no History is reported by the bot.
