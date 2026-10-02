# Task W23 — One wiki update command, and a notice on every page the bot draws

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** `core/cli/wiki_data.py` (or a new `wiki-update`), `core/wiki/data_pages.py`, `docs/publishing-to-the-wiki.md`, `docs/workflow.md`, `docs/guide.md`, `Template:TableNotes` and `Module:TableNotes`, the shared templates entity pages use, the system articles that lack the notice

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What the maintainer asked, as given

> Do we have documentation on how a user can update the .json files on the
> wiki? Do we have like an update-wiki command that will update all changed
> .jsons and the rest that is needed?
>
> I also need a task, perhaps the same one, to ensure that the little heading on
> pages that have bot generated data, pointing the user to the notes page, help
> page and {{outdated}} go on all bot generated table pages, in a pretty way

## What there is, measured 2026-10-02

**The update command.** `python -m idleonwikibot wiki-data --upload` builds every
bot-owned `Module:*/data.json` (57 builders; 65 data pages on the wiki) and
uploads each, then null-edits the pages that store its Cargo rows
(`_refresh`; `action=purge` does not move rows on this wiki). It:

- rewrites all of them every run: no comparison with the live page, so every
  storing page is re-saved even when nothing changed;
- does not check that the live page is the bot's last write (an editor's edit
  would be overwritten silently);
- does not re-render or check the articles that show the data;
- is one of three separate publish steps after `update` (`docs/workflow.md`
  step 5), with nothing chaining them;
- is documented in `docs/publishing-to-the-wiki.md`, whose table lists **18**
  data pages of the 57.

**The notice.** `{{TableNotes|<notes page>|…}}` (a `{{MessageBox}}`, label
DATA: "The tables on this page are drawn from game data … an edit to a table
here does not stay", linking the notes pages through `Module:TableNotes`) is on
**63 articles**. 2,674 articles read a bot data page; **2,611 have no notice**:

- **System articles, about 50**: Bosses (11), the card packs (8), Events (8),
  Colosseum (6), The Caverns (6), Dungeon (3), Arcade (2), Post Office (2),
  Bribes, The Button, Royal Guardian, Sushi Station, Forging, Wind Walker,
  Tasks (one each).
- **Entity pages, about 2,500**: item pages (the used-in and sources tables
  and the infobox), NPCs (116), enemies, Area pages (325). Their notes live in
  per-page templates (`{{NPCNote}}`, `{{QuestNote}}`, `{{EnemyNote}}`, the item
  written-source store), not a `Data:` page.
- W5 wrote the help pages (`Help:Bot Data` and subpages) and decided that a
  wrong value is flagged with `{{Outdated}}` and named on Discord. The notice
  does not mention the help page or `{{Outdated}}` today.

## How it runs

1. **Read-only, a stop**: the command's design, and the notice's design shown
   rendered at 375px and desktop: one full form for system articles, one
   compact form for entity pages, each naming the notes page or template,
   `Help:Bot Data`, and `{{Outdated}}`. With the questions.
2. **The command** (`wiki-update`, or `wiki-data` extended): build every data
   page; compare each with the live page; with `--upload`, send only the
   changed ones, **refusing a page whose live revision is not the bot's last
   write**; re-store only those pages' Cargo tables; purge the articles that
   read them and scan each for `class="error"`, `<BAD NUMBER>` and `1 in INF`;
   print a report. Without `--upload` it prints the plan and the diff summary.
3. **The docs**: `docs/publishing-to-the-wiki.md`'s table generated from
   `data_pages.BUILDERS` (a test fails when they disagree);
   `docs/workflow.md` and `docs/guide.md` give the one command after `update`.
4. **The notice, with the maintainer's go**: `Template:TableNotes` restyled; the
   compact form placed through the shared entity templates (one template edit
   reaches thousands of pages), and the full form added to the system articles
   that lack it, as one-off edits.

## Open questions

1. **The command**: a new `wiki-update`, or `wiki-data` made to do this?
2. **Entity pages**: the compact notice inside the infobox, at the foot of the
   page, or beside each bot table?
3. **Area pages** (325): the same compact form, or none?

## Acceptance

- A run with nothing changed sends nothing and says so; a run after one data
  change sends that page and re-stores only its tables.
- An editor's edit on a data page stops the run with the page named.
- The publishing guide lists every data page, kept so by a test.
- Every article that reads a bot data page shows the notice (full or compact),
  counted before and after, naming the notes page or template, `Help:Bot Data`
  and `{{Outdated}}`, readable at 375px.
