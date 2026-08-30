# Hand-maintained data the game does not supply

Five folders, and **which folder a file is in says what kind of claim it
makes.** That is the whole reason the directory is not flat: a worker adding to
`names/` needs to know an entry there has to be evidenced, and a worker adding
to `layout/` needs to know one there does not.

| Folder | Files | Entries | What a file in it claims |
| --- | ---: | ---: | --- |
| `names/` | 6 files, 2 folders | 480 | *this thing is identified as X*, and the identification needs evidence |
| `tables/` | 15 | 624 | the game ships no data for this, so a person wrote it down |
| `sprites/` | 3 | 138 | which sheet is which monster, and how it is cut |
| `layout/` | 3 | 44 | you would rather look for these in one place |
| `archive/` | 1 | 53 | what a build is called |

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

Look for `WRITTEN BY CODE:` in the header before you type in one. Three places
say yes:

| | Written by | What it does to a hand edit |
| --- | --- | --- |
| `archive/versions.toml` | `archive capture`, `archive relabel` | touches one line, leaves the rest as typed |
| `names/section_indexes/*.toml` | `core.tools.reports.index_atlas` | merges: keeps every entry, drops comments between them |
| `sprites/sprite_grids.toml` | `sprites --check-grids` | fills in the `0 x 0` stub you answered, in place |

Everything else is hand-written only, and no code path leads to it.

## Adding a file

Declare its stem in `FOLDER_OF` in `repos/overrides.py`, in the folder whose
kind of claim it makes. A stem that is not declared is refused rather than
searched for in five places: a file that could be in any of them is a file
nobody has decided about.
