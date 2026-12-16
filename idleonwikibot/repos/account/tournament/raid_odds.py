"""The chance of winning a raid, by the pet-by-pet queue the page labels an assumption.

The game decides a duel between two pets by their power: a pet wins with its power over the two
pets' combined power (a 150 power pet against a 50 power pet wins 150 in 200). The client receives
each raid match already decided, so how a whole army is matched is not in any file it holds. The
chance here assumes the simplest matching: the front pets of the two armies duel, the winner stays
(its power unchanged) and the loser is out, the player's pets all have the same power, and the raid's
pets come in the order the server sends the roster. The player wins when no raid pet is left.
"""

from __future__ import annotations

from collections.abc import Sequence


def win_chance(total_power: float, pets: int, raid: Sequence[float]) -> float:
    """The chance that ``pets`` pets sharing ``total_power`` beat the raid's pets, in order.

    State (i, j) has the player's i-th pet facing the raid's j-th; the duel moves it to (i, j + 1) with
    the pet's winning chance and to (i + 1, j) otherwise, so the chance is exact, not simulated.
    """
    if pets <= 0 or not raid:
        return 0.0
    power = total_power / pets
    here = [0.0] * (pets + 1)
    here[0] = 1.0
    for enemy in raid:
        wins = power / (power + enemy)
        after = [0.0] * (pets + 1)
        # Mass at pet i faces this enemy: it wins (the enemy is out, pet i faces the next) or loses
        # (pet i is out, pet i + 1 faces the same enemy, and so on until a pet wins or none is left).
        carried = 0.0
        for i in range(pets):
            carried += here[i]
            after[i] = carried * wins
            carried *= 1 - wins
        here = after
    return sum(here[:pets])
