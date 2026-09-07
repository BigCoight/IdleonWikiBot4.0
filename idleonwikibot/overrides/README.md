# Hand-maintained data the game does not supply

Six folders, and **which folder a file is in says what kind of claim it
makes.** That is the whole reason the directory is not flat: a worker adding to
`names/` needs to know an entry there has to be evidenced, and a worker adding
to `layout/` needs to know one there does not.

| Folder | Files | Entries | What a file in it claims |
| --- | ---: | ---: | --- |
| `names/` | 13 files, 2 folders | 1,606 | *this thing is identified as X*, and the identification needs evidence |
| `tables/` | 21 | 705 | the game ships no data for this, so a person wrote it down |
| `sprites/` | 3 | 78 | which sheet is which monster, and how it is cut |
| `layout/` | 4 | 78 | you would rather look for these in one place |
| `archive/` | 1 | 55 | what a build is called |
| `wiki/` | 4 | 3,564 | how the wiki writes something this project already holds |

Entries are counted as the file reads back: one per item of an array of tables,
one per key of a plain table.

`wiki/` is the one whose claim is not about the game. An entry there can only be
wrong on a published page, and its evidence is what the wiki's own templates do
rather than what the bundle says -- which is why it is not in `tables/`.

**Which of the two a file goes in is settled by what would make it wrong.** A
file whose entries could be contradicted by the bundle is `tables/`; one that
could only be contradicted by the wiki is `wiki/`. `wiki_pages.toml` holds page
titles and equipment sets the wiki chose, `wiki_prose.toml` is what the wiki's
own pages say, `wiki_bonus_tabs.toml` is which tab a bonus is shown under, and
`number_templates.toml` is which template a published number goes through. The
game contradicts none of them.

The split that carries information is `names/` against `layout/`. A family
binding claims the game's data says something and can be wrong about the game;
a group claims only that you would rather look for these pictures in one place,
and can only be wrong about what is useful. One needs evidence and one cannot
have any.

`names/port_map.toml` is in `names/` because a rename is an identification: it
says *3.0's `DungItemRepo` is 4.0's `DungeonItemRepo`*, and `port_coverage`
raises unless it names a section both repositories actually read. What it
identifies is one of our own classes rather than something in the game, which
is why the folder's line above says "this thing" and not "this thing the game
ships".

## Two of them are folders, not files

`names/save_indexes/` is one file per save container and
`names/section_indexes/` one file per shipped section. They read back as one
list -- nothing above `repos/overrides.py` can tell -- and what the split buys
is that a regeneration touching `HolesInfo` cannot rewrite the file holding
`RANDOlist`. Each has its own `README.md`.

## Every file says whether code writes it

Look for `WRITTEN BY CODE:` in the header before you type in one. **All 111 files
carry the line and 70 of them say yes**, so the header is the answer and this
table is a summary of it -- read the file.

| | Written by | What it does to a hand edit |
| --- | --- | --- |
| `archive/versions.toml` | `archive capture`, `archive relabel` | touches one line, leaves the rest as typed |
| `names/asset_families.toml` | `naming --write-proposals` | appends only; an entry already here is never touched |
| `names/logic_inputs.toml` | `naming --write-proposals` | appends only; an entry already here is never touched |
| `names/save_indexes/*.toml` (37) | `naming --write-proposals` | appends only; an entry already here is never touched |
| `names/section_indexes/*.toml` (28) | `core.tools.reports.index_atlas` | merges: keeps every entry, drops comments between them |
| `sprites/sprite_grids.toml` | `sprites --check-grids` | fills in the `0 x 0` stub you answered, in place |
| `wiki/wiki_prose.toml` | `wiki-prose` | rewrites the whole file from the live wiki; nothing typed in survives, and nothing typed in belongs there |

Everything else is hand-written only, and no code path leads to it.

**The answer is per file and not per folder**, which is why the header is where
it is. `sprites/` is three files and only one of them is written: `sprite_grids`
is filled in by `sprites --check-grids`, `sprite_groups` and `sprite_sheets` are
hand-written only. A rule about the folder would be wrong about two of its three
files.

## Adding a file

Declare its stem in `FOLDER_OF` in `repos/overrides.py`, in the folder whose
kind of claim it makes. A stem that is not declared is refused rather than
searched for in six places: a file that could be in any of them is a file
nobody has decided about.
