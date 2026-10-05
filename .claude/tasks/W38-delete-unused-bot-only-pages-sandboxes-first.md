# Task W38 — Delete unused bot-only pages, sandboxes first

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** `core/wiki/sandbox_client.py` (the delete limit), `core/cli/wiki_sandbox.py` (or a new `wiki-cleanup`), a ledger of the pages the bot creates, the sandbox pages themselves

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"Deleting" section.

## What the maintainer asked

> Scope a task to clean up any bot generated module sandboxes or template
> sandboxes that are not in use. The bot cannot currently do that, but we
> should allow it to delete bot only pages

## What there is, measured 2026-10-06

- **The bot can delete today, but only in its own user sandbox.**
  `Wiki.delete` (`core/wiki/sandbox_client.py`) refuses anything that is not a
  subpage of `User:<account>/sandbox/`, a page another account edited, or one
  linked or transcluded from outside the sandbox, all checked live. The
  command is `wiki-sandbox` (survey; `--delete` with named pages).
- **Sandboxes outside it**:

  | Where | Pages | Every revision by the bot account | Of those, in use or linked | Edited by others |
  | --- | ---: | ---: | ---: | ---: |
  | `Module:*/sandbox` | 23 | 22 | 4 | 1 |
  | `Template:*/sandbox`, `/test` | 9 | 4 | 0 | 5 |
  | `User:BigCoight/*` | 185 | 181 | 79 | 4 |

- **The bot's account is the maintainer's account.** The bot logs in as
  `BigCoight` through a bot password, so "every revision by `BigCoight`" also
  matches pages the maintainer made by hand (`User:BigCoight/common.js`,
  `common.css`, `Calculator.js`, `User:BigCoight/Sandbox`). **Authorship alone
  cannot say a page is the bot's.**

## What it builds

1. **A ledger of bot-created pages**: every page the bot creates is recorded
   (title, creation revision, the command or task that made it), and the
   existing ones are back-filled from the bot's own records (`wiki/_pages.json`,
   the sandbox scripts, the edit summaries the bot writes). A page is
   **bot-only** when it is in the ledger **and** every revision is by the bot
   account **and** each of those revisions is one the ledger or a bot summary
   accounts for.
2. **The delete limit widened, in the client, to bot-only pages that are
   unused**, in the namespaces the maintainer names (see the questions). "Unused":
   no transclusion, and no link from a content page (main, `Data:`,
   `Template:`, `Module:` outside sandboxes); a link from another sandbox page
   does not count. Checked live at the moment of deletion, as today, and no
   argument can widen it. The maintainer's own pages are refused by name
   (`User:<account>/common.js`, `.css`, any page not in the ledger).
3. **`wiki-cleanup`** (or `wiki-sandbox` extended): lists every candidate with
   its size, last edit, what links to it and why it is or is not deletable;
   deletes nothing without `--delete` and the pages named or a batch file;
   prints what it deleted. A deletion stays reversible (`Special:Undelete`).
4. **The first sweep**: the unused bot-only sandboxes in `Module:`,
   `Template:` and `User:BigCoight/sandbox/`, shown to the maintainer as a list
   and deleted with the maintainer's go per batch. The `wiki/` copies and
   `_pages.json` entries of deleted pages are removed in the same commit.

## Added 2026-10-06, from W35

The old source layer is retired: ExtraSourceData now holds rows only from six
bot sandbox drafts (`User:BigCoight/sandbox/Gaming`, `Gaming Bits`,
`Calculators/Gaming`, `W24/Divinity`, `Royal Guardian Tables/Minigames`,
`Card Review`), and `Module:SourcesQuery`'s last caller is `User:Jasaj/test`
(another editor's page: never a candidate). Those six drafts are early
candidates; once they go, `Template:Sources/datarow`, `Module:SourcesQuery`
and the ExtraSourceData table are proposed for deletion, with the maintainer's
go.

## How it runs

1. **Read-only, a stop**: the ledger's back-fill with how each page was
   matched, every candidate with its verdict, and the pages refused with why.
2. **The ledger, the client limit and the command**, with tests that a page
   outside the limit, edited by another account, in use, or not in the ledger
   is refused whatever is named.
3. **The sweep**, batch by batch, with the maintainer's go.

## Open questions

1. **Which pages may it delete beyond sandboxes?** Only sandboxes
   (`*/sandbox`, `*/test`, `User:<account>/sandbox/…`), or any unused page in
   the ledger (a data page or module the bot replaced, an old `Data:` page)?
2. **The maintainer's own pages under `BigCoight`**: refused by the ledger rule
   alone, or also by a list of names to protect?
3. **Links from other sandbox pages**: ignored when judging "in use" (the 79
   linked user sandbox pages are mostly linked from other sandbox pages), or
   counted?
4. **Who runs it**: the maintainer, or may a worker run the sweep after a go?

## Acceptance

- The bot deletes an unused bot-only page in the agreed namespaces, and
  refuses every other page, live, whatever is named.
- The maintainer's own pages are never candidates.
- The first sweep is done, every deletion listed with its reason.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
