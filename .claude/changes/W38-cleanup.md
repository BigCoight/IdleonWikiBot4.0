---
task: W38-cleanup
bump: minor
format: false
renderer: false
---
- The bot deletes unused sandbox pages it made, in three places: subpages of
  `User:<account>/sandbox/`, and `Module:` or `Template:` pages named
  `*/sandbox` or `*/test`. Every other title is refused whatever is named,
  checked live at the moment of deletion.
- A page is deletable only when it is bot-only and unused. Bot-only: it is in
  the ledger `wiki/_bot_pages.json`, every revision is by the bot account, and
  each revision is the ledger's creating revision or carries a bot-written
  summary (a blank summary or the interface's own marks a browser edit).
  Unused: no page of any kind links to it or transcludes it, another sandbox
  included, so a page used by drafts goes after them.
- The maintainer's own pages under the account (`User:<account>`, `/Sandbox`,
  `/sandbox`, `/sandbox/quests`, `/common.js`, `/common.css`, `/Calculator.js`)
  are refused by name as well, so a ledger error cannot expose them.
- `Wiki.edit` enters every page it creates in the ledger. `wiki-sandbox
  --backfill` entered the 202 earlier pages and prints how each was matched
  (named in a script or record, or by edit summaries alone).
- `wiki-sandbox` lists all three kinds of sandbox with size, last edit, Cargo
  rows, ledger entry and the reason a page is refused. It accepts `User:`,
  `Module:` and `Template:` titles and deletes only the pages named after
  `--delete`.
- Tests: refusals for a non-sandbox, a protected name, a page outside the
  ledger, another author, an imported revision, a browser edit, a link from
  any page, and the back-fill.
- The first sweep deleted 181 unused bot-only sandbox pages in two batches (21
  `Module:`/`Template:` sandboxes and 160 drafts under the user sandbox), each
  named by the maintainer and re-checked live. Their ledger entries and the
  local copy of `Module:ItemSources/sandbox` are removed. Pages that another
  editor's sandbox uses, pages another editor edited, and pages held by running
  work were refused or left out.
