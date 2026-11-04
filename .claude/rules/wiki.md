---
paths:
  - "idleonwikibot/core/wiki/**"
  - "wiki/**"
  - "docs/publishing-to-the-wiki.md"
---

# The wiki: reading and writing idleon.wiki

**Seam:** all wiki I/O goes through `core/wiki/client.py` (`revisions`, `rendered_with`, `edit`, `upload`, `purge`), `sandbox_write.py` (`wiki-sandbox --write`), `handover.py`, `maintenance.py` (`wiki-purge`, `wiki-check`) and `files.py` (`wiki-files`). The full rules are `.claude/standards/wiki_editing.md`.

**Before writing a helper:** search `docs/library.md` (every shared function by need). A copy of one fails `tests/test_banned_patterns.py`, `tests/test_identical_functions.py` or `tests/test_package_habits.py`, each naming the helper to use.

**Check:** `action=parse` of every changed page with no `class="error"`; a dry run listing every page and its diff before any send.

- No wiki write, purge or upload without the maintainer's go for that change, shown with its diff first.
- Edits are built on the live page and revision-guarded; other editors fix modules live.
- Every table a module or template draws goes through `Module:GameTable` (`T.draw`, `T.subject`); neither writes `{|` wikitext or `mw.html.create('table')` itself. `tests/test_wiki_tables_use_gametable.py` fails one, and its exception list only shrinks.
- A module writes no markup, GameTable calculator attributes, formula, inline style, category or sentence of its own: a formula is the bot's, published in the data and drawn with `T.formulaField` or the at-level box; a sentence is the article's; a look is the subject's class. `tests/test_wiki_module_habits.py` counts each, and a count only falls.
- No code name on the wiki: a term, formula or label is written in the wiki's words (the thing it is, linked), never as the game's identifier (`FractalIslandBonus`, `DungeonGenINFO109`, `VotingBonusz14`). A term with no words refuses; it is never printed as the code names it.
- Amounts go through `{{Numdisplay}}`, probabilities through `{{Chancedisplay}}`; no render may show `<BAD NUMBER>` or `1 in INF`.
- Pictures: link the wiki's existing file; upload only what is missing, under the wiki's naming.
- Nothing on the wiki names a task, a decision or an assistant.
- A Cargo table is rebuilt in place: never `createReplacement`, never a staging (`__NEXT`) table.
