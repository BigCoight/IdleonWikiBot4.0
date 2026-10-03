# W19: the wiki's look on a phone and a desktop

Decisions for W19. The survey behind them is
[`state/look-survey.md`](../state/look-survey.md).

## The maintainer's answers, 2026-10-03

**1. One phone rule for every table, live for everyone.** Every `.wikitable`
on a phone scrolls sideways in its own box, and headers and captions wrap.
It goes in `MediaWiki:Mobile.css` with no opt-in, being CSS only: the same
markup and content, drawn narrower. Measured on the 115 articles that fail
at 375 px, the rule brings articles laid out wider than the phone from 105
to 6, and tables past the column from 419 to 2. The remaining 6 are
captions held on one line, tabber tab strips, and one table without
`.wikitable`; a phone-only `caption { white-space: normal }` covers the
captions. (Superseded on 2026-10-03: an earlier answer put this rule behind
the opt-in.)

**2. The form follows the content.** Boards become boards, upgrade lists
become cards or lists, and tables of numbers stay tables. Few readers
compare one column across rows, so a table is not kept only for comparison.

**3. The style for each kind is open.** It is chosen from the renderings
page. Recommended: T2 compact table (with T1's scroll box for wider
tables), U3 two-column list, and B3 coordinate tiles on a phone with B2's
named board and key on a desktop.

**4. Scope.** The bot's tables, through `Module:GameTable`. Research's Grid
becomes a board. The phone rule covers every other table. Hand-written
tables are converted only on pages the maintainer names.

**5. The switches and the trial wait** on seeing the new look on a phone.

**6. Sandbox pages are written only for the chosen styles**, drawn by the
real Lua, each shown before it is written.

**7. The browser pane may be used read-only** to render and measure wiki
pages, at phone and desktop widths. This supersedes the guide's "never open
the wiki in a browser" and W13's decision 500 for rendering checks. Wiki
writes stay `api.php` only.

**8. Screenshots stay out of git.** The renderings page is a private
Artifact: https://claude.ai/artifact/UEkYMPZC6zyASdJ1u7cdHj

**9. Both looks are kept for good.** The old look is never retired; the new
one is a choice a reader makes. Every changed table draws both forms, so its
page carries both forms' weight permanently. This supersedes the brief's
"retiring the old look".

**10. What needs the opt-in (2026-10-03).** CSS-only changes go live for
every reader without a switch: the phone rule (1) and any table polish that
keeps the same markup. Cards, lists and boards draw different markup and
sit behind the opt-in, both forms kept (9). The style for each kind (3)
is still being decided.

**11. Off-centre pictures are open.** `Singulon.png` (32 x 32) has its ring
drawn in rows 10 to 30, so it sits 12.5% low in a box centred on the file.
Options: a CSS shift per affected picture, a trimmed upload, or leaving it.
