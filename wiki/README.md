# Wiki pages this project does not generate

The templates, modules and editor-owned data pages that make the wiki read from
Cargo. **The bot never writes these**: it writes `Module:X/data.json` and
nothing else, which is enforced by `data_pages.only_data`.

They are kept here so a page lost on the wiki can be restored, and so a change
to one is reviewable alongside the code that produces the data it reads.

`docs/publishing-to-the-wiki.md` explains the arrangement and the wiki
constraints that shape it.

## Filenames

A wiki title cannot be a filename on Windows: `Module:Talent/data.json` holds a
colon and a slash. Each file is named for its page with `:` and `/` replaced by
`_`.

| File | Page |
|---|---|
| `Template_CompanionStore.wiki` | `Template:CompanionStore` |
| `Template_CompanionTable_row.wiki` | `Template:CompanionTable/row` |
| `Module_Talent.lua` | `Module:Talent` |
| `Data_Talent_notes.wiki` | `Data:Talent notes` |

## Companions

| File | Page | Written by |
|---|---|---|
| `Template_CompanionStore.wiki` | `Template:CompanionStore` | a person |
| `Template_CompanionNote.wiki` | `Template:CompanionNote` | a person |
| `Module_Companion.lua` | `Module:Companion` | a person |
| `Data_Companions.wiki` | `Data:Companions` | a person |
| `Data_Companion_notes.wiki` | `Data:Companion notes` | **editors** |
| `Template_CompanionTable.wiki` | `Template:CompanionTable` | a person |
| `Template_CompanionTable_row.wiki` | `Template:CompanionTable/row` | a person |
| `Template_CompanionTable_image.wiki` | `Template:CompanionTable/image` | a person |

## Talents

| File | Page | Written by |
|---|---|---|
| `Template_TalentStore.wiki` | `Template:TalentStore` | a person |
| `Template_TalentTabStore.wiki` | `Template:TalentTabStore` | a person |
| `Template_TalentNote.wiki` | `Template:TalentNote` | a person |
| `Module_Talent.lua` | `Module:Talent` | a person |
| `Module_TalentTab.lua` | `Module:TalentTab` | a person |
| `Data_Talents.wiki` | `Data:Talents` | a person |
| `Data_Talent_tabs.wiki` | `Data:Talent tabs` | a person |
| `Data_Talent_notes.wiki` | `Data:Talent notes` | **editors** |
| `Template_TalentTable.wiki` | `Template:TalentTable` | a person |
| `Template_TalentTable_row.wiki` | `Template:TalentTable/row` | a person |
| `Template_TalentTable_icon.wiki` | `Template:TalentTable/icon` | a person |
| `Template_TalentFromStore.wiki` | `Template:TalentFromStore` | a person, optional |
| `Template_TalentFromStore_row.wiki` | `Template:TalentFromStore/row` | a person, optional |

## Gem shop

| File | Page | Written by |
|---|---|---|
| `Template_GemShopStore.wiki` | `Template:GemShopStore` | a person |
| `Template_GemShopNote.wiki` | `Template:GemShopNote` | a person |
| `Module_Gemshop.lua` | `Module:Gemshop` | a person |
| `Data_Gem_shop.wiki` | `Data:Gem shop` | a person |
| `Data_Gem_shop_notes.wiki` | `Data:Gem shop notes` | **editors** |
| `Template_GemShopTable.wiki` | `Template:GemShopTable` | a person |
| `Template_GemShopTable_row.wiki` | `Template:GemShopTable/row` | a person |
| `Template_GemShopTable_image.wiki` | `Template:GemShopTable/image` | a person |

`Module:Gemshop` and its data page already existed and are replaced rather than
added. The module used to format the tables itself and the data was shaped for
that, so **the module and the data page must be pasted together** — either one
alone leaves the page blank. `Template:Gemshop/head` is retired by
`Template:GemShopTable`, which opens its own table.

## Tome

| File | Page | Written by |
|---|---|---|
| `Template_TomeStore.wiki` | `Template:TomeStore` | a person |
| `Template_TomeNote.wiki` | `Template:TomeNote` | a person |
| `Module_Tome.lua` | `Module:Tome` | a person |
| `Data_Tome.wiki` | `Data:Tome` | a person |
| `Data_Tome_notes.wiki` | `Data:Tome notes` | **editors** |
| `Template_TomeTable.wiki` | `Template:TomeTable` | a person |
| `Template_TomeTable_row.wiki` | `Template:TomeTable/row` | a person |

The notes page was built from the table already on `The Tome`, so every link
and note on it is an editor's, carried across rather than retyped.

## NPC quests

New pages are named in Title Case; the sentence-case ones above predate that
convention and are expected to move.

| File | Page | Written by |
|---|---|---|
| `Template_QuestStore.wiki` | `Template:QuestStore` | a person |
| `Template_QuestNote.wiki` | `Template:QuestNote` | a person |
| `Module_Quest.lua` | `Module:Quest` | a person |
| `Data_Quests.wiki` | `Data:Quests` | a person |
| `Template_NPCQuestTable.wiki` | `Template:NPCQuestTable` | a person |
| `Template_NPCQuestTable_Row.wiki` | `Template:NPCQuestTable/Row` | a person |
| `Data_NPCNotes.wiki` | `Data:NPCNotes` | a person, a view only |
| `Template_NPCNotes_Row.wiki` | `Template:NPCNotes/Row` | a person |

**Notes are not on a data page.** A quest's note is written on its NPC's own
article with `{{QuestNote|<number>|note=...}}`, keyed on the NPC and the quest's
position. `Data:NPCNotes` queries them back for review and stores nothing.

**A new table rather than a replacement.** `QuestData` sits beside the old
`Quests`, which `Template:Quest` still fills from typed calls, so nothing
breaks while both exist. `Quests` can be dropped once `Template:Quest` and
`Template:Quest/head` are retired.

**`Template:QuestTable` is somebody else's** — it already exists, queries the
old `Quests` table and is transcluded on eight pages. It is left alone, which
is why the display template here is called `NPCQuestTable`. It takes the same
parameters, so moving a page across is a change of name and nothing else.

### Before retiring anything, count the transclusions

| Template | Transcluded on |
|---|---|
| `Template:Quest` | 95 pages |
| `Template:Quest/head` | 137 pages |
| `Template:quest/row` | 107 pages |
| `Template:Usedin` | 500+ pages |

`quest/row` is on 107 pages, which is why the new row template reproduces what
it draws rather than replacing it.

## NPC infobox and dialogue

| File | Page | Written by |
|---|---|---|
| `Template_NPCStore.wiki` | `Template:NPCStore` | a person |
| `Module_NPC.lua` | `Module:NPC` | a person |
| `Data_NPCs.wiki` | `Data:NPCs` | a person |
| `Template_NPCNote.wiki` | `Template:NPCNote` | a person, called on articles |
| `Template_NPCInfobox.wiki` | `Template:NPCInfobox` | a person |
| `Template_NPCInfobox_Box.wiki` | `Template:NPCInfobox/Box` | a person |
| `Template_DialogueStore.wiki` | `Template:DialogueStore` | a person |
| `Module_NPCDialogue.lua` | `Module:NPCDialogue` | a person |
| `Data_NPCDialogue.wiki` | `Data:NPCDialogue` | a person |
| `Template_NPCDialogueTable.wiki` | `Template:NPCDialogueTable` | a person |
| `Template_NPCDialogueTable_Row.wiki` | `Template:NPCDialogueTable/Row` | a person |

**The infobox is the one piece not rendered before shipping.** A portable
infobox reads its values from the template's own parameters, and a Cargo query
supplies those only when the template actually exists, which cannot be arranged
from outside the wiki.

### Deferred: a used-in table of our own

`Template:Usedin` has a quests section, and it is **commented out**. It matched
an item by looking for `>ItemName<` inside the rendered Requirements cell —
a substring search against expanded HTML, which breaks on any item whose name
sits inside another's.

The decision (2026-09-03) is to build a used-in table the way these others are
built rather than restore that. Nothing here blocks it: the quest rows already
carry requirements and rewards, and a later run can add the item lists a real
join needs.

## Help pages

| File | Page | Written by |
|---|---|---|
| `Help_Bot_Data.wiki` | `Help:Bot Data` | a person |
| `Help_Bot_Data_Notes.wiki` | `Help:Bot Data/Notes` | a person, index rows by `.claude/scratch/w5_help_index.py` |
| `Help_Bot_Data_Sources.wiki` | `Help:Bot Data/Sources` | a person |
| `Help_Bot_Data_Tables.wiki` | `Help:Bot Data/Tables` | a person |

`.claude/scratch/w5_check_help.py` compares every documented parameter with the live
template. Run it before a change to these pages is written to the wiki.

## Keeping these in step

A copy here is not the wiki. An editor changing a page on the wiki does not
change this folder, and the two drift silently.

The editor-owned pages drift by design — `Data:Companion notes` and
`Data:Talent notes` are theirs, and the copies here are a snapshot rather than
a source. The rest should match; compare before assuming this folder is
current.

## Putting these on the wiki

`wiki-pages` creates them, from `_pages.json` beside them — which names each
file's page because the filename cannot be turned back into a title. `_` stands
for a colon in `Template_TomeStore.wiki`, a slash in
`Template_TomeTable_row.wiki` and a space in `Data_Talent_notes.wiki`, and no
rule recovers which. A test holds the manifest and the folder in step.

```bash
python -m idleonwikibot wiki-pages --subject Tome
```

**Created, never edited.** A page already on the wiki is reported and left
alone: after the first write it belongs to whoever maintains it. `--overwrite`
rewrites one anyway, for a template still being designed — off by default,
asked for by name, and the diff is printed first.

**None of these carries the generated marker.** The marker promises that the
next run replaces the page, which is true of `Module:X/data.json` and false of
everything here.

**Nothing in this folder may be an article.** Every title is under `Template:`,
`Module:`, `Data:` or `Help:`, and `wiki-pages` refuses any other namespace. That is what
bounds `--overwrite`: these pages carry no marker, so the marker guard is not
what protects an article from being rewritten from here — the namespace is.

To point an article at a table once it exists, `wiki-edit-once` takes one page
and one file, prints the diff and asks. It writes no marker and records no
ownership: the article stays its editors'.
