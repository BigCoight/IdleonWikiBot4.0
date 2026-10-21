# The nested changelog over every archived build

Decisions for the nested `Changelog/<build>` page drawn from every archived build, and for replacing the per-repository pages (`Changelog/<build>/<repository>`). Asked on the 1.22 → 1.23 rows (2026-10-21).

## 1. The page nests by place

Area → system → subsystem (where the game has one) → table (a repository's rows) → row. Every table carries its full place (`["World 6", "Sneaking", "Jade Emporium"]`) and every row the key its table uses.

## 2. A table is named without its place's words

Leading words of a repository's name that its place already says are dropped: under Jade Emporium, `Jade Emporium Order` is `Order`; under Luminous Menagerie, `Menagerie Rank` is `Rank`; under Statues, `Statue Flair` is `Flair` (a word matches its plural). A name is never stripped to nothing. The full name stays in the data (`table`).

- **Why**: the fold above already names the place; repeating it makes every line under World 6 read "Sneaking …".

## 3. A level with one child is one fold

A chain of single children is drawn as one fold named by its path (`Sailing › Artifacts`), and a table alone in its place takes the place's name (`Statues`, `Weekly Battles`).

## 4. The words are system and table; the top cards are the systems

What the page called a "system" is a table (one repository). A system is the game's (Luminous Menagerie, with its six tables). The cards at the top of the page are one per system, under their area; `NEW SYSTEM` marks a system none of whose tables had rows on the older build, `NEW TABLE` a new table in a system that was there. The final look is agreed on the sandbox render.

## 5. A page per archived build

Every consecutive pair in the archive's capture order is its own page, hotfixes included: `Changelog/1.00a`, `Changelog/1.20d`. 1.00 is compared with O2.35, the build before it.

## 6. `Changelog/<build>` becomes the module call

The page's text (today `{{Patchnote/display|X}}`, a list of its subpages) is replaced by `{{#invoke:Changelog|build|X}}`, as one-off article edits with the maintainer's go per batch; a build with no page yet gets one. No bot marker is stamped.
