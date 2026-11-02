# Update checklist: 1.24 -> 1.25

Read first: C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/.claude/context/updates/1.24.md (what broke, was slow and was missed last time).

## 1. Gained and read by no repository (14)
- code: chain of 14 in ActorEvents_201._event_Mapoptions
- code: chain of 12 in ActorEvents_623._customEvent_FarmingStuff
- code: chain of 10 in ActorEvents_201._event_Mapoptions
- code: packed of 7 in ActorEvents_672.init
- code: packed of 7 in ActorEvents_672._event_Click, ActorEvents_672.init
- code: packed of 7 in ActorEvents_672.init
- code: packed of 7 in ActorEvents_672.init
- code: packed of 7 in ActorEvents_672.init
- code: packed of 6 in ActorEvents_670._event_10
- code: packed of 6 in ActorEvents_713._event_11
- code: array of 5 in ActorEvents_713._event_8
- code: array of 5 in ActorEvents_201._event_Mapoptions
- code: packed of 5 in ActorEvents_741._event_6, ActorEvents_741._event_7, ActorEvents_741._event_8
- code: array of 4 in ActorEvents_741._event_7

## 1b. Sections whose row width changed (0)
none

## 1c. Entries marked as padding by hand: confirm each is still padding (0)
none

## 2. Facts that read before and fail now (1)
- orion_poppy_bonuses: the build holds no record of it; read by no page recorded

## 2a. Facts whose rule the game removed (retired, not broken) (1)
- clamworks_class_exp: retired in 1.23: the game removed this rule (piece 1 (holes: above, per) matches nothing; holes not found: above, per; nearest at byte 4248657 (31% alike): `DNSM.h.AlchVials.h["7classexp"] / 100 + 1`; differs: `max(0, (OptionsListAccount[464] - $above) * $per)` where the code has `DNSM.h.AlchVials.h["7classexp"]`)

## 3. Repositories short of rows (0)
none

## 2b. Pages priced from a cost rule that do not build (0)
none

## 2c. Cost rules new on this build that no page reads (0)
none

## 2d. Claims about the game this build contradicts (0)
none

## 3b. Bonus rows no code asks for, new on this build (1)
- stale verdict: CompanionRepo 'r0d'

## 3c. Repositories the changelog holds back: fix each before publishing it (0)
none

## 3d. Bonus text against effect: judge each in text_effect.toml (2)
- stale verdict: KillroySkullShopRepo 16
- stale verdict: TalentRepo 237

## 3e. Reads refused, by row: bind the term or declare it the player's state (0)
none

## 3f. Save reads taken at a new account's value: confirm each in core/logic/new_account.py (6)
- JellyUpgradeFillRepo: read Companions(...) as a new account's value
- JellyUpgradeFillRepo: read Spelunk[53] as a new account's value
- MineheadUpgradeFillRepo: read Companions(...) as a new account's value
- MineheadUpgradeFillRepo: read Spelunk[51] as a new account's value
- SushiUpgradeFillsRepo: read Companions(...) as a new account's value
- SushiUpgradeFillsRepo: read Spelunk[52] as a new account's value

## 4. Pages that would change (1759)
- Module:Item/data.json (other build)
    items: 2477 -> 2478 rows; 1 added (Lovely Balloon)
- Module:ItemSource/data.json (other build)
    sources: 7190 -> 7191 rows; 1 added (#932)
- Module:Enemy/data.json (other build)
    enemies: 398 -> 399 rows; 1 added (Catherine)
- Module:Arcade/data.json (other build)
    table:bonuses: 74 -> 74 rows; 74 changed (#0, #1, #10, #11, +70 more)
    FLAG table:bonuses: #0: isPercent goes from a value to none
    FLAG table:bonuses: #0: func goes from a value to none
    FLAG table:bonuses: #0: x1 goes from a value to none
    FLAG table:bonuses: #0: x2 goes from a value to none
    FLAG table:bonuses: #1: isPercent goes from a value to none
    FLAG table:bonuses: #1: func goes from a value to none
    FLAG table:bonuses: #1: x1 goes from a value to none
    FLAG table:bonuses: #1: x2 goes from a value to none
    FLAG table:bonuses: #10: isPercent goes from a value to none
    FLAG table:bonuses: #10: func goes from a value to none
    FLAG table:bonuses: #10: x1 goes from a value to none
    FLAG table:bonuses: #10: x2 goes from a value to none
    FLAG table:bonuses: #11: isPercent goes from a value to none
    FLAG table:bonuses: #11: func goes from a value to none
    FLAG table:bonuses: #11: x1 goes from a value to none
    FLAG table:bonuses: #11: x2 goes from a value to none
    FLAG table:bonuses: #12: isPercent goes from a value to none
    FLAG table:bonuses: #12: func goes from a value to none
    FLAG table:bonuses: #12: x1 goes from a value to none
    FLAG table:bonuses: #12: x2 goes from a value to none
    FLAG table:bonuses: #13: isPercent goes from a value to none
    FLAG table:bonuses: #13: func goes from a value to none
    FLAG table:bonuses: #13: x1 goes from a value to none
    FLAG table:bonuses: #13: x2 goes from a value to none
    FLAG table:bonuses: #14: isPercent goes from a value to none
    FLAG table:bonuses: #14: func goes from a value to none
    FLAG table:bonuses: #14: x1 goes from a value to none
    FLAG table:bonuses: #14: x2 goes from a value to none
    FLAG table:bonuses: #15: isPercent goes from a value to none
    FLAG table:bonuses: #15: func goes from a value to none
    FLAG table:bonuses: #15: x1 goes from a value to none
    FLAG table:bonuses: #15: x2 goes from a value to none
    FLAG table:bonuses: #16: isPercent goes from a value to none
    FLAG table:bonuses: #16: func goes from a value to none
    FLAG table:bonuses: #16: x1 goes from a value to none
    FLAG table:bonuses: #16: x2 goes from a value to none
    FLAG table:bonuses: #17: isPercent goes from a value to none
    FLAG table:bonuses: #17: func goes from a value to none
    FLAG table:bonuses: #17: x1 goes from a value to none
    FLAG table:bonuses: #17: x2 goes from a value to none
    FLAG table:bonuses: #18: isPercent goes from a value to none
    FLAG table:bonuses: #18: func goes from a value to none
    FLAG table:bonuses: #18: x1 goes from a value to none
    FLAG table:bonuses: #18: x2 goes from a value to none
    FLAG table:bonuses: #19: isPercent goes from a value to none
    FLAG table:bonuses: #19: func goes from a value to none
    FLAG table:bonuses: #19: x1 goes from a value to none
    FLAG table:bonuses: #19: x2 goes from a value to none
    FLAG table:bonuses: #2: isPercent goes from a value to none
    FLAG table:bonuses: #2: func goes from a value to none
    FLAG table:bonuses: #2: x1 goes from a value to none
    FLAG table:bonuses: #2: x2 goes from a value to none
    FLAG table:bonuses: #20: isPercent goes from a value to none
    FLAG table:bonuses: #20: func goes from a value to none
    FLAG table:bonuses: #20: x1 goes from a value to none
    FLAG table:bonuses: #20: x2 goes from a value to none
    FLAG table:bonuses: #21: isPercent goes from a value to none
    FLAG table:bonuses: #21: func goes from a value to none
    FLAG table:bonuses: #21: x1 goes from a value to none
    FLAG table:bonuses: #21: x2 goes from a value to none
    FLAG table:bonuses: #22: isPercent goes from a value to none
    FLAG table:bonuses: #22: func goes from a value to none
    FLAG table:bonuses: #22: x1 goes from a value to none
    FLAG table:bonuses: #22: x2 goes from a value to none
    FLAG table:bonuses: #23: isPercent goes from a value to none
    FLAG table:bonuses: #23: func goes from a value to none
    FLAG table:bonuses: #23: x1 goes from a value to none
    FLAG table:bonuses: #23: x2 goes from a value to none
    FLAG table:bonuses: #24: isPercent goes from a value to none
    FLAG table:bonuses: #24: func goes from a value to none
    FLAG table:bonuses: #24: x1 goes from a value to none
    FLAG table:bonuses: #24: x2 goes from a value to none
    FLAG table:bonuses: #25: isPercent goes from a value to none
    FLAG table:bonuses: #25: func goes from a value to none
    FLAG table:bonuses: #25: x1 goes from a value to none
    FLAG table:bonuses: #25: x2 goes from a value to none
    FLAG table:bonuses: #26: isPercent goes from a value to none
    FLAG table:bonuses: #26: func goes from a value to none
    FLAG table:bonuses: #26: x1 goes from a value to none
    FLAG table:bonuses: #26: x2 goes from a value to none
    FLAG table:bonuses: #27: isPercent goes from a value to none
    FLAG table:bonuses: #27: func goes from a value to none
    FLAG table:bonuses: #27: x1 goes from a value to none
    FLAG table:bonuses: #27: x2 goes from a value to none
    FLAG table:bonuses: #28: isPercent goes from a value to none
    FLAG table:bonuses: #28: func goes from a value to none
    FLAG table:bonuses: #28: x1 goes from a value to none
    FLAG table:bonuses: #28: x2 goes from a value to none
    FLAG table:bonuses: #29: isPercent goes from a value to none
    FLAG table:bonuses: #29: func goes from a value to none
    FLAG table:bonuses: #29: x1 goes from a value to none
    FLAG table:bonuses: #29: x2 goes from a value to none
    FLAG table:bonuses: #3: isPercent goes from a value to none
    FLAG table:bonuses: #3: func goes from a value to none
    FLAG table:bonuses: #3: x1 goes from a value to none
    FLAG table:bonuses: #3: x2 goes from a value to none
    FLAG table:bonuses: #30: isPercent goes from a value to none
    FLAG table:bonuses: #30: func goes from a value to none
    FLAG table:bonuses: #30: x1 goes from a value to none
    FLAG table:bonuses: #30: x2 goes from a value to none
    FLAG table:bonuses: #31: isPercent goes from a value to none
    FLAG table:bonuses: #31: func goes from a value to none
    FLAG table:bonuses: #31: x1 goes from a value to none
    FLAG table:bonuses: #31: x2 goes from a value to none
    FLAG table:bonuses: #32: isPercent goes from a value to none
    FLAG table:bonuses: #32: func goes from a value to none
    FLAG table:bonuses: #32: x1 goes from a value to none
    FLAG table:bonuses: #32: x2 goes from a value to none
    FLAG table:bonuses: #33: isPercent goes from a value to none
    FLAG table:bonuses: #33: func goes from a value to none
    FLAG table:bonuses: #33: x1 goes from a value to none
    FLAG table:bonuses: #33: x2 goes from a value to none
    FLAG table:bonuses: #34: isPercent goes from a value to none
    FLAG table:bonuses: #34: func goes from a value to none
    FLAG table:bonuses: #34: x1 goes from a value to none
    FLAG table:bonuses: #34: x2 goes from a value to none
    FLAG table:bonuses: #35: isPercent goes from a value to none
    FLAG table:bonuses: #35: func goes from a value to none
    FLAG table:bonuses: #35: x1 goes from a value to none
    FLAG table:bonuses: #35: x2 goes from a value to none
    FLAG table:bonuses: #36: isPercent goes from a value to none
    FLAG table:bonuses: #36: func goes from a value to none
    FLAG table:bonuses: #36: x1 goes from a value to none
    FLAG table:bonuses: #36: x2 goes from a value to none
    FLAG table:bonuses: #37: isPercent goes from a value to none
    FLAG table:bonuses: #37: func goes from a value to none
    FLAG table:bonuses: #37: x1 goes from a value to none
    FLAG table:bonuses: #37: x2 goes from a value to none
    FLAG table:bonuses: #38: isPercent goes from a value to none
    FLAG table:bonuses: #38: func goes from a value to none
    FLAG table:bonuses: #38: x1 goes from a value to none
    FLAG table:bonuses: #38: x2 goes from a value to none
    FLAG table:bonuses: #39: isPercent goes from a value to none
    FLAG table:bonuses: #39: func goes from a value to none
    FLAG table:bonuses: #39: x1 goes from a value to none
    FLAG table:bonuses: #39: x2 goes from a value to none
    FLAG table:bonuses: #4: isPercent goes from a value to none
    FLAG table:bonuses: #4: func goes from a value to none
    FLAG table:bonuses: #4: x1 goes from a value to none
    FLAG table:bonuses: #4: x2 goes from a value to none
    FLAG table:bonuses: #40: isPercent goes from a value to none
    FLAG table:bonuses: #40: func goes from a value to none
    FLAG table:bonuses: #40: x1 goes from a value to none
    FLAG table:bonuses: #40: x2 goes from a value to none
    FLAG table:bonuses: #41: isPercent goes from a value to none
    FLAG table:bonuses: #41: func goes from a value to none
    FLAG table:bonuses: #41: x1 goes from a value to none
    FLAG table:bonuses: #41: x2 goes from a value to none
    FLAG table:bonuses: #42: isPercent goes from a value to none
    FLAG table:bonuses: #42: func goes from a value to none
    FLAG table:bonuses: #42: x1 goes from a value to none
    FLAG table:bonuses: #42: x2 goes from a value to none
    FLAG table:bonuses: #43: isPercent goes from a value to none
    FLAG table:bonuses: #43: func goes from a value to none
    FLAG table:bonuses: #43: x1 goes from a value to none
    FLAG table:bonuses: #43: x2 goes from a value to none
    FLAG table:bonuses: #44: isPercent goes from a value to none
    FLAG table:bonuses: #44: func goes from a value to none
    FLAG table:bonuses: #44: x1 goes from a value to none
    FLAG table:bonuses: #44: x2 goes from a value to none
    FLAG table:bonuses: #45: isPercent goes from a value to none
    FLAG table:bonuses: #45: func goes from a value to none
    FLAG table:bonuses: #45: x1 goes from a value to none
    FLAG table:bonuses: #45: x2 goes from a value to none
    FLAG table:bonuses: #46: isPercent goes from a value to none
    FLAG table:bonuses: #46: func goes from a value to none
    FLAG table:bonuses: #46: x1 goes from a value to none
    FLAG table:bonuses: #46: x2 goes from a value to none
    FLAG table:bonuses: #47: isPercent goes from a value to none
    FLAG table:bonuses: #47: func goes from a value to none
    FLAG table:bonuses: #47: x1 goes from a value to none
    FLAG table:bonuses: #47: x2 goes from a value to none
    FLAG table:bonuses: #48: isPercent goes from a value to none
    FLAG table:bonuses: #48: func goes from a value to none
    FLAG table:bonuses: #48: x1 goes from a value to none
    FLAG table:bonuses: #48: x2 goes from a value to none
    FLAG table:bonuses: #49: isPercent goes from a value to none
    FLAG table:bonuses: #49: func goes from a value to none
    FLAG table:bonuses: #49: x1 goes from a value to none
    FLAG table:bonuses: #49: x2 goes from a value to none
    FLAG table:bonuses: #5: isPercent goes from a value to none
    FLAG table:bonuses: #5: func goes from a value to none
    FLAG table:bonuses: #5: x1 goes from a value to none
    FLAG table:bonuses: #5: x2 goes from a value to none
    FLAG table:bonuses: #50: isPercent goes from a value to none
    FLAG table:bonuses: #50: func goes from a value to none
    FLAG table:bonuses: #50: x1 goes from a value to none
    FLAG table:bonuses: #50: x2 goes from a value to none
    FLAG table:bonuses: #51: isPercent goes from a value to none
    FLAG table:bonuses: #51: func goes from a value to none
    FLAG table:bonuses: #51: x1 goes from a value to none
    FLAG table:bonuses: #51: x2 goes from a value to none
    FLAG table:bonuses: #52: isPercent goes from a value to none
    FLAG table:bonuses: #52: func goes from a value to none
    FLAG table:bonuses: #52: x1 goes from a value to none
    FLAG table:bonuses: #52: x2 goes from a value to none
    FLAG table:bonuses: #53: isPercent goes from a value to none
    FLAG table:bonuses: #53: func goes from a value to none
    FLAG table:bonuses: #53: x1 goes from a value to none
    FLAG table:bonuses: #53: x2 goes from a value to none
    FLAG table:bonuses: #54: isPercent goes from a value to none
    FLAG table:bonuses: #54: func goes from a value to none
    FLAG table:bonuses: #54: x1 goes from a value to none
    FLAG table:bonuses: #54: x2 goes from a value to none
    FLAG table:bonuses: #55: isPercent goes from a value to none
    FLAG table:bonuses: #55: func goes from a value to none
    FLAG table:bonuses: #55: x1 goes from a value to none
    FLAG table:bonuses: #55: x2 goes from a value to none
    FLAG table:bonuses: #56: isPercent goes from a value to none
    FLAG table:bonuses: #56: func goes from a value to none
    FLAG table:bonuses: #56: x1 goes from a value to none
    FLAG table:bonuses: #56: x2 goes from a value to none
    FLAG table:bonuses: #57: isPercent goes from a value to none
    FLAG table:bonuses: #57: func goes from a value to none
    FLAG table:bonuses: #57: x1 goes from a value to none
    FLAG table:bonuses: #57: x2 goes from a value to none
    FLAG table:bonuses: #58: isPercent goes from a value to none
    FLAG table:bonuses: #58: func goes from a value to none
    FLAG table:bonuses: #58: x1 goes from a value to none
    FLAG table:bonuses: #58: x2 goes from a value to none
    FLAG table:bonuses: #59: isPercent goes from a value to none
    FLAG table:bonuses: #59: func goes from a value to none
    FLAG table:bonuses: #59: x1 goes from a value to none
    FLAG table:bonuses: #59: x2 goes from a value to none
    FLAG table:bonuses: #6: isPercent goes from a value to none
    FLAG table:bonuses: #6: func goes from a value to none
    FLAG table:bonuses: #6: x1 goes from a value to none
    FLAG table:bonuses: #6: x2 goes from a value to none
    FLAG table:bonuses: #60: isPercent goes from a value to none
    FLAG table:bonuses: #60: func goes from a value to none
    FLAG table:bonuses: #60: x1 goes from a value to none
    FLAG table:bonuses: #60: x2 goes from a value to none
    FLAG table:bonuses: #61: isPercent goes from a value to none
    FLAG table:bonuses: #61: func goes from a value to none
    FLAG table:bonuses: #61: x1 goes from a value to none
    FLAG table:bonuses: #61: x2 goes from a value to none
    FLAG table:bonuses: #62: isPercent goes from a value to none
    FLAG table:bonuses: #62: func goes from a value to none
    FLAG table:bonuses: #62: x1 goes from a value to none
    FLAG table:bonuses: #62: x2 goes from a value to none
    FLAG table:bonuses: #63: isPercent goes from a value to none
    FLAG table:bonuses: #63: func goes from a value to none
    FLAG table:bonuses: #63: x1 goes from a value to none
    FLAG table:bonuses: #63: x2 goes from a value to none
    FLAG table:bonuses: #64: isPercent goes from a value to none
    FLAG table:bonuses: #64: func goes from a value to none
    FLAG table:bonuses: #64: x1 goes from a value to none
    FLAG table:bonuses: #64: x2 goes from a value to none
    FLAG table:bonuses: #65: isPercent goes from a value to none
    FLAG table:bonuses: #65: func goes from a value to none
    FLAG table:bonuses: #65: x1 goes from a value to none
    FLAG table:bonuses: #65: x2 goes from a value to none
    FLAG table:bonuses: #66: isPercent goes from a value to none
    FLAG table:bonuses: #66: func goes from a value to none
    FLAG table:bonuses: #66: x1 goes from a value to none
    FLAG table:bonuses: #66: x2 goes from a value to none
    FLAG table:bonuses: #67: isPercent goes from a value to none
    FLAG table:bonuses: #67: func goes from a value to none
    FLAG table:bonuses: #67: x1 goes from a value to none
    FLAG table:bonuses: #67: x2 goes from a value to none
    FLAG table:bonuses: #68: isPercent goes from a value to none
    FLAG table:bonuses: #68: func goes from a value to none
    FLAG table:bonuses: #68: x1 goes from a value to none
    FLAG table:bonuses: #68: x2 goes from a value to none
    FLAG table:bonuses: #69: isPercent goes from a value to none
    FLAG table:bonuses: #69: func goes from a value to none
    FLAG table:bonuses: #69: x1 goes from a value to none
    FLAG table:bonuses: #69: x2 goes from a value to none
    FLAG table:bonuses: #7: isPercent goes from a value to none
    FLAG table:bonuses: #7: func goes from a value to none
    FLAG table:bonuses: #7: x1 goes from a value to none
    FLAG table:bonuses: #7: x2 goes from a value to none
    FLAG table:bonuses: #70: isPercent goes from a value to none
    FLAG table:bonuses: #70: func goes from a value to none
    FLAG table:bonuses: #70: x1 goes from a value to none
    FLAG table:bonuses: #70: x2 goes from a value to none
    FLAG table:bonuses: #71: isPercent goes from a value to none
    FLAG table:bonuses: #71: func goes from a value to none
    FLAG table:bonuses: #71: x1 goes from a value to none
    FLAG table:bonuses: #71: x2 goes from a value to none
    FLAG table:bonuses: #72: isPercent goes from a value to none
    FLAG table:bonuses: #72: func goes from a value to none
    FLAG table:bonuses: #72: x1 goes from a value to none
    FLAG table:bonuses: #72: x2 goes from a value to none
    FLAG table:bonuses: #73: isPercent goes from a value to none
    FLAG table:bonuses: #73: func goes from a value to none
    FLAG table:bonuses: #73: x1 goes from a value to none
    FLAG table:bonuses: #73: x2 goes from a value to none
    FLAG table:bonuses: #8: isPercent goes from a value to none
    FLAG table:bonuses: #8: func goes from a value to none
    FLAG table:bonuses: #8: x1 goes from a value to none
    FLAG table:bonuses: #8: x2 goes from a value to none
    FLAG table:bonuses: #9: isPercent goes from a value to none
    FLAG table:bonuses: #9: func goes from a value to none
    FLAG table:bonuses: #9: x1 goes from a value to none
    FLAG table:bonuses: #9: x2 goes from a value to none
- Module:Bonuses/data.json (other build)
    a new page
- Module:Caverns/data.json (other build)
    table:amplifiers: 8 -> 8 rows; 8 changed (BIGGER BITE, BIGGER BOW WOW, CANINE RECOVERY, CURSED HOWL, +4 more)
    table:bellActions: 4 -> 4 rows; 4 added (Cleaning the Bell, Pinging the Bell, Renewing the Bell, Ringing the Bell); 4 removed (Cleaning_the_Bell, Pinging_the_Bell, Renewing_the_Bell, Ringing_the_Bell)
    table:bellBonuses: 7 -> 7 rows; 7 changed (#0, #1, #2, #3, +3 more)
    table:bellMethods: 6 -> 6 rows; 6 changed (#0, #1, #2, #3, +2 more)
    table:caverns: 4 -> 0 rows; 4 removed (#0, #1, #2, #3)
    table:cove: 23 -> 23 rows; 23 changed (Active Drops, Big Hit Multkill, Blue Collector, Cavernicus, +19 more)
    table:gambit: 19 -> 19 rows; 19 changed (#0, #1, #10, #11, +15 more)
    table:justiceCases: 90 -> 90 rows; 90 changed (#0, #1, #10, #11, +86 more)
    table:lamp: 12 -> 12 rows; 12 changed (1000000 Opals, A Moderate Discount, Another Try, Bring Them Back, +8 more)
    table:layers: 4 -> 4 rows; 4 added (#0, #1, #2, #3); 4 removed (0, 1, 2, 3)
    table:measurements: 17 -> 17 rows; 17 changed (#0, #1, #10, #11, +13 more)
    table:schematics: 106 -> 106 rows; 106 changed (2nd Billion Dollar Grant, 2nd Bucket!, 3rd Bucket!, 4th Bucket!, +102 more)
    table:sediments: 10 -> 10 rows; 10 changed (#0, #1, #2, #3, +6 more)
    table:studies: 18 -> 18 rows; 18 added (BRAVERY, EVERTREE, FOUNTAIN, GAMBIT, +14 more); 18 removed (#0, #1, #10, #11, +14 more)
    table:villagers: 8 -> 5 rows; 5 added (#0, #1, #2, #3, +1 more); 8 removed (0, 1, 2, 3, +4 more)
    FLAG table:amplifiers: BIGGER BITE: index goes from a value to none
    FLAG table:amplifiers: BIGGER BITE: description goes from a value to none
    FLAG table:amplifiers: BIGGER BOW WOW: index goes from a value to none
    FLAG table:amplifiers: BIGGER BOW WOW: description goes from a value to none
    FLAG table:amplifiers: CANINE RECOVERY: index goes from a value to none
    FLAG table:amplifiers: CANINE RECOVERY: description goes from a value to none
    FLAG table:amplifiers: CANINE RECOVERY: formula goes from a value to none
    FLAG table:amplifiers: CURSED HOWL: index goes from a value to none
    FLAG table:amplifiers: CURSED HOWL: description goes from a value to none
    FLAG table:amplifiers: CURSED HOWL: formula goes from a value to none
    FLAG table:amplifiers: DEN DESPAIR: index goes from a value to none
    FLAG table:amplifiers: DEN DESPAIR: description goes from a value to none
    FLAG table:amplifiers: DEN DESPAIR: formula goes from a value to none
    FLAG table:amplifiers: DOGGO EMP EFFECT: index goes from a value to none
    FLAG table:amplifiers: DOGGO EMP EFFECT: description goes from a value to none
    FLAG table:amplifiers: ELUSIVE INSTINCT: index goes from a value to none
    FLAG table:amplifiers: ELUSIVE INSTINCT: description goes from a value to none
    FLAG table:amplifiers: FAST AND DEADLY: index goes from a value to none
    FLAG table:amplifiers: FAST AND DEADLY: description goes from a value to none
    FLAG table:amplifiers: FAST AND DEADLY: formula goes from a value to none
    FLAG table:bellBonuses: #0: index goes from a value to none
    FLAG table:bellBonuses: #0: bonusCurve goes from a value to none
    FLAG table:bellBonuses: #0: description goes from a value to none
    FLAG table:bellBonuses: #0: value goes from a value to none
    FLAG table:bellBonuses: #1: index goes from a value to none
    FLAG table:bellBonuses: #1: bonusCurve goes from a value to none
    FLAG table:bellBonuses: #1: description goes from a value to none
    FLAG table:bellBonuses: #1: value goes from a value to none
    FLAG table:bellBonuses: #2: index goes from a value to none
    FLAG table:bellBonuses: #2: bonusCurve goes from a value to none
    FLAG table:bellBonuses: #2: description goes from a value to none
    FLAG table:bellBonuses: #2: value goes from a value to none
    FLAG table:bellBonuses: #3: index goes from a value to none
    FLAG table:bellBonuses: #3: bonusCurve goes from a value to none
    FLAG table:bellBonuses: #3: description goes from a value to none
    FLAG table:bellBonuses: #3: value goes from a value to none
    FLAG table:bellBonuses: #4: index goes from a value to none
    FLAG table:bellBonuses: #4: bonusCurve goes from a value to none
    FLAG table:bellBonuses: #4: description goes from a value to none
    FLAG table:bellBonuses: #4: value goes from a value to none
    FLAG table:bellBonuses: #5: index goes from a value to none
    FLAG table:bellBonuses: #5: bonusCurve goes from a value to none
    FLAG table:bellBonuses: #5: description goes from a value to none
    FLAG table:bellBonuses: #5: value goes from a value to none
    FLAG table:bellBonuses: #6: index goes from a value to none
    FLAG table:bellBonuses: #6: bonusCurve goes from a value to none
    FLAG table:bellBonuses: #6: description goes from a value to none
    FLAG table:bellBonuses: #6: value goes from a value to none
    FLAG table:bellMethods: #0: index goes from a value to none
    FLAG table:bellMethods: #0: description goes from a value to none
    FLAG table:bellMethods: #0: buildingMultiplier goes from a value to none
    FLAG table:bellMethods: #1: index goes from a value to none
    FLAG table:bellMethods: #1: description goes from a value to none
    FLAG table:bellMethods: #1: buildingMultiplier goes from a value to none
    FLAG table:bellMethods: #2: index goes from a value to none
    FLAG table:bellMethods: #2: description goes from a value to none
    FLAG table:bellMethods: #2: buildingMultiplier goes from a value to none
    FLAG table:bellMethods: #3: index goes from a value to none
    FLAG table:bellMethods: #3: description goes from a value to none
    FLAG table:bellMethods: #3: buildingMultiplier goes from a value to none
    FLAG table:bellMethods: #4: index goes from a value to none
    FLAG table:bellMethods: #4: description goes from a value to none
    FLAG table:bellMethods: #4: buildingMultiplier goes from a value to none
    FLAG table:bellMethods: #5: index goes from a value to none
    FLAG table:bellMethods: #5: description goes from a value to none
    FLAG table:bellMethods: #5: buildingMultiplier goes from a value to none
    FLAG table:caverns: 4 rows fall to 0
    FLAG table:cove: Active Drops: index goes from a value to none
    FLAG table:cove: Active Drops: bonusCurve goes from a value to none
    FLAG table:cove: Active Drops: bonusPerLevel goes from a value to none
    FLAG table:cove: Active Drops: cost goes from a value to none
    FLAG table:cove: Big Hit Multkill: index goes from a value to none
    FLAG table:cove: Big Hit Multkill: bonusCurve goes from a value to none
    FLAG table:cove: Big Hit Multkill: bonusPerLevel goes from a value to none
    FLAG table:cove: Big Hit Multkill: cost goes from a value to none
    FLAG table:cove: Blue Collector: index goes from a value to none
    FLAG table:cove: Blue Collector: bonusCurve goes from a value to none
    FLAG table:cove: Blue Collector: bonusPerLevel goes from a value to none
    FLAG table:cove: Blue Collector: cost goes from a value to none
    FLAG table:cove: Cavernicus: index goes from a value to none
    FLAG table:cove: Cavernicus: bonusCurve goes from a value to none
    FLAG table:cove: Cavernicus: bonusPerLevel goes from a value to none
    FLAG table:cove: Cavernicus: cost goes from a value to none
    FLAG table:cove: DeEmGe: index goes from a value to none
    FLAG table:cove: DeEmGe: bonusCurve goes from a value to none
    FLAG table:cove: DeEmGe: bonusPerLevel goes from a value to none
    FLAG table:cove: DeEmGe: cost goes from a value to none
    FLAG table:cove: Droplier: index goes from a value to none
    FLAG table:cove: Droplier: bonusCurve goes from a value to none
    FLAG table:cove: Droplier: bonusPerLevel goes from a value to none
    FLAG table:cove: Droplier: cost goes from a value to none
    FLAG table:cove: Droplier+: index goes from a value to none
    FLAG table:cove: Droplier+: bonusCurve goes from a value to none
    FLAG table:cove: Droplier+: bonusPerLevel goes from a value to none
    FLAG table:cove: Droplier+: cost goes from a value to none
    FLAG table:cove: Grandioso: index goes from a value to none
    FLAG table:cove: Grandioso: bonusCurve goes from a value to none
    FLAG table:cove: Grandioso: bonusPerLevel goes from a value to none
    FLAG table:cove: Grandioso: cost goes from a value to none
    FLAG table:cove: Insta-Ribbon: index goes from a value to none
    FLAG table:cove: Insta-Ribbon: bonusCurve goes from a value to none
    FLAG table:cove: Insta-Ribbon: bonusPerLevel goes from a value to none
    FLAG table:cove: Insta-Ribbon: cost goes from a value to none
    FLAG table:cove: Killionaire: index goes from a value to none
    FLAG table:cove: Killionaire: bonusCurve goes from a value to none
    FLAG table:cove: Killionaire: bonusPerLevel goes from a value to none
    FLAG table:cove: Killionaire: cost goes from a value to none
    FLAG table:cove: Multikill: index goes from a value to none
    FLAG table:cove: Multikill: bonusCurve goes from a value to none
    FLAG table:cove: Multikill: bonusPerLevel goes from a value to none
    FLAG table:cove: Multikill: cost goes from a value to none
    FLAG table:cove: One Big Blue: index goes from a value to none
    FLAG table:cove: One Big Blue: bonusCurve goes from a value to none
    FLAG table:cove: One Big Blue: bonusPerLevel goes from a value to none
    FLAG table:cove: One Big Blue: cost goes from a value to none
    FLAG table:cove: One Big Purp: index goes from a value to none
    FLAG table:cove: One Big Purp: bonusCurve goes from a value to none
    FLAG table:cove: One Big Purp: bonusPerLevel goes from a value to none
    FLAG table:cove: One Big Purp: cost goes from a value to none
    FLAG table:cove: Opal Find: index goes from a value to none
    FLAG table:cove: Opal Find: bonusCurve goes from a value to none
    FLAG table:cove: Opal Find: bonusPerLevel goes from a value to none
    FLAG table:cove: Opal Find: cost goes from a value to none
    FLAG table:cove: Purp Collector: index goes from a value to none
    FLAG table:cove: Purp Collector: bonusCurve goes from a value to none
    FLAG table:cove: Purp Collector: bonusPerLevel goes from a value to none
    FLAG table:cove: Purp Collector: cost goes from a value to none
    FLAG table:cove: Researchy: index goes from a value to none
    FLAG table:cove: Researchy: bonusCurve goes from a value to none
    FLAG table:cove: Researchy: bonusPerLevel goes from a value to none
    FLAG table:cove: Researchy: cost goes from a value to none
    FLAG table:cove: Reslime: index goes from a value to none
    FLAG table:cove: Reslime: bonusCurve goes from a value to none
    FLAG table:cove: Reslime: bonusPerLevel goes from a value to none
    FLAG table:cove: Reslime: cost goes from a value to none
    FLAG table:cove: Rich Get Rich: index goes from a value to none
    FLAG table:cove: Rich Get Rich: bonusCurve goes from a value to none
    FLAG table:cove: Rich Get Rich: bonusPerLevel goes from a value to none
    FLAG table:cove: Rich Get Rich: cost goes from a value to none
    FLAG table:cove: Sleepy Drops: index goes from a value to none
    FLAG table:cove: Sleepy Drops: bonusCurve goes from a value to none
    FLAG table:cove: Sleepy Drops: bonusPerLevel goes from a value to none
    FLAG table:cove: Sleepy Drops: cost goes from a value to none
    FLAG table:cove: Sleepy Drops+: index goes from a value to none
    FLAG table:cove: Sleepy Drops+: bonusCurve goes from a value to none
    FLAG table:cove: Sleepy Drops+: bonusPerLevel goes from a value to none
    FLAG table:cove: Sleepy Drops+: cost goes from a value to none
    FLAG table:cove: Slop Drop: index goes from a value to none
    FLAG table:cove: Slop Drop: bonusCurve goes from a value to none
    FLAG table:cove: Slop Drop: bonusPerLevel goes from a value to none
    FLAG table:cove: Slop Drop: cost goes from a value to none
    FLAG table:cove: Slop Drop+: index goes from a value to none
    FLAG table:cove: Slop Drop+: bonusCurve goes from a value to none
    FLAG table:cove: Slop Drop+: bonusPerLevel goes from a value to none
    FLAG table:cove: Slop Drop+: cost goes from a value to none
    FLAG table:cove: Slop Drop++: index goes from a value to none
    FLAG table:cove: Slop Drop++: bonusCurve goes from a value to none
    FLAG table:cove: Slop Drop++: bonusPerLevel goes from a value to none
    FLAG table:cove: Slop Drop++: cost goes from a value to none
    FLAG table:gambit: #0: index goes from a value to none
    FLAG table:gambit: #0: growsWithPoints goes from a value to none
    FLAG table:gambit: #0: description goes from a value to none
    FLAG table:gambit: #1: index goes from a value to none
    FLAG table:gambit: #1: growsWithPoints goes from a value to none
    FLAG table:gambit: #1: description goes from a value to none
    FLAG table:gambit: #10: index goes from a value to none
    FLAG table:gambit: #10: growsWithPoints goes from a value to none
    FLAG table:gambit: #10: description goes from a value to none
    FLAG table:gambit: #11: index goes from a value to none
    FLAG table:gambit: #11: growsWithPoints goes from a value to none
    FLAG table:gambit: #11: description goes from a value to none
    FLAG table:gambit: #12: index goes from a value to none
    FLAG table:gambit: #12: growsWithPoints goes from a value to none
    FLAG table:gambit: #12: description goes from a value to none
    FLAG table:gambit: #13: index goes from a value to none
    FLAG table:gambit: #13: growsWithPoints goes from a value to none
    FLAG table:gambit: #13: description goes from a value to none
    FLAG table:gambit: #14: index goes from a value to none
    FLAG table:gambit: #14: growsWithPoints goes from a value to none
    FLAG table:gambit: #14: description goes from a value to none
    FLAG table:gambit: #15: index goes from a value to none
    FLAG table:gambit: #15: growsWithPoints goes from a value to none
    FLAG table:gambit: #15: description goes from a value to none
    FLAG table:gambit: #16: index goes from a value to none
    FLAG table:gambit: #16: growsWithPoints goes from a value to none
    FLAG table:gambit: #16: description goes from a value to none
    FLAG table:gambit: #17: index goes from a value to none
    FLAG table:gambit: #17: growsWithPoints goes from a value to none
    FLAG table:gambit: #17: description goes from a value to none
    FLAG table:gambit: #18: index goes from a value to none
    FLAG table:gambit: #18: growsWithPoints goes from a value to none
    FLAG table:gambit: #18: description goes from a value to none
    FLAG table:gambit: #2: index goes from a value to none
    FLAG table:gambit: #2: growsWithPoints goes from a value to none
    FLAG table:gambit: #2: description goes from a value to none
    FLAG table:gambit: #3: index goes from a value to none
    FLAG table:gambit: #3: growsWithPoints goes from a value to none
    FLAG table:gambit: #3: description goes from a value to none
    FLAG table:gambit: #4: index goes from a value to none
    FLAG table:gambit: #4: growsWithPoints goes from a value to none
    FLAG table:gambit: #4: description goes from a value to none
    FLAG table:gambit: #5: index goes from a value to none
    FLAG table:gambit: #5: growsWithPoints goes from a value to none
    FLAG table:gambit: #5: description goes from a value to none
    FLAG table:gambit: #6: index goes from a value to none
    FLAG table:gambit: #6: growsWithPoints goes from a value to none
    FLAG table:gambit: #6: description goes from a value to none
    FLAG table:gambit: #7: index goes from a value to none
    FLAG table:gambit: #7: growsWithPoints goes from a value to none
    FLAG table:gambit: #7: description goes from a value to none
    FLAG table:gambit: #8: index goes from a value to none
    FLAG table:gambit: #8: growsWithPoints goes from a value to none
    FLAG table:gambit: #8: description goes from a value to none
    FLAG table:gambit: #9: index goes from a value to none
    FLAG table:gambit: #9: growsWithPoints goes from a value to none
    FLAG table:gambit: #9: description goes from a value to none
    FLAG table:justiceCases: #0: index goes from a value to none
    FLAG table:justiceCases: #0: approveEffects goes from a value to none
    FLAG table:justiceCases: #0: rejectEffects goes from a value to none
    FLAG table:justiceCases: #0: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #0: appears goes from a value to none
    FLAG table:justiceCases: #0: redrawn goes from a value to none
    FLAG table:justiceCases: #0: changes goes from a value to none
    FLAG table:justiceCases: #1: index goes from a value to none
    FLAG table:justiceCases: #1: approveEffects goes from a value to none
    FLAG table:justiceCases: #1: rejectEffects goes from a value to none
    FLAG table:justiceCases: #1: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #1: appears goes from a value to none
    FLAG table:justiceCases: #1: redrawn goes from a value to none
    FLAG table:justiceCases: #1: changes goes from a value to none
    FLAG table:justiceCases: #10: index goes from a value to none
    FLAG table:justiceCases: #10: approveEffects goes from a value to none
    FLAG table:justiceCases: #10: rejectEffects goes from a value to none
    FLAG table:justiceCases: #10: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #10: changes goes from a value to none
    FLAG table:justiceCases: #11: index goes from a value to none
    FLAG table:justiceCases: #11: approveEffects goes from a value to none
    FLAG table:justiceCases: #11: rejectEffects goes from a value to none
    FLAG table:justiceCases: #11: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #11: changes goes from a value to none
    FLAG table:justiceCases: #12: index goes from a value to none
    FLAG table:justiceCases: #12: approveEffects goes from a value to none
    FLAG table:justiceCases: #12: rejectEffects goes from a value to none
    FLAG table:justiceCases: #12: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #12: changes goes from a value to none
    FLAG table:justiceCases: #13: index goes from a value to none
    FLAG table:justiceCases: #13: approveEffects goes from a value to none
    FLAG table:justiceCases: #13: rejectEffects goes from a value to none
    FLAG table:justiceCases: #13: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #13: changes goes from a value to none
    FLAG table:justiceCases: #14: index goes from a value to none
    FLAG table:justiceCases: #14: approveEffects goes from a value to none
    FLAG table:justiceCases: #14: rejectEffects goes from a value to none
    FLAG table:justiceCases: #14: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #14: changes goes from a value to none
    FLAG table:justiceCases: #15: index goes from a value to none
    FLAG table:justiceCases: #15: approveEffects goes from a value to none
    FLAG table:justiceCases: #15: rejectEffects goes from a value to none
    FLAG table:justiceCases: #15: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #16: index goes from a value to none
    FLAG table:justiceCases: #16: approveEffects goes from a value to none
    FLAG table:justiceCases: #16: rejectEffects goes from a value to none
    FLAG table:justiceCases: #16: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #16: appears goes from a value to none
    FLAG table:justiceCases: #16: redrawn goes from a value to none
    FLAG table:justiceCases: #16: changes goes from a value to none
    FLAG table:justiceCases: #17: index goes from a value to none
    FLAG table:justiceCases: #17: approveEffects goes from a value to none
    FLAG table:justiceCases: #17: rejectEffects goes from a value to none
    FLAG table:justiceCases: #17: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #17: appears goes from a value to none
    FLAG table:justiceCases: #17: redrawn goes from a value to none
    FLAG table:justiceCases: #17: changes goes from a value to none
    FLAG table:justiceCases: #18: index goes from a value to none
    FLAG table:justiceCases: #18: approveEffects goes from a value to none
    FLAG table:justiceCases: #18: rejectEffects goes from a value to none
    FLAG table:justiceCases: #18: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #18: appears goes from a value to none
    FLAG table:justiceCases: #18: redrawn goes from a value to none
    FLAG table:justiceCases: #18: changes goes from a value to none
    FLAG table:justiceCases: #19: index goes from a value to none
    FLAG table:justiceCases: #19: approveEffects goes from a value to none
    FLAG table:justiceCases: #19: rejectEffects goes from a value to none
    FLAG table:justiceCases: #19: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #19: appears goes from a value to none
    FLAG table:justiceCases: #19: redrawn goes from a value to none
    FLAG table:justiceCases: #19: changes goes from a value to none
    FLAG table:justiceCases: #2: index goes from a value to none
    FLAG table:justiceCases: #2: approveEffects goes from a value to none
    FLAG table:justiceCases: #2: rejectEffects goes from a value to none
    FLAG table:justiceCases: #2: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #2: appears goes from a value to none
    FLAG table:justiceCases: #2: redrawn goes from a value to none
    FLAG table:justiceCases: #20: index goes from a value to none
    FLAG table:justiceCases: #20: approveEffects goes from a value to none
    FLAG table:justiceCases: #20: rejectEffects goes from a value to none
    FLAG table:justiceCases: #20: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #20: appears goes from a value to none
    FLAG table:justiceCases: #20: redrawn goes from a value to none
    FLAG table:justiceCases: #20: changes goes from a value to none
    FLAG table:justiceCases: #21: index goes from a value to none
    FLAG table:justiceCases: #21: approveEffects goes from a value to none
    FLAG table:justiceCases: #21: rejectEffects goes from a value to none
    FLAG table:justiceCases: #21: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #21: redrawn goes from a value to none
    FLAG table:justiceCases: #21: changes goes from a value to none
    FLAG table:justiceCases: #22: index goes from a value to none
    FLAG table:justiceCases: #22: approveEffects goes from a value to none
    FLAG table:justiceCases: #22: rejectEffects goes from a value to none
    FLAG table:justiceCases: #22: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #22: redrawn goes from a value to none
    FLAG table:justiceCases: #22: changes goes from a value to none
    FLAG table:justiceCases: #23: index goes from a value to none
    FLAG table:justiceCases: #23: approveEffects goes from a value to none
    FLAG table:justiceCases: #23: rejectEffects goes from a value to none
    FLAG table:justiceCases: #23: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #23: appears goes from a value to none
    FLAG table:justiceCases: #23: redrawn goes from a value to none
    FLAG table:justiceCases: #23: changes goes from a value to none
    FLAG table:justiceCases: #24: index goes from a value to none
    FLAG table:justiceCases: #24: approveEffects goes from a value to none
    FLAG table:justiceCases: #24: rejectEffects goes from a value to none
    FLAG table:justiceCases: #24: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #24: appears goes from a value to none
    FLAG table:justiceCases: #24: redrawn goes from a value to none
    FLAG table:justiceCases: #25: index goes from a value to none
    FLAG table:justiceCases: #25: approveEffects goes from a value to none
    FLAG table:justiceCases: #25: rejectEffects goes from a value to none
    FLAG table:justiceCases: #25: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #25: changes goes from a value to none
    FLAG table:justiceCases: #26: index goes from a value to none
    FLAG table:justiceCases: #26: approveEffects goes from a value to none
    FLAG table:justiceCases: #26: rejectEffects goes from a value to none
    FLAG table:justiceCases: #26: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #26: appears goes from a value to none
    FLAG table:justiceCases: #27: index goes from a value to none
    FLAG table:justiceCases: #27: approveEffects goes from a value to none
    FLAG table:justiceCases: #27: rejectEffects goes from a value to none
    FLAG table:justiceCases: #27: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #27: redrawn goes from a value to none
    FLAG table:justiceCases: #28: index goes from a value to none
    FLAG table:justiceCases: #28: approveEffects goes from a value to none
    FLAG table:justiceCases: #28: rejectEffects goes from a value to none
    FLAG table:justiceCases: #28: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #28: redrawn goes from a value to none
    FLAG table:justiceCases: #29: index goes from a value to none
    FLAG table:justiceCases: #29: approveEffects goes from a value to none
    FLAG table:justiceCases: #29: rejectEffects goes from a value to none
    FLAG table:justiceCases: #29: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #3: index goes from a value to none
    FLAG table:justiceCases: #3: approveEffects goes from a value to none
    FLAG table:justiceCases: #3: rejectEffects goes from a value to none
    FLAG table:justiceCases: #3: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #3: appears goes from a value to none
    FLAG table:justiceCases: #3: redrawn goes from a value to none
    FLAG table:justiceCases: #30: index goes from a value to none
    FLAG table:justiceCases: #30: approveEffects goes from a value to none
    FLAG table:justiceCases: #30: rejectEffects goes from a value to none
    FLAG table:justiceCases: #30: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #30: appears goes from a value to none
    FLAG table:justiceCases: #30: redrawn goes from a value to none
    FLAG table:justiceCases: #30: changes goes from a value to none
    FLAG table:justiceCases: #31: index goes from a value to none
    FLAG table:justiceCases: #31: approveEffects goes from a value to none
    FLAG table:justiceCases: #31: rejectEffects goes from a value to none
    FLAG table:justiceCases: #31: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #31: appears goes from a value to none
    FLAG table:justiceCases: #31: redrawn goes from a value to none
    FLAG table:justiceCases: #32: index goes from a value to none
    FLAG table:justiceCases: #32: approveEffects goes from a value to none
    FLAG table:justiceCases: #32: rejectEffects goes from a value to none
    FLAG table:justiceCases: #32: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #32: appears goes from a value to none
    FLAG table:justiceCases: #32: redrawn goes from a value to none
    FLAG table:justiceCases: #32: changes goes from a value to none
    FLAG table:justiceCases: #33: index goes from a value to none
    FLAG table:justiceCases: #33: approveEffects goes from a value to none
    FLAG table:justiceCases: #33: rejectEffects goes from a value to none
    FLAG table:justiceCases: #33: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #33: redrawn goes from a value to none
    FLAG table:justiceCases: #34: index goes from a value to none
    FLAG table:justiceCases: #34: approveEffects goes from a value to none
    FLAG table:justiceCases: #34: rejectEffects goes from a value to none
    FLAG table:justiceCases: #34: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #34: appears goes from a value to none
    FLAG table:justiceCases: #34: redrawn goes from a value to none
    FLAG table:justiceCases: #35: index goes from a value to none
    FLAG table:justiceCases: #35: approveEffects goes from a value to none
    FLAG table:justiceCases: #35: rejectEffects goes from a value to none
    FLAG table:justiceCases: #35: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #35: appears goes from a value to none
    FLAG table:justiceCases: #35: redrawn goes from a value to none
    FLAG table:justiceCases: #35: changes goes from a value to none
    FLAG table:justiceCases: #36: index goes from a value to none
    FLAG table:justiceCases: #36: approveEffects goes from a value to none
    FLAG table:justiceCases: #36: rejectEffects goes from a value to none
    FLAG table:justiceCases: #36: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #36: appears goes from a value to none
    FLAG table:justiceCases: #37: index goes from a value to none
    FLAG table:justiceCases: #37: approveEffects goes from a value to none
    FLAG table:justiceCases: #37: rejectEffects goes from a value to none
    FLAG table:justiceCases: #37: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #37: redrawn goes from a value to none
    FLAG table:justiceCases: #37: changes goes from a value to none
    FLAG table:justiceCases: #38: index goes from a value to none
    FLAG table:justiceCases: #38: approveEffects goes from a value to none
    FLAG table:justiceCases: #38: rejectEffects goes from a value to none
    FLAG table:justiceCases: #38: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #38: appears goes from a value to none
    FLAG table:justiceCases: #38: redrawn goes from a value to none
    FLAG table:justiceCases: #38: changes goes from a value to none
    FLAG table:justiceCases: #39: index goes from a value to none
    FLAG table:justiceCases: #39: approveEffects goes from a value to none
    FLAG table:justiceCases: #39: rejectEffects goes from a value to none
    FLAG table:justiceCases: #39: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #39: redrawn goes from a value to none
    FLAG table:justiceCases: #39: changes goes from a value to none
    FLAG table:justiceCases: #4: index goes from a value to none
    FLAG table:justiceCases: #4: approveEffects goes from a value to none
    FLAG table:justiceCases: #4: rejectEffects goes from a value to none
    FLAG table:justiceCases: #4: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #4: appears goes from a value to none
    FLAG table:justiceCases: #4: redrawn goes from a value to none
    FLAG table:justiceCases: #4: changes goes from a value to none
    FLAG table:justiceCases: #40: index goes from a value to none
    FLAG table:justiceCases: #40: approveEffects goes from a value to none
    FLAG table:justiceCases: #40: rejectEffects goes from a value to none
    FLAG table:justiceCases: #40: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #40: appears goes from a value to none
    FLAG table:justiceCases: #40: redrawn goes from a value to none
    FLAG table:justiceCases: #41: index goes from a value to none
    FLAG table:justiceCases: #41: approveEffects goes from a value to none
    FLAG table:justiceCases: #41: rejectEffects goes from a value to none
    FLAG table:justiceCases: #41: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #41: appears goes from a value to none
    FLAG table:justiceCases: #41: redrawn goes from a value to none
    FLAG table:justiceCases: #42: index goes from a value to none
    FLAG table:justiceCases: #42: approveEffects goes from a value to none
    FLAG table:justiceCases: #42: rejectEffects goes from a value to none
    FLAG table:justiceCases: #42: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #42: appears goes from a value to none
    FLAG table:justiceCases: #42: redrawn goes from a value to none
    FLAG table:justiceCases: #43: index goes from a value to none
    FLAG table:justiceCases: #43: approveEffects goes from a value to none
    FLAG table:justiceCases: #43: rejectEffects goes from a value to none
    FLAG table:justiceCases: #43: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #43: appears goes from a value to none
    FLAG table:justiceCases: #44: index goes from a value to none
    FLAG table:justiceCases: #44: approveEffects goes from a value to none
    FLAG table:justiceCases: #44: rejectEffects goes from a value to none
    FLAG table:justiceCases: #44: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #44: appears goes from a value to none
    FLAG table:justiceCases: #44: redrawn goes from a value to none
    FLAG table:justiceCases: #44: changes goes from a value to none
    FLAG table:justiceCases: #45: index goes from a value to none
    FLAG table:justiceCases: #45: approveEffects goes from a value to none
    FLAG table:justiceCases: #45: rejectEffects goes from a value to none
    FLAG table:justiceCases: #45: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #45: appears goes from a value to none
    FLAG table:justiceCases: #45: redrawn goes from a value to none
    FLAG table:justiceCases: #45: changes goes from a value to none
    FLAG table:justiceCases: #46: index goes from a value to none
    FLAG table:justiceCases: #46: approveEffects goes from a value to none
    FLAG table:justiceCases: #46: rejectEffects goes from a value to none
    FLAG table:justiceCases: #46: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #46: appears goes from a value to none
    FLAG table:justiceCases: #46: redrawn goes from a value to none
    FLAG table:justiceCases: #46: changes goes from a value to none
    FLAG table:justiceCases: #47: index goes from a value to none
    FLAG table:justiceCases: #47: approveEffects goes from a value to none
    FLAG table:justiceCases: #47: rejectEffects goes from a value to none
    FLAG table:justiceCases: #47: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #47: appears goes from a value to none
    FLAG table:justiceCases: #47: redrawn goes from a value to none
    FLAG table:justiceCases: #47: changes goes from a value to none
    FLAG table:justiceCases: #48: index goes from a value to none
    FLAG table:justiceCases: #48: approveEffects goes from a value to none
    FLAG table:justiceCases: #48: rejectEffects goes from a value to none
    FLAG table:justiceCases: #48: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #48: appears goes from a value to none
    FLAG table:justiceCases: #48: redrawn goes from a value to none
    FLAG table:justiceCases: #48: changes goes from a value to none
    FLAG table:justiceCases: #49: index goes from a value to none
    FLAG table:justiceCases: #49: approveEffects goes from a value to none
    FLAG table:justiceCases: #49: rejectEffects goes from a value to none
    FLAG table:justiceCases: #49: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #49: appears goes from a value to none
    FLAG table:justiceCases: #49: redrawn goes from a value to none
    FLAG table:justiceCases: #49: changes goes from a value to none
    FLAG table:justiceCases: #5: index goes from a value to none
    FLAG table:justiceCases: #5: approveEffects goes from a value to none
    FLAG table:justiceCases: #5: rejectEffects goes from a value to none
    FLAG table:justiceCases: #5: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #5: changes goes from a value to none
    FLAG table:justiceCases: #50: index goes from a value to none
    FLAG table:justiceCases: #50: approveEffects goes from a value to none
    FLAG table:justiceCases: #50: rejectEffects goes from a value to none
    FLAG table:justiceCases: #50: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #50: appears goes from a value to none
    FLAG table:justiceCases: #51: index goes from a value to none
    FLAG table:justiceCases: #51: approveEffects goes from a value to none
    FLAG table:justiceCases: #51: rejectEffects goes from a value to none
    FLAG table:justiceCases: #51: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #51: appears goes from a value to none
    FLAG table:justiceCases: #51: redrawn goes from a value to none
    FLAG table:justiceCases: #51: changes goes from a value to none
    FLAG table:justiceCases: #52: index goes from a value to none
    FLAG table:justiceCases: #52: approveEffects goes from a value to none
    FLAG table:justiceCases: #52: rejectEffects goes from a value to none
    FLAG table:justiceCases: #52: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #52: redrawn goes from a value to none
    FLAG table:justiceCases: #52: changes goes from a value to none
    FLAG table:justiceCases: #53: index goes from a value to none
    FLAG table:justiceCases: #53: approveEffects goes from a value to none
    FLAG table:justiceCases: #53: rejectEffects goes from a value to none
    FLAG table:justiceCases: #53: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #53: appears goes from a value to none
    FLAG table:justiceCases: #54: index goes from a value to none
    FLAG table:justiceCases: #54: approveEffects goes from a value to none
    FLAG table:justiceCases: #54: rejectEffects goes from a value to none
    FLAG table:justiceCases: #54: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #54: appears goes from a value to none
    FLAG table:justiceCases: #54: redrawn goes from a value to none
    FLAG table:justiceCases: #55: index goes from a value to none
    FLAG table:justiceCases: #55: approveEffects goes from a value to none
    FLAG table:justiceCases: #55: rejectEffects goes from a value to none
    FLAG table:justiceCases: #55: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #55: appears goes from a value to none
    FLAG table:justiceCases: #56: index goes from a value to none
    FLAG table:justiceCases: #56: approveEffects goes from a value to none
    FLAG table:justiceCases: #56: rejectEffects goes from a value to none
    FLAG table:justiceCases: #56: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #56: appears goes from a value to none
    FLAG table:justiceCases: #56: redrawn goes from a value to none
    FLAG table:justiceCases: #56: changes goes from a value to none
    FLAG table:justiceCases: #57: index goes from a value to none
    FLAG table:justiceCases: #57: approveEffects goes from a value to none
    FLAG table:justiceCases: #57: rejectEffects goes from a value to none
    FLAG table:justiceCases: #57: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #57: appears goes from a value to none
    FLAG table:justiceCases: #57: redrawn goes from a value to none
    FLAG table:justiceCases: #57: changes goes from a value to none
    FLAG table:justiceCases: #58: index goes from a value to none
    FLAG table:justiceCases: #58: approveEffects goes from a value to none
    FLAG table:justiceCases: #58: rejectEffects goes from a value to none
    FLAG table:justiceCases: #58: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #58: appears goes from a value to none
    FLAG table:justiceCases: #58: redrawn goes from a value to none
    FLAG table:justiceCases: #59: index goes from a value to none
    FLAG table:justiceCases: #59: approveEffects goes from a value to none
    FLAG table:justiceCases: #59: rejectEffects goes from a value to none
    FLAG table:justiceCases: #59: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #59: appears goes from a value to none
    FLAG table:justiceCases: #59: changes goes from a value to none
    FLAG table:justiceCases: #6: index goes from a value to none
    FLAG table:justiceCases: #6: approveEffects goes from a value to none
    FLAG table:justiceCases: #6: rejectEffects goes from a value to none
    FLAG table:justiceCases: #6: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #6: changes goes from a value to none
    FLAG table:justiceCases: #60: index goes from a value to none
    FLAG table:justiceCases: #60: approveEffects goes from a value to none
    FLAG table:justiceCases: #60: rejectEffects goes from a value to none
    FLAG table:justiceCases: #60: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #60: appears goes from a value to none
    FLAG table:justiceCases: #60: redrawn goes from a value to none
    FLAG table:justiceCases: #61: index goes from a value to none
    FLAG table:justiceCases: #61: approveEffects goes from a value to none
    FLAG table:justiceCases: #61: rejectEffects goes from a value to none
    FLAG table:justiceCases: #61: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #61: changes goes from a value to none
    FLAG table:justiceCases: #62: index goes from a value to none
    FLAG table:justiceCases: #62: approveEffects goes from a value to none
    FLAG table:justiceCases: #62: rejectEffects goes from a value to none
    FLAG table:justiceCases: #62: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #62: appears goes from a value to none
    FLAG table:justiceCases: #63: index goes from a value to none
    FLAG table:justiceCases: #63: approveEffects goes from a value to none
    FLAG table:justiceCases: #63: rejectEffects goes from a value to none
    FLAG table:justiceCases: #63: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #63: appears goes from a value to none
    FLAG table:justiceCases: #64: index goes from a value to none
    FLAG table:justiceCases: #64: approveEffects goes from a value to none
    FLAG table:justiceCases: #64: rejectEffects goes from a value to none
    FLAG table:justiceCases: #64: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #64: appears goes from a value to none
    FLAG table:justiceCases: #64: redrawn goes from a value to none
    FLAG table:justiceCases: #65: index goes from a value to none
    FLAG table:justiceCases: #65: approveEffects goes from a value to none
    FLAG table:justiceCases: #65: rejectEffects goes from a value to none
    FLAG table:justiceCases: #65: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #65: appears goes from a value to none
    FLAG table:justiceCases: #65: redrawn goes from a value to none
    FLAG table:justiceCases: #66: index goes from a value to none
    FLAG table:justiceCases: #66: approveEffects goes from a value to none
    FLAG table:justiceCases: #66: rejectEffects goes from a value to none
    FLAG table:justiceCases: #66: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #66: appears goes from a value to none
    FLAG table:justiceCases: #66: redrawn goes from a value to none
    FLAG table:justiceCases: #67: index goes from a value to none
    FLAG table:justiceCases: #67: approveEffects goes from a value to none
    FLAG table:justiceCases: #67: rejectEffects goes from a value to none
    FLAG table:justiceCases: #67: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #67: appears goes from a value to none
    FLAG table:justiceCases: #67: redrawn goes from a value to none
    FLAG table:justiceCases: #68: index goes from a value to none
    FLAG table:justiceCases: #68: approveEffects goes from a value to none
    FLAG table:justiceCases: #68: rejectEffects goes from a value to none
    FLAG table:justiceCases: #68: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #68: appears goes from a value to none
    FLAG table:justiceCases: #68: redrawn goes from a value to none
    FLAG table:justiceCases: #69: index goes from a value to none
    FLAG table:justiceCases: #69: approveEffects goes from a value to none
    FLAG table:justiceCases: #69: rejectEffects goes from a value to none
    FLAG table:justiceCases: #69: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #69: appears goes from a value to none
    FLAG table:justiceCases: #69: redrawn goes from a value to none
    FLAG table:justiceCases: #7: index goes from a value to none
    FLAG table:justiceCases: #7: approveEffects goes from a value to none
    FLAG table:justiceCases: #7: rejectEffects goes from a value to none
    FLAG table:justiceCases: #7: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #7: changes goes from a value to none
    FLAG table:justiceCases: #70: index goes from a value to none
    FLAG table:justiceCases: #70: approveEffects goes from a value to none
    FLAG table:justiceCases: #70: rejectEffects goes from a value to none
    FLAG table:justiceCases: #70: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #70: appears goes from a value to none
    FLAG table:justiceCases: #70: redrawn goes from a value to none
    FLAG table:justiceCases: #70: changes goes from a value to none
    FLAG table:justiceCases: #71: index goes from a value to none
    FLAG table:justiceCases: #71: approveEffects goes from a value to none
    FLAG table:justiceCases: #71: rejectEffects goes from a value to none
    FLAG table:justiceCases: #71: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #71: appears goes from a value to none
    FLAG table:justiceCases: #71: redrawn goes from a value to none
    FLAG table:justiceCases: #71: changes goes from a value to none
    FLAG table:justiceCases: #72: index goes from a value to none
    FLAG table:justiceCases: #72: approveEffects goes from a value to none
    FLAG table:justiceCases: #72: rejectEffects goes from a value to none
    FLAG table:justiceCases: #72: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #72: appears goes from a value to none
    FLAG table:justiceCases: #73: index goes from a value to none
    FLAG table:justiceCases: #73: approveEffects goes from a value to none
    FLAG table:justiceCases: #73: rejectEffects goes from a value to none
    FLAG table:justiceCases: #73: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #73: appears goes from a value to none
    FLAG table:justiceCases: #73: redrawn goes from a value to none
    FLAG table:justiceCases: #73: changes goes from a value to none
    FLAG table:justiceCases: #74: index goes from a value to none
    FLAG table:justiceCases: #74: approveEffects goes from a value to none
    FLAG table:justiceCases: #74: rejectEffects goes from a value to none
    FLAG table:justiceCases: #74: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #74: appears goes from a value to none
    FLAG table:justiceCases: #74: redrawn goes from a value to none
    FLAG table:justiceCases: #75: index goes from a value to none
    FLAG table:justiceCases: #75: approveEffects goes from a value to none
    FLAG table:justiceCases: #75: rejectEffects goes from a value to none
    FLAG table:justiceCases: #75: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #75: appears goes from a value to none
    FLAG table:justiceCases: #76: index goes from a value to none
    FLAG table:justiceCases: #76: approveEffects goes from a value to none
    FLAG table:justiceCases: #76: rejectEffects goes from a value to none
    FLAG table:justiceCases: #76: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #76: appears goes from a value to none
    FLAG table:justiceCases: #76: redrawn goes from a value to none
    FLAG table:justiceCases: #76: changes goes from a value to none
    FLAG table:justiceCases: #77: index goes from a value to none
    FLAG table:justiceCases: #77: approveEffects goes from a value to none
    FLAG table:justiceCases: #77: rejectEffects goes from a value to none
    FLAG table:justiceCases: #77: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #77: appears goes from a value to none
    FLAG table:justiceCases: #77: redrawn goes from a value to none
    FLAG table:justiceCases: #77: changes goes from a value to none
    FLAG table:justiceCases: #78: index goes from a value to none
    FLAG table:justiceCases: #78: approveEffects goes from a value to none
    FLAG table:justiceCases: #78: rejectEffects goes from a value to none
    FLAG table:justiceCases: #78: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #78: appears goes from a value to none
    FLAG table:justiceCases: #78: redrawn goes from a value to none
    FLAG table:justiceCases: #78: changes goes from a value to none
    FLAG table:justiceCases: #79: index goes from a value to none
    FLAG table:justiceCases: #79: approveEffects goes from a value to none
    FLAG table:justiceCases: #79: rejectEffects goes from a value to none
    FLAG table:justiceCases: #79: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #79: appears goes from a value to none
    FLAG table:justiceCases: #79: redrawn goes from a value to none
    FLAG table:justiceCases: #79: changes goes from a value to none
    FLAG table:justiceCases: #8: index goes from a value to none
    FLAG table:justiceCases: #8: approveEffects goes from a value to none
    FLAG table:justiceCases: #8: rejectEffects goes from a value to none
    FLAG table:justiceCases: #8: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #8: changes goes from a value to none
    FLAG table:justiceCases: #80: index goes from a value to none
    FLAG table:justiceCases: #80: approveEffects goes from a value to none
    FLAG table:justiceCases: #80: rejectEffects goes from a value to none
    FLAG table:justiceCases: #80: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #80: appears goes from a value to none
    FLAG table:justiceCases: #80: redrawn goes from a value to none
    FLAG table:justiceCases: #81: index goes from a value to none
    FLAG table:justiceCases: #81: approveEffects goes from a value to none
    FLAG table:justiceCases: #81: rejectEffects goes from a value to none
    FLAG table:justiceCases: #81: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #81: appears goes from a value to none
    FLAG table:justiceCases: #82: index goes from a value to none
    FLAG table:justiceCases: #82: approveEffects goes from a value to none
    FLAG table:justiceCases: #82: rejectEffects goes from a value to none
    FLAG table:justiceCases: #82: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #82: appears goes from a value to none
    FLAG table:justiceCases: #83: index goes from a value to none
    FLAG table:justiceCases: #83: approveEffects goes from a value to none
    FLAG table:justiceCases: #83: rejectEffects goes from a value to none
    FLAG table:justiceCases: #83: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #83: appears goes from a value to none
    FLAG table:justiceCases: #84: index goes from a value to none
    FLAG table:justiceCases: #84: approveEffects goes from a value to none
    FLAG table:justiceCases: #84: rejectEffects goes from a value to none
    FLAG table:justiceCases: #84: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #84: appears goes from a value to none
    FLAG table:justiceCases: #85: index goes from a value to none
    FLAG table:justiceCases: #85: approveEffects goes from a value to none
    FLAG table:justiceCases: #85: rejectEffects goes from a value to none
    FLAG table:justiceCases: #85: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #85: appears goes from a value to none
    FLAG table:justiceCases: #86: index goes from a value to none
    FLAG table:justiceCases: #86: approveEffects goes from a value to none
    FLAG table:justiceCases: #86: rejectEffects goes from a value to none
    FLAG table:justiceCases: #86: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #86: appears goes from a value to none
    FLAG table:justiceCases: #87: index goes from a value to none
    FLAG table:justiceCases: #87: approveEffects goes from a value to none
    FLAG table:justiceCases: #87: rejectEffects goes from a value to none
    FLAG table:justiceCases: #87: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #87: appears goes from a value to none
    FLAG table:justiceCases: #87: redrawn goes from a value to none
    FLAG table:justiceCases: #87: changes goes from a value to none
    FLAG table:justiceCases: #88: index goes from a value to none
    FLAG table:justiceCases: #88: approveEffects goes from a value to none
    FLAG table:justiceCases: #88: rejectEffects goes from a value to none
    FLAG table:justiceCases: #88: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #88: appears goes from a value to none
    FLAG table:justiceCases: #88: redrawn goes from a value to none
    FLAG table:justiceCases: #88: changes goes from a value to none
    FLAG table:justiceCases: #89: index goes from a value to none
    FLAG table:justiceCases: #89: approveEffects goes from a value to none
    FLAG table:justiceCases: #89: rejectEffects goes from a value to none
    FLAG table:justiceCases: #89: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #89: appears goes from a value to none
    FLAG table:justiceCases: #89: redrawn goes from a value to none
    FLAG table:justiceCases: #89: changes goes from a value to none
    FLAG table:justiceCases: #9: index goes from a value to none
    FLAG table:justiceCases: #9: approveEffects goes from a value to none
    FLAG table:justiceCases: #9: rejectEffects goes from a value to none
    FLAG table:justiceCases: #9: scaledCurrencies goes from a value to none
    FLAG table:justiceCases: #9: changes goes from a value to none
    FLAG table:lamp: 1000000 Opals: baseCost goes from a value to none
    FLAG table:lamp: 1000000 Opals: costIncrement goes from a value to none
    FLAG table:lamp: 1000000 Opals: unreadColumn3 goes from a value to none
    FLAG table:lamp: 1000000 Opals: desc goes from a value to none
    FLAG table:lamp: 1000000 Opals: index goes from a value to none
    FLAG table:lamp: A Moderate Discount: baseCost goes from a value to none
    FLAG table:lamp: A Moderate Discount: costIncrement goes from a value to none
    FLAG table:lamp: A Moderate Discount: unreadColumn3 goes from a value to none
    FLAG table:lamp: A Moderate Discount: desc goes from a value to none
    FLAG table:lamp: A Moderate Discount: index goes from a value to none
    FLAG table:lamp: Another Try: baseCost goes from a value to none
    FLAG table:lamp: Another Try: costIncrement goes from a value to none
    FLAG table:lamp: Another Try: unreadColumn3 goes from a value to none
    FLAG table:lamp: Another Try: desc goes from a value to none
    FLAG table:lamp: Another Try: index goes from a value to none
    FLAG table:lamp: Bring Them Back: baseCost goes from a value to none
    FLAG table:lamp: Bring Them Back: costIncrement goes from a value to none
    FLAG table:lamp: Bring Them Back: unreadColumn3 goes from a value to none
    FLAG table:lamp: Bring Them Back: desc goes from a value to none
    FLAG table:lamp: Bring Them Back: index goes from a value to none
    FLAG table:lamp: Infinite Resources: baseCost goes from a value to none
    FLAG table:lamp: Infinite Resources: costIncrement goes from a value to none
    FLAG table:lamp: Infinite Resources: unreadColumn3 goes from a value to none
    FLAG table:lamp: Infinite Resources: desc goes from a value to none
    FLAG table:lamp: Infinite Resources: markCurves goes from a value to none
    FLAG table:lamp: Infinite Resources: index goes from a value to none
    FLAG table:lamp: Infinite Resources: bonuses goes from a value to none
    FLAG table:lamp: Knowledge of Future: baseCost goes from a value to none
    FLAG table:lamp: Knowledge of Future: costIncrement goes from a value to none
    FLAG table:lamp: Knowledge of Future: unreadColumn3 goes from a value to none
    FLAG table:lamp: Knowledge of Future: desc goes from a value to none
    FLAG table:lamp: Knowledge of Future: index goes from a value to none
    FLAG table:lamp: More Wishes: baseCost goes from a value to none
    FLAG table:lamp: More Wishes: costIncrement goes from a value to none
    FLAG table:lamp: More Wishes: unreadColumn3 goes from a value to none
    FLAG table:lamp: More Wishes: desc goes from a value to none
    FLAG table:lamp: More Wishes: index goes from a value to none
    FLAG table:lamp: World 4 Stuff: baseCost goes from a value to none
    FLAG table:lamp: World 4 Stuff: costIncrement goes from a value to none
    FLAG table:lamp: World 4 Stuff: unreadColumn3 goes from a value to none
    FLAG table:lamp: World 4 Stuff: desc goes from a value to none
    FLAG table:lamp: World 4 Stuff: markCurves goes from a value to none
    FLAG table:lamp: World 4 Stuff: index goes from a value to none
    FLAG table:lamp: World 4 Stuff: bonuses goes from a value to none
    FLAG table:lamp: World 5 Things: baseCost goes from a value to none
    FLAG table:lamp: World 5 Things: costIncrement goes from a value to none
    FLAG table:lamp: World 5 Things: unreadColumn3 goes from a value to none
    FLAG table:lamp: World 5 Things: desc goes from a value to none
    FLAG table:lamp: World 5 Things: markCurves goes from a value to none
    FLAG table:lamp: World 5 Things: index goes from a value to none
    FLAG table:lamp: World 5 Things: bonuses goes from a value to none
    FLAG table:lamp: World 6 Majigers: baseCost goes from a value to none
    FLAG table:lamp: World 6 Majigers: costIncrement goes from a value to none
    FLAG table:lamp: World 6 Majigers: unreadColumn3 goes from a value to none
    FLAG table:lamp: World 6 Majigers: desc goes from a value to none
    FLAG table:lamp: World 6 Majigers: markCurves goes from a value to none
    FLAG table:lamp: World 6 Majigers: index goes from a value to none
    FLAG table:lamp: World 6 Majigers: bonuses goes from a value to none
    FLAG table:lamp: World 7 Watsinames: baseCost goes from a value to none
    FLAG table:lamp: World 7 Watsinames: costIncrement goes from a value to none
    FLAG table:lamp: World 7 Watsinames: unreadColumn3 goes from a value to none
    FLAG table:lamp: World 7 Watsinames: desc goes from a value to none
    FLAG table:lamp: World 7 Watsinames: markCurves goes from a value to none
    FLAG table:lamp: World 7 Watsinames: index goes from a value to none
    FLAG table:lamp: World 7 Watsinames: bonuses goes from a value to none
    FLAG table:lamp: World 8 Stuff: baseCost goes from a value to none
    FLAG table:lamp: World 8 Stuff: costIncrement goes from a value to none
    FLAG table:lamp: World 8 Stuff: unreadColumn3 goes from a value to none
    FLAG table:lamp: World 8 Stuff: desc goes from a value to none
    FLAG table:lamp: World 8 Stuff: index goes from a value to none
    FLAG table:lamp: World 8 Stuff: bonuses goes from a value to none
    FLAG table:measurements: #0: index goes from a value to none
    FLAG table:measurements: #0: bonusCurve goes from a value to none
    FLAG table:measurements: #0: description goes from a value to none
    FLAG table:measurements: #0: costResource goes from a value to none
    FLAG table:measurements: #0: baseBonus goes from a value to none
    FLAG table:measurements: #0: approachesCap goes from a value to none
    FLAG table:measurements: #0: cost goes from a value to none
    FLAG table:measurements: #0: multi goes from a value to none
    FLAG table:measurements: #1: index goes from a value to none
    FLAG table:measurements: #1: bonusCurve goes from a value to none
    FLAG table:measurements: #1: description goes from a value to none
    FLAG table:measurements: #1: costResource goes from a value to none
    FLAG table:measurements: #1: baseBonus goes from a value to none
    FLAG table:measurements: #1: approachesCap goes from a value to none
    FLAG table:measurements: #1: cost goes from a value to none
    FLAG table:measurements: #1: multi goes from a value to none
    FLAG table:measurements: #10: index goes from a value to none
    FLAG table:measurements: #10: bonusCurve goes from a value to none
    FLAG table:measurements: #10: description goes from a value to none
    FLAG table:measurements: #10: costResource goes from a value to none
    FLAG table:measurements: #10: baseBonus goes from a value to none
    FLAG table:measurements: #10: approachesCap goes from a value to none
    FLAG table:measurements: #10: cost goes from a value to none
    FLAG table:measurements: #10: multi goes from a value to none
    FLAG table:measurements: #11: index goes from a value to none
    FLAG table:measurements: #11: bonusCurve goes from a value to none
    FLAG table:measurements: #11: description goes from a value to none
    FLAG table:measurements: #11: costResource goes from a value to none
    FLAG table:measurements: #11: baseBonus goes from a value to none
    FLAG table:measurements: #11: approachesCap goes from a value to none
    FLAG table:measurements: #11: cost goes from a value to none
    FLAG table:measurements: #11: multi goes from a value to none
    FLAG table:measurements: #12: index goes from a value to none
    FLAG table:measurements: #12: bonusCurve goes from a value to none
    FLAG table:measurements: #12: description goes from a value to none
    FLAG table:measurements: #12: costResource goes from a value to none
    FLAG table:measurements: #12: baseBonus goes from a value to none
    FLAG table:measurements: #12: approachesCap goes from a value to none
    FLAG table:measurements: #12: cost goes from a value to none
    FLAG table:measurements: #12: multi goes from a value to none
    FLAG table:measurements: #13: index goes from a value to none
    FLAG table:measurements: #13: bonusCurve goes from a value to none
    FLAG table:measurements: #13: description goes from a value to none
    FLAG table:measurements: #13: costResource goes from a value to none
    FLAG table:measurements: #13: baseBonus goes from a value to none
    FLAG table:measurements: #13: approachesCap goes from a value to none
    FLAG table:measurements: #13: cost goes from a value to none
    FLAG table:measurements: #13: multi goes from a value to none
    FLAG table:measurements: #14: index goes from a value to none
    FLAG table:measurements: #14: bonusCurve goes from a value to none
    FLAG table:measurements: #14: description goes from a value to none
    FLAG table:measurements: #14: costResource goes from a value to none
    FLAG table:measurements: #14: baseBonus goes from a value to none
    FLAG table:measurements: #14: approachesCap goes from a value to none
    FLAG table:measurements: #14: cost goes from a value to none
    FLAG table:measurements: #14: multi goes from a value to none
    FLAG table:measurements: #15: index goes from a value to none
    FLAG table:measurements: #15: bonusCurve goes from a value to none
    FLAG table:measurements: #15: description goes from a value to none
    FLAG table:measurements: #15: costResource goes from a value to none
    FLAG table:measurements: #15: baseBonus goes from a value to none
    FLAG table:measurements: #15: approachesCap goes from a value to none
    FLAG table:measurements: #15: cost goes from a value to none
    FLAG table:measurements: #15: multi goes from a value to none
    FLAG table:measurements: #16: index goes from a value to none
    FLAG table:measurements: #16: bonusCurve goes from a value to none
    FLAG table:measurements: #16: description goes from a value to none
    FLAG table:measurements: #16: costResource goes from a value to none
    FLAG table:measurements: #16: baseBonus goes from a value to none
    FLAG table:measurements: #16: approachesCap goes from a value to none
    FLAG table:measurements: #16: cost goes from a value to none
    FLAG table:measurements: #16: multi goes from a value to none
    FLAG table:measurements: #2: index goes from a value to none
    FLAG table:measurements: #2: bonusCurve goes from a value to none
    FLAG table:measurements: #2: description goes from a value to none
    FLAG table:measurements: #2: costResource goes from a value to none
    FLAG table:measurements: #2: baseBonus goes from a value to none
    FLAG table:measurements: #2: approachesCap goes from a value to none
    FLAG table:measurements: #2: cost goes from a value to none
    FLAG table:measurements: #2: multi goes from a value to none
    FLAG table:measurements: #3: index goes from a value to none
    FLAG table:measurements: #3: bonusCurve goes from a value to none
    FLAG table:measurements: #3: description goes from a value to none
    FLAG table:measurements: #3: costResource goes from a value to none
    FLAG table:measurements: #3: baseBonus goes from a value to none
    FLAG table:measurements: #3: approachesCap goes from a value to none
    FLAG table:measurements: #3: cost goes from a value to none
    FLAG table:measurements: #3: multi goes from a value to none
    FLAG table:measurements: #4: index goes from a value to none
    FLAG table:measurements: #4: bonusCurve goes from a value to none
    FLAG table:measurements: #4: description goes from a value to none
    FLAG table:measurements: #4: costResource goes from a value to none
    FLAG table:measurements: #4: baseBonus goes from a value to none
    FLAG table:measurements: #4: approachesCap goes from a value to none
    FLAG table:measurements: #4: cost goes from a value to none
    FLAG table:measurements: #4: multi goes from a value to none
    FLAG table:measurements: #5: index goes from a value to none
    FLAG table:measurements: #5: bonusCurve goes from a value to none
    FLAG table:measurements: #5: description goes from a value to none
    FLAG table:measurements: #5: costResource goes from a value to none
    FLAG table:measurements: #5: baseBonus goes from a value to none
    FLAG table:measurements: #5: approachesCap goes from a value to none
    FLAG table:measurements: #5: cost goes from a value to none
    FLAG table:measurements: #5: multi goes from a value to none
    FLAG table:measurements: #6: index goes from a value to none
    FLAG table:measurements: #6: bonusCurve goes from a value to none
    FLAG table:measurements: #6: description goes from a value to none
    FLAG table:measurements: #6: costResource goes from a value to none
    FLAG table:measurements: #6: baseBonus goes from a value to none
    FLAG table:measurements: #6: approachesCap goes from a value to none
    FLAG table:measurements: #6: cost goes from a value to none
    FLAG table:measurements: #6: multi goes from a value to none
    FLAG table:measurements: #7: index goes from a value to none
    FLAG table:measurements: #7: bonusCurve goes from a value to none
    FLAG table:measurements: #7: description goes from a value to none
    FLAG table:measurements: #7: costResource goes from a value to none
    FLAG table:measurements: #7: baseBonus goes from a value to none
    FLAG table:measurements: #7: approachesCap goes from a value to none
    FLAG table:measurements: #7: cost goes from a value to none
    FLAG table:measurements: #7: multi goes from a value to none
    FLAG table:measurements: #8: index goes from a value to none
    FLAG table:measurements: #8: bonusCurve goes from a value to none
    FLAG table:measurements: #8: description goes from a value to none
    FLAG table:measurements: #8: costResource goes from a value to none
    FLAG table:measurements: #8: baseBonus goes from a value to none
    FLAG table:measurements: #8: approachesCap goes from a value to none
    FLAG table:measurements: #8: cost goes from a value to none
    FLAG table:measurements: #8: multi goes from a value to none
    FLAG table:measurements: #9: index goes from a value to none
    FLAG table:measurements: #9: bonusCurve goes from a value to none
    FLAG table:measurements: #9: description goes from a value to none
    FLAG table:measurements: #9: costResource goes from a value to none
    FLAG table:measurements: #9: baseBonus goes from a value to none
    FLAG table:measurements: #9: approachesCap goes from a value to none
    FLAG table:measurements: #9: cost goes from a value to none
    FLAG table:measurements: #9: multi goes from a value to none
    FLAG table:schematics: 2nd Billion Dollar Grant: frame goes from a value to none
    FLAG table:schematics: 2nd Billion Dollar Grant: costResource goes from a value to none
    FLAG table:schematics: 2nd Billion Dollar Grant: flatCost goes from a value to none
    FLAG table:schematics: 2nd Billion Dollar Grant: flatCostApplies goes from a value to none
    FLAG table:schematics: 2nd Bucket!: frame goes from a value to none
    FLAG table:schematics: 2nd Bucket!: costResource goes from a value to none
    FLAG table:schematics: 2nd Bucket!: flatCost goes from a value to none
    FLAG table:schematics: 2nd Bucket!: flatCostApplies goes from a value to none
    FLAG table:schematics: 3rd Bucket!: frame goes from a value to none
    FLAG table:schematics: 3rd Bucket!: costResource goes from a value to none
    FLAG table:schematics: 3rd Bucket!: flatCost goes from a value to none
    FLAG table:schematics: 3rd Bucket!: flatCostApplies goes from a value to none
    FLAG table:schematics: 4th Bucket!: frame goes from a value to none
    FLAG table:schematics: 4th Bucket!: costResource goes from a value to none
    FLAG table:schematics: 4th Bucket!: flatCost goes from a value to none
    FLAG table:schematics: 4th Bucket!: flatCostApplies goes from a value to none
    FLAG table:schematics: 6th Bucket!: frame goes from a value to none
    FLAG table:schematics: 6th Bucket!: costResource goes from a value to none
    FLAG table:schematics: 6th Bucket!: flatCost goes from a value to none
    FLAG table:schematics: 6th Bucket!: flatCostApplies goes from a value to none
    FLAG table:schematics: 7rth Barckot?!: frame goes from a value to none
    FLAG table:schematics: 7rth Barckot?!: costResource goes from a value to none
    FLAG table:schematics: 7rth Barckot?!: flatCost goes from a value to none
    FLAG table:schematics: 7rth Barckot?!: flatCostApplies goes from a value to none
    FLAG table:schematics: 9th Bucket!: frame goes from a value to none
    FLAG table:schematics: 9th Bucket!: costResource goes from a value to none
    FLAG table:schematics: 9th Bucket!: flatCost goes from a value to none
    FLAG table:schematics: 9th Bucket!: flatCostApplies goes from a value to none
    FLAG table:schematics: Advanced Collection: frame goes from a value to none
    FLAG table:schematics: Advanced Collection: costResource goes from a value to none
    FLAG table:schematics: Advanced Collection: flatCost goes from a value to none
    FLAG table:schematics: Advanced Collection: flatCostApplies goes from a value to none
    FLAG table:schematics: All This Ringing in my Ears: frame goes from a value to none
    FLAG table:schematics: All This Ringing in my Ears: costResource goes from a value to none
    FLAG table:schematics: All This Ringing in my Ears: flatCost goes from a value to none
    FLAG table:schematics: All This Ringing in my Ears: flatCostApplies goes from a value to none
    FLAG table:schematics: Amplifier Stackin': frame goes from a value to none
    FLAG table:schematics: Amplifier Stackin': costResource goes from a value to none
    FLAG table:schematics: Amplifier Stackin': flatCost goes from a value to none
    FLAG table:schematics: Amplifier Stackin': flatCostApplies goes from a value to none
    FLAG table:schematics: Anotha One: frame goes from a value to none
    FLAG table:schematics: Anotha One: costResource goes from a value to none
    FLAG table:schematics: Anotha One: flatCost goes from a value to none
    FLAG table:schematics: Anotha One: flatCostApplies goes from a value to none
    FLAG table:schematics: Aye String: frame goes from a value to none
    FLAG table:schematics: Aye String: costResource goes from a value to none
    FLAG table:schematics: Aye String: flatCost goes from a value to none
    FLAG table:schematics: Aye String: flatCostApplies goes from a value to none
    FLAG table:schematics: Bar Expand-o-rama: frame goes from a value to none
    FLAG table:schematics: Bar Expand-o-rama: costResource goes from a value to none
    FLAG table:schematics: Bar Expand-o-rama: flatCost goes from a value to none
    FLAG table:schematics: Bar Expand-o-rama: flatCostApplies goes from a value to none
    FLAG table:schematics: Bee String: frame goes from a value to none
    FLAG table:schematics: Bee String: costResource goes from a value to none
    FLAG table:schematics: Bee String: flatCost goes from a value to none
    FLAG table:schematics: Bee String: flatCostApplies goes from a value to none
    FLAG table:schematics: Better Buckets: frame goes from a value to none
    FLAG table:schematics: Better Buckets: costResource goes from a value to none
    FLAG table:schematics: Better Buckets: flatCost goes from a value to none
    FLAG table:schematics: Better Buckets: flatCostApplies goes from a value to none
    FLAG table:schematics: Big Jar Mach II: frame goes from a value to none
    FLAG table:schematics: Big Jar Mach II: costResource goes from a value to none
    FLAG table:schematics: Big Jar Mach II: flatCost goes from a value to none
    FLAG table:schematics: Big Jar Mach II: flatCostApplies goes from a value to none
    FLAG table:schematics: Big Jar Mach III: frame goes from a value to none
    FLAG table:schematics: Big Jar Mach III: costResource goes from a value to none
    FLAG table:schematics: Big Jar Mach III: flatCost goes from a value to none
    FLAG table:schematics: Big Jar Mach III: flatCostApplies goes from a value to none
    FLAG table:schematics: Big Jar Mach IV: frame goes from a value to none
    FLAG table:schematics: Big Jar Mach IV: costResource goes from a value to none
    FLAG table:schematics: Big Jar Mach IV: flatCost goes from a value to none
    FLAG table:schematics: Big Jar Mach IV: flatCostApplies goes from a value to none
    FLAG table:schematics: Big Jar Mach V: frame goes from a value to none
    FLAG table:schematics: Big Jar Mach V: costResource goes from a value to none
    FLAG table:schematics: Big Jar Mach V: flatCost goes from a value to none
    FLAG table:schematics: Big Jar Mach V: flatCostApplies goes from a value to none
    FLAG table:schematics: Big Jar Mach VI: frame goes from a value to none
    FLAG table:schematics: Big Jar Mach VI: costResource goes from a value to none
    FLAG table:schematics: Big Jar Mach VI: flatCost goes from a value to none
    FLAG table:schematics: Big Jar Mach VI: flatCostApplies goes from a value to none
    FLAG table:schematics: Big Jar Mach VII: frame goes from a value to none
    FLAG table:schematics: Big Jar Mach VII: costResource goes from a value to none
    FLAG table:schematics: Big Jar Mach VII: flatCost goes from a value to none
    FLAG table:schematics: Big Jar Mach VII: flatCostApplies goes from a value to none
    FLAG table:schematics: Big Jar Mach VIII: frame goes from a value to none
    FLAG table:schematics: Big Jar Mach VIII: costResource goes from a value to none
    FLAG table:schematics: Big Jar Mach VIII: flatCost goes from a value to none
    FLAG table:schematics: Big Jar Mach VIII: flatCostApplies goes from a value to none
    FLAG table:schematics: Billion Dollar Grant: frame goes from a value to none
    FLAG table:schematics: Billion Dollar Grant: costResource goes from a value to none
    FLAG table:schematics: Billion Dollar Grant: flatCost goes from a value to none
    FLAG table:schematics: Billion Dollar Grant: flatCostApplies goes from a value to none
    FLAG table:schematics: Bishop Gambit: frame goes from a value to none
    FLAG table:schematics: Bishop Gambit: costResource goes from a value to none
    FLAG table:schematics: Bishop Gambit: flatCost goes from a value to none
    FLAG table:schematics: Bishop Gambit: flatCostApplies goes from a value to none
    FLAG table:schematics: Break All Button: frame goes from a value to none
    FLAG table:schematics: Break All Button: costResource goes from a value to none
    FLAG table:schematics: Break All Button: flatCost goes from a value to none
    FLAG table:schematics: Break All Button: flatCostApplies goes from a value to none
    FLAG table:schematics: Bucket Finale!: frame goes from a value to none
    FLAG table:schematics: Bucket Finale!: costResource goes from a value to none
    FLAG table:schematics: Bucket Finale!: flatCost goes from a value to none
    FLAG table:schematics: Bucket Finale!: flatCostApplies goes from a value to none
    FLAG table:schematics: Castle Gambit: frame goes from a value to none
    FLAG table:schematics: Castle Gambit: costResource goes from a value to none
    FLAG table:schematics: Castle Gambit: flatCost goes from a value to none
    FLAG table:schematics: Castle Gambit: flatCostApplies goes from a value to none
    FLAG table:schematics: Cavern 'Porting: frame goes from a value to none
    FLAG table:schematics: Cavern 'Porting: costResource goes from a value to none
    FLAG table:schematics: Cavern 'Porting: flatCost goes from a value to none
    FLAG table:schematics: Cavern 'Porting: flatCostApplies goes from a value to none
    FLAG table:schematics: Collect 'Em All: frame goes from a value to none
    FLAG table:schematics: Collect 'Em All: costResource goes from a value to none
    FLAG table:schematics: Collect 'Em All: flatCost goes from a value to none
    FLAG table:schematics: Collect 'Em All: flatCostApplies goes from a value to none
    FLAG table:schematics: Compound Interest: frame goes from a value to none
    FLAG table:schematics: Compound Interest: costResource goes from a value to none
    FLAG table:schematics: Compound Interest: flatCost goes from a value to none
    FLAG table:schematics: Compound Interest: flatCostApplies goes from a value to none
    FLAG table:schematics: Cutting Edge Research: frame goes from a value to none
    FLAG table:schematics: Cutting Edge Research: costResource goes from a value to none
    FLAG table:schematics: Cutting Edge Research: flatCost goes from a value to none
    FLAG table:schematics: Cutting Edge Research: flatCostApplies goes from a value to none
    FLAG table:schematics: Cyan Amplifier: frame goes from a value to none
    FLAG table:schematics: Cyan Amplifier: costResource goes from a value to none
    FLAG table:schematics: Cyan Amplifier: flatCost goes from a value to none
    FLAG table:schematics: Cyan Amplifier: flatCostApplies goes from a value to none
    FLAG table:schematics: DNA Rock Tumbler: frame goes from a value to none
    FLAG table:schematics: DNA Rock Tumbler: costResource goes from a value to none
    FLAG table:schematics: DNA Rock Tumbler: flatCost goes from a value to none
    FLAG table:schematics: DNA Rock Tumbler: flatCostApplies goes from a value to none
    FLAG table:schematics: Dark Amplifier: frame goes from a value to none
    FLAG table:schematics: Dark Amplifier: costResource goes from a value to none
    FLAG table:schematics: Dark Amplifier: flatCost goes from a value to none
    FLAG table:schematics: Dark Amplifier: flatCostApplies goes from a value to none
    FLAG table:schematics: Dark Luck: frame goes from a value to none
    FLAG table:schematics: Dark Luck: costResource goes from a value to none
    FLAG table:schematics: Dark Luck: flatCost goes from a value to none
    FLAG table:schematics: Dark Luck: flatCostApplies goes from a value to none
    FLAG table:schematics: Domino Effect: frame goes from a value to none
    FLAG table:schematics: Domino Effect: costResource goes from a value to none
    FLAG table:schematics: Domino Effect: flatCost goes from a value to none
    FLAG table:schematics: Domino Effect: flatCostApplies goes from a value to none
    FLAG table:schematics: Double Dinger Ringer: frame goes from a value to none
    FLAG table:schematics: Double Dinger Ringer: costResource goes from a value to none
    FLAG table:schematics: Double Dinger Ringer: flatCost goes from a value to none
    FLAG table:schematics: Double Dinger Ringer: flatCostApplies goes from a value to none
    FLAG table:schematics: Eee String: frame goes from a value to none
    FLAG table:schematics: Eee String: costResource goes from a value to none
    FLAG table:schematics: Eee String: flatCost goes from a value to none
    FLAG table:schematics: Eee String: flatCostApplies goes from a value to none
    FLAG table:schematics: Eff String: frame goes from a value to none
    FLAG table:schematics: Eff String: costResource goes from a value to none
    FLAG table:schematics: Eff String: flatCost goes from a value to none
    FLAG table:schematics: Eff String: flatCostApplies goes from a value to none
    FLAG table:schematics: Even Better Buckets: frame goes from a value to none
    FLAG table:schematics: Even Better Buckets: costResource goes from a value to none
    FLAG table:schematics: Even Better Buckets: flatCost goes from a value to none
    FLAG table:schematics: Even Better Buckets: flatCostApplies goes from a value to none
    FLAG table:schematics: Even More Goo: frame goes from a value to none
    FLAG table:schematics: Even More Goo: costResource goes from a value to none
    FLAG table:schematics: Even More Goo: flatCost goes from a value to none
    FLAG table:schematics: Even More Goo: flatCostApplies goes from a value to none
    FLAG table:schematics: Evertree Trickledown: frame goes from a value to none
    FLAG table:schematics: Evertree Trickledown: costResource goes from a value to none
    FLAG table:schematics: Evertree Trickledown: flatCost goes from a value to none
    FLAG table:schematics: Evertree Trickledown: flatCostApplies goes from a value to none
    FLAG table:schematics: Evertree ~ Rupie Synergy: frame goes from a value to none
    FLAG table:schematics: Evertree ~ Rupie Synergy: costResource goes from a value to none
    FLAG table:schematics: Evertree ~ Rupie Synergy: flatCost goes from a value to none
    FLAG table:schematics: Evertree ~ Rupie Synergy: flatCostApplies goes from a value to none
    FLAG table:schematics: Expander Extravaganza: frame goes from a value to none
    FLAG table:schematics: Expander Extravaganza: costResource goes from a value to none
    FLAG table:schematics: Expander Extravaganza: flatCost goes from a value to none
    FLAG table:schematics: Expander Extravaganza: flatCostApplies goes from a value to none
    FLAG table:schematics: Final Ballad of the Snail: frame goes from a value to none
    FLAG table:schematics: Final Ballad of the Snail: costResource goes from a value to none
    FLAG table:schematics: Final Ballad of the Snail: flatCost goes from a value to none
    FLAG table:schematics: Final Ballad of the Snail: flatCostApplies goes from a value to none
    FLAG table:schematics: First Try, I swear!: frame goes from a value to none
    FLAG table:schematics: First Try, I swear!: costResource goes from a value to none
    FLAG table:schematics: First Try, I swear!: flatCost goes from a value to none
    FLAG table:schematics: First Try, I swear!: flatCostApplies goes from a value to none
    FLAG table:schematics: Five Nights at Bucket: frame goes from a value to none
    FLAG table:schematics: Five Nights at Bucket: costResource goes from a value to none
    FLAG table:schematics: Five Nights at Bucket: flatCost goes from a value to none
    FLAG table:schematics: Five Nights at Bucket: flatCostApplies goes from a value to none
    FLAG table:schematics: Fractalfly Trickledown: frame goes from a value to none
    FLAG table:schematics: Fractalfly Trickledown: costResource goes from a value to none
    FLAG table:schematics: Fractalfly Trickledown: flatCost goes from a value to none
    FLAG table:schematics: Fractalfly Trickledown: flatCostApplies goes from a value to none
    FLAG table:schematics: Fractalfly ~ Harp Synergy: frame goes from a value to none
    FLAG table:schematics: Fractalfly ~ Harp Synergy: costResource goes from a value to none
    FLAG table:schematics: Fractalfly ~ Harp Synergy: flatCost goes from a value to none
    FLAG table:schematics: Fractalfly ~ Harp Synergy: flatCostApplies goes from a value to none
    FLAG table:schematics: Geez String: frame goes from a value to none
    FLAG table:schematics: Geez String: costResource goes from a value to none
    FLAG table:schematics: Geez String: flatCost goes from a value to none
    FLAG table:schematics: Geez String: flatCostApplies goes from a value to none
    FLAG table:schematics: Gloomie Expie: frame goes from a value to none
    FLAG table:schematics: Gloomie Expie: costResource goes from a value to none
    FLAG table:schematics: Gloomie Expie: flatCost goes from a value to none
    FLAG table:schematics: Gloomie Expie: flatCostApplies goes from a value to none
    FLAG table:schematics: Gloomie Lootie: frame goes from a value to none
    FLAG table:schematics: Gloomie Lootie: costResource goes from a value to none
    FLAG table:schematics: Gloomie Lootie: flatCost goes from a value to none
    FLAG table:schematics: Gloomie Lootie: flatCostApplies goes from a value to none
    FLAG table:schematics: Gloomie Mulch: frame goes from a value to none
    FLAG table:schematics: Gloomie Mulch: costResource goes from a value to none
    FLAG table:schematics: Gloomie Mulch: flatCost goes from a value to none
    FLAG table:schematics: Gloomie Mulch: flatCostApplies goes from a value to none
    FLAG table:schematics: Gloomie Opie: frame goes from a value to none
    FLAG table:schematics: Gloomie Opie: costResource goes from a value to none
    FLAG table:schematics: Gloomie Opie: flatCost goes from a value to none
    FLAG table:schematics: Gloomie Opie: flatCostApplies goes from a value to none
    FLAG table:schematics: Glunko Conglomeration: frame goes from a value to none
    FLAG table:schematics: Glunko Conglomeration: costResource goes from a value to none
    FLAG table:schematics: Glunko Conglomeration: flatCost goes from a value to none
    FLAG table:schematics: Glunko Conglomeration: flatCostApplies goes from a value to none
    FLAG table:schematics: Green Amplifier: frame goes from a value to none
    FLAG table:schematics: Green Amplifier: costResource goes from a value to none
    FLAG table:schematics: Green Amplifier: flatCost goes from a value to none
    FLAG table:schematics: Green Amplifier: flatCostApplies goes from a value to none
    FLAG table:schematics: Heavy Redstone Seasoning: frame goes from a value to none
    FLAG table:schematics: Heavy Redstone Seasoning: costResource goes from a value to none
    FLAG table:schematics: Heavy Redstone Seasoning: flatCost goes from a value to none
    FLAG table:schematics: Heavy Redstone Seasoning: flatCostApplies goes from a value to none
    FLAG table:schematics: Hefty Harp: frame goes from a value to none
    FLAG table:schematics: Hefty Harp: costResource goes from a value to none
    FLAG table:schematics: Hefty Harp: flatCost goes from a value to none
    FLAG table:schematics: Hefty Harp: flatCostApplies goes from a value to none
    FLAG table:schematics: Hiring the Hounds from Beyond: frame goes from a value to none
    FLAG table:schematics: Hiring the Hounds from Beyond: costResource goes from a value to none
    FLAG table:schematics: Hiring the Hounds from Beyond: flatCost goes from a value to none
    FLAG table:schematics: Hiring the Hounds from Beyond: flatCostApplies goes from a value to none
    FLAG table:schematics: Horsey Gambit: frame goes from a value to none
    FLAG table:schematics: Horsey Gambit: costResource goes from a value to none
    FLAG table:schematics: Horsey Gambit: flatCost goes from a value to none
    FLAG table:schematics: Horsey Gambit: flatCostApplies goes from a value to none
    FLAG table:schematics: Improvement Stackin': frame goes from a value to none
    FLAG table:schematics: Improvement Stackin': costResource goes from a value to none
    FLAG table:schematics: Improvement Stackin': flatCost goes from a value to none
    FLAG table:schematics: Improvement Stackin': flatCostApplies goes from a value to none
    FLAG table:schematics: Increasingly More Goo: frame goes from a value to none
    FLAG table:schematics: Increasingly More Goo: costResource goes from a value to none
    FLAG table:schematics: Increasingly More Goo: flatCost goes from a value to none
    FLAG table:schematics: Increasingly More Goo: flatCostApplies goes from a value to none
    FLAG table:schematics: Jar Production Line: frame goes from a value to none
    FLAG table:schematics: Jar Production Line: costResource goes from a value to none
    FLAG table:schematics: Jar Production Line: flatCost goes from a value to none
    FLAG table:schematics: Jar Production Line: flatCostApplies goes from a value to none
    FLAG table:schematics: Justin Opal: frame goes from a value to none
    FLAG table:schematics: Justin Opal: costResource goes from a value to none
    FLAG table:schematics: Justin Opal: flatCost goes from a value to none
    FLAG table:schematics: Justin Opal: flatCostApplies goes from a value to none
    FLAG table:schematics: Last Bucket!: frame goes from a value to none
    FLAG table:schematics: Last Bucket!: costResource goes from a value to none
    FLAG table:schematics: Last Bucket!: flatCost goes from a value to none
    FLAG table:schematics: Last Bucket!: flatCostApplies goes from a value to none
    FLAG table:schematics: Light Speed: frame goes from a value to none
    FLAG table:schematics: Light Speed: costResource goes from a value to none
    FLAG table:schematics: Light Speed: flatCost goes from a value to none
    FLAG table:schematics: Light Speed: flatCostApplies goes from a value to none
    FLAG table:schematics: Loaded Harp: frame goes from a value to none
    FLAG table:schematics: Loaded Harp: costResource goes from a value to none
    FLAG table:schematics: Loaded Harp: flatCost goes from a value to none
    FLAG table:schematics: Loaded Harp: flatCostApplies goes from a value to none
    FLAG table:schematics: Loadin' some 'Lode: frame goes from a value to none
    FLAG table:schematics: Loadin' some 'Lode: costResource goes from a value to none
    FLAG table:schematics: Loadin' some 'Lode: flatCost goes from a value to none
    FLAG table:schematics: Loadin' some 'Lode: flatCostApplies goes from a value to none
    FLAG table:schematics: Max Monument Rewards: frame goes from a value to none
    FLAG table:schematics: Max Monument Rewards: costResource goes from a value to none
    FLAG table:schematics: Max Monument Rewards: flatCost goes from a value to none
    FLAG table:schematics: Max Monument Rewards: flatCostApplies goes from a value to none
    FLAG table:schematics: Monument Mogmaxing: frame goes from a value to none
    FLAG table:schematics: Monument Mogmaxing: costResource goes from a value to none
    FLAG table:schematics: Monument Mogmaxing: flatCost goes from a value to none
    FLAG table:schematics: Monument Mogmaxing: flatCostApplies goes from a value to none
    FLAG table:schematics: More Goo: frame goes from a value to none
    FLAG table:schematics: More Goo: costResource goes from a value to none
    FLAG table:schematics: More Goo: flatCost goes from a value to none
    FLAG table:schematics: More Goo: flatCostApplies goes from a value to none
    FLAG table:schematics: Motherlode Trickledown: frame goes from a value to none
    FLAG table:schematics: Motherlode Trickledown: costResource goes from a value to none
    FLAG table:schematics: Motherlode Trickledown: flatCost goes from a value to none
    FLAG table:schematics: Motherlode Trickledown: flatCostApplies goes from a value to none
    FLAG table:schematics: Motherlode ~ Bucket Synergy: frame goes from a value to none
    FLAG table:schematics: Motherlode ~ Bucket Synergy: costResource goes from a value to none
    FLAG table:schematics: Motherlode ~ Bucket Synergy: flatCost goes from a value to none
    FLAG table:schematics: Motherlode ~ Bucket Synergy: flatCostApplies goes from a value to none
    FLAG table:schematics: Multitudinal Harp: frame goes from a value to none
    FLAG table:schematics: Multitudinal Harp: costResource goes from a value to none
    FLAG table:schematics: Multitudinal Harp: flatCost goes from a value to none
    FLAG table:schematics: Multitudinal Harp: flatCostApplies goes from a value to none
    FLAG table:schematics: Noise Reduction Therapy: frame goes from a value to none
    FLAG table:schematics: Noise Reduction Therapy: costResource goes from a value to none
    FLAG table:schematics: Noise Reduction Therapy: flatCost goes from a value to none
    FLAG table:schematics: Noise Reduction Therapy: flatCostApplies goes from a value to none
    FLAG table:schematics: Noob Gambit: frame goes from a value to none
    FLAG table:schematics: Noob Gambit: costResource goes from a value to none
    FLAG table:schematics: Noob Gambit: flatCost goes from a value to none
    FLAG table:schematics: Noob Gambit: flatCostApplies goes from a value to none
    FLAG table:schematics: Opal Dividends: frame goes from a value to none
    FLAG table:schematics: Opal Dividends: costResource goes from a value to none
    FLAG table:schematics: Opal Dividends: flatCost goes from a value to none
    FLAG table:schematics: Opal Dividends: flatCostApplies goes from a value to none
    FLAG table:schematics: Packed Harp: frame goes from a value to none
    FLAG table:schematics: Packed Harp: costResource goes from a value to none
    FLAG table:schematics: Packed Harp: flatCost goes from a value to none
    FLAG table:schematics: Packed Harp: flatCostApplies goes from a value to none
    FLAG table:schematics: Peer Reviewed Books: frame goes from a value to none
    FLAG table:schematics: Peer Reviewed Books: costResource goes from a value to none
    FLAG table:schematics: Peer Reviewed Books: flatCost goes from a value to none
    FLAG table:schematics: Peer Reviewed Books: flatCostApplies goes from a value to none
    FLAG table:schematics: Pink Amplifier: frame goes from a value to none
    FLAG table:schematics: Pink Amplifier: costResource goes from a value to none
    FLAG table:schematics: Pink Amplifier: flatCost goes from a value to none
    FLAG table:schematics: Pink Amplifier: flatCostApplies goes from a value to none
    FLAG table:schematics: Purple Amplifier: frame goes from a value to none
    FLAG table:schematics: Purple Amplifier: costResource goes from a value to none
    FLAG table:schematics: Purple Amplifier: flatCost goes from a value to none
    FLAG table:schematics: Purple Amplifier: flatCostApplies goes from a value to none
    FLAG table:schematics: Queen Gambit: frame goes from a value to none
    FLAG table:schematics: Queen Gambit: costResource goes from a value to none
    FLAG table:schematics: Queen Gambit: flatCost goes from a value to none
    FLAG table:schematics: Queen Gambit: flatCostApplies goes from a value to none
    FLAG table:schematics: RNG Oxidizing Layer: frame goes from a value to none
    FLAG table:schematics: RNG Oxidizing Layer: costResource goes from a value to none
    FLAG table:schematics: RNG Oxidizing Layer: flatCost goes from a value to none
    FLAG table:schematics: RNG Oxidizing Layer: flatCostApplies goes from a value to none
    FLAG table:schematics: Reroll Keeper: frame goes from a value to none
    FLAG table:schematics: Reroll Keeper: costResource goes from a value to none
    FLAG table:schematics: Reroll Keeper: flatCost goes from a value to none
    FLAG table:schematics: Reroll Keeper: flatCostApplies goes from a value to none
    FLAG table:schematics: Rift Guy: frame goes from a value to none
    FLAG table:schematics: Rift Guy: costResource goes from a value to none
    FLAG table:schematics: Rift Guy: flatCost goes from a value to none
    FLAG table:schematics: Rift Guy: flatCostApplies goes from a value to none
    FLAG table:schematics: Roaring Flame: frame goes from a value to none
    FLAG table:schematics: Roaring Flame: costResource goes from a value to none
    FLAG table:schematics: Roaring Flame: flatCost goes from a value to none
    FLAG table:schematics: Roaring Flame: flatCostApplies goes from a value to none
    FLAG table:schematics: Rock Smart: frame goes from a value to none
    FLAG table:schematics: Rock Smart: costResource goes from a value to none
    FLAG table:schematics: Rock Smart: flatCost goes from a value to none
    FLAG table:schematics: Rock Smart: flatCostApplies goes from a value to none
    FLAG table:schematics: Sanctum of DMG: frame goes from a value to none
    FLAG table:schematics: Sanctum of DMG: costResource goes from a value to none
    FLAG table:schematics: Sanctum of DMG: flatCost goes from a value to none
    FLAG table:schematics: Sanctum of DMG: flatCostApplies goes from a value to none
    FLAG table:schematics: Sanctum of EXP: frame goes from a value to none
    FLAG table:schematics: Sanctum of EXP: costResource goes from a value to none
    FLAG table:schematics: Sanctum of EXP: flatCost goes from a value to none
    FLAG table:schematics: Sanctum of EXP: flatCostApplies goes from a value to none
    FLAG table:schematics: Sanctum of LOOT: frame goes from a value to none
    FLAG table:schematics: Sanctum of LOOT: costResource goes from a value to none
    FLAG table:schematics: Sanctum of LOOT: flatCost goes from a value to none
    FLAG table:schematics: Sanctum of LOOT: flatCostApplies goes from a value to none
    FLAG table:schematics: Size DOES Matter: frame goes from a value to none
    FLAG table:schematics: Size DOES Matter: costResource goes from a value to none
    FLAG table:schematics: Size DOES Matter: flatCost goes from a value to none
    FLAG table:schematics: Size DOES Matter: flatCostApplies goes from a value to none
    FLAG table:schematics: Stringy Effect: frame goes from a value to none
    FLAG table:schematics: Stringy Effect: costResource goes from a value to none
    FLAG table:schematics: Stringy Effect: flatCost goes from a value to none
    FLAG table:schematics: Stringy Effect: flatCostApplies goes from a value to none
    FLAG table:schematics: Sumptuous Harp: frame goes from a value to none
    FLAG table:schematics: Sumptuous Harp: costResource goes from a value to none
    FLAG table:schematics: Sumptuous Harp: flatCost goes from a value to none
    FLAG table:schematics: Sumptuous Harp: flatCostApplies goes from a value to none
    FLAG table:schematics: Supergiant Jars: frame goes from a value to none
    FLAG table:schematics: Supergiant Jars: costResource goes from a value to none
    FLAG table:schematics: Supergiant Jars: flatCost goes from a value to none
    FLAG table:schematics: Supergiant Jars: flatCostApplies goes from a value to none
    FLAG table:schematics: The Sicilian: frame goes from a value to none
    FLAG table:schematics: The Sicilian: costResource goes from a value to none
    FLAG table:schematics: The Sicilian: flatCost goes from a value to none
    FLAG table:schematics: The Sicilian: flatCostApplies goes from a value to none
    FLAG table:schematics: The Story Changes Over Time...: frame goes from a value to none
    FLAG table:schematics: The Story Changes Over Time...: costResource goes from a value to none
    FLAG table:schematics: The Story Changes Over Time...: flatCost goes from a value to none
    FLAG table:schematics: The Story Changes Over Time...: flatCostApplies goes from a value to none
    FLAG table:schematics: Trench Trickledown: frame goes from a value to none
    FLAG table:schematics: Trench Trickledown: costResource goes from a value to none
    FLAG table:schematics: Trench Trickledown: flatCost goes from a value to none
    FLAG table:schematics: Trench Trickledown: flatCostApplies goes from a value to none
    FLAG table:schematics: Trench ~ Coin Synergy: frame goes from a value to none
    FLAG table:schematics: Trench ~ Coin Synergy: costResource goes from a value to none
    FLAG table:schematics: Trench ~ Coin Synergy: flatCost goes from a value to none
    FLAG table:schematics: Trench ~ Coin Synergy: flatCostApplies goes from a value to none
    FLAG table:schematics: Triple Decker Extender: frame goes from a value to none
    FLAG table:schematics: Triple Decker Extender: costResource goes from a value to none
    FLAG table:schematics: Triple Decker Extender: flatCost goes from a value to none
    FLAG table:schematics: Triple Decker Extender: flatCostApplies goes from a value to none
    FLAG table:schematics: Triple Tap Tinkle: frame goes from a value to none
    FLAG table:schematics: Triple Tap Tinkle: costResource goes from a value to none
    FLAG table:schematics: Triple Tap Tinkle: flatCost goes from a value to none
    FLAG table:schematics: Triple Tap Tinkle: flatCostApplies goes from a value to none
    FLAG table:schematics: True Golden Edge: frame goes from a value to none
    FLAG table:schematics: True Golden Edge: costResource goes from a value to none
    FLAG table:schematics: True Golden Edge: flatCost goes from a value to none
    FLAG table:schematics: True Golden Edge: flatCostApplies goes from a value to none
    FLAG table:schematics: Tune of Artifaction: frame goes from a value to none
    FLAG table:schematics: Tune of Artifaction: costResource goes from a value to none
    FLAG table:schematics: Tune of Artifaction: flatCost goes from a value to none
    FLAG table:schematics: Tune of Artifaction: flatCostApplies goes from a value to none
    FLAG table:schematics: UBER Bar Expand-o-rama-hala: frame goes from a value to none
    FLAG table:schematics: UBER Bar Expand-o-rama-hala: costResource goes from a value to none
    FLAG table:schematics: UBER Bar Expand-o-rama-hala: flatCost goes from a value to none
    FLAG table:schematics: UBER Bar Expand-o-rama-hala: flatCostApplies goes from a value to none
    FLAG table:schematics: Variety Effect: frame goes from a value to none
    FLAG table:schematics: Variety Effect: costResource goes from a value to none
    FLAG table:schematics: Variety Effect: flatCost goes from a value to none
    FLAG table:schematics: Variety Effect: flatCostApplies goes from a value to none
    FLAG table:schematics: White Amplifier: frame goes from a value to none
    FLAG table:schematics: White Amplifier: costResource goes from a value to none
    FLAG table:schematics: White Amplifier: flatCost goes from a value to none
    FLAG table:schematics: White Amplifier: flatCostApplies goes from a value to none
    FLAG table:schematics: Yellow Amplifier: frame goes from a value to none
    FLAG table:schematics: Yellow Amplifier: costResource goes from a value to none
    FLAG table:schematics: Yellow Amplifier: flatCost goes from a value to none
    FLAG table:schematics: Yellow Amplifier: flatCostApplies goes from a value to none
    FLAG table:sediments: #0: index goes from a value to none
    FLAG table:sediments: #0: rocksToClear goes from a value to none
    FLAG table:sediments: #1: index goes from a value to none
    FLAG table:sediments: #1: rocksToClear goes from a value to none
    FLAG table:sediments: #2: index goes from a value to none
    FLAG table:sediments: #2: rocksToClear goes from a value to none
    FLAG table:sediments: #3: index goes from a value to none
    FLAG table:sediments: #3: rocksToClear goes from a value to none
    FLAG table:sediments: #4: index goes from a value to none
    FLAG table:sediments: #4: rocksToClear goes from a value to none
    FLAG table:sediments: #5: index goes from a value to none
    FLAG table:sediments: #5: rocksToClear goes from a value to none
    FLAG table:sediments: #6: index goes from a value to none
    FLAG table:sediments: #6: rocksToClear goes from a value to none
    FLAG table:sediments: #7: index goes from a value to none
    FLAG table:sediments: #7: rocksToClear goes from a value to none
    FLAG table:sediments: #8: index goes from a value to none
    FLAG table:sediments: #8: rocksToClear goes from a value to none
    FLAG table:sediments: #9: index goes from a value to none
    FLAG table:sediments: #9: rocksToClear goes from a value to none
- Module:Companion/data.json (other build)
    table:companions: 103 -> 104 rows; 1 added (Catherine)
- Module:EventPets/data.json (other build)
    table:gambles: 6 -> 6 rows; 2 changed (#0, #5)
- Module:FriendBonuses/data.json (other build)
    a new page
- Module:Gaming/data.json (other build)
    table:fertilizer: 3 -> 3 rows; 1 changed (Sprout Value)
- Module:Killroy/data.json (other build)
    table:shop: 20 -> 20 rows; 1 changed (#16)
- Module:Leaderboards/data.json (other build)
    table:history: 37 -> 67 rows; 30 added (#0, #10, #11, #12, +26 more)
    table:latest: 18 -> 18 rows; 15 added (ARISEHUNT, Barnot, Jakesimpleton, MrSnuggles13, +11 more); 15 removed (Adorinuk, Applausey, Buttsaggington3, DandyDinkleber, +11 more); 2 changed (Faeturim, OneNonly)
    table:players: 67 -> 109 rows; 41 added (ARISEHUNT, Barnot, Bubonaut, CarryForMoney, +37 more); 19 changed (Adorinuk, AldSiGnS, Chauntea666, Faeturim, +15 more)
    table:scores: 37 -> 67 rows; 30 added (#12, #13, #14, #15, +26 more)
- Module:Menagerie/data.json (other build)
    table:missions: 33 -> 33 rows; 1 changed (#22)
- Module:PetMart/data.json (other build)
    table:discounts: 10 -> 10 rows; 9 changed (#0, #1, #2, #3, +5 more)
    table:offer: 10 -> 10 rows; 9 added (Cool Bird, Crystal Cuttlefish, Crystal Glunko, Dedotated Ram, +5 more); 9 removed (Baby Boa, Bloque, Boomy Mine, Crystal Custard, +5 more); 1 changed (Bored Bean)
    table:pool: 57 -> 63 rows; 6 added (Ancient Golem, Bored Bean, Crystal Custard, Imperial Ogre, +2 more)
    table:stats: 57 -> 63 rows; 2 added (Imperial Ogre, Mr Pig); 48 changed (Abacus Frog, Ancient Golem, Baby Boa, Balloonfish, +44 more)
- Module:SkillMastery/data.json (other build)
    table:skills: 19 -> 20 rows; 1 added (Spelunking)
- Module:Talent/data.json (other build)
    table:talents: 680 -> 680 rows; 1 changed (Pit O' Pages)
    FLAG table:talents: Pit O' Pages: enhancementNote goes from a value to none
- Module:Tournament/data.json (other build)
    table:divisions: 3 -> 3 rows; 2 changed (Gold, Silver)
    table:odds: 30 -> 30 rows; 7 changed (#23, #24, #25, #26, +3 more)
    table:roster: 10 -> 10 rows; 2 changed (#7, #8)
- Module:Worlds/data.json (other build)
    table:areas: 153 -> 153 rows; 2 changed (Outer World Town, The Hole)

83 pages are unchanged.

## 5. Renamed rows and the page moves they need (0)
none

## 6. Pictures the wiki lacks (0)
none

## 6b. Animations the wiki holds an older copy of, or lacks (10)
- new version: File:Blunder Hills Vend.gif <- Towns/Blunder Hills Vend.gif
- new file: File:Dog Bone.gif <- Sprites/Dog Bone.gif
- new version: File:Encroaching Forest Villas Vendor.gif <- Towns/Encroaching Forest Villas Vendor.gif
- new version: File:Faraway Piers Vendor.gif <- Towns/Faraway Piers Vendor.gif
- new version: File:Frostbite Towndra Vendor.gif <- Towns/Frostbite Towndra Vendor.gif
- new version: File:Magma Rivertown Vendor.gif <- Towns/Magma Rivertown Vendor.gif
- new version: File:Outer World Town Vendor.gif <- Towns/Outer World Town Vendor.gif
- new version: File:Shimmerfin Grove Vendor.gif <- Towns/Shimmerfin Grove Vendor.gif
- new version: File:Spirit Village Vendor.gif <- Towns/Spirit Village Vendor.gif
- new version: File:Yum Yum Grotto Vendor.gif <- Towns/Yum Yum Grotto Vendor.gif
python -m idleonwikibot wiki-animations --version 1.25 --upload

## 6c. Rows with no picture and no recorded reason (69)
- AchievementRepo: 1 row(s) (Mobless)
- AlchemyBubbleRepo: 88 row(s) (Liquid Shop: LUMINOUS SHELL, Vials: 40-40 PURITY, Vials: ANEARFUL, Vials: ASH AGUA, Vials: BALL PICKLE JAR, ...)
- AlchemyLiquidShopCostRepo: 80 row(s) (13:0, 13:1, 13:10, 13:11, 13:12, ...)
- ArmoryUpgradeRepo: 14 row(s) (Command Rank, Compounding Outposting, Farmer Joe, Intel Rank, Military Rank, ...)
- BallotBonusRepo: 35 row(s) (0, 1, 10, 11, 12, ...)
- BellBonusRepo: 7 row(s) (0, 1, 2, 3, 4, ...)
- BellMethodRepo: 6 row(s) (0, 1, 2, 3, 4, ...)
- BigFishBonusRepo: 7 row(s) (Advice on Being Smart, Advice on Being Tired, Advice on Life and Death, Advice on Materialism, Advice on Murder One, ...)
- BolaiaStudyRepo: 18 row(s) (0, 1, 10, 11, 12, ...)
- BreedingArenaBonusRepo: 32 row(s) (0, 1, 10, 11, 12, ...)
- BreedingPetRepo: 51 row(s) (Pet0, Pet1, Pet10, Pet11, Pet3, ...)
- BreedingUpgradeRepo: 13 row(s) (Blooming Axe, Breedability Mobs, Egg Capacity, Failsafe Restitution Cloud, Fence Extension, ...)
- BribeRepo: 41 row(s) (AFKeylogging, Artifact Pilfering, Artificial Demand, Bottle Service, Bottomless Bags, ...)
- BubbaUpgradeRepo: 28 row(s) (1st Slice, 2X Smoke, 2nd Slice, 3rd Slice, Bargain, ...)
- CardSetBonusRepo: 13 row(s) (0, 1, 10, 11, 12, ...)
- ClamworksPromotionRepo: 12 row(s) (0, 1, 10, 11, 2, ...)
- CompanionRepo: 6 row(s) (bubbab, cathie, caveA, ghost, shovel, ...)
- CompassUpgrade: 2 row(s) (Grumblo's Guarantee, Stop Drop and Roll)
- CookingMasteryRepo: 6 row(s) (0, 1, 2, 3, 4, ...)
- CoralKidUpgradeRepo: 12 row(s) (0, 1, 10, 11, 2, ...)
- CosmoUpgradeRepo: 33 row(s) (0:0, 0:1, 0:2, 0:3, 0:4, ...)
- CoveUpgradeRepo: 24 row(s) (0, 1, 10, 11, 12, ...)
- DancingCoralUpgradeRepo: 9 row(s) (0, 1, 2, 3, 4, ...)
- DungeonFlurboShopRepo: 6 row(s) (EquipmentRings18, Key0, Key1, Key2, Key3, ...)
- DungeonPassiveRepo: 2 row(s) (Dungeon, Flurbo)
- EmperorBonusRepo: 12 row(s) (0, 1, 10, 11, 2, ...)
- EquinoxChallengeRepo: 77 row(s) (0, 1, 10, 11, 12, ...)
- EquinoxUpgradeRepo: 14 row(s) (0, 1, 10, 11, 12, ...)
- EquipmentSetRepo: 19 row(s) (AMAROK_SET, CHIZOAR_SET, COPPER_SET, DEMENTIA_SET, DIABOLICAL_SET, ...)
- ExoticMarketUpgradeRepo: 60 row(s) (4 LEAF CLOVER, 5 LEAF CLOVER, BETTER DAY I, BETTER DAY II, BETTER EXOTIC, ...)
- FarmingCropScientistRepo: 10 row(s) (0, 1, 2, 3, 4, ...)
- FarmingMarketUpgradeRepo: 16 row(s) (BIOLOGY BOOST, EVOLUTION GMO, EXP GMO, LAND PLOTS, LAND RANK, ...)
- FractalIslandBonusFacts: 8 row(s) (0, 1, 2, 3, 4, ...)
- GambitBonusRepo: 19 row(s) (0, 1, 10, 11, 12, ...)
- GameClassRepo: 4 row(s) (CALM BASICS, INFINILYTE, RAGE BASICS, SAVVY BASICS)
- GamingPalette: 37 row(s) (Babby Blue, Balmy Red, Bleu Royale, Bold Teal, Bright Cyan, ...)
- GamingShopUpgradeRepo: 8 row(s) (Bog Log (Highest Round), Immortal Snail (Bits Multiplier), Immortal Snail (Reset Chance If It Fails), Immortal Snail (Success Chance), King Rat of Olde (Crown Chance), ...)
- GamingSuperbit: 72 row(s) (+1 LV for all Talents per 100 Class LV over 500.      Total Bonus: +{ LV, +1 Max Evolution for all plants. This is 10Mx rarer than normal evolutions, +1 Max Evolution for all plants. This is 20x rarer than normal evolutions, +1 Max Evolution for all plants. This is 250Kx rarer than normal evolutions, +1 Max Evolution for all plants. This one is 250x rarer than normal, ...)
- GemShopItemRepo: 111 row(s) (Bonuses/World 1&2/1, Bonuses/World 1&2/2, Bonuses/World 1&2/3, Bonuses/World 1&2/4, Bonuses/World 1&2/5, ...)
- GrimoireUpgradeRepo: 1 row(s) (Ripped Page)
- HarpStringRepo: 7 row(s) (0, 1, 2, 3, 4, ...)
- HoleBuildingRepo: 1 row(s) (NameNameName)
- HoleMeasurementRepo: 17 row(s) (0, 1, 10, 11, 12, ...)
- ItemRepo: 6 row(s) (CardsC13, CardsC14, CardsC15, CardsD12, CardsD13, ...)
- KillroySkullShopRepo: 20 row(s) (0, 1, 10, 11, 12, ...)
- LampWishRepo: 12 row(s) (1000000 Opals, A Moderate Discount, Another Try, Bring Them Back, Infinite Resources, ...)
- MeritocracyBonusRepo: 28 row(s) (0, 1, 10, 11, 12, ...)
- MineheadOpponent: 1 row(s) (21)
- MonumentRewardRepo: 28 row(s) (3:0, 3:1, 3:2, 3:3, 3:4, ...)
- MsaBonusFacts: 11 row(s) (0, 1, 10, 2, 3, ...)
- NamedBonusRepo: 7 row(s) (ArcMultBon, ConstBuildBONUSES:3, Have_ban_k, Have_ban_l, Have_ban_m, ...)
- OrbletMarketUpgrade: 10 row(s) (BARGAIN, EMULSION, FULL CLEAR, GLORIFICATION, HYDRATION, ...)
- OrionBonusRepo: 6 row(s) (0, 1, 2, 3, 4, ...)
- PoppyBonusRepo: 7 row(s) (0, 1, 2, 3, 4, ...)
- PostOfficeBox: 24 row(s) (Blacksmith Box, Box of Gosh, Box of Unwanted Stats, Bug Hunting Supplies, Carepack From Mum, ...)
- ResearchGridBonusRepo: 238 row(s) (0, 1, 10, 100, 101, ...)
- RiftSkillMasteryFacts: 140 row(s) (0:0, 0:1, 0:2, 0:3, 0:4, ...)
- RoyalStatueRepo: 8 row(s) (0, 1, 2, 3, 4, ...)
- SailingCaptainBonusRepo: 5 row(s) (0, 1, 2, 3, 4)
- SpelunkingChapterRepo: 7 row(s) (Burning Crusade, Decay Surrounds, Kelp Primeval, No Escape, Sunken Plunder, ...)
- SpelunkingElixirRepo: 12 row(s) (1, 10, 11, 12, 2, ...)
- StarSignRepo: 94 row(s) (Activelius, Agitagi, All Rounder, All Rounderi, Artifosho, ...)
- SummoningUpgradeRepo: 81 row(s); 81 with a sprite the wiki lacks (Allstar, Another Slot, Beefier Units, Bloomy, Blue Essence Ballin', ...)
- SummoningWinBonusRepo: 32 row(s) (0, 1, 10, 11, 12, ...)
- TalentRepo: 280 row(s) (126, 128, 134, 150, 151, ...)
- TaskShopUpgradeRepo: 49 row(s) (0:0, 0:1, 0:2, 0:3, 0:4, ...)
- TomeBonusRepo: 6 row(s) (0, 1, 2, 3, 4, ...)
- TomeEpilogueBonusRepo: 10 row(s) (0, 1, 2, 3, 4, ...)
- ZenithMarketUpgradeRepo: 12 row(s) (BUBBLE BOOST, CLASSY GOGO, DOUBLE CLUSTER, GIGA SYMBOLS, KINGDOMERCIAL, ...)
python -m idleonwikibot wiki-files --version 1.25 --pictures

## 7. Notes that match no row (0)
none

## 7b. Bonus-list notes that repeat a bonus the game's data draws (1)
- other stat: Data:3D Printer Notes: [Sample Size Bonuses] 'More Sample Spaces' is the bonus 'More Sample Spaces' (3D Printer)

## 7c. Stats with bonuses that no page draws (42)
- Accuracy
- Alchemy Bubble Slots
- All Skill AFK Gains
- Arcane Cultist Damage
- Bonus Ballot Multiplier
- Boss Damage
- Bubble Cost
- Captain EXP
- Card Drop Chance
- Carry Capacity
- Class EXP
- Compass Dust
- Cooking AFK Gains
- Cooking Fire Speed
- Critical Chance
- Critical Damage
- Damage
- Death Bringer Damage
- Defence
- Dungeon Damage
- Farming EXP
- Fighting AFK Gains
- Food Not Consumed
- Giant Monster Chance
- Kill Per Kill
- Laboratory AFK Gains
- Meal Max Level
- Meritocracy Multiplier
- Minehead Currency
- Mining Minigame
- Movement Speed
- Multikill
- Research AFK Gains
- Sailing EXP
- Spelunking AFK Gains
- Summoning Essence
- Tachyon Gain
- Talent Max Level
- Talent Points
- Total Accuracy
- Weapon Power
- Wind Walker Damage

## 8. Patch notes against the changelog (0)
no patch notes were given (--patch-notes FILE)
