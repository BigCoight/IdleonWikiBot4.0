"""The bridge between ``N.js`` and ``firebase.js``: every handler, and where it reads.

``N.js`` reaches the host through one call, ``window.React.createElement(name,
args)``. ``firebase.js`` replaces ``createElement`` with a dispatcher that looks
the name up in its handler table under **the base64 of the name reversed, with
``=``, ``+``, ``/`` and spaces stripped** -- ``getShopData`` is
``E.YXRhRHBvaFN0ZWc``. :func:`dispatch_key` computes that key and
:func:`handler_names` reads every handler back out of a ``firebase.js``.

:data:`HANDLERS` classifies each one by **scope**:

- ``game-wide`` -- the same value for every player, and so a value the wiki may
  state. Read from a document no player owns.
- ``per-player`` -- read from a document or path keyed by the signed-in player,
  their guild, their party, or another player. Never fetched.
- ``action`` -- writes something or calls a server function. Never called.
- ``client`` -- answered by ``firebase.js`` or the host app without the server:
  a constant, a status flag, the save being assembled.

**A game-wide source is not thereby fetched.** Leaderboards and tournament finals
are game-wide documents holding other players' names and results; the server
clock (``ttg``) is a callable function, not a read. :data:`fetch.DOCUMENTS` is
the list of what is read, and it is shorter than the list of what could be.
"""

from __future__ import annotations

import base64
import re
from dataclasses import dataclass
from enum import StrEnum


class Scope(StrEnum):
    GAME = "game-wide"
    PLAYER = "per-player"
    ACTION = "action"
    CLIENT = "client"


class Source(StrEnum):
    FIRESTORE = "Firestore"
    RTDB = "Realtime Database"
    CALLABLE = "callable function"
    CLIENT = "client"


@dataclass(frozen=True, slots=True)
class Handler:
    """One name ``N.js`` may pass to ``createElement``."""

    name: str
    scope: Scope
    source: Source
    #: The document, path or function, with ``<uid>``-style placeholders for
    #: whatever the client fills in at run time.
    location: str
    #: What the handler returns or sends, in ``firebase.js``'s own field names.
    fields: str


G, P, A, C = Scope.GAME, Scope.PLAYER, Scope.ACTION, Scope.CLIENT
FS, DB, FN, CL = Source.FIRESTORE, Source.RTDB, Source.CALLABLE, Source.CLIENT

#: The tournament document every player's client subscribes to.
TOURNAMENT = "_TOURNAMENT/_TOURNAMENT"
#: The server variables document.
VARS = "_vars/_vars"
#: The per-player companion record in the Realtime Database.
COMP = "_comp/<uid>"
#: The party database is a second Realtime Database, ``idlemmo-party``.
PARTY = "(idlemmo-party) _party/<party>"

_ROWS: tuple[tuple[str, Scope, Source, str, str], ...] = (
    # -- set-up, sign-in and the client itself --------------------------------
    ("detectCheats", C, CL, "firebase.js", "sets the name decoder to btoa"),
    ("init", C, CL, "firebase.js", "initialises the Firebase apps"),
    ("signIn", A, CL, "Firebase Auth", "Google sign-in"),
    ("signout", A, CL, "Firebase Auth", "signs out, removes room entries"),
    ("getSignInStatus", C, CL, "Firebase Auth", "1 when signed in"),
    ("changeTopBarColor", C, CL, "window.changeColor", "colour index"),
    ("areaCheck", C, CL, "window.agIis", "area"),
    ("setRich", C, CL, "window.setRich", "Steam rich presence"),
    ("isElectron", C, CL, "firebase.js", "true"),
    ("isSteamDeck", C, CL, "window.api_val_IoGNp23", "device flag"),
    ("showKeyboard", C, CL, "window.xTE72l9d", "on-screen keyboard"),
    ("analyticsEvent", C, CL, "firebase.js", "nothing (empty body)"),
    ("setPlayerDisplay", C, CL, "firebase.js", "nothing (empty body)"),
    ("cleanMarkedFiles", C, CL, "firebase.js", "suppresses room writes"),
    ("setPartyId", C, CL, "firebase.js", "party id"),
    # -- characters -----------------------------------------------------------
    ("getUserNameList", P, DB, "_uid/<uid>", "character names"),
    ("selectUserName", A, DB, "_rooms/<map>", "removes the old character's room entries"),
    ("attemptRegisterPlayerName", A, FN, "at", "desiredUsername, index"),
    ("getRegisterPlayerNameStatus", P, FN, "at", "the call's answer"),
    # -- rooms, chat, friends -------------------------------------------------
    ("setPlayerStatic", A, DB, "_rooms/<map>/PlayerList_Data/<name>", "a..f"),
    ("switchLevels", A, DB, "_rooms/<map>", "subscribes, writes own entries"),
    ("updateMovement", A, DB, "_rooms/<map>/PlayerList_Move/<name>", "a..d"),
    ("notifyOnline", A, DB, "_usersOnline/<uid>", "t, l, u, d"),
    (
        "getEvents",
        P,
        DB,
        "_ser, _dm/<uid>/_msg, _rooms/<map>/Event_Data",
        "message queue",
    ),
    ("sendFriendMessage", A, FN, "mfs", "to, message, fr"),
    ("sendChat", A, FN, "tms", "username, key, message"),
    ("playButton", A, FN, "lpn", "username, deviceId"),
    ("addFriend", A, FN, "fa", "friendUsername"),
    ("removeFriend", A, FN, "fr", "friendUsername"),
    ("getCurrentFriendsList", P, DB, "_friends/_list/<uid>", "ou, cu"),
    ("startBuy", A, FN, "ptc", "a, b, c (Steam purchase)"),
    # -- party ----------------------------------------------------------------
    ("partyDealDamage", A, DB, f"{PARTY}/e/<map>", "a=1, b..e, t"),
    ("partyCastAbility", A, DB, f"{PARTY}/e/<map>", "a=2, b..e, t"),
    ("partyOther", A, DB, f"{PARTY}/e/<map>", "a=3, b..e, t"),
    ("getPartyEvents", P, DB, f"{PARTY}/e/<map>", "a..e"),
    ("getPartyMembers", P, DB, f"{PARTY}/m", "a, leader flag"),
    ("getPartyInvites", P, DB, "_upt/<uid>/i", "n"),
    ("getPartyRequests", P, DB, f"{PARTY}/r", "a"),
    ("partySendInvite", A, FN, "isp", "otherUsername, pid, username"),
    ("partyAcceptInvite", A, FN, "iapab", "partyId, username"),
    ("partyRejectInvite", A, FN, "irp", "partyId"),
    ("leaveCurrentParty", A, FN, "pclab", "partyId"),
    ("createParty", A, FN, "pcab", "username"),
    ("givePartyLeader", A, FN, "lpgab", "currentPartyId, otherUsername"),
    ("requestPartyInvite", A, FN, "iprab", "otherUsername, username"),
    ("startPartyDungeon", A, FN, "dpsab", "currentPartyId, dungeonId, destination"),
    ("kickParty", A, FN, "pkab", "currentPartyId, otherUsername"),
    ("removePartyRequest", A, FN, "rprab", "currentPartyId, otherUsername"),
    # -- loot and the server clock -------------------------------------------
    ("requestLoot", A, FN, "getLoot", "enemyType"),
    ("getLoot", P, FN, "getLoot", "the calls' answers"),
    ("requestTime", A, FN, "ttg", "asks the server clock"),
    ("getTime", G, FN, "ttg", "server time, or -1"),
    # -- guild ----------------------------------------------------------------
    ("requestCreateGuild", A, FN, "gc", "guildName, username, classNum, lvl, icon"),
    ("getCreateGuildStatus", P, FN, "gc", "the call's answer"),
    ("requestJoinGuild", A, FN, "gjr", "guildName, username, level"),
    ("kickGuild", A, FN, "gk", "uid, gid"),
    ("leaveGuild", A, FN, "gvl", "gid"),
    ("levelUpGuild", A, FN, "gul", "gid, bonus"),
    ("handleGuildRequest", A, FN, "rgh", "uid, statusBool, gid"),
    ("sendGuildMessage", A, FN, "mgs", "message, gid"),
    ("guildPointAdjust", A, FN, "apg", "points, gid"),
    ("guildChangeRank", A, FN, "rcg", "uid, newRank, gid"),
    ("acceptGuildInvite", A, FN, "iga", "gid, username, classNum, level"),
    ("rejectGuildInvite", A, FN, "igr", "gid"),
    ("updateGuildRep", A, FN, "rgu", "username, classNum, level"),
    ("sendGuildInvite", A, FN, "igs", "targetUsername, gid"),
    ("setWantedBonus", A, FN, "bws", "bonus, gid"),
    ("getGuildMembers", P, DB, "_guild/<gid>/m", "a..g"),
    ("getFromGuild", P, DB, "_guild/<gid>/m", "a..g of one member"),
    ("getGuildApplicants", P, DB, "_guild/<gid>/w", "a, b"),
    ("getGuildPoints", P, DB, "_guild/<gid>/p", "points"),
    ("getGuildEvents", P, DB, "_usgu/<uid>, Firestore _guildStat/<gid>", "n, i, stats"),
    # -- the save -------------------------------------------------------------
    ("saveStatus", C, CL, "firebase.js", "save state"),
    ("loadStatus", C, CL, "firebase.js", "load state"),
    ("beginSave", C, CL, "firebase.js", "clears the pending save"),
    ("addSaveEntry", C, CL, "firebase.js", "one save key"),
    ("addSaveEntryString", C, CL, "firebase.js", "one save key"),
    ("addSaveEntryList", C, CL, "firebase.js", "one save key"),
    ("addSaveEntryStringMap", C, CL, "firebase.js", "one save key, as JSON"),
    ("addSaveEntryStringMapMap", C, CL, "firebase.js", "one save key, as JSON"),
    ("addSaveEntryMap", C, CL, "firebase.js", "one save key"),
    ("commitSave", A, FS, "_data/<uid>", "the save, merged"),
    ("startLoad", P, FS, "_data/<uid>", "the save"),
    ("getLoad", P, FS, "_data/<uid>", "one save key, or -1"),
    ("getLoadString", P, FS, "_data/<uid>", 'one save key, or ""'),
    ("getLoadList", P, FS, "_data/<uid>", "one save key, or []"),
    ("getLoadMapKeys", P, FS, "_data/<uid>", "one save key's keys"),
    ("getLoadMapValue", P, FS, "_data/<uid>", "one save key's value"),
    ("isStringType", P, FS, "_data/<uid>", "whether a save key is a string"),
    # -- server variables -----------------------------------------------------
    ("startServerVarLoad", G, FS, VARS, "every field"),
    ("loadVarStatus", G, FS, VARS, "1 once read"),
    ("getServerVarLoad", G, FS, VARS, "one field, or -1"),
    ("getServerVarLoadString", G, FS, VARS, 'one field, or ""'),
    ("getServerVarLoadList", G, FS, VARS, "one field, or []"),
    # -- companions -----------------------------------------------------------
    ("buyCompanionBox", A, FN, "bpb", "boxNum"),
    ("freeCompanionBox", A, FN, "bpf", "boxSeries"),
    ("setCompanionFollower", A, FN, "fps", "index"),
    ("swapCompanionOrder", A, FN, "ps", "a, b"),
    ("deleteCompanion", A, FN, "pd", "index, compString"),
    (
        "getCompanionRaffleTickets",
        P,
        FS,
        "_raffleStore/<uid>, _raffleStore2/<uid>",
        "tickets",
    ),
    ("getMyStars", P, DB, COMP, "s"),
    ("getCompanionInfoMe", P, DB, COMP, "l"),
    ("getStorage", P, DB, COMP, "p"),
    ("getCurrentCompanion", P, DB, COMP, "e"),
    ("getTotalBoxesOpened", P, DB, COMP, "x"),
    ("getCompanionGuarantee", P, DB, COMP, "y, z22, z23, z24, zm"),
    ("getFreeCompanionRemainingTime", P, DB, COMP, "t"),
    ("getFreeCompanionRemainingTimeDaily", P, DB, COMP, "d"),
    (
        "startGetCompanionInfo",
        P,
        DB,
        "_comp/<other uid>/l",
        "another player's companions",
    ),
    (
        "getCompanionInfoOther",
        P,
        DB,
        "_comp/<other uid>/l",
        "another player's companions",
    ),
    ("getInboundTrades", P, DB, COMP, "a"),
    ("getOutboundTrades", P, DB, COMP, "b"),
    ("sendTradeOffer", A, FN, "rts", "otherUid, username, sendC, getC"),
    ("acceptTradeOffer", A, FN, "rta", "offerId"),
    ("declineTradeOffer", A, FN, "rtd", "offerId, inbound=true"),
    ("revokeTradeOffer", A, FN, "rtd", "offerId, inbound=false"),
    ("sendNumberToServer", A, FN, "stns", "num"),
    ("sendUserVote", A, FN, "vus", "num"),
    ("sendUserVote2", A, FN, "vusb", "num"),
    # -- April Fools ----------------------------------------------------------
    ("getAprilFoolsRank", P, DB, "_apr/rank/<uid>", "rank"),
    ("getAprilFoolsTimer", G, DB, "_apr/timers/<rank>", "timer of a rank"),
    ("sendPingForRank", A, FN, "fas", "rank"),
    # -- tournament -----------------------------------------------------------
    ("registerForTournament", A, FN, "tfr", "user, tId"),
    ("isRegisteredForCurrentTournament", P, DB, "_tournament/<uid>", "l >= T"),
    ("getTournamentRankPoints", P, DB, "_tournament/<uid>", "r"),
    ("fetchAllPlayerMatches", P, FS, "_T_RES_UID/<uid>", "d, a, t"),
    ("statusAllPlayerMatches", P, FS, "_T_RES_UID/<uid>", "read state"),
    ("countAllPlayerMatches", P, FS, "_T_RES_UID/<uid>", "d.length"),
    ("getPlayerMatchDay", P, FS, "_T_RES_UID/<uid>", "a"),
    ("getPlayerMatchDivison", P, FS, "_T_RES_UID/<uid>", "t"),
    ("getPlayerMatch", P, FS, "_T_RES_UID/<uid>", "d[n]"),
    (
        "fetchFinalsMatches",
        G,
        FS,
        "_T_RES_F<div>/R0_b, _T_RES_F<div>/R<round>",
        "_US, g<n>",
    ),
    ("statusFinalsMatches", G, FS, "_T_RES_F<div>/R<round>", "read state"),
    ("getFinalsList", G, FS, "_T_RES_F<div>/R<round>", "_US"),
    ("getFinalsMatch", G, FS, "_T_RES_F<div>/R<round>", "g<n>"),
    ("fetchTournamentLeaderboard", G, FS, "_T_LEAD/T<n>", "d"),
    ("statusTournamentLeaderboard", G, FS, "_T_LEAD/T<n>", "read state"),
    ("getTournamentLeaderboard", G, FS, "_T_LEAD/T<n>", "d"),
    ("getTournamentDay", G, FS, TOURNAMENT, "T"),
    ("getTournamentDivReqs", G, FS, TOURNAMENT, "R"),
    ("isTournamentRegisterationClosed", G, FS, TOURNAMENT, "C"),
    ("getTournamentRewards", G, FS, TOURNAMENT, "P"),
    ("getShopDay", G, FS, TOURNAMENT, "S"),
    ("getShopData", G, FS, TOURNAMENT, "rows of I, B, A"),
    ("getLevelUpData", G, FS, TOURNAMENT, "rows of LI, LB, LA"),
    ("purchaseShopItem", A, FN, "psi", "ii, sd"),
    ("hasPurchasedItem", P, DB, COMP, "sd, sp, against S"),
    ("purchaseLevelUp", A, FN, "pul", "ii, sd"),
    ("hasPurchasedLevelUp", P, DB, COMP, "ld, lp, against S"),
    ("freeLevelUpRoll", A, FN, "rulf", "nothing"),
    ("hasDoneLevelUpFree", P, DB, COMP, "lf, against S"),
    ("getAvailableTournamentBackgrounds", P, DB, COMP, "ub"),
    ("getTournamentBackground", P, DB, COMP, "bg"),
    ("setTournamentBackground", A, FN, "gbs", "bg"),
    ("getSuperPowerAvailSlots", P, DB, COMP, "tps"),
    ("getSuperPowerList", P, DB, COMP, "tp"),
    ("setSuperPowerSlot", A, FN, "spss", "s, p"),
    # -- raid -----------------------------------------------------------------
    ("registerForRaid", A, FN, "rfr", "user, diff"),
    ("isRaidRegisterationClosed", G, FS, TOURNAMENT, "RC"),
    ("getCurrentRaidDay", G, FS, TOURNAMENT, "RD"),
    ("getRaidRewards", G, FS, TOURNAMENT, "RR"),
    ("getRaidLineupList", G, FS, TOURNAMENT, "RL"),
    ("isRegisteredForCurrentRaid", P, DB, "_raid/<uid>", "l >= RD"),
    ("getMyBestAttempt", P, DB, "_raid/<uid>", "b"),
    ("getHighestUnlockedRaid", P, DB, "_raid/<uid>", "u"),
    ("fetchPlayerRaid", P, FS, "_RD_UID/<uid>", "d, r, a, w"),
    ("statusPlayerRaid", P, FS, "_RD_UID/<uid>", "read state"),
    ("getPlayerRaidDifficulty", P, FS, "_RD_UID/<uid>", "r"),
    ("getPlayerRaidDay", P, FS, "_RD_UID/<uid>", "a"),
    ("getPlayerRaidWinnings", P, FS, "_RD_UID/<uid>", "w"),
    ("getPlayerRaid", P, FS, "_RD_UID/<uid>", "d"),
    ("fetchRaidLeaderboard", G, FS, "_RD_LEAD/R<n>", "d"),
    ("statusRaidLeaderboard", G, FS, "_RD_LEAD/R<n>", "read state"),
    ("getRaidLeaderboard", G, FS, "_RD_LEAD/R<n>", "d"),
)

#: Every handler ``firebase.js`` defines, by the name ``N.js`` calls it.
HANDLERS: dict[str, Handler] = {row[0]: Handler(*row) for row in _ROWS}

_HANDLER = re.compile(r"E\.([A-Za-z0-9]+)=function")


def dispatch_key(name: str) -> str:
    """The key ``firebase.js`` files a handler under: base64 of the reversed name."""
    encoded = base64.b64encode(name[::-1].encode("latin-1")).decode("ascii")
    return re.sub(r"[=+ /]", "", encoded)


def handler_names(firebase_js: str) -> dict[str, str]:
    """Every handler a ``firebase.js`` defines, as ``{name: dispatch key}``.

    Read by decoding each key rather than by matching a list, so a handler the
    host gains in a patch appears here whether or not :data:`HANDLERS` knows it.
    """
    found: dict[str, str] = {}
    for match in _HANDLER.finditer(firebase_js):
        key = match.group(1)
        padded = key + "=" * (-len(key) % 4)
        name = base64.b64decode(padded).decode("latin-1")[::-1]
        found[name] = key
    return found


def answered_by(documents: set[str]) -> set[str]:
    """The handlers whose value a snapshot of these documents supplies.

    Game-wide Firestore handlers whose document is in the snapshot, and every
    client handler -- which ``firebase.js`` answers itself, the same way on any
    machine. Everything else a rule calls rests on a value the harness cannot
    have, and the answer is set aside.
    """
    return {
        one.name
        for one in HANDLERS.values()
        if one.scope is Scope.CLIENT
        or (
            one.scope is Scope.GAME
            and one.source is Source.FIRESTORE
            and one.location in documents
        )
    }


def markdown() -> str:
    """The whole map as one table per scope, for the state document."""
    lines: list[str] = []
    for scope in Scope:
        rows = [one for one in HANDLERS.values() if one.scope is scope]
        lines += [f"## {scope.value} -- {len(rows)}", ""]
        lines += ["| Handler | Source | Where | Fields |", "| --- | --- | --- | --- |"]
        for one in sorted(rows, key=lambda row: (row.source, row.location, row.name)):
            lines.append(
                f"| `{one.name}` | {one.source.value} | `{one.location}` | {one.fields} |"
            )
        lines.append("")
    return "\n".join(lines)
