# Events: where the data lives, the editions, and the page plan (W3 part 1)

Measured 2026-09-28. Game: the archive's 53 builds, 1.00 to 1.22, each bundle
read in release order, and each build's sections under `generated/sections/`.
Wiki: the live revisions listed under *Counts*, read through `api.php`.
Offsets are byte offsets into the 1.22 bundle unless a build is named. `OLA[n]`
is `a.engine.getGameAttribute("OptionsListAccount")[n]`; `D` is
`a.engine.getGameAttribute("DummyNumber")`. Item names are `ItemRepo`'s on 1.22.

Scripts, all read-only, under `.claude/scratch/`:

| Script | Reads | Gives |
| --- | --- | --- |
| `w3_read_event_pages.py` | every `Events*` page, its revision, the Cropfall search | page texts |
| `w3_recount_tables.py` | those texts, W6's parser and cached template roles | tables and rows per page |
| `w3_changelog_dates.py` | `Changelog/1.00`–`1.22`, `Changelog/2020`–`2026` | release and event dates |
| `w3_event_editions.py` | every archived bundle and its sections | each event kind per build (`editions.json`) |
| `w3_event_changes.py` | `editions.json` | each kind where it changes between builds |
| `w3_event_shops.py` | `editions.json` | each edition's shop, from its own build |
| `w3_links.py` | backlinks of the `Events` titles, `Template:Sources/datarow` | link counts |

## 1. Counts

Re-measured on the live pages with the W6 inventory's parser: **63 tables, 1,134
rows on 11 `Events/` pages**, equal per page and per table to the inventory of
2026-09-27. No page has been edited since (latest edit 2026-08-19).

| Page | Tables | Rows | Kind 1 | Kind 2 | Kind 3 | Kind 4 | `Sources/datarow` | Revision | Last edit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Events/Giftmas | 12 | 263 | 132 | 20 | 111 | 0 | 111 | 92042 | 2026-02-27 Crimsonfox |
| Events/Anniversary | 7 | 218 | 112 | 18 | 88 | 0 | 88 | 93121 | 2026-04-21 Crimsonfox |
| Events/Summer Break | 14 | 218 | 161 | 0 | 52 | 5 | 52 | 89008 | 2025-07-19 Yairzzz |
| Events/Valenslimes Day | 9 | 134 | 70 | 11 | 53 | 0 | 53 | 92614 | 2026-03-26 Crimsonfox |
| Events/Spring Splendor | 2 | 69 | 34 | 0 | 35 | 0 | 35 | 81477 | 2025-02-12 Kiokurashi |
| Events/Falloween | 2 | 55 | 27 | 0 | 28 | 0 | 28 | 81475 | 2025-02-12 Kiokurashi |
| Events/Easter | 8 | 52 | 35 | 0 | 13 | 4 | 13 | 81474 | 2025-02-12 Kiokurashi |
| Events/Shop | 1 | 45 | 45 | 0 | 0 | 0 | 0 | 93674 | 2026-08-19 Dancy29 |
| Events/Goldrush | 3 | 32 | 21 | 11 | 0 | 0 | 0 | 92812 | 2026-03-29 Crimsonfox |
| Events/iOS Release | 3 | 29 | 10 | 0 | 14 | 5 | 14 | 81646 | 2025-02-12 Kiokurashi |
| Events/Idle Skilling Crossover | 2 | 19 | 10 | 0 | 9 | 0 | 9 | 81644 | 2025-02-12 Kiokurashi |
| **Total** | **63** | **1,134** | **657** | **60** | **403** | **14** | **403** | | |

- `Events` (revision 83102) holds no table and 2 `Sources/datarow` calls
  (Steam Cap, Steamy Time Candy, "Steam Launch Event"); with them the family's
  kind 3 is the inventory's 405.
- `Events/Valentslimes Day` (revision 81332, created 2025-02-09) is
  `#REDIRECT [[Events/Valenslimes Day]]`.
- `Events/Cropfall` does not exist; no title starting `Events/` other than the
  thirteen above exists.
- Kind 3 is the `Sources/datarow` store rows (Cargo `ExtraSourceData`): 403 on
  the event pages. Their `Link=` targets: `Events/Giftmas` 108,
  `Events/Anniversary` 88, **`Events/Valentslimes Day` 53** (the redirect),
  `Events/Summer Break` 52 (plus 2 from the Giftmas page), `Events/Spring
  Splendor` 35, `Events/Falloween` 28, `Events/iOS Release` 14, `Events/Easter`
  13, `Events/Idle Skilling Crossover` 9, `Events/Giftmas#Dig Locations` 1.

## 2. Where each kind lives in the game

One code site per kind, shared by every event; an edition is the state of these
sites in the build that ran it. Repository names marked *proposed* are Task 5's
mapping (`wiki-table-sources.md`, Appendix G) for Task 6, which has not built
them.

| Kind | Code site (1.22) | The line that defines it | Repository |
| --- | --- | --- | --- |
| Running event and its end | `ActorEvents_345` static `p._customBlock_eventStatus` @7743249 | `return"CropFun"==u.getServerVarLoadString("EventActive")&&(1789974e6>c.asNumber(…"NONdummies")[10])\|\|…<1789974e6+864e5*Math.max(0,u.getServerVarLoad("EventTimerBypass")))?"On":"NahOff"` | **gap** |
| Event names, box, end sentence, pets | `x._customBlock_RunCodeOfType` (`ActorEvents_12`) @4027127, from 1.09a | `if("Event_Game_Name"==e)return"Singed_Cards";if("Event_BoxDrop"==e)return"Quest109";if("Event_BigPetName"==e)return"Verminous";if("Event_BoxDropNAME"==e)return"Baskets";if("Event_EndedSentence"==e\|\|"Event_EndedSentence2"==e)return"Event_ends_Sept_14th";…"Event_SpectacularPetType"==e)return"174";…"Event_SpectacularPetCost"==e)return"375"` | **gap** |
| Event box drop from monsters | `ActorEvents_1._event_KILL` @3442708 | `"On"==""+p._customBlock_eventStatus()&&…&&12<c.asNumber(…"Lv0")[0])&&50>c.asNumber(OLA[29])&&(1==c.randomInt(1,0\|Math.max(3,3+Math.round(2*Math.floor(Lv/25)+20*Math.floor(Lv/300))))&&(q._customBlock_DropSomething(""+x._customBlock_RunCodeOfType("Event_BoxDrop"),1,…)` | **gap** |
| 50th box of the day, candles | same branch, @3442958 | `50==OLA[29]&&(OLA[325]=Math.round(c.asNumber(OLA[325])+1),…"That's_all_50_daily_"+…+"_collected,_you've_earned_a_FREE_PLAY_at_the_"…)`; on every box drop, `D.contains(…"InventoryOrder"),"Quest111")\|\|q._customBlock_DropSomething("Quest111",1,…)`, the same for `Quest114`, and `Quest119` once an account (`OLA[615]=1`) | **gap** |
| Event box loot | `ActorEvents_38._customEvent_OpenEventBox` @8346878, `…2` @8388879, `…3` @8428924; item → trigger dispatch @8067678 | branch per `_TRIGGERtext`; one draw, ascending thresholds. Giftmas 2025: `t=c.randomFloatBetween(1,100)…20>D?(DummyText2="PremiumGem",500<OLA[25]?…randomInt(1,3):150<OLA[25]?…randomInt(3,4):…randomInt(15,20)):55>D?(DummyText2="GfoodcouponS",…randomInt(5,50))` | `EventBoxRepo` (proposed) |
| Event item summons | same functions: `EasterGoldEgg`, `EasterCandyBunny`, `OpenSummerOyster`, `OpenLoveLetter` | `37>D?DummyText2="mushG":58>D?…"babayaga"…` with `t=c.randomFloatBetween(0,100)` | `EventBoxRepo` (proposed) |
| Box items opened outside the three functions | `ActorEvents_38` inventory dispatch: Gem Envelope `Quest71` @8162856, Skeleton Key `Quest120` @8210402 (from 1.19) | `"Quest71"==…){if(r=a.engine,_=c.randomFloatBetween(0,100),…,.01>D)for(i=0;10>i;)…DummyText2="PremiumGem",DummyNumber=1e3`; `"Quest120"==…).22>c.randomFloat()?…OLA[383]+1:.16>c.randomFloat()?…OLA[324]+1:…t=125*Math.pow(2,Math.floor(9.65*Math.pow(c.randomFloat(),5)))…OLA[75]` | **gap** |
| Minigame selector | `ActorEvents_670.init` @12271955 | `this._GenINFO.push(4)` = `_GenINFO[213]`: 0 wheel, 1 ticket, 2 score game (trigger `"j"`), 3 coin slots, 4 card game (trigger `"l"`) | **gap** |
| Minigame odds | `ActorEvents_670.init`, `_GenINFO[242]` @12296341 (1.00–1.00d: a draw-time literal `this._DT1="…"` @10950083 in 1.00) | `this._GenINFO.push("1.318%,2.561%,8.992%,22.050%,32.918%,32.161%")` | **gap** (the mapping records chances as "not in the game's data"; they are, one string per build) |
| Minigame prizes | `ActorEvents_670._event_Events` @11771695 (wheel `_GenINFO[146]`, ticket), `._event_7` @11791594 (coin slots), `._customEvent_OwlStuffz` @12119350 (`"j"`, `"l"`) | wheel tier 0: `0==this._GenINFO[146]?(OLA[310]=…+10,OLA[324]=…+10,w._customBlock_GiveItem("EquipmentNametag30",1,new l)` | `EventMinigamePrizeRepo` (proposed) |
| Minigame ribbons | inline in the ticket chain (1.04: `DummyNumber2=15` placed on the `Ribbon` shelf) and `p._customBlock_ActionBlock("GiveCookRibbon","none",16,0)` in `"j"` | — | `EventMinigamePrizeRepo` (proposed); both forms must be read |
| Jackpot pity | `ActorEvents_266._event_Drawing` @6388424 (set), `ActorEvents_670` @11624916 (decrement) | `OLA[344]=59`; `OLA[344]=Math.round(c.asNumber(OLA[344])-1)`; display `"Jackpot_Guaranteed_in_"+OLA[344]+"_plays!"` | **gap**; start value unlabelled (§8) |
| Shop upgrades | `CustomLists.NinjaInfo[39]` | pairs `[name_@_description, price]`, 56 in 1.22 | `EventShopRepo` (Task 5, built) |
| Shop lineup | `ActorEvents_670.init` @12289655 | `this._GenINFO.push("10 7 53 30 19 13 55 37 51 43 54 52".split(" "))`, four to a page through `_GenINFO[219]` | Task 6 (brief row 2); `EventShopLineupRepo` optional in the mapping |
| Daily Dig | `ActorEvents_91` chat, `"dig"`, @13542560–13554449 | location and prize from the server string `EventFun` = `id,map,node,x,type,amount`; type 0 gems (25 drops of amount/25), 1 event plays (`OLA[325]`), 2 Prisma Bubbles (`OLA[383]`), 3 two drops of the event box (amount/2 each), 4 two drops of `Quest89` Event Points; `25>OLA[386]` | mechanism: **gap** (small); dates, maps, prizes: server-side, the wiki's |
| Event card and its bonus | `CustomLists` card rows @14157219 | `["cropfallEvent1","Y20","6","+{%_Gold_Food_Effect_(Passive)","4"]` | `CardRepo` (held) |
| Event monster tables | `MonsterDrops` `xmasEvent`…`anni5Event1` | `luckEvent2 = [["COIN","0.5","69","N/A"],["CardsY2","0.00","1","N/A"],["EquipmentNametag33","0.01804","1","N/A"],["EquipmentNametag34","0.03360","1","N/A"],…]` | `EnemyTableRepo` (held) |
| Event NPCs and quests | `scripts.DialogueDefinitions`, `…2` | Giftmas_Blobulyte, Loveulyte, Egggulyte, Coastiolyte, Falloween_Pumpkin, Bubbulyte, Bort, Luckulyte, Keymaster | `NpcRepo`, `QuestNameRepo` (held) |
| Idle Skilling Crossover rewards | `ActorEvents_345`, `"GiveIdleSkillingReward"==e` @7868986 | tier 5: `for(var nt=0;11>nt;)…DropSomething("PremiumGem",50,…)`; tier 4 `DropSomething("Timecandy9",5…)`, `DropSomething("Pearl4",25…)` | `CrossoverRewardRepo` (proposed by the mapping; not in Task 6's brief) |

Rules the table rests on:

- **The game holds the running edition, and every branch keeps its last
  edition until the next edition rewrites it.** No site carries an edition
  number or a date other than the end epoch in `_customBlock_eventStatus`. An
  older edition is read from the build that ran it.
- A box chance is (upper − lower) / (draw high − draw low): `randomFloatBetween(1,100)`
  divides by 99, `randomFloatBetween(1,102)` by 101.
- The odds string is displayed for the live minigame only; one string per
  build.
- The last branch of each `OpenEventBox*` function runs into the function's
  tail; its literal diffs at 1.04, 1.07 and 1.09 are the tail, not the chain.

## 3. Editions and the builds that ship them

Dates: the wiki's section titles and `Changelog/<year>`; **end** from the
epoch in `_customBlock_eventStatus` where a build holds it. Build ranges are
measured: the first and last archived build holding the edition's state of a
site. "Read" is the build part 2 draws from: the last archived build of a
game version released on or before the edition's end.

| Edition | Ran | Server key, end (code) | Builds holding it | Read |
| --- | --- | --- | --- | --- |
| Summer Break 2025 | 2025-06-07 – 06-26 | `SummerFRlessgo`, 2025-06-26 08:01:01 UTC | all kinds 1.00–1.00d; score game (Buried Treasure) 1.00–1.05a; cooler 1.00–1.18c | 1.00, not recommended (§6 Q1) |
| Cropfall 2025 | 2025-11-09 (v1.00b) – 11-24 | `WeeklyDealz`, 2025-11-24 07:59:57 UTC | 1.00e–1.03c; basket 1.00e–1.20b; wheel prizes 1.00e–1.22 | 1.02 |
| Giftmas 2025 | 2025-12-08 – 12-31 | `SummerSummer`, 2025-12-31 14:47:51 UTC (start test 2025-12-01 14:47:51) | 1.04–1.05a; ticket prizes 1.04–1.12a; gift 1.04–1.22 | 1.04c |
| Valenslimes Day 2026 | 2026-02-26 – 03-09 | `LovelyDovey`, 2026-03-09 17:00 UTC | 1.06–1.08; score game 1.06–1.18c; choco box 1.06–1.22 | 1.07 |
| Goldrush 2026 | 2026-03-17 – 03-27 | `NowayyyYes`, 2026-03-27 07:00 UTC | 1.09–1.12a; coin slots and Edible Coin 1.09–1.22 | 1.09a |
| Anniversary 2026 (5th) | 2026-04-17 – 05-04 | `EventioG`, 2026-05-04 07:00 UTC | 1.13–1.18c; ticket and box 1.13–1.22 | 1.14a |
| Summer Break 2026 | 2026-06-21 – 07-08 | `SummerFunner`, 2026-07-08 19:00 UTC | 1.19–1.20b; score game, cooler, Skeleton Key 1.19–1.22 | 1.19b |
| Cropfall 2026 | 2026-08-26 – 09-21 | `CropFun`, 2026-09-21 07:00 UTC; the game's sentence says "Event_ends_Sept_14th" | 1.20c–1.22 | 1.22 |

Earlier editions. Their code is in the archive only where no later edition
rewrote the branch:

| Edition | Ran (wiki) | In the archive |
| --- | --- | --- |
| Giftmas 2020 | 2020-12-29 – 2021-01-22 | none: no open branch names `Quest30` Giftmas Box in any build |
| Giftmas 2021 | 2021-12-12 – 2022-01-01 | `Xmas2021` branch, unchanged in all 53 builds |
| Giftmas 2024 | 2024-12-06 – 2025-01-03 | `OpenGiftmasPresent24`, `OpenGiftmasGold24`, unchanged in all 53; wheel, odds and shop in none |
| Anniversary 2024 (3rd) | 2024-04-02 – 04-22 | none |
| Anniversary 2025 (4th) | 2025-04-02 – 04-26 | box 1.00–1.12a ("Happy_4th_Anniversary_Idleoneer!"); ticket prizes 1.00–1.03c; odds and shop in none |
| Summer Break 2021, 2023, 2024 | see §4 | none |
| Valenslimes Day 2021, 2023 | see §4 | none |
| Valenslimes Day 2025 | 2025-02-08 – 03-02 | choco box 1.00–1.05a; wheel prizes 1.00–1.00d; odds and shop in none |
| Easter 2021 | 2021-04-08 – 04-20 | none |
| Easter 2022 | 2022-04-21 – 05-01 | `EasterEgg`, `EasterGoldEgg`, unchanged in all 53 |
| Falloween 2021 | 2021-11-01 – 11-15 | quest only (`NpcRepo`) |
| Falloween 2023 | 2023-10-21 – 11-06 | `OpenSummerCooler2` (Falloween Treat), unchanged in all 53 |
| Spring Splendor 2023 | 2023-05-24 – 06-11 | `OpenSpringBox`, unchanged in all 53 |
| iOS Release 2022 | 2022-08-12 – 08-26 | `iOSbox` and the Gem Envelope handler, unchanged in all 53 |
| Idle Skilling Crossover 2022 | from 2022-09-15 | reward branch, unchanged in all 53 |
| Steam Launch Event 2021 | — | datarows on `Events` only |

What differs between editions, build against build:

| Site | Change | First build |
| --- | --- | --- |
| Box drop item | `Quest49` Summer Cooler → `Quest109` Cropfall Basket → `Quest113` Giftmas Gift → `Quest40` Choco Box → `Quest117` Edible Coin → `Event_BoxDrop` | 1.00, 1.00e, 1.04, 1.06, 1.09, 1.09a |
| Box drop roll | 1 in `max(4, 4 + 3⌊Lv/25⌋ + 30⌊Lv/300⌋)` → 1 in `max(3, 3 + 2⌊Lv/25⌋ + 20⌊Lv/300⌋)` | 1.00e |
| Box drop gate | adds `12 < Lv0[0]` | 1.20c |
| Selector `_GenINFO[213]` | 2 → 0 → 1 → 2 → 3 → 1 → 2 → 4 | 1.00, 1.00e, 1.04, 1.06, 1.09, 1.13, 1.19, 1.20c |
| Odds string | `1.108%,1.712%,5.354%,15.590%,36.634%,39.602%` → `1.70%,3.17%,5.74%,14.25%,34.06%,41.08%` → `2.50%,2.65%,5.85%,14.30%,34.50%,40.20%` → `1.962%,2.974%,8.311%,20.177%,36.885%,29.691%` → `1.804%,3.360%,12.264%,21.445%,26.757%,34.370%` → `2.037%,3.015%,10.008%,17.336%,28.168%,39.436%` → `1.776%,3.306%,9.540%,22.315%,37.079%,25.981%` → `1.318%,2.561%,8.992%,22.050%,32.918%,32.161%` | same eight builds |
| Wheel prizes | Lovely Day Nametag, Valenslime Chest (Valenslimes 2025) → Cropfall Nametag, Cosmic Balls, arcade balls, Funny 2hr Feather | 1.00e |
| Ticket prizes | Spectacular 4th Year Nametag, 4th Anniversary Bag, Gold Balls 8,000/4,000 → Gingerbread Nametag, Alpine Beanie, Statue Coupons, Funny 2hr Slices → score tiers 5,555/3,500/2,000/1,250/750 with the 5th, 4th and 3rd anniversary nametags | 1.04, 1.13 |
| Score game `"j"` prizes | Deadbones Nametag, Buried Treasure Chest, Prisma Bubbles (Summer 2025) → Lovely Day and Sweet Chocolate Nametags, Gold Balls (Valenslimes 2026) → All That Glitters Nametag, Treasure Nametag, Skeleton Keys, ribbons 16/14/13 (Summer 2026) | 1.06, 1.19 |
| Coin slots, card game | added: Pot of Gold / Emerald Nametags; Singed Nametag, Skeleton Keys | 1.09, 1.20c |
| Shop lineup | `21 1 10 19 18 2 20 17` → `24 5 9 22 23 4 25 26` → `3 14 12 7 15 16 30 32 27 28 29 31` → `0 34 21 10 35 33 37 38 39 36 31 28` → `2 8 20 41 11 13 19 42 27 29 40 43` → `9 22 24 45 4 17 18 44 36 39 46 47` → `0 1 6 12 15 23 26 48 28 31 49 50` → `10 7 53 30 19 13 55 37 51 43 54 52` | 1.00, 1.00e, 1.04, 1.06, 1.09, 1.13, 1.19, 1.20c |
| `NinjaInfo[39]` | 22 → 27 → 33 → 40 → 44 → 48 → 51 → 56 upgrades; price changes at 1.09 (Extra Page 22→20, Storage Vault 32→40, Ribbon Connoisseur 35→55, Smiley Statue 30→70), 1.18 (Monumental Reverence 100→175), 1.19 (Golden Tome 25→35, Village Encouragement 30→40, Secret Pouch 27→30, Summoning Star 30→50, Royal Vote Button 25→35, Omega Bubble 75→90), 1.20c (Storage Chest 15→20, Ribbon Connoisseur 55→60, Smiley Statue 70→90, King of the Rack 30→35); index 32 is a second "Plain Showcase", "Get +2 more Legend Talent PTS for World 7", in 1.04–1.05a (index 26 Plain Showcase is the trophy slot) and is named Legend Scroll from 1.06 | per column |
| Jackpot pity start `OLA[344]` | 58 → 38 → 49 → 39 → 48 → 52 → 59 | 1.00, 1.00e, 1.04, 1.06, 1.09, 1.13, 1.19 |
| `3rdYearAnni` (Anniversary Box) | `EquipmentHats1116` → `EquipmentHats116` (Goldberry); 4th → 5th anniversary contents | 1.00e; 1.13 |
| `OpenChocoBox` | Rose Cape (`EquipmentCape8` Giant Rose) at 500 → `EquipmentNametag32` Sweet Chocolate Nametag; hats 113, Beg1, 34 → 128, 129, 48; `Quest39` Lovey Dovey Letter → `Pearl6` Divinity Pearl; Gem 3–6 → 7–11 / 2–4 above 500 | 1.06 |
| `OpenSummerCooler` | 700th → 500th; `Quest88` Golden Oyster roll removed; `EquipmentHats139` Sun Hat added; Gem Envelope upper bound 58 → 58.2, Summer Shovel Nametag 58.7 → 58.62, the cards' branch 95.5 → 98 | 1.19 |
| Golden Oyster (`OpenSummerGoldenOyster`) | 3 / 2 / 1 Event Points at `2>D` / `20>D` / else → always 1 | 1.19 |
| `OpenCropfallBasket` | Carrotman Mask, Falloween Nametag (`EquipmentNametag9`), Real Civil Engineer Helmet → Fudd Hat, Strawbiggy, Hotdog Hero; gems 1–3 / 3–4 / 12–14 (above 400 / above 150 / else) → 1–2 / 3–4 / 12–15 (above 400 / above 100 / else); 400th keeps `EquipmentNametag9` | 1.20c |
| `EasterCandyBunny`, `OpenSummerOyster` | map checks added (maps 73, 166, 306; no odds changed) | 1.19 |

## 4. Per event

Each event: its kinds, the builds, what differs, and what only the wiki knows.
"Wiki only" items are quoted with their section and line on the revision in §1;
part 2 carries each word for word. Prose that restates a changelog entry is the
wiki's text and moves with its edition.

### Giftmas

- **Kinds:** box `Quest113` Giftmas Gift (`OpenGiftmasPresent25`, Box3); ticket
  "Starry Night Delight" (selector 1); shop (lineup 1.04); Giftmas Present
  `Quest92` and Golden Gift `Quest91` (2024, Box2); 2021 box `Quest64`
  (`Xmas2021`); Giftmas Blobulyte quests (`NpcRepo`); card `xmasEvent4`
  `CardsY21` Big Ol Giftmas Box Card (`CardRepo`).
- **Editions:** 2020, 2021, 2024, 2025. 2025 is in 1.04–1.05a; 2021 and 2024 box
  branches in all 53 builds; 2020 in none.
- **Differs:** 2025 matches the wiki in every measured row (ticket odds, six
  prize tiers, 23 gift rows, 12 shop rows at 1.04 prices). 2024 Present: golden
  foods are `"FoodG"+randomInt(1,4)` (Jam, Kebabs, Meat Pie, Nomwich) with a
  1-in-6 Golden Cake, where the wiki lists Kebabs, Meat Pie, Nomwich, Ham,
  Cake; event foods are `"FoodEvent"+randomInt(1,4)` including Mistleberries,
  where the wiki has Critter Numnums. 2024 Golden Gift: 24 HR (wiki 12 HR),
  72 HR (wiki 24 HR), Large Balloon ×3 (wiki ×4), and the ring/nametag/hat
  branch overwritten to Cosmic Time Candy for this trigger. 2021: game cards
  0.1616 + 0.0606, Helmet stone 0.1111, event foods 0.0606 each; wiki 23 %,
  10 %, 6 % in all.
- **Wiki only:**
  - Section titles with dates: L1 "Giftmas 2025 (December 8, 2025 - December 31, 2025)"; L169 "Giftmas 2024 (December 6, 2024 - January 3, 2025)"; L342 "Giftmas 2021 (December 12, 2021 - January 1, 2022)"; L414 "Giftmas 2020 (December 29, 2020 - January 22, 2021)".
  - Images: `File:Giftmas 2021 Event.png` (L2, L170, L343), `File:Giftmas_banner.png` (L415), `File:Giftmas 2025 Ticket.png` (L12), `File:Giftmas Wheel.png` (L178).
  - 2025 announcement bullets L4–L9 (the text of Changelog v1.04).
  - L30 "Jackpot Guaranteed in 50 Tries" (game start value 49, §8).
  - Shop dividers L46 "Obtaining all bonuses from regular shop unlocks Blackmarket", L56 "Obtaining all bonuses from Blackmarket unlocks Forbidden Aisle" (the page names are the wiki's).
  - L66 and L210 "Unspent {{ItemDisplay|Event Point}} will carry over to the next event."
  - **Dig Locations (2025)**, L120–L165: "Must be in Pizza 1 server to dig for prizes." (the game's dialogue says the same) and 20 rows: December 8 The Mimic Hole Giftmas Gift 50×; December 9–10 Froggy Fields 50×; December 11 Snowfield Outskirts 50×; December 12 Poopy Sewers 50×; December 13 Hollowed Trunk 50×; December 14 Dessert Dunes 70×; December 15 Rollin' Tundra 40×; December 16 Freefall Caverns 50×; December 17 TV Outpost 30×; December 18 The Oasis 60×; December 19 Grand Owl Perch 40×; December 20 Djonnuttown 70×; December 21 Trappers Folley 40×; December 22 The Great Molehill 50×; December 23 Spore Meadows 20×; December 24 Pincer Plateau 20×; December 25–28 Froggy Fields 200×; December 28–29 Picnic Bridgeways 30×; December 30 Companion Park 50×; December 31 Froggy Fields Gem 400×.
  - 2024 bullets L172–L175; the 2024 wheel table L180–L195 and shop L198–L209 (not in the archive).
  - 2021 text L345–L349 and **Daily Login Gifts** L380–L411 (Dec 16–25, 10 rows; no code grants them).
  - 2020 text L417–L433 including the quoted developer message L423–L427, the box table L436–L473, `{{QuestTable|npc=Giftmas Blobulyte}}` L434.
  - 111 datarows L475–L589; L525–L526 link Golden Gift candies to `Events/Summer Break`.

### Anniversary

- **Kinds:** box `Quest85` Anniversary Box (`3rdYearAnni`, Box2); ticket
  (selector 1; "5th Year Ticket", 2025 "Spectacular tickets" per the box
  dialogue); shop; cards `anni4Event1` `CardsY19`, `anni5Event1` `CardsY24`.
- **Editions:** 2024 (3rd), 2025 (4th), 2026 (5th). 2026 in 1.13–1.18c; 2025 box
  in 1.00–1.12a and ticket prizes in 1.00–1.03c; 2024 in none.
- **Differs:** 2026 matches the wiki in odds, six prize tiers and 12 shop rows
  at 1.13 prices; Monumental Reverence rises 100 → 175 at 1.18, after the
  edition. The wiki has **no 2026 box table**; 1.13–1.22 hold it (hats 135, 108,
  133, 134, 117, 115, 116, 109, 80; 500th → 5th Anniversary IdleOn Nametag).
  2025: box table equals 1.00 (§9), including the "NOTHING" row, which is the
  code's `EquipmentHats1116` (not an item); prize tiers equal 1.00's ticket chain.
- **Wiki only:**
  - Titles: L1 "5th Anniversary Celebreation (April 17, 2026 - May 4, 2026)"; L109 "4th Anniversary Celebration (April 2, 2025 - April 26, 2025)"; L238 "3rd Anniversary Celebration (April 2, 2024 - April 22, 2024)".
  - Images: `File:5th Anniversary Celebration banner.png` L2, `File:4th Anniversary Celebration Banner.png` L110, `File:3rd Anniversary Celebration Banner.png` L239.
  - 2026 bullets L4–L9, including L7 "Every 5 minutes, a random player online will win an exclusive pet like Riptide or even Glunko Supreme! You can see a full list of recent winners by holding down on your Green Candle item!".
  - L27 "Jackpot Guaranteed in 50 Tries"; L144 "Jackpot Guaranteed in 60 Wheel Spins".
  - **Dig Locations (2026)** L65–L106: "Must be in Pizza 1 server to dig for prizes." and 18 date rows, April 17 – May 4, 2026, with Area and Prize empty.
  - 2025 text L112–L125 (L112 reads "Celebration for the 3rd year anniversary of Idleon."), the shop given as bullets L115–L125 pointing to `Events/Shop`; 2024 text L241–L243.
  - Caption L129 "Wheel Spin Prizes" (2025).
  - 88 datarows from L333.

### Summer Break

- **Kinds:** box `Quest49` Summer Cooler (`OpenSummerCooler`, Box2); Golden
  Oyster `Quest88`; Beach Oyster `Quest50` summons; score game "Buried
  Treasure" (selector 2, trigger `"j"`); Skeleton Key `Quest120` (2026); shop;
  Coastiolyte quests; cards `SummerEvent1/2`.
- **Editions:** 2021, 2023, 2024, 2025, **2026 (not on the page)**. 2025: every
  kind in 1.00–1.00d. 2026: 1.19–1.20b.
- **Differs:** 2025 cooler equals 1.00 except Gold Food Coupon quantity (code 2,
  wiki 1); 2025 shop equals 1.00 (8 upgrades, 2 pages); 2025 Golden Oyster
  (wiki 19 rows) is in no build: 1.00 gives 3/2/1 Event Points, 1.19 gives 1;
  the wiki has no 2025 Buried Treasure table, which 1.00 holds (odds
  `1.108%…`, Deadbones Nametag top prize). Shop page's "Summer Break (2026)"
  names the 2026 edition the page lacks.
- **Wiki only:**
  - Titles: L2 "Summer Break (June 7, 2025 - June 26, 2025)"; L173 "Summer Break (August 10, 2024 - August 26, 2024)"; L328 "Summer Break (August 12, 2023 - August 28, 2023)"; L408 "Summer Break (June 26, 2021 - July 18, 2021)".
  - L5 and L176 "each dropped Cooler decreases its chance to drop" (the game's roll depends on character level, not on the count; carried as the wiki's).
  - L6, L178 "{{ItemDisplay|Gold Pocketwatch}} can't be used during event."; L177 "50th {{ItemDisplay|Summer Cooler}} drop of the day guarantees to additionally drop one {{ItemDisplay|Event Point}}".
  - L22 "Obtaining all Items from Event Shop unlocks Blackmarket with additional purchases:".
  - 2024 shop L181–L192, cooler L195–L275, oyster L277–L326; 2023 text L331–L334 and tables L336–L405; 2021 weeks L413–L416, tables L421–L490.
  - 52 datarows.

### Valenslimes Day

- **Kinds:** box `Quest40` Choco Box (`OpenChocoBox`, Box1, draw 1–102); score
  game "Bittersweet Bites" (selector 2, 2026); wheel (2025); Lovey Dovey Letter
  `Quest39` summons (`OpenLoveLetter`); shop; Loveulyte quests; cards
  `loveEvent`–`loveEvent3`.
- **Editions:** 2021, 2023, 2025, 2026. 2026 in 1.06–1.08; 2025 box in
  1.00–1.05a and wheel prizes in 1.00–1.00d.
- **Differs:** 2026 matches in odds and all six tiers; shop differs on Higgs
  Boson (1.06: 150, wiki 200). The tier-2 nametag is `EquipmentNametag32`
  "Sweet Chocolate Nametag"; the wiki writes "Choco Nametag". 2025 box equals
  1.00 in all 25 rows.
- **Wiki only:**
  - Titles: L2 "Valenslimes Day (February 26, 2026 - March 9, 2026)"; L98 "(February 8, 2025 - March 2, 2025)"; L205 "(February 14, 2023 - Feburary 24, 2023)"; L213 "(February 24, 2021 - March 8, 2021)".
  - Images: `File:Valenslimes day 2026 banner.png` L3, `File:Valenslimes day banner.png` L99, L206, L214, `File:Valenslimes Day Wheel.png` L106.
  - 2026 bullets and the numbered list of play sources L5–L13.
  - L31 "Jackpot Guaranteed in 50 Tries"; L124 "Jackpot Guaranteed in 50 Wheel Spins".
  - **Dig Locations (2026)** L68–L95: "Must be in Pizza 1 server to dig for prizes." and 11 rows: February 26 Spore Meadows Choco Box 20×; February 27 Valley Of The Beans 30×; February 28 Steep Sheep Ledge 50×; March 1 Dessert Dunes "+2 Event Plays (Bittersweet Bites)"; March 2 Poopy Sewers 30×; March 3 Birch Enclave 50×; March 4 Froggy Fields 100×; March 5 TV Outpost "+1 Event Play (Bittersweet Bites)"; March 6 Tunnels Entrance 100×; March 7 Freefall Caverns 50×; March 8 The Base Of The Bark 200×.
  - 2025 bullets L101–L103, wheel table L108–L125, 2025 shop L128–L139.
  - 2023 text L208 and `{{QuestTable|npc=Loveulyte}}`; 2021 text L216 ("up to 30 … per day"), the two `{{Quest/row}}` quests L218–L221, the 2021 box percentages L223–L246.
  - 53 datarows, all `Link=Events/Valentslimes Day{{!}}…`.

### Goldrush

- **Kinds:** box `Quest117` Edible Coin (`GoldrushEventBox`, Box3, draw 1–102);
  coin-slot game "Pots o' Gold" (selector 3); Lucky Candle `Quest111`; shop;
  Luckulyte; cards `luckEvent1/2` (`luckEvent2` also holds the two top odds).
- **Editions:** 2026, in 1.09–1.12a; the box branch and coin chain stay to 1.22.
- **Differs:** odds and shop (12 rows) match; tier 2 Gold Balls: code
  `OLA[75]+12500`, wiki "12000x". The wiki has **no Edible Coin table**.
- **Wiki only:** L1 "Goldrush (March 17, 2026 - March 27, 2026)"; `File:Goldrush 2026 banner.png` L2; bullets L4–L13; L31 "Jackpot Guaranteed in 50 Tries"; **Dig Locations** L68–L95 with 11 date rows (March 17–27, 2026), Area and Prize empty. No datarows.

### Easter

- **Kinds:** box `Quest42` Egg Capsule (`EasterEgg`); Goldegg `Quest44` and
  Gummy Bunny `Quest43` summons; Egggulyte quests; cards `EasterEvent1/2`.
- **Editions:** 2021, 2022. The 2022 state is in all 53 builds.
- **Differs:** draw 1–100 (/99) against the wiki's percentages (48 % Gummy Bunny
  is 47/99); Bunny Ears: the game rolls
  `c.randomInt(1,0|Math.max(500-3*OLA[25],1))` and discards the value
  (`EquipmentHats56` is not in the branch). Goldegg spawns match exactly (draw
  0–100).
- **Wiki only:** L1 "Easter (April 21, 2022 to May 1, 2022)"; L67 "Easter (April 8, 2021 - April 20, 2021)"; L5–L11 "Differences from previous times:" list; L13, L72 prose; L43 the Bunny Ears footnote; comments L42 and L58 ("Search for "EasterEgg" in the code."); the two 2021 `{{Quest}}` blocks L74–L91 (`nocargo=true`); 13 datarows.

### Falloween

- **Kinds:** box `Quest79` Falloween Treat, opened by `OpenSummerCooler2`;
  Falloween Pumpkin quests; card `fallEvent1`.
- **Editions:** 2021 (quests only), 2023 (all 53 builds).
- **Differs:** Gold Food Coupon ×5: game (31−25)/99 = 0.0606, wiki 0.02;
  other rows match within the /99 convention.
- **Wiki only:** L1 "Falloween (October 21, 2023 - November 6, 2023)"; L68 "Falloween (November 1, 2021 - November 15, 2021)"; L4–L8 bullets; L73–L74 the quoted developer note; 28 datarows.

### Spring Splendor

- **Kinds:** box `Quest75` Spring Baggie (`OpenSpringBox`); Bubbulyte quest; cards `springEvent1/2`.
- **Edition:** 2023, all 53 builds. **Differs:** the wiki uses /100 (0.2) where the game gives /99 (0.1919); rows otherwise match.
- **Wiki only:** L1 "Spring Splendor (May 24, 2023 - June 11, 2023)"; L4–L5 bullets; `{{QuestTable|npc=Bubbulyte}}` L7; 35 datarows.

### iOS Release

- **Kinds:** box `Quest70` Phone Box (`iOSbox`); Gem Envelope `Quest71` (inline handler).
- **Edition:** 2022, all 53 builds. **Differs:** Gem ×2 and Gem Envelope ×2 in
  code, no quantities on the wiki; the "0.033333333 chance for Apple Launch
  Hat" note: the branch draws `c.randomInt(1,0|Math.max(400-2*OLA[25],30))` and
  discards it. Gem Envelope: 0.01 % → 10 × 1,000 gems matches.
- **Wiki only:** L1 "iOS Release (August 12, 2022 - August 26, 2022)"; L5 the Phone NPC bundle; L29 note; L44 the Gem Envelope range note; 14 datarows.

### Idle Skilling Crossover

- **Kinds:** reward tiers 0–9 and wait days (`GiveIdleSkillingReward`), all 53 builds unchanged; Keymaster (`NpcRepo`).
- **Differs:** tier 4 Cosmic Time Candy ×5 in code, ×2 on the wiki.
- **Wiki only:** L1 "Idle Skilling Crossover (September 15th 2022 to ?)"; L4–L8 bullets (code redemption, Keymaster at Slip Slidy Ledges); the "Unlock Requirement" column (Idle Skilling milestones); L35 "Note: For the final task to unlock {{ItemDisplay|Idle Skiller}}, you need to reach Tee Hee 16 to unlock the code."; 9 datarows.

### Shop

- **Kinds:** `NinjaInfo[39]` (`EventShopRepo`) and the lineup per edition.
- **Differs:** prices are the build's; the page's "Source" column and its
  bracketed prices ("32 (40)", "35 (55)", "30 (70)", "15 (20)") are the wiki's
  history. Measured: Storage Vault 32 until 1.08, 40 from 1.09; Ribbon
  Connoisseur 35 → 55 (1.09) → 60 (1.20c); Smiley Statue 30 → 70 → 90; Bubble
  Broth 20 in every build (the "15" precedes 1.00). "More Storage" is in no
  build's `NinjaInfo[39]`. From the archive, the Source column is computable for
  Summer Break 2025 onward (8 lineups); for example Supreme Wiring was also sold
  in Cropfall 2025 and Fossil Meritocracy in Cropfall 2025 and Summer Break 2026.
- **Wiki only:** L1 intro; the Source column for editions before 1.00; the notes "Works like Sacred Methods Pack from [[Gem Shop]]" and the price tooltips.

### Cropfall

- **Kinds:** box `Quest109` Cropfall Basket (`OpenCropfallBasket`, Box2); 2025
  Prize Wheel (selector 0); 2026 "Singed Cards", High/Low (selector 4, trigger
  `"l"`); shop (NPC `Bort`, "Bort_The_Cornhusk"); card `cropfallEvent1`
  `CardsY20` Bort The Cornhusk Card, "+{%_Gold_Food_Effect_(Passive)".
- **Editions:** 2025 (1.00e–1.03c), 2026 (1.20c–1.22).
- **Game values:** 2025 odds `1.70%,3.17%,5.74%,14.25%,34.06%,41.08%`; tiers EP 10
  + Cosmic 10 + Cropfall Nametag, EP 4 + Cosmic 4 + 500 arcade balls, EP 3 +
  Cosmic 2 + Funny 2hr Feather ×30, EP 2 + Cosmic 1 + 150 arcade balls, EP 1 +
  Feather ×5, EP 1 + 30 arcade balls; shop (1.02) Bonus Points 20, Sleepy Joe
  Armstrong 25, Coin Stacking 15, Friendly Slot 12 | Fossil Meritocracy 45,
  Supreme Wiring 45, Coolral 30, Plain Showcase 35. 2026 odds
  `1.318%,2.561%,8.992%,22.050%,32.918%,32.161%`; tiers EP 10 + Cosmic 5 +
  Singed Nametag, EP 7 + Cosmic 2 + Skeleton Key ×2, EP 4 + Cosmic 1 + Skeleton
  Key, EP 3 + Funny 2hr Slice ×12, EP 2 + Statue Coupon 2,500, EP 1 + Statue
  Coupon 1,000; shop 12 upgrades (§3 lineup `10 7 53 …`). Basket: draw 1–100,
  400th basket → `EquipmentNametag9` in both editions.
- **Wiki knows:** no page. `Changelog/2025` v1.00b "Wheel Event (November 9,
  2025)" and `Changelog/2026` v1.20d "Cropfall Event (August 26, 2026)" hold
  the announcements; no Daily Dig is recorded for either edition.

## 5. The page plan

Titles are free (`Events/Cropfall` has no page and no link; no `Events/*/<year>`
page exists). Each edition subpage keeps the wiki's section of that edition
word for word, with its generated tables in place of the typed ones where the
edition is archived.

**Every event:**

- `Events/<Event>` (hub): what the event is, the mechanics common to its
  editions (box, daily 50, event plays, the minigame by name, the shop, Daily
  Dig), the NPC's `{{QuestTable|npc=…}}` where the quests are the same across
  editions, and an **editions table**: edition → subpage, dates, box, minigame,
  banner. No per-edition table stays on the hub.
- `Events/<Event>/<Year>` (edition): the section title's date range, the banner,
  the announcement text, then the tables, the Dig Locations, and the edition's
  `Sources/datarow` calls with `Link=` pointed at the subpage (`Source=`
  unchanged).
- Generated tables come from **one subject**, `Module:Events/data.json`, built by
  `core/wiki/subjects/events.py`, rows keyed by edition and each edition naming
  the build it is read from (the **Read** column of §3). The page draws them
  with `{{#invoke:Events|prizes|edition=…}}`, `|shop|`, `|box|box=…`. Every
  amount through `{{Numdisplay}}`, every chance through `{{Chancedisplay}}`,
  prices written in full (field `plain`).

| Subpage | Holds | Generated from | Moves verbatim |
| --- | --- | --- | --- |
| `Events/Giftmas/2025` | ticket odds and prizes, shop, Giftmas Gift loot | 1.04c: `EventMinigamePrizeRepo` + odds (gap 2), `EventShopRepo` + lineup, `EventBoxRepo` | L1–L9, L12, L30, L66, Dig Locations L120–L165, datarows L562–L589 |
| `Events/Giftmas/2024` | wheel, shop, Present, Golden Gift | — | L169–L340, datarows L508–L561 |
| `Events/Giftmas/2021` | box, login gifts | — | L342–L412, datarows L490–L506 |
| `Events/Giftmas/2020` | box, quests | — | L414–L474, datarows L475–L487 |
| `Events/Anniversary/2026` | ticket, shop, **box (new: the wiki has none)** | 1.14a | L1–L106, datarows of 2026 |
| `Events/Anniversary/2025` | wheel/ticket prizes, shop list, box | — | L109–L236 |
| `Events/Anniversary/2024` | box | — | L238–L332 |
| `Events/Summer Break/2026` | **new**: Buried Treasure odds and prizes, shop, cooler, Golden Oyster, Skeleton Key | 1.19b | none; Changelog v1.19 text as the announcement, labelled |
| `Events/Summer Break/2025` … `/2021` | as today | — | L2–L172, L173–L327, L328–L407, L408–L491 |
| `Events/Valenslimes Day/2026` | Bittersweet Bites, shop, Choco Box **(2026 contents, new)** | 1.07 | L2–L96 |
| `Events/Valenslimes Day/2025` … `/2021` | as today | — | L98–L203, L205–L212, L213–L247 |
| `Events/Goldrush/2026` | Pots o' Gold, shop, **Edible Coin loot (new)** | 1.09a | L1–L96 |
| `Events/Easter/2022`, `/2021` | as today | — | L1–L66, L67–L143 |
| `Events/Falloween/2023`, `/2021` | as today | — | L1–L67, L68–L76 |
| `Events/Cropfall/2025` | Prize Wheel, shop, basket | 1.02 | Changelog v1.00b text, labelled |
| `Events/Cropfall/2026` | Singed Cards, shop, basket | 1.22 | Changelog v1.20d text, labelled |

- **Spring Splendor, iOS Release, Idle Skilling Crossover** (one edition each,
  none from an archived run): the page stays as it is, no subpage. Alternative:
  `/2023`, `/2022`, `/2022` for uniformity.
- **`Events/Shop`** stays one page. Its table can be drawn from `EventShopRepo`
  on 1.22 with the Source column computed from the eight archived lineups and
  the wiki's pre-1.00 entries kept; that is a separate change, not in this plan.
- **`Events`**: gains a Cropfall entry. No Cropfall banner file is on the wiki;
  one comes from the maintainer (pictures are uploaded by the maintainer).
- **Cropfall hub** `Events/Cropfall`: the Cropfall Basket (50 a day from any
  monster, 400th basket guarantee), the event plays (+1 at 50 baskets, timer),
  the NPC Bort The Cornhusk and the shop, the card Bort The Cornhusk Card, and
  the editions table (2025 Prize Wheel, ended 2025-11-24; 2026 Singed Cards,
  ended 2026-09-21).
- Box loot of pre-archive editions whose branch is still in every build
  (Giftmas 2024, Giftmas 2021, Easter 2022, Falloween 2023, Spring Splendor
  2023, iOS Release 2022) stays typed; the measured differences in §4 go to the
  maintainer as a list, not onto the page.

## 6. The brief's three questions

**Q1. Past editions.** *Recommendation:* generate an edition's tables from the
build that ran it for the **eight editions the archive ran** (Cropfall 2025 to
Cropfall 2026, the **Read** column of §3), and move the wiki's text word for
word to the subpage for every earlier edition. Measured on real rows: Giftmas
2025, Goldrush 2026 and Anniversary 2026 shops equal their builds exactly, and
their minigame odds equal the build's odds string digit for digit; the same
tables differ from 1.22 in 9 prices and 1 description, which is why each
edition reads its own build and not the current one. The pre-1.00 editions whose code survives in
1.00 (Summer Break 2025, Valenslimes Day 2025 box, Anniversary 2025) are also
moved verbatim: 1.00 postdates them by four to seven months, and the Summer
Break 2025 Golden Oyster table equals no build. Their measured matches (§9) are
a check, not a source. 1.00 also holds the Summer Break 2025 Buried Treasure
odds and prizes, which the wiki lacks; adding them to `Summer Break/2025` is a
choice for the maintainer.

**Q2. The hub.** *Recommendation:* `Events/Giftmas` becomes an overview: what
the event is, the mechanics its editions share, the quest table where the NPC's
quests do not change, and the editions table linking every subpage with dates,
box and minigame. It keeps no edition's table, no Dig Locations and no
datarow; the latest edition is one row of the editions table like the others,
so a new edition adds a subpage and one row. Side by side on the Giftmas page
today: 12 tables and 111 datarows on one page, of which the hub would keep none;
`Events/Giftmas` keeps its 82 backlinks by staying the overview.

**Q3. `Events/Valenslimes Day` or `Events/Valentslimes Day`.** *Recommendation:*
`Events/Valenslimes Day` stays, and the subpages go under it.
`Events/Valentslimes Day` is already a redirect to it (revision 81332). The
game spells the event "Valenslimes": `"Happy_Valenslimes_Day!_If_you_open_500_of_these…"`
in the Choco Box dialogue, `Valenslime_Chest`, "summon some Valenslimes"; its
one "Valentslime" is the monster's name. The changelog writes "Valenslimes
Day". The redirect's 58 backlinks come from the page's own 53 datarows
(`Link=Events/Valentslimes Day{{!}}…`) shown on item pages; pointing those
links at the edition subpages removes the traffic through the redirect, which
then stays for old links.

## 7. For the Master Architect: gaps

Kinds no repository carries or is proposed to carry. None is built here.

1. **Minigame odds** — `ActorEvents_670.init` push into `_GenINFO[242]`
   (`this._GenINFO.push("1.318%,…")`, @12296341); in 1.00–1.00d a draw-time
   literal `this._DT1="1.108%,…"` (1.00 @10950083). Belongs with
   `EventMinigamePrizeRepo`; the mapping records chances as not in the game.
2. **Minigame selector** — `this._GenINFO.push(4)` at index 213 in
   `ActorEvents_670.init`; tells which prize chain is the live edition's.
3. **Running event and its end** — `p._customBlock_eventStatus` in
   `ActorEvents_345` (@7743249): server key and end epoch per build.
4. **Event names block** — `x._customBlock_RunCodeOfType("Event_*")`
   (@4027127, from 1.09a): game name, box item, box plural, end sentence, big
   pet name, spectacular pet type and cost.
5. **Event box drop from monsters** — `ActorEvents_1._event_KILL` (@3442708):
   level gate, daily cap `OLA[29]`, the roll, the item; the 50th box's +1 play
   (`OLA[325]`); the candle and token drops `Quest111`, `Quest114`, `Quest119`.
6. **Box items opened outside `OpenEventBox*`** — Gem Envelope `Quest71`
   (`ActorEvents_38` @8162856) and Skeleton Key `Quest120` (@8210402, from
   1.19); Task 6's brief names only the three functions.
7. **Jackpot pity** — `OLA[344]` start value (`ActorEvents_266._event_Drawing`
   @6388424) and its decrement (@11624916).
8. **Idle Skilling Crossover rewards** — `ActorEvents_345`
   `"GiveIdleSkillingReward"==e` (@7868986); `CrossoverRewardRepo` is proposed
   in the mapping but is not in Task 6's brief.
9. **Daily Dig reward kinds** — `ActorEvents_91` chat `"dig"` (@13542560–13554449):
   the meaning of `EventFun` fields 4 and 5. The day's values are server-side.
10. **Archived builds as input** — the event repositories must run on an
    archived build's bundle and sections (eight builds, §3), not only the
    current one: Task 6's code-literal pass must accept a bundle from
    `archive/bundles/` by label.
11. **Ribbon prizes** — two forms in the prize chains (inline `Ribbon` shelf with
    `DummyNumber2=N` in the 1.04 ticket chain; `GiveCookRibbon` action in
    `"j"`); the proposed `EventMinigamePrize` columns have no ribbon field.

## 8. For the developer list

Unlabelled values, each with its section, to be filed by the architect in
`docs/questions-for-the-developer.md`:

- `OptionsListAccount[344]` start value per edition (58, 38, 49, 39, 48, 52, 59;
  set in `ActorEvents_266._event_Drawing`); the wiki prints "Jackpot Guaranteed
  in 50" and, for Anniversary 2025, "60".
- `OptionsListAccount[324]` — added beside Event Points in every prize chain;
  the wiki reads it as Cosmic Balls; the Skeleton Key dialogue names
  `OLA[324]+1` "a Cosmic Ball".
- `OptionsListAccount[383]` — Prisma Bubbles per the Daily Dig and Skeleton Key
  dialogues; used in the 2025 Buried Treasure chain.
- `OptionsListAccount[385]`, `[386]` — Daily Dig claimed id and count (`25>OLA[386]`).
- `OptionsListAccount[615]` — set when `Quest119` Pet Bonus Token is given.
- `OptionsListAccount[337]` — set to 1 by the ticket's top tiers (1.04) and by
  `"ValOn"==EventActive`.
- `EventFun` server string fields 0–5 (`ActorEvents_91`).
- `_customBlock_eventStatus` start test: 1.04–1.05a compare against
  `1764600471e3` and `1767192471e3`, other builds one epoch.

## 9. Spot checks

Five or more values per event against the quoted code site; chance =
(upper − lower) / span.

| Event | Value | Wiki | Code (build, site) | Result |
| --- | --- | --- | --- | --- |
| Giftmas | 2025 ticket tier 1 odds | 0.0250 | `"2.50%,…"` (1.04, init) | equal |
| Giftmas | 2025 ticket tier 1 | EP 15, Gingerbread Nametag | `OLA[310]+15`, `GiveItem("EquipmentNametag31",1…)` (1.04 `_event_Events`) | equal |
| Giftmas | Gift Statue Coupon | 0.3535, 5–50 | `55>D` after 20, `randomInt(5,50)`, span 99 (1.04 Box3) | 35/99 = 0.35354, equal |
| Giftmas | Gift Big Ol Giftmas Box Card | 0.0909 | `89>D` after 80 → `CardsY21` | 9/99, equal |
| Giftmas | 2025 Secret Pouch | 27 | `NinjaInfo[39]` index 12 (1.04) = 27 | equal (1.22: 30) |
| Giftmas | 2024 Golden Gift 12 HR row | 0.08 | `73>D` after 65 → `Timecandy5` (24 HR) | differs |
| Anniversary | 2026 odds tier 1 | 0.02037 | `"2.037%,…"` (1.13 init) | equal |
| Anniversary | 2026 tier 1 | EP 10, Cosmic 5, Wonderful 5th Year Nametag | `5555<=Math.ceil(i._DN3*i._DN4)`, `OLA[310]+10`, `OLA[324]+5`, `EquipmentNametag36` | equal |
| Anniversary | Monumental Reverence | 100 | 100 (1.13), 175 (1.18) | equal on 1.13 |
| Anniversary | 2025 box Gem | 0.1919192, 6~9 | `20>D`, `randomInt(6,9)` (1.00 `3rdYearAnni`) | equal |
| Anniversary | 2025 box NOTHING | 0.0010101 | `58.2>D` after 58.1 → `"EquipmentHats1116"` (no such item) | equal |
| Anniversary | 2025 tier 1 | Cosmic 15, EP 10, Spectacular 4th Year Nametag | `OLA[324]+15`, `EquipmentNametag17` (1.00) | equal |
| Summer Break | 2025 Gem | 0.1919 | `20>D` (1.00 `OpenSummerCooler`) | equal |
| Summer Break | 2025 Gem Envelope | 0.0253 | `58>D` after 55.5 | 2.5/99 = 0.02525, equal |
| Summer Break | 2025 Hat Premiumifier | 0.0020 | `58.3>D` after 58.1 → `Ht` | equal |
| Summer Break | 2025 Gold Food Coupon | 0.0626, ×1 | `65>D` after 58.8, quantity 2 | chance equal, quantity differs |
| Summer Break | 2025 700th | Treasure Nametag | `700<=OLA[25]` → `EquipmentNametag21` | equal |
| Summer Break | 2025 Extra Page | 22 | `NinjaInfo[39]` index 17 (1.00) = 22 | equal |
| Summer Break | 2025 Golden Oyster | 19 rows, EP 7/4/2/1 … | `2>D?3:20>D?2:1` × `Quest89` (1.00) | differs |
| Valenslimes Day | 2026 odds tier 1 | 0.01962 | `"1.962%,…"` (1.06 init) | equal |
| Valenslimes Day | 2026 tier 2 | Cosmic 2, EP 7, "Choco Nametag" | `OLA[324]+2`, `OLA[310]+7`, `EquipmentNametag32` Sweet Chocolate Nametag | equal but for the name |
| Valenslimes Day | 2026 Higgs Boson | 200 | 150 (1.06) | differs |
| Valenslimes Day | 2025 Gem | 0.18811881 | `randomFloatBetween(1,102)`, `20>D` (1.00) | 19/101, equal |
| Valenslimes Day | 2025 Lovey Dovey Letter | 0.12871287, ×10 | `81>D` after 68 → `Quest39`, 10 | equal |
| Valenslimes Day | 2025 500th | Giant Rose | `500==OLA[25]` → `EquipmentCape8` | equal |
| Goldrush | odds tier 1 | 0.01804 | `"1.804%,…"` (1.09 init); `luckEvent2` `"0.01804"` | equal |
| Goldrush | tier 1 Gold Balls | 25000 | `OLA[75]+25e3` (1.09 `_event_7`) | equal |
| Goldrush | tier 2 Gold Balls | 12000 | `OLA[75]+12500` | differs |
| Goldrush | Glimbo VIP Pass | 199 | `NinjaInfo[39]` index 40 (1.09) | equal |
| Goldrush | Storage Vault | 40 | index 11 (1.09) = 40 | equal |
| Goldrush | end | "until March 27th" | `17745948e5` = 2026-03-27 07:00 UTC | equal |
| Easter | Gummy Bunny | 48 % | `48>D`, span 99 (`EasterEgg`) | 47/99, rounding |
| Easter | Goldegg Capsule | 9 % | `57>D` after 48 | 9/99, rounding |
| Easter | Gem ×4 | 15 % | `77>D` after 62, 4 | 15/99, rounding |
| Easter | Green Mushroom | 37 % | `37>D`, `randomFloatBetween(0,100)` (`EasterGoldEgg`) | equal |
| Easter | Bunny Ears | 4 %* | roll discarded; `EquipmentHats56` absent | differs |
| Falloween | Gem | 0.2 | `20>D` (`OpenSummerCooler2`) | 0.1919, /100 convention |
| Falloween | Gold Food Coupon ×5 | 0.02 | `31>D` after 25 | 0.0606, differs |
| Falloween | 500th | Falloween Nametag | `500..599` → `EquipmentNametag9` | equal |
| Falloween | masks | 0.001 each | `69.94>D` after 69.64, `"EquipmentHats"+[86..88]` | 0.3/99/3, equal |
| Falloween | Falloween Pumpkin Card | 0.08 | else after 92 → `CardsY18` | 8/99, equal |
| Spring Splendor | pearls ×25 | 0.0333 each | `30>D` after 20, `"Pearl"+randomInt(1,3)` | 0.0337, /100 convention |
| Spring Splendor | Black Pearl | 0.095 | `65>D` after 55.5 → `Pearl4` | 0.096, equal |
| Spring Splendor | six old cards | 0.00833 each | `97>D` after 92, `"CardsY"+randomInt(0,5)` | 0.00842, equal |
| Spring Splendor | Bubbulyte Card ×2 | 0.015 | `98.5>D` after 97 → `CardsY16`, 2 | 0.01515, equal |
| Spring Splendor | 500th | Spring Flowers Nametag | `500..599` → `EquipmentNametag5` | equal |
| iOS Release | Gem | 45 % | `-10>D` → `Quest50` (unreachable), then `45>D` → `PremiumGem` 2 | 44/99, quantity absent on wiki |
| iOS Release | Gem Envelope | 17 % | `62>D` after 45, `Quest71` 2 | 17/99, equal |
| iOS Release | 1 HR Time Candy | 9 % | `71>D` after 62 | equal |
| iOS Release | Apple Launch Hat | 0.0333 | value of `randomInt(1,…)` discarded | differs |
| iOS Release | Gem Envelope 10,000 gems | 0.01 % | `.01>D` → 10 × `PremiumGem` 1e3 | equal |
| Idle Skilling Crossover | tier 0 | Gem ×300 | 10 × `PremiumGem` 30 | equal |
| Idle Skilling Crossover | tier 1 | Eternal Card Pack ×2 | 2 × `CardPack3` | equal |
| Idle Skilling Crossover | tier 4 | Cosmic ×2, Black Pearl ×25 | `Timecandy9` 5, `Pearl4` 25 | differs (×5) |
| Idle Skilling Crossover | tier 5 | Gem ×550 | 11 × `PremiumGem` 50 | equal |
| Idle Skilling Crossover | tier 8 | 750 arcade balls, wait 7 | `OLA[74]+750`; `OLA[121]=7` set by tier 7 | equal |
| Shop | Storage Vault | 32 (40) | 32 to 1.08, 40 from 1.09 | equal |
| Shop | Ribbon Connoisseur | 35 (55) | 35 → 55 (1.09) → 60 (1.20c) | equal to 1.20b |
| Shop | Smiley Statue | 30 (70) | 30 → 70 (1.09) → 90 (1.20c) | equal to 1.20b |
| Shop | Bubble Broth | 15 (20) | 20 in every build | 15 not in the archive |
| Shop | More Storage | 10 | absent from `NinjaInfo[39]` in all 53 | absent |
| Cropfall | 2025 odds | — | `"1.70%,3.17%,5.74%,14.25%,34.06%,41.08%"` (1.00e init) | as quoted |
| Cropfall | 2025 wheel tier 0 | — | `OLA[310]+10`, `OLA[324]+10`, `EquipmentNametag30` (1.00e) | as quoted |
| Cropfall | 400th basket | — | `400<=OLA[25]` → `EquipmentNametag9` (1.00e, 1.22) | as quoted |
| Cropfall | 2026 odds and tier 0 | — | `"1.318%,…"`; `35<=this._GenINFO[271].length` → `OLA[310]+10`, `OLA[324]+5`, `EquipmentNametag42` (1.22) | as quoted |
| Cropfall | ends | — | `1763971197e3` = 2025-11-24 07:59:57 UTC; `1789974e6` = 2026-09-21 07:00 UTC | as quoted |
