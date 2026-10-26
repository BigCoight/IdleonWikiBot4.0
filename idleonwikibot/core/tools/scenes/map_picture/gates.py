"""Whether a map takes an actor out for this player: the questions its init asks, and the answers a save gives."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.maps import Actor
from idleonwikibot.core.extract.scene_code.questions import Gate
from idleonwikibot.core.tools.scenes.map_picture.common import Drawn, Reader


def _gated_away(actor: Actor, drawn: Drawn, player: Reader | None) -> bool:
    """Whether this player's own save says the map takes this actor out.

    **51 of the 54 actors a map hides, it hides conditionally**, and until a
    save is read there is no answer -- so the picture draws them and says it is
    showing what a map holds rather than what anybody sees. With a save the
    question can be put: `Town_Marble` is gone until that NPC's dialogue passes
    three, and `Scenery 2` until an account option is set.

    Every one is named on the page either way, with the question and this save's
    answer. **Three answers, not two** -- removed, kept, and could not be told:
    12 of the 51 hang on a call into the game's own blocks rather than on a
    value, and treating those as kept would claim an answer nobody has.

    A removal in another handler is reported and **not** applied. The picture is
    the map as it loads; `GrasslandaTown` keeps its marble through `init` and
    ``_event_Updating`` takes it away a frame later, which is why a picture can
    hold something a player never sees.
    """
    one = actor.arrangement
    if one is None:
        return False
    said: list[str] = []
    gone = False
    if one.removed_maybe:
        gone = _answer(one, player, said)
    for handler, asked in one.removed_running:
        said.append(f"removed later by `{handler}` when {asked}")
    if said:
        drawn.gated[actor.name] = "; ".join(said)
    if gone:
        drawn.removed[actor.name] = one.removed_maybe
    return gone


def _answer(one: Any, player: Reader | None, said: list[str]) -> bool:
    """Put each question `init` asks about the player, and record the answers."""
    gates = one.removed_when
    if not gates:
        said.append("drawn; the question it hangs on cannot be read")
        return False
    if player is None:
        asked = "; ".join(_asked(gate) for gate in gates)
        said.append(f"drawn; nothing was read to answer {asked}")
        return False
    # **Any** of them removes it: a map can ask more than one question and take
    # the actor out if either is answered yes.
    answers = [(gate, gate.holds(player) if gate.readable else None) for gate in gates]
    for gate, held in answers:
        if held:
            said.append(f"not drawn; the map removes it when {_asked(gate)}")
            return True
    unknown = [gate for gate, held in answers if held is None]
    if unknown:
        said.append(
            "drawn; this save cannot answer "
            + "; ".join(_asked(gate) for gate in unknown)
        )
        return False
    said.append(
        "drawn; the map would remove it when "
        + "; ".join(_asked(gate) for gate in gates)
    )
    return False


def _asked(gate: Gate) -> str:
    """The question a gate puts, in the words of the values it reads."""
    joined = f" {gate.joiner} ".join(one.render() for one in gate.tests)
    return joined or gate.text
