# The server bridge -- every handler `firebase.js` defines

**Measured 2026-09-29 on the 1.22 install** (`N.js` sha256 `49a106e5ea60`,
`firebase.js` `bb2308efbf01`, 33,314 bytes, kept in `archive-server/firebase/`).
The table below is generated from `core/server/bridge.py:HANDLERS`; a test holds
it equal to the handlers the kept `firebase.js` defines.

## Counts

| What | Count |
| --- | ---: |
| Handlers `firebase.js` defines (`E.<key>=function`) | **174** |
| Of those, named by `N.js` in a `createElement("<name>")` call | 171 |
| ... inside a `u.<name>` wrapper | 168 |
| ... whose wrapper `N.js` calls | **156** (the brief's figure) |
| Defined and never named by `N.js`: `detectCheats`, `setPartyId`, `addSaveEntryMap` | 3 |
| game-wide / per-player / action / client | 28 / 60 / 64 / 22 |

**The dispatcher key** is base64 of the name reversed, `=`, `+`, `/` and space
stripped: `getShopData` -> `YXRhRHBvaFN0ZWc`. All 174 round-trip.

## Which rules read the bridge

- **25 of the 237 `_customBlock_` rule functions** call a bridge wrapper.
- **None calls a `_TOURNAMENT` getter.** `getShopData`'s 11 call sites are in four
  event handlers: `_event_Tournament` 5, `_customEvent_TournyStuff` 3,
  `_event_7` 2, `_event_8` 1. A shop row is `[CompanionDB row, base price, price]`;
  `TournyStuff` sets the companion's animation from `CompanionDB[row[0]]`, and
  shows a `TournyPetDiscount` badge when `round(row[2]/row[1]*100)` is 90, 85,
  80, 70 or 50. Level-up rows have the same shape.
- **14 rule functions read `getServerVarLoad*`**, 19 keys: `ArbitraryCode`
  (`LavaHacks`), `dungeonKill`, `IncreaseExpREQ` (`A_ResXP`), `NetworkMove`,
  `eventStatus`, `DungeonStat` (`HappyHours`), `DungeonCalc`, `Sailing`,
  `GamingStatType`, `Divinity` (`DivCostAfter3`), `RandomEvent`, `Stuff2`,
  `Windwalker` (`DustCost`), `Minehead` (`A_MineCost`, `A_MineHP`).

## Server variables

- **321 `getServerVarLoad*` call sites in `N.js`, every one with a literal key**;
  65 distinct keys. The document holds 78; all 65 are among them.
- **13 held and never read by 1.22:** `A_empoExpon`, `CompBatch`, `EventOddz`,
  `EventVal1`, `LetIOSin`, `PristineCharm`, `RandomTest`, `RemoveVials`, `Test`,
  `TestData`, `WhateverKeyYouWant`, `tgt_RPid`, `tgt_req`.
- The cloud saves' `servervars` (`outside_data/saves/latest.json`) hold the same
  78 keys: they are a copy of this document as it stood when the save was taken.
  `GameVERSION` is 136 there and 141 on 2026-09-28.

## Access, measured

| Document | Without an account | Why it matters |
| --- | --- | --- |
| `_vars/_vars` | **HTTP 200**, 37,178 bytes, 78 fields | readable by anybody with the public API key |
| `_TOURNAMENT/_TOURNAMENT` | **HTTP 403 `PERMISSION_DENIED`** | needs the bot's signed-in account |

## What a client reaches at sign-in

Measured by running the kept `firebase.js` on the harness's stub SDK: `init`
signs in and subscribes to **4 Firestore documents** (`_TOURNAMENT/_TOURNAMENT`,
`_vars/_vars`, `_raffleStore/<uid>`, `_raffleStore2/<uid>`) and **10 Realtime
Database paths** (`_uid/<uid>`, `_dm/<uid>/_lt`, `_ser`, `_friends/_list/<uid>`,
`_usgu/<uid>/g`, `_upt/<uid>/c`, `_comp/<uid>`, `_tournament/<uid>`,
`_raid/<uid>`, `_apr/rank/<uid>`). The fetch reads the first two and nothing else.

## Game-wide and not fetched

- `_T_LEAD/T<n>`, `_RD_LEAD/R<n>`, `_T_RES_F<div>/R<round>` -- leaderboards and
  finals: other players' names and results.
- `ttg` (`requestTime`/`getTime`) -- the server clock, a callable function.
- `_apr/timers/<rank>` -- April Fools timers, Realtime Database.

## game-wide -- 28

| Handler | Source | Where | Fields |
| --- | --- | --- | --- |
| `fetchRaidLeaderboard` | Firestore | `_RD_LEAD/R<n>` | d |
| `getRaidLeaderboard` | Firestore | `_RD_LEAD/R<n>` | d |
| `statusRaidLeaderboard` | Firestore | `_RD_LEAD/R<n>` | read state |
| `getCurrentRaidDay` | Firestore | `_TOURNAMENT/_TOURNAMENT` | RD |
| `getLevelUpData` | Firestore | `_TOURNAMENT/_TOURNAMENT` | rows of LI, LB, LA |
| `getRaidLineupList` | Firestore | `_TOURNAMENT/_TOURNAMENT` | RL |
| `getRaidRewards` | Firestore | `_TOURNAMENT/_TOURNAMENT` | RR |
| `getShopData` | Firestore | `_TOURNAMENT/_TOURNAMENT` | rows of I, B, A |
| `getShopDay` | Firestore | `_TOURNAMENT/_TOURNAMENT` | S |
| `getTournamentDay` | Firestore | `_TOURNAMENT/_TOURNAMENT` | T |
| `getTournamentDivReqs` | Firestore | `_TOURNAMENT/_TOURNAMENT` | R |
| `getTournamentRewards` | Firestore | `_TOURNAMENT/_TOURNAMENT` | P |
| `isRaidRegisterationClosed` | Firestore | `_TOURNAMENT/_TOURNAMENT` | RC |
| `isTournamentRegisterationClosed` | Firestore | `_TOURNAMENT/_TOURNAMENT` | C |
| `fetchTournamentLeaderboard` | Firestore | `_T_LEAD/T<n>` | d |
| `getTournamentLeaderboard` | Firestore | `_T_LEAD/T<n>` | d |
| `statusTournamentLeaderboard` | Firestore | `_T_LEAD/T<n>` | read state |
| `fetchFinalsMatches` | Firestore | `_T_RES_F<div>/R0_b, _T_RES_F<div>/R<round>` | _US, g<n> |
| `getFinalsList` | Firestore | `_T_RES_F<div>/R<round>` | _US |
| `getFinalsMatch` | Firestore | `_T_RES_F<div>/R<round>` | g<n> |
| `statusFinalsMatches` | Firestore | `_T_RES_F<div>/R<round>` | read state |
| `getServerVarLoad` | Firestore | `_vars/_vars` | one field, or -1 |
| `getServerVarLoadList` | Firestore | `_vars/_vars` | one field, or [] |
| `getServerVarLoadString` | Firestore | `_vars/_vars` | one field, or "" |
| `loadVarStatus` | Firestore | `_vars/_vars` | 1 once read |
| `startServerVarLoad` | Firestore | `_vars/_vars` | every field |
| `getAprilFoolsTimer` | Realtime Database | `_apr/timers/<rank>` | timer of a rank |
| `getTime` | callable function | `ttg` | server time, or -1 |

## per-player -- 60

| Handler | Source | Where | Fields |
| --- | --- | --- | --- |
| `fetchPlayerRaid` | Firestore | `_RD_UID/<uid>` | d, r, a, w |
| `getPlayerRaid` | Firestore | `_RD_UID/<uid>` | d |
| `getPlayerRaidDay` | Firestore | `_RD_UID/<uid>` | a |
| `getPlayerRaidDifficulty` | Firestore | `_RD_UID/<uid>` | r |
| `getPlayerRaidWinnings` | Firestore | `_RD_UID/<uid>` | w |
| `statusPlayerRaid` | Firestore | `_RD_UID/<uid>` | read state |
| `countAllPlayerMatches` | Firestore | `_T_RES_UID/<uid>` | d.length |
| `fetchAllPlayerMatches` | Firestore | `_T_RES_UID/<uid>` | d, a, t |
| `getPlayerMatch` | Firestore | `_T_RES_UID/<uid>` | d[n] |
| `getPlayerMatchDay` | Firestore | `_T_RES_UID/<uid>` | a |
| `getPlayerMatchDivison` | Firestore | `_T_RES_UID/<uid>` | t |
| `statusAllPlayerMatches` | Firestore | `_T_RES_UID/<uid>` | read state |
| `getLoad` | Firestore | `_data/<uid>` | one save key, or -1 |
| `getLoadList` | Firestore | `_data/<uid>` | one save key, or [] |
| `getLoadMapKeys` | Firestore | `_data/<uid>` | one save key's keys |
| `getLoadMapValue` | Firestore | `_data/<uid>` | one save key's value |
| `getLoadString` | Firestore | `_data/<uid>` | one save key, or "" |
| `isStringType` | Firestore | `_data/<uid>` | whether a save key is a string |
| `startLoad` | Firestore | `_data/<uid>` | the save |
| `getCompanionRaffleTickets` | Firestore | `_raffleStore/<uid>, _raffleStore2/<uid>` | tickets |
| `getPartyEvents` | Realtime Database | `(idlemmo-party) _party/<party>/e/<map>` | a..e |
| `getPartyMembers` | Realtime Database | `(idlemmo-party) _party/<party>/m` | a, leader flag |
| `getPartyRequests` | Realtime Database | `(idlemmo-party) _party/<party>/r` | a |
| `getAprilFoolsRank` | Realtime Database | `_apr/rank/<uid>` | rank |
| `getCompanionInfoOther` | Realtime Database | `_comp/<other uid>/l` | another player's companions |
| `startGetCompanionInfo` | Realtime Database | `_comp/<other uid>/l` | another player's companions |
| `getAvailableTournamentBackgrounds` | Realtime Database | `_comp/<uid>` | ub |
| `getCompanionGuarantee` | Realtime Database | `_comp/<uid>` | y, z22, z23, z24, zm |
| `getCompanionInfoMe` | Realtime Database | `_comp/<uid>` | l |
| `getCurrentCompanion` | Realtime Database | `_comp/<uid>` | e |
| `getFreeCompanionRemainingTime` | Realtime Database | `_comp/<uid>` | t |
| `getFreeCompanionRemainingTimeDaily` | Realtime Database | `_comp/<uid>` | d |
| `getInboundTrades` | Realtime Database | `_comp/<uid>` | a |
| `getMyStars` | Realtime Database | `_comp/<uid>` | s |
| `getOutboundTrades` | Realtime Database | `_comp/<uid>` | b |
| `getStorage` | Realtime Database | `_comp/<uid>` | p |
| `getSuperPowerAvailSlots` | Realtime Database | `_comp/<uid>` | tps |
| `getSuperPowerList` | Realtime Database | `_comp/<uid>` | tp |
| `getTotalBoxesOpened` | Realtime Database | `_comp/<uid>` | x |
| `getTournamentBackground` | Realtime Database | `_comp/<uid>` | bg |
| `hasDoneLevelUpFree` | Realtime Database | `_comp/<uid>` | lf, against S |
| `hasPurchasedItem` | Realtime Database | `_comp/<uid>` | sd, sp, against S |
| `hasPurchasedLevelUp` | Realtime Database | `_comp/<uid>` | ld, lp, against S |
| `getCurrentFriendsList` | Realtime Database | `_friends/_list/<uid>` | ou, cu |
| `getFromGuild` | Realtime Database | `_guild/<gid>/m` | a..g of one member |
| `getGuildMembers` | Realtime Database | `_guild/<gid>/m` | a..g |
| `getGuildPoints` | Realtime Database | `_guild/<gid>/p` | points |
| `getGuildApplicants` | Realtime Database | `_guild/<gid>/w` | a, b |
| `getHighestUnlockedRaid` | Realtime Database | `_raid/<uid>` | u |
| `getMyBestAttempt` | Realtime Database | `_raid/<uid>` | b |
| `isRegisteredForCurrentRaid` | Realtime Database | `_raid/<uid>` | l >= RD |
| `getEvents` | Realtime Database | `_ser, _dm/<uid>/_msg, _rooms/<map>/Event_Data` | message queue |
| `getTournamentRankPoints` | Realtime Database | `_tournament/<uid>` | r |
| `isRegisteredForCurrentTournament` | Realtime Database | `_tournament/<uid>` | l >= T |
| `getUserNameList` | Realtime Database | `_uid/<uid>` | character names |
| `getPartyInvites` | Realtime Database | `_upt/<uid>/i` | n |
| `getGuildEvents` | Realtime Database | `_usgu/<uid>, Firestore _guildStat/<gid>` | n, i, stats |
| `getRegisterPlayerNameStatus` | callable function | `at` | the call's answer |
| `getCreateGuildStatus` | callable function | `gc` | the call's answer |
| `getLoot` | callable function | `getLoot` | the calls' answers |

## action -- 64

| Handler | Source | Where | Fields |
| --- | --- | --- | --- |
| `commitSave` | Firestore | `_data/<uid>` | the save, merged |
| `partyCastAbility` | Realtime Database | `(idlemmo-party) _party/<party>/e/<map>` | a=2, b..e, t |
| `partyDealDamage` | Realtime Database | `(idlemmo-party) _party/<party>/e/<map>` | a=1, b..e, t |
| `partyOther` | Realtime Database | `(idlemmo-party) _party/<party>/e/<map>` | a=3, b..e, t |
| `selectUserName` | Realtime Database | `_rooms/<map>` | removes the old character's room entries |
| `switchLevels` | Realtime Database | `_rooms/<map>` | subscribes, writes own entries |
| `setPlayerStatic` | Realtime Database | `_rooms/<map>/PlayerList_Data/<name>` | a..f |
| `updateMovement` | Realtime Database | `_rooms/<map>/PlayerList_Move/<name>` | a..d |
| `notifyOnline` | Realtime Database | `_usersOnline/<uid>` | t, l, u, d |
| `guildPointAdjust` | callable function | `apg` | points, gid |
| `attemptRegisterPlayerName` | callable function | `at` | desiredUsername, index |
| `buyCompanionBox` | callable function | `bpb` | boxNum |
| `freeCompanionBox` | callable function | `bpf` | boxSeries |
| `setWantedBonus` | callable function | `bws` | bonus, gid |
| `startPartyDungeon` | callable function | `dpsab` | currentPartyId, dungeonId, destination |
| `addFriend` | callable function | `fa` | friendUsername |
| `sendPingForRank` | callable function | `fas` | rank |
| `setCompanionFollower` | callable function | `fps` | index |
| `removeFriend` | callable function | `fr` | friendUsername |
| `setTournamentBackground` | callable function | `gbs` | bg |
| `requestCreateGuild` | callable function | `gc` | guildName, username, classNum, lvl, icon |
| `requestLoot` | callable function | `getLoot` | enemyType |
| `requestJoinGuild` | callable function | `gjr` | guildName, username, level |
| `kickGuild` | callable function | `gk` | uid, gid |
| `levelUpGuild` | callable function | `gul` | gid, bonus |
| `leaveGuild` | callable function | `gvl` | gid |
| `partyAcceptInvite` | callable function | `iapab` | partyId, username |
| `acceptGuildInvite` | callable function | `iga` | gid, username, classNum, level |
| `rejectGuildInvite` | callable function | `igr` | gid |
| `sendGuildInvite` | callable function | `igs` | targetUsername, gid |
| `requestPartyInvite` | callable function | `iprab` | otherUsername, username |
| `partyRejectInvite` | callable function | `irp` | partyId |
| `partySendInvite` | callable function | `isp` | otherUsername, pid, username |
| `givePartyLeader` | callable function | `lpgab` | currentPartyId, otherUsername |
| `playButton` | callable function | `lpn` | username, deviceId |
| `sendFriendMessage` | callable function | `mfs` | to, message, fr |
| `sendGuildMessage` | callable function | `mgs` | message, gid |
| `createParty` | callable function | `pcab` | username |
| `leaveCurrentParty` | callable function | `pclab` | partyId |
| `deleteCompanion` | callable function | `pd` | index, compString |
| `kickParty` | callable function | `pkab` | currentPartyId, otherUsername |
| `swapCompanionOrder` | callable function | `ps` | a, b |
| `purchaseShopItem` | callable function | `psi` | ii, sd |
| `startBuy` | callable function | `ptc` | a, b, c (Steam purchase) |
| `purchaseLevelUp` | callable function | `pul` | ii, sd |
| `guildChangeRank` | callable function | `rcg` | uid, newRank, gid |
| `registerForRaid` | callable function | `rfr` | user, diff |
| `handleGuildRequest` | callable function | `rgh` | uid, statusBool, gid |
| `updateGuildRep` | callable function | `rgu` | username, classNum, level |
| `removePartyRequest` | callable function | `rprab` | currentPartyId, otherUsername |
| `acceptTradeOffer` | callable function | `rta` | offerId |
| `declineTradeOffer` | callable function | `rtd` | offerId, inbound=true |
| `revokeTradeOffer` | callable function | `rtd` | offerId, inbound=false |
| `sendTradeOffer` | callable function | `rts` | otherUid, username, sendC, getC |
| `freeLevelUpRoll` | callable function | `rulf` | nothing |
| `setSuperPowerSlot` | callable function | `spss` | s, p |
| `sendNumberToServer` | callable function | `stns` | num |
| `registerForTournament` | callable function | `tfr` | user, tId |
| `sendChat` | callable function | `tms` | username, key, message |
| `requestTime` | callable function | `ttg` | asks the server clock |
| `sendUserVote` | callable function | `vus` | num |
| `sendUserVote2` | callable function | `vusb` | num |
| `signIn` | client | `Firebase Auth` | Google sign-in |
| `signout` | client | `Firebase Auth` | signs out, removes room entries |

## client -- 22

| Handler | Source | Where | Fields |
| --- | --- | --- | --- |
| `getSignInStatus` | client | `Firebase Auth` | 1 when signed in |
| `addSaveEntry` | client | `firebase.js` | one save key |
| `addSaveEntryList` | client | `firebase.js` | one save key |
| `addSaveEntryMap` | client | `firebase.js` | one save key |
| `addSaveEntryString` | client | `firebase.js` | one save key |
| `addSaveEntryStringMap` | client | `firebase.js` | one save key, as JSON |
| `addSaveEntryStringMapMap` | client | `firebase.js` | one save key, as JSON |
| `analyticsEvent` | client | `firebase.js` | nothing (empty body) |
| `beginSave` | client | `firebase.js` | clears the pending save |
| `cleanMarkedFiles` | client | `firebase.js` | suppresses room writes |
| `detectCheats` | client | `firebase.js` | sets the name decoder to btoa |
| `init` | client | `firebase.js` | initialises the Firebase apps |
| `isElectron` | client | `firebase.js` | true |
| `loadStatus` | client | `firebase.js` | load state |
| `saveStatus` | client | `firebase.js` | save state |
| `setPartyId` | client | `firebase.js` | party id |
| `setPlayerDisplay` | client | `firebase.js` | nothing (empty body) |
| `areaCheck` | client | `window.agIis` | area |
| `isSteamDeck` | client | `window.api_val_IoGNp23` | device flag |
| `changeTopBarColor` | client | `window.changeColor` | colour index |
| `setRich` | client | `window.setRich` | Steam rich presence |
| `showKeyboard` | client | `window.xTE72l9d` | on-screen keyboard |
