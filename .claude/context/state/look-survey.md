# Tables on a phone and a desktop: the survey

W19's survey, measured 2026-10-02 on the live wiki, read-only. Renderings to
choose from: [`scratch/W19-renderings/index.html`](../../scratch/W19-renderings/index.html).

## How it was measured

- **Pages**: every article in `wiki-tables.json` with a table (1,131) plus every
  article transcluding a bot module that draws through `Module:GameTable` (64),
  less the `Changelog/<build>/<table>` subpages, of which 4 of about 840 were
  measured (they share one generated layout). 312 articles, 1,820 tables.
  Message boxes, infoboxes and navboxes are not counted.
- **Where**: the browser pane, each article loaded in a frame of the given width,
  collapsed sections and tabber panels opened. 375 px with the pane's phone
  emulation (Android user agent, so MobileFrontend serves the phone layout);
  1,280 px with a desktop user agent (Timeless, content column 959 px).
- **Per table**: drawn width against the content column (361 px on a phone);
  whether it scrolls in a box of its own; the narrowest column; a word broken
  across lines inside a run of letters or digits (a break at a hyphen is not
  counted).
- Collapsed tables were measured open.

## Totals

| Width | Tables | Fit | Past the column, no box of its own | Scroll in own box | Word broken |
| --- | ---: | ---: | ---: | ---: | ---: |
| 375 px | 1,820 | 1,331 | 419 on 115 articles | 17 | 5 |
| 1,280 px | 1,820 | 1,758 | 58 on 15 articles | 0 | 4 |

On a phone, 106 articles are laid out wider than the screen (up to 1,943 px on
Research), and the browser shrinks the whole article to fit, prose included.

## Causes, at 375 px

| Cause | Tables | Measured by | Form it should take |
| --- | ---: | --- | --- |
| Headers held on one line: `MediaWiki:Timeless.css` sets `th { white-space: nowrap }` on every `.wikitable` | 66 | fit once headers may wrap | The site-wide phone rule |
| More columns than a phone holds: 5 to 7 | 207 | still wider with headers wrapping | A table: compact on a phone, scrolling in its own box |
| More columns than a phone holds: 8 or more | 111 | as above | A table scrolling in its own box (Obols to 21 columns, Sailing 22, Cooking 20) |
| 1 to 4 columns, one long unbreakable cell (a picture, a figure, a link) | 35 | as above | The site-wide phone rule |
| A list of upgrades with long effect text drawn as a table | in the rows above | read from the captions | Cards or a two-column list |
| A board drawn as a table | 1 (Research's Grid, 11 columns, 1,937 px) | | A board (`p.cards`) |
| A long word in a narrow column | 5 | broken inside a word | The site-wide phone rule (the table scrolls instead of squeezing) |

## Causes, at 1,280 px

| Cause | Tables | Articles |
| --- | ---: | --- |
| 9 to 22 columns | 49 | Obols (23), Bestiary/Table (9), Weapons (5), Cooking (2), Sailing (2), Breeding, Trapping (2), Worship, Gem Shop, Alchemy |
| Long text held on one line | 9 | Spelunking objects (8), Upgrade Vault Bonuses (5 columns, 1,029 px), Arcane Cultist's Required Kills (3 columns, 1,129 px) |
| A board drawn as a table | 1 | Research's Grid (175 px a column) |
| A figure broken across lines in a narrow column | 4 | Gem to W7 Card, Magma Geode Card, Spirit Diamond Card, Valentslime Card |

## Articles, at 375 px

Columns: tables measured, tables past the column, the widest (px), its column
count, how far the article is laid out past 375 px.

| Article | Tables | Past | Widest | Columns | Page past |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3D Printer | 52 | 1 | 813 | 12 | 0 |
| Alchemy | 24 | 9 | 1,026 | 10 | 657 |
| Alchemy/High-IQ Cauldron | 37 | 1 | 372 | 4 | 4 |
| Alchemy/Kazam Cauldron | 37 | 1 | 374 | 4 | 6 |
| Alchemy/Power Cauldron | 37 | 1 | 392 | 4 | 24 |
| Alchemy/Quicc Cauldron | 37 | 1 | 368 | 4 | 0 |
| Alchemy/Vials | 2 | 2 | 673 | 6 | 305 |
| Amarok | 3 | 2 | 384 | 4 | 0 |
| Ancient Card Pack | 2 | 1 | 529 | 4 | 161 |
| Arcade | 10 | 1 | 406 | 4 | 38 |
| Arcane Cultist | 3 | 2 | 1,129 | 6 | 760 |
| Atom Collider | 2 | 1 | 901 | 4 | 533 |
| Bandit Bob | 2 | 1 | 722 | 7 | 354 |
| Bestiary/Table | 9 | 9 | 989 | 11 | 621 |
| Blunder Hills Achievements | 1 | 1 | 484 | 5 | 116 |
| Breeding | 22 | 12 | 1,130 | 16 | 762 |
| Cardboard Traps | 3 | 1 | 595 | 7 | 227 |
| Cards | 26 | 13 | 901 | 12 | 533 |
| Catching | 19 | 3 | 893 | 13 | 525 |
| Chizoar | 3 | 2 | 386 | 4 | 0 |
| Choppin | 21 | 3 | 893 | 13 | 525 |
| Classes | 10 | 2 | 562 | 5 | 194 |
| Colosseum/Astro | 6 | 1 | 426 | 5 | 58 |
| Colosseum/Chillsnap | 7 | 1 | 456 | 5 | 88 |
| Colosseum/Dewdrop | 7 | 1 | 426 | 5 | 58 |
| Colosseum/Molten | 6 | 1 | 426 | 5 | 58 |
| Colosseum/Sandstone | 7 | 1 | 443 | 5 | 75 |
| Colosseum/Whimsical | 6 | 1 | 426 | 5 | 58 |
| Construction | 46 | 8 | 847 | 12 | 479 |
| Containment of the Zrgyios | 5 | 1 | 659 | 7 | 291 |
| Cooking | 14 | 3 | 1,305 | 20 | 937 |
| Coral Kid | 2 | 1 | 399 | 4 | 31 |
| Coral Reef | 3 | 2 | 721 | 6 | 353 |
| Death Bringer | 2 | 1 | 738 | 7 | 370 |
| Divinity | 8 | 3 | 676 | 7 | 308 |
| Drop Rate | 10 | 3 | 844 | 12 | 476 |
| Dungeon Card Pack | 3 | 2 | 553 | 4 | 185 |
| Dungeons/Grandfrog's Gazebo | 29 | 1 | 581 | 6 | 213 |
| Efaunt | 3 | 2 | 372 | 4 | 0 |
| Eternal Card Pack | 3 | 2 | 489 | 4 | 120 |
| Events/Shop | 1 | 1 | 423 | 4 | 55 |
| Farming | 20 | 11 | 523 | 5 | 370 |
| Farming/Market | 2 | 1 | 389 | 4 | 21 |
| Fishing | 21 | 3 | 893 | 13 | 525 |
| Forbidden Traps | 5 | 1 | 659 | 7 | 291 |
| Forging | 8 | 1 | 527 | 7 | 159 |
| Frostbite Tundra Achievements | 1 | 1 | 511 | 5 | 143 |
| Galaxy Card Pack | 3 | 2 | 387 | 3 | 19 |
| Gaming | 6 | 1 | 770 | 5 | 402 |
| Gem Shop | 29 | 27 | 1,144 | 9 | 776 |
| Gem Shop/Limited Specials | 44 | 44 | 493 | 5 | 125 |
| Giant Monsters | 5 | 3 | 726 | 7 | 444 |
| Glimbo's Swap Meet | 2 | 1 | 420 | 3 | 52 |
| Guild Giftbox | 3 | 1 | 431 | 5 | 63 |
| Guilds | 5 | 4 | 431 | 5 | 63 |
| Hyperion Nebula Achievements | 1 | 1 | 473 | 5 | 105 |
| Island Expeditions | 3 | 1 | 468 | 3 | 100 |
| Jelly | 13 | 5 | 790 | 9 | 422 |
| Kattlekruk | 4 | 2 | 433 | 4 | 0 |
| Killroy's Slaughterhouse | 2 | 2 | 595 | 10 | 227 |
| Laboratory | 19 | 2 | 690 | 5 | 322 |
| Massive Troll | 9 | 1 | 372 | 4 | 0 |
| Massless Unit for Physics Questions | 3 | 1 | 436 | 3 | 67 |
| Masterius | 3 | 1 | 716 | 7 | 347 |
| Meaty Traps | 5 | 1 | 651 | 7 | 283 |
| Mining | 20 | 3 | 893 | 13 | 525 |
| Mr Minehead's Depth Charge | 2 | 2 | 481 | 5 | 113 |
| Natural Traps | 5 | 1 | 659 | 7 | 291 |
| Newbie Card Pack | 2 | 1 | 477 | 4 | 109 |
| Obols | 28 | 26 | 1,620 | 21 | 83 |
| Orion the Great Horned Owl's Feather Enterprise | 3 | 1 | 427 | 4 | 59 |
| Pets | 8 | 8 | 906 | 8 | 0 |
| Portal Requirements | 9 | 9 | 573 | 5 | 205 |
| Post Office | 19 | 13 | 717 | 11 | 349 |
| Prehistoric Traps | 4 | 1 | 659 | 7 | 291 |
| Quest Items | 8 | 8 | 387 | 5 | 19 |
| Research | 5 | 2 | 1,937 | 11 | 1,568 |
| Sailing | 13 | 6 | 1,000 | 22 | 631 |
| Salt Lick | 2 | 1 | 465 | 5 | 97 |
| Silkskin Traps | 4 | 1 | 595 | 7 | 227 |
| Smithing | 17 | 2 | 860 | 9 | 492 |
| Smithing/Anvil Tab 1 | 2 | 1 | 813 | 9 | 445 |
| Smithing/Anvil Tab 2 | 2 | 1 | 848 | 9 | 480 |
| Smithing/Anvil Tab 3 | 2 | 1 | 830 | 9 | 461 |
| Smithing/Anvil Tab 4 | 2 | 1 | 813 | 9 | 445 |
| Smithing/Anvil Tab 5 | 2 | 1 | 821 | 9 | 453 |
| Smithing/Anvil Tab 6 | 2 | 1 | 820 | 9 | 452 |
| Smithing/Anvil Tab 7 | 2 | 1 | 824 | 9 | 456 |
| Smolderin Card Pack | 3 | 2 | 390 | 3 | 22 |
| Smolderin' Plateau Achievements | 1 | 1 | 455 | 5 | 87 |
| Sneaking | 13 | 5 | 672 | 7 | 304 |
| Spelunking | 18 | 15 | 980 | 10 | 611 |
| Spirited Valley Achievements | 1 | 1 | 460 | 5 | 92 |
| Stamps | 5 | 5 | 918 | 5 | 550 |
| Star Signs | 4 | 4 | 548 | 5 | 179 |
| Steel Traps | 5 | 1 | 590 | 7 | 222 |
| Storage | 11 | 10 | 758 | 8 | 390 |
| Summoning | 22 | 17 | 734 | 8 | 116 |
| The Caverns/Glowshroom Tunnels | 10 | 3 | 791 | 6 | 0 |
| The Caverns/Underground Overgrowth | 10 | 1 | 459 | 5 | 0 |
| The Clamworks | 3 | 1 | 495 | 4 | 127 |
| The Rift | 3 | 2 | 779 | 6 | 411 |
| The Tome | 3 | 1 | 756 | 6 | 436 |
| Tokens | 2 | 2 | 387 | 5 | 19 |
| Tools | 7 | 7 | 925 | 13 | 557 |
| Trapping | 15 | 3 | 1,216 | 16 | 848 |
| Upgrade Vault | 2 | 1 | 1,029 | 5 | 661 |
| Valve Patented Circle Thingies | 3 | 1 | 397 | 3 | 28 |
| Vendors | 10 | 1 | 412 | 5 | 44 |
| Weapons | 5 | 5 | 1,159 | 16 | 791 |
| Wind Walker | 8 | 7 | 565 | 6 | 197 |
| Wind Walker/Enemies Drops | 0 | 0 | 0 | 0 | 455 |
| Wooden Traps | 5 | 1 | 590 | 7 | 222 |
| Worship | 20 | 4 | 1,326 | 17 | 958 |
| Yum Yum Desert Achievements | 1 | 1 | 514 | 5 | 146 |
| Zenith Market | 1 | 1 | 556 | 5 | 187 |

Articles drawing bot tables (`Module:GameTable`) with a table past the column:
34 of 64, 126 tables (hand-written tables on those articles included).
