"""Each Depth Charge opponent's hit points and depth charges, from the game's code."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.rules import RuleRefused
from idleonwikibot.facts.world7.table_rules import MINEHEAD_OPPONENT_RULES
from idleonwikibot.models.world7.minehead_opponent_fight import MineheadOpponentFight
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.server.server_var_repo import VARS, ServerVarRepo
from idleonwikibot.repos.world7.minehead_opponent_repo import MineheadOpponentRepo

HIT_POINTS, DEPTH_CHARGES = "MaxHP_Opp", "Mines_Opp"

#: The server variable the hit points read.
SERVER_VAR = "A_MineHP"

#: The player's bonuses ``Mines_Opp`` subtracts, at a new account's value.
NEW_ACCOUNT: dict[str, Any] = {
    "GamingStatType(...)": lambda *_: 0,
    "Dreamstuff(...)": lambda *_: 0,
    "Ninja(...)": lambda *_: 0,
    # A new account's save: build 1.23 reads `Spelunk[18][40]` in the depth charges.
    "Spelunk": [[0] * 64 for _ in range(64)],
}


class MineheadOpponentFightRepo(Repository[MineheadOpponentFight]):
    """One row per opponent `MineheadOpponentRepo` holds, keyed by its position.

    **The hit points read the server's ``A_MineHP``** past the tenth opponent,
    through `ServerVarRepo`; a build whose server holds no such variable has
    no rows, and says so.
    """

    sections = (VARS,)
    place = Place("Minehead")

    server: ServerVarRepo
    opponents: MineheadOpponentRepo

    def build(self) -> None:
        rules = self.rules(MINEHEAD_OPPONENT_RULES)
        if rules is None:
            return
        growth = self.server.get(SERVER_VAR)
        if growth is None:
            self.version.problem(f"{type(self).__name__}: no server variable {SERVER_VAR}, which the hit points read")
            return
        server = {f"server.{SERVER_VAR}": growth.value}
        for opponent in self.opponents.as_list:
            at = opponent.position
            try:
                row = MineheadOpponentFight(
                    position=at,
                    hit_points=rules[HIT_POINTS].run(at, 0, bindings=server),
                    depth_charges=round(rules[DEPTH_CHARGES].run(at, 0, bindings=NEW_ACCOUNT)),
                )
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{MINEHEAD_OPPONENT_RULES.name} {at}: {error}")
                continue
            self.add(str(at), row)
