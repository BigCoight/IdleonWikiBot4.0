# Task W7 — Give the bot image uploads and sandbox deletion, and generate the Sailing map

**Model:** Opus · **Size:** M · **Touches:** `core/wiki/client.py`, a new upload command under `core/cli/`, a map renderer under `core/`, `File:` pages

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What and why

**Three parts: the bot uploads images, it deletes pages in the maintainer's sandbox and nowhere else, and the Sailing map is the first upload.**

### 1. Image uploads

Images reach the wiki by hand today: every upload in the log is made through
MsUpload, including the ones W1's tables needed. The bot's account holds
`upload` and `reupload`. The wiki takes `png`, `gif`, `jpg`, `jpeg`, `webp` and
`svg`, up to 104,857,600 bytes. The archive holds the game's images already:
17,517 catalogued, 14,988 written, and the sprite sheets cut into GIFs.

Build an upload command on the pattern of `wiki-data`: it prints its plan and
sends nothing without `--upload`.

- **Which files.** A named list, or the files a set of bot pages links to that
  do not exist yet (red file links), each mapped to the extracted asset it is.
- **No duplicate.** Before uploading, ask the wiki for a file with the same
  SHA-1 (`list=allimages&aisha1=`). An identical file under another name is
  reported, not uploaded again.
- **No overwrite by default.** A file that exists is left alone. A new version
  of an existing file is a separate flag, needs the maintainer's go per file,
  and never replaces a file another editor uploaded without showing them both.
- **Embargoes.** Extractable is not publishable: nothing listed on
  `IdleOn:Embargoes` and its subpages is uploaded. The companion embargo covers
  internal names beginning `w7b`.
- **The description page** follows the wiki's convention for a file, agreed
  with the maintainer (question 4).

### 2. Deleting pages in the maintainer's sandbox, and nowhere else

The maintainer's sandbox holds **230 pages** (`User:<account>/sandbox` and its
subpages, measured 2026-09-28), many no longer used. The account is an admin
and holds `delete`. A deletion is reversible: the page and its history go to
the deletion archive, and `Special:Undelete` restores them.

A delete command on the same pattern: it prints its plan and deletes nothing
without `--delete`.

- **Only subpages of the logged-in account's own `User:<account>/sandbox/`.**
  The prefix is built from the account the credentials log in as, never typed,
  and a title outside it is refused **in the client**, whatever the caller
  asks. The sandbox root page is not deleted. A test proves a title outside the
  prefix is refused.
- **Refused, and listed for the maintainer:**
  - a page another account has edited: **1** today, `/quests`;
  - a page linked or transcluded from outside the sandbox: **4** today
    (Catching, Choppin, Fishing and Mining, linked from another user's
    sandbox).
- **Listed with each page:** its size, last edit, and any Cargo rows it stores.
  A sandbox page that calls a store template holds rows in that table, and
  deleting the page removes them.
- **The maintainer chooses the pages.** The plan lists every candidate; the
  maintainer names which to delete, and one go covers the pages it names. Each
  deletion carries a reason in the log.

### 3. The Sailing map

[`File:Sailing Map.png`](https://idleon.wiki/images/e/ed/Sailing_Map.png) is a
hand-made image, 944 × 460, uploaded 2022-12-27 and used on
[Sailing](https://idleon.wiki/wiki/Sailing). It lacks the two islands the game
has added since. The maintainer wants it generated from the game's own assets,
with the islands numbered automatically, so that a new island reaches the map
without anyone redrawing it.

## What the game ships, measured on 1.22

- `IslandInfo`: **17** islands, one row each.
- `IslandInfobox`: 17 rows of 7 numbers, one per island: its position on the
  map and its info box's placement.
- `SailingMapPaths`: 17 routes, each a list of points from the harbour at
  `[195, 111]`.
- Images in the bundle's asset table: `SailProgMap`, `SailProg0` …
  `SailProg16` (one per island), `Island0`, `Island1` and their `_x1` forms,
  and the `SailT*` and `IslandSail*` families.

## What to build

1. **Find how the game draws its Sailing map**: which image is the background,
   where each island sprite goes, which of `IslandInfobox`'s columns are the
   position, and whether the routes are drawn. Read it from the code that
   draws the screen, not from a guess on the numbers.
2. **Compose the map** with Pillow from the extracted assets (`images` and
   `sprites` commands), placing every island where the game does, and draw each
   island's number. The number is the island's position in `IslandInfo`,
   counted from 1, the order the Sailing page's island table uses. Check that
   against the page.
3. **Upload it** through part 1's command, as a new version of the file or a
   new file (question 1), with the maintainer's go.

## Open questions

1. **A new version of `File:Sailing Map.png`, or a new file** (`File:Sailing
   Map (Generated).png`) that the page is switched to? A new version keeps
   every link and keeps the old image in the file history.
2. **What is drawn**: the islands and their numbers only, or the routes, the
   island names, and the info boxes as well?
3. **The size**: the game's own map size, or the current 944 × 460?
4. **A file's description page**: the log shows `File uploaded with MsUpload`
   and nothing else. Add a category, a source line naming the game asset, or
   leave it bare?

## Acceptance

- The delete command's dry run lists every sandbox page with the refusals
  marked. It deletes only pages the maintainer named, and each can be restored
  from `Special:Undelete`.
- A test proves a title outside the sandbox prefix is refused by the client.

- The upload command's dry run lists every file it would send, the asset each
  comes from, and those it skips as duplicates, existing or embargoed.
- A test covers each refusal: a duplicate by SHA-1, an existing file, an
  embargoed asset.

- The generated map shows all 17 islands, numbered, each where the game draws
  it, compared side by side with the game's screen.
- Regenerating from the same build gives the same bytes.
- The upload goes only with the maintainer's go. The Sailing page renders the
  image, with no broken file link.
