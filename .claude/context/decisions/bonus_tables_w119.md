# Bonus tables on skill, stat and cavern pages

Measured on the live wiki, 2026-11-02:

- Post-expand include size counts a template's output once for every level it is nested in. `{{Skillingbonus}}` on Choppin: 838,822 bytes; the same lists as `{{#invoke:Bonuses|skilling}}`: 437,342. Choppin was at the 2,097,152 cap; Cooking 1,894,704, Spelunking 1,864,123.
- Alchemy: 926 KB of HTML, 680 KB of it the bonus tabs; the Wisdom stat tab alone 390 KB (318 KB include).
- A stacking chip's inline style was about 220 bytes on every row.

Rulings (the maintainer, 2026-11-02):

1. Articles call `{{#invoke:Bonuses|skilling|…}}` and `{{#invoke:Bonuses|list|…}}` directly; `Template:Skillingbonus` stays for other callers.
2. A stat's lists (Wisdom, Strength, Agility) are drawn once, on the stat's own page under `==Bonuses==`; every skill page that names the stat shows a line linking there instead of a tab.
3. Each cavern's own list is drawn on its tab with `only=`; Monument AFK Gain on each of the three monument tabs; Villager EXP on The Caverns#Camp as well as Hole Bonuses.
4. Royal Armory upgrade pictures: the game draws `RAupg<row>`; the wiki numbers its files by the upgrade's shelf, from 1. An upgrade on no shelf is not drawn by the game.

After publishing (2026-11-02): Choppin 996,517; Fishing 656,822; Catching 682,478; Laboratory 629,237; Trapping 598,758; Smithing 506,301; Worship 475,355; Alchemy 444,289 (HTML 929 KB to 476 KB); Cooking 1,600,935. Spelunking stays in the category: its own tables 1,831,903 without the bonus call, the bonus call 371,824.

Spelunking (the maintainer, 2026-11-02): the tunnel object tables are drawn by `Module:Spelunking` `p.objects` from the module's data, in place of a Cargo query with a row template whose nested calls were counted many times over. Spelunking: 1,864,066 with templates skipped by the limit, now 1,513,181 with every table drawn; out of the include-size category. Compared tunnel by tunnel with the old template in the Scribunto console: identical but for two tooltips' 14th digit (PHP's rounding of `#expr`); the shown figures are the same.
