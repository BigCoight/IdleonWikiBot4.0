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

## Keeping these in step

A copy here is not the wiki. An editor changing a page on the wiki does not
change this folder, and the two drift silently.

The editor-owned pages drift by design — `Data:Companion notes` and
`Data:Talent notes` are theirs, and the copies here are a snapshot rather than
a source. The rest should match; compare before assuming this folder is
current.
