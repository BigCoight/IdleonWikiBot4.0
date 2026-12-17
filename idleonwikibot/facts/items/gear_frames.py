"""Which frame of the player's gear sheets shows which item.

The weapon, helmet, cape and shirt are actors of their own that follow the
player (``ActorEvents_24``, ``_31``, ``_573``, ``_683``); each reads the equipped
item's ``ID`` and turns it into a frame or an animation. The player's own
behaviour (``ActorEvents_20``) picks the attack animation by the weapon's type.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.text import distinct
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.atoms import Alternatives, Atom, Atoms
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.models.items.gear_frames import GearFrames
from idleonwikibot.repos._core.places import Place

#: The player's current animation, as the gear actors read it.
PLAYER = "OtherPlayers.h[$_]"
#: The equipped item's ``ID`` in one ``EquipmentOrder[0]`` slot.
EQUIPPED = 'ItemDefinitionsGET.h["" + EquipmentOrder[0][${slot}]].h.ID'

#: A test that the player plays one of several animations.
ANIMATIONS = Alternatives(Atoms(kinds=(Atom(f"{PLAYER}.getAnimation() == $animation", {"animation": Text()}),)))

#: The weapon type's offset on a one-frame animation.
TYPED_FRAME = "(this.actor.setAnimation($_), $_ = this.actor, $_.setCurrentFrame(CustomMaps.h.NumberOfWeaponsMAP.h[$_] + this._WeaponFrame))"

ATTACKS = Pieces(
    (
        Each('ItemDefinitionsGET.h["" + this._PlayerEquipmentOrder[0][$_]].h.Type == $type ? this.actor.setAnimation($attack) : $_',
             into="attacks", keyed="type"),
        Same('ItemDefinitionsGET.h["" + this._PlayerEquipmentOrder[0][$_]].h.Type == $_ ? this.actor.setAnimation($_)'
             ' : this.actor.setAnimation($attack_otherwise)'),
    ),
    holes={"type": Text(), "attack": Text(), "attack_otherwise": Text()},
    anchor=Screen(named="scripts.ActorEvents_20"),
)

WEAPON = Pieces(
    (
        EQUIPPED.replace("${slot}", "$weapon_slot").replace("ItemDefinitionsGET", "this._WeaponFrame = ItemDefinitionsGET") + " - $shift_less",
        Same(f"{PLAYER}.getAnimation().charAt(0) == $shift_lead && {PLAYER}.getAnimation() != $shift_whole"),
        f"EquipmentOrder[$tool_row][round({PLAYER}.getAnimation() - $tool_first)]",
        Each(f"$animations ? {PLAYER}.getAnimation() == this.actor.getAnimation() && this._WeaponFrame * $size + "
             f"{PLAYER}.getCurrentFrame() == this.actor.getCurrentFrame() || $_ : $_", into="tools"),
        Each(f"$plain ? {TYPED_FRAME} : $_"),
        Each(f'$fisted ? ItemDefinitionsGET.h[this._WeaponNAME].h.Type != $_ ? {TYPED_FRAME} : $_ : $_'),
    ),
    holes={"weapon_slot": Int(), "shift_less": Int(), "shift_lead": Text(), "shift_whole": Text(),
           "tool_row": Int(), "tool_first": Int(), "animations": ANIMATIONS, "size": Int(low=1),
           "plain": ANIMATIONS, "fisted": ANIMATIONS},
    anchor=Screen(named="scripts.ActorEvents_24"),
)

HELMET = Pieces(
    (Each("this._HelmetFrame = " + EQUIPPED.replace("${slot}", "$helmet_slots") + " + $helmet_shift"),),
    holes={"helmet_slots": Int(), "helmet_shift": Int()},
    anchor=Screen(named="scripts.ActorEvents_31"),
)

CAPE = Pieces(
    ("this._CapeFrame = " + EQUIPPED.replace("${slot}", "$cape_slot"), Same('this.actor.setAnimation("" + this._CapeFrame)')),
    holes={"cape_slot": Int()},
    anchor=Screen(named="scripts.ActorEvents_573"),
)

SHIRT = Pieces(
    (
        "this._ShirtFrame = " + EQUIPPED.replace("${slot}", "$shirt_slot"),
        Same('this.actor.setAnimation("" + this._ShirtFrame)'),
        Each(f"{PLAYER}.getAnimation() == $animation ? this.actor.setCurrentFrame(round({PLAYER}.getCurrentFrame() + $offset)) : $_",
             into="shirt_offsets", keyed="animation"),
    ),
    holes={"shirt_slot": Int(), "animation": Text(), "offset": Int(low=0)},
    anchor=Screen(named="scripts.ActorEvents_683"),
)


def _named(tests: Json) -> list[str]:
    """The animations an ``||`` of ``getAnimation() == "x"`` tests names, in order; a test of anything
    else names none (the weapon-type test guarding a typed frame)."""
    parts = [atom for part in tests if isinstance(part, list) for atom in part] if isinstance(tests, list) else []
    return [str(table(atom)["animation"]) for atom in parts if "animation" in table(atom)]


def _listed(record: dict[str, Json], name: str) -> list[Json]:
    value = record[name]
    return value if isinstance(value, list) else []


def _record(parts: dict[str, Json]) -> Json:
    """The five actors' readings as one :class:`GearFrames`.

    Raises:
        FactNotFound: If the helmet's slots do not share one shift.
    """
    weapon, helmet, shirt = table(parts["weapon"]), table(parts["helmet"]), table(parts["shirt"])
    shifts = set(_listed(helmet, "helmet_shift"))
    if len(shifts) != 1:
        raise FactNotFound(f"the helmet frame is shifted by {sorted(map(str, shifts))}, wanted one shift")
    typed = [one for name in ("plain", "fisted") for tests in _listed(weapon, name) for one in _named(tests)]
    tools: list[Json] = [{"animations": list[Json](_named(table(row)["animations"])), "size": table(row)["size"]}
                         for row in _listed(weapon, "tools")]
    return {
        **table(parts["attacks"]),
        **{key: weapon[key] for key in ("weapon_slot", "shift_lead", "shift_whole", "shift_less", "tool_row", "tool_first")},
        "typed": list[Json](distinct(typed)), "tools": tools,
        "helmet_slots": distinct(_listed(helmet, "helmet_slots")), "helmet_shift": shifts.pop(),
        **table(parts["cape"]),
        "shirt_slot": shirt["shirt_slot"], "shirt_offsets": shirt["shirt_offsets"],
    }


GEAR_FRAMES = Fact(
    name="gear_frames",
    at=WHOLE_FILE,
    about="which frame of the player's weapon, helmet, cape and shirt sheets each item's ID shows",
    read=Join({"attacks": ATTACKS, "weapon": WEAPON, "helmet": HELMET, "cape": CAPE, "shirt": SHIRT}, record=_record),
    gives=GearFrames,
    place=Place("Items"),
)
