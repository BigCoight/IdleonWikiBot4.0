---
task: shared-item-names
bump: minor
format: false
renderer: false
---
- Two items that share a name no longer share a page, picture or link. `Witch Hat (Halloween 2026)` (`EquipmentHats145`) and `Halloween Pumpkin (Hat)` (`EquipmentHats36`) take the wiki's name in `[wiki_names]`, so their page, picture file and `{{ItemDisplay}}` argument follow it. `wiki-pictures` reports a build in which two items in the Slab still share a name.
- The picture index refuses a row-name match whose wiki file holds the bytes of another game sprite (54 files on the newest build, among them `Witch Hat.png` for the second hat and `Halloween Pumpkin.png` for the monster). The row takes the wiki file holding its own sprite, or records that its name is taken. An item picture is drawn by the wiki's name for the item.
