# Task W103 — Item pictures from the picture index, not guessed from the name

**Model:** Sonnet 5.5 · **Effort:** high · **Size:** M

GOAL: an item's infobox picture is the file the picture index found for its sprite, so a page title that differs from the picture's name (`Halloween Pumpkin (Premium Helmet)`, the `(Dungeon)` copies, any future shared name) still shows its picture, with one place to change: the picture index.

RULES: [`standards/merge_review.md`](../standards/merge_review.md); [`standards/wiki_editing.md`](../standards/wiki_editing.md) (widely used pages, sandbox first, saved once each, a go per write); [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md).

Now: `Module:ItemBox`'s `picture(name, kind)` writes `File:<name>.png` from the ItemData Cargo row's `Name`. The picture index (`generated/exported/<v>/pictures.json`, `core/wiki/picture_index.py`) already maps each sprite to its wiki file (`EquipmentHats36` → `Halloween Pumpkin.png`), but the item data does not carry it. A stopgap is live: `File:Halloween Pumpkin (Premium Helmet).png` redirects to `File:Halloween Pumpkin.png`; remove it once this lands.

- The item subject publishes `picture` for each item whose index file is not `<name>.png` (other rows leave it out), read from `PictureIndex`.
- `Module:Item`'s `FIELDS` and `Template:ItemDataStore` carry it as `Picture`; the ItemData table is rebuilt once (`cargorecreatetables`, paced).
- `Module:ItemBox` queries `Picture` and draws `one.Picture or name`; galleries (`GALLERY`) unchanged.
- List every item whose infobox picture changes, from the dry run, before any write.

READ: `idleonwikibot/subjects/item.py`; `idleonwikibot/core/wiki/picture_index.py`; `wiki/Module_Item.lua`; `wiki/Module_ItemBox.lua`; `Template:ItemDataStore` (live).

TOUCH: `idleonwikibot/subjects/item.py`, its tests, `wiki/Module_Item.lua`, `wiki/Module_ItemBox.lua`, `wiki/Template_ItemDataStore.wiki`.

NOT: other subjects' pictures; the picture index itself.

OPEN QUESTIONS: none.

DONE WHEN: the dry run lists the items whose picture changes; the three wiki pages are drafted, run through the Scribunto console on the hat, a dungeon copy and an ordinary item, and saved once each with the maintainer's go (data page first, the table rebuilt, then `Module:ItemBox` last); the stopgap redirect is deleted; `.claude/logs/W103.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
