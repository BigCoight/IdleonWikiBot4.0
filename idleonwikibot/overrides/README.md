# Hand-maintained data the game does not supply

Six folders, and **which folder a file is in says what kind of claim it
makes.** Each folder's own `README.md` lists its files: what each controls, the
modules that read it, whether code writes it, and the check it rests on. Those
tables are generated from the files' headers
(`python -m idleonwikibot.core.tools.reports.override_readmes`), so they cannot
go stale; `tests/test_override_readmes.py` fails when one differs.

| Folder | What a file in it claims |
| --- | --- |
| `names/` | *this thing is identified as X*, and the identification needs evidence |
| `tables/` | the game ships no data for this, so a person wrote it down |
| `sprites/` | which sheet is which monster, and how it is cut |
| `layout/` | you would rather look for these in one place |
| `archive/` | what a build is called |
| `wiki/` | how the wiki writes something this project already holds |

**Which of `tables/` and `wiki/` a file goes in is settled by what would make it
wrong.** A file whose entries the bundle could contradict is `tables/`; one only
the wiki could contradict is `wiki/`.

The split that carries information is `names/` against `layout/`. A family
binding claims the game's data says something and can be wrong about the game;
a group claims only that you would rather look for these pictures in one place,
and can only be wrong about what is useful. One needs evidence and one cannot
have any.

## Every file opens with its check

An override's claim about the game is tested against every build. The header of
each file states one of:

- `CHECKED BY:` the code that refuses or reports when a build contradicts the
  file, and what it compares;
- `NOT CHECKABLE:` why nothing in the game can contradict it (a claim about the
  wiki, a person's judgement, a choice of layout).

It also says `WRITTEN BY CODE:` -- whether a command writes the file, and what a
hand edit survives. A file that states neither check line is refused by
`tests/test_override_readmes.py`.

## Two of them are folders, not files

`names/save_indexes/` is one file per save container and
`names/section_indexes/` one file per shipped section. They read back as one
list -- nothing above `repos/_core/overrides/` can tell -- and what the split buys
is that a regeneration touching `HolesInfo` cannot rewrite the file holding
`RANDOlist`. Each has its own `README.md`, which carries the check line.

## Adding a file

Declare its stem in `FOLDER_OF` in `repos/_core/overrides/loader.py`, in the folder
whose kind of claim it makes, give it its header, and regenerate the folder's
README. A stem that is not declared is refused rather than searched for in six
places: a file that could be in any of them is a file nobody has decided about.
