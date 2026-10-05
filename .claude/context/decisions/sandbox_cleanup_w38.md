# Deleting unused bot-only pages

Decisions on which pages the bot may delete. The maintainer answered on
2026-10-06.

Measured on the live wiki, 2026-10-06: 217 sandbox pages of the three kinds
(`User:BigCoight/sandbox/…`, `Module:*/sandbox`, `Template:*/sandbox`, `*/test`)
plus the account's own pages. The bot's account is the maintainer's account, so
authorship cannot say a page is the bot's: 374 of the 416 revisions of
`User:BigCoight/sandbox` carry no summary, and `common.css` and
`User:BigCoight/Sandbox` are imported revisions.

## 1. Sandboxes only

The bot deletes `*/sandbox` and `*/test` pages of `Module:` and `Template:`, and
subpages of `User:<account>/sandbox/`. An old `Data:` page or a module the bot
replaced stays the maintainer's to delete.

**Why:** "replaced and no longer used" is not in any record the bot keeps; a
sandbox's purpose is its name.

**How to apply:** `is_sandbox` in `core/wiki/sandbox_client.py`.

## 2. Every link counts, ordered passes

"In use" is any page linking to or transcluding the page, another sandbox
included. A page used only by drafts is deleted after them, in a later pass.

**Why:** the maintainer chose the strict reading. Measured: 69 drafts
(`Enemy/Frog`, `W28/Salt Lick`, `Calculators/Cooking`) are linked only from one
hub page (`Changes`, `Changes 2` …), so pass 1 deletes the hubs and pass 2 the
drafts. Two pages that link each other (`Module:Chancedisplay/sandbox` and
`Template:Chancedisplay/sandbox`) never free each other and are named for the
maintainer instead.

**How to apply:** `sandbox_refusals` ignores only a page's link to itself.

## 3. The ledger rule plus a list of names

A page needs a ledger entry, every revision by the account, and each revision
the ledger's creating revision or one with a bot-written summary. The
maintainer's own pages are also refused by name: `User:<account>`, `/Sandbox`,
`/sandbox`, `/sandbox/quests`, `/common.js`, `/common.css`, `/Calculator.js`.

**Why:** a ledger error then cannot expose them. A revision imported under the
account's name (`imported>BigCoight`) was made by hand on another wiki and is
not the bot's.

**How to apply:** `PROTECTED` in `sandbox_client.py`; `core/wiki/ledger.py`.

## 4. The maintainer runs the sweep

A worker writes each batch as a file and shows it; `wiki-sandbox --delete` runs
after the maintainer's go, per batch, in the session that holds it.

## Back-fill

`wiki-sandbox --backfill` entered 202 pages: those with every revision by the
account and a bot-written summary on each. 58 are also named in a script,
record or test; 144 are matched by edit summaries alone (their scripts were not
committed). Pages other editors touched, and pages with a blank or interface
summary, were left out. Pages of running workers are asked for first and left
out of every batch until their task has merged.
