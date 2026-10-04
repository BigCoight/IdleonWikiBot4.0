---
task: W26
bump: minor
format: false
renderer: false
---
- **Every bot card reads by one style list**, written into
  `standards/wiki_editing.md` ("Cards read well (W26)") and decided with the
  maintainer on a review sheet and checklist (`context/decisions/cards_w26.md`,
  decisions 1-10):
  - a quantity before its item (`1x Crimson String`, `4.64 Kx Dead DNA`),
    in Anvil, Breeding, Colosseum, Dungeon, Events, Laboratory and Skilling;
  - name, small chips, text, then big fields (costs, materials, lists) at the
    card's foot under a rule, at the card text's size, a foot picture at the
    size its module asks up to 80 px;
  - cards in a 280 px grid at every width (4 at 1920 px, 3 at 1440, 1 on a
    phone), replacing W19's two-column list on a desktop;
  - the Main Page's frame on every card through the skin's variables, with
    no per-card shadow (repainted on scroll);
  - a table whose rows lead with a name, with two fields more, draws as cards
    (36 tables more); a row leading with a number, a step or a blank cell
    keeps a table; Alchemy vials by level, Colosseum waves, Construction salts
    and Dungeons shop are cards by their modules;
  - every table and board titled: `Module:GameTable/titles.json` (new, 126
    keys, the articles' own headings) fills a missing caption; nine tables
    with no usable name take a default in their own module; an empty
    `|caption=` is no caption.
- **Published** with the maintainer's go, each change rebuilt on the live
  text and guarded by its revid: `Module:GameTable/titles.json` (100330,
  100357), `Template:GameTable/styles.css` (100331, 100356, 100382),
  `Module:GameTable` (100332, 100358, 100361) and the subject modules
  (100333-100344, `Module:Events` again 100359). Local copies under `wiki/`
  hold the saved text; `wiki/_pages.json` gains the titles page. Every page
  using `Module:GameTable` purged after each publish (2,818, 0 failed).
- **`card_check.py` stays** (`.claude/scratch/`): renders every article drawing
  through `Module:GameTable` and reports quantities after their item, leaked
  placeholders, empty fields, narrow tables at full width, nameless cards and
  untitled tables. Before: 692 quantities after their item. After, over 339
  pages and 14,533 cards: 0 in every check but nameless, 2 (Alchemy gift's
  "Every gift" row, Breeding territories, left for the maintainer).
- **The review sheet stays**: `User:BigCoight/sandbox/Card Review` draws three
  sample cards from each table still under review (102) through
  `Module:GameTable/review` (`gt_rows=`), on the live modules; the sandbox
  drafts (`Module:GameTable/sandbox`, `Module:<subject>/sandbox`) remain from
  the review rounds. The checklist is a private Artifact.
- `test_wiki_titles` accepts `titles.json` beside `data.json` and `styles.css`.

`format: false`: no repository, model or exported data changed (the branch
changes no file under `idleonwikibot/`). `renderer: false`: no rendered logic
text moved.

The suite ran in `wt-W26` without `generated/` (the data-bound tests skipped:
511). 4,644 passed. Two fail on `main` as here:
`test_docs.py::test_the_commands_page_is_what_the_parser_renders` and
`test_wiki_titles.py::test_a_new_page_is_named_in_title_case`
(`Template:CompanionTable/price`). `ruff` passes; `mypy` reports 87 errors in
9 files, the same as `main`.
