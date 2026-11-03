"""The clicks shape: what a player can click on a map, and the menu each click opens.

Two kinds of behaviour bind a click:

- **A map's own behaviour** (``scripts.SceneEvents_<scene>``) binds a region of the map to one of
  its handlers in ``init``::

      this.addListener(c.getRegion(6).whenMousedOver, w(this, this._event_Anvil))

  The handler walks the player to the spot, then opens a menu by setting ``MenuType`` and
  ``MenuType2`` (``MenuType = 1, MenuType2 = 14``); a handler that opens none (a portal, a walk)
  sets neither.
- **An actor type's behaviour** (``scripts.ActorEvents_<type>``) tests the clicked actor's picture
  in its ``_event_press`` and ``_event_release`` handlers, by an ``if``, a ``?:`` or an ``&&``::

      if ("Vote" == this.actor.getAnimation()) ... MenuType2 = 66 ...
      else if ("Owl" == this.actor.getAnimation()) ...
      "Toucan" == this.actor.getAnimation() ? ... : ...

  Each picture a test names is clickable; the menu is the first ``MenuType2`` what runs when the
  test holds sets.

The record: ``{"regions": {scene: [{region, handler, menu, menu2}, ...]}, "actors": {type:
{picture: {menu, menu2}}}}``, ``menu`` and ``menu2`` ``None`` where the click sets neither.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    literal,
    text_of,
)
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.nodes import field, operator, unwrapped, walk
from idleonwikibot.core.extract.scene_code.common import ACTOR_PREFIX, SCENE_PREFIX
from idleonwikibot.facts.shapes.scenes import acts_in_order, called, property_of

#: The handler a map binds a region to, and the one an actor type's click runs.
REGION_EVENT = "whenMousedOver"
#: The handlers an actor type's click runs: on the press and on the release.
CLICK_HANDLERS = ("_event_press", "_event_release")
#: The game attributes a click opens a menu by, and the object they are set on.
MENUS = ("MenuType", "MenuType2")
ATTRIBUTES = "gameAttributes.h"
#: What an actor type's test reads the clicked actor's picture by.
PICTURE = "this.actor.getAnimation()"


def methods(prototype: Node, source: bytes) -> dict[str, Node]:
    """A behaviour's methods by name: each ``pair`` of its prototype whose value is a function."""
    found: dict[str, Node] = {}
    for pair in prototype.named_children:
        key, value = pair.child_by_field_name("key"), pair.child_by_field_name("value")
        if pair.type == "pair" and key is not None and value is not None and value.type == "function_expression":
            found[text_of(key, source).strip('"')] = value
    return found


def _menu(node: Node, source: bytes) -> dict[str, Json]:
    """``{"menu", "menu2"}``: the first number each of `MENUS` is set to under ``node``, ``None`` for one never set."""
    menu: dict[str, Json] = {}
    for act in acts_in_order(node):
        if act.type != "assignment_expression":
            continue
        left, right = field(act, "left"), unwrapped(field(act, "right"))
        name, owner = property_of(left, source), left.child_by_field_name("object")
        if (name in MENUS and name not in menu and right.type == "number"
                and owner is not None and text_of(owner, source).endswith(ATTRIBUTES)):
            menu[name] = literal(right, source)
    return {"menu": menu.get("MenuType"), "menu2": menu.get("MenuType2")}


def _region(listener: Node, source: bytes) -> tuple[int, str] | None:
    """``(region, handler)`` where ``listener`` is ``addListener(getRegion(N).whenMousedOver, w(this, this.<handler>))``."""
    name, arguments = called(listener, source)
    if name != "addListener" or len(arguments) != 2 or property_of(arguments[0], source) != REGION_EVENT:
        return None
    region_call = arguments[0].child_by_field_name("object")
    region_name, region = called(region_call, source) if region_call is not None else ("", [])
    _wrap, wrapped = called(arguments[1], source)
    if region_name != "getRegion" or len(region) != 1 or region[0].type != "number" or len(wrapped) != 2:
        return None
    return int(literal(region[0], source) or 0), property_of(wrapped[1], source)


def _scene_clicks(prototype: Node, source: bytes) -> list[Json]:
    handlers = methods(prototype, source)
    init = handlers.get("init")
    if init is None:
        return []
    bound = [found for act in acts_in_order(init) if (found := _region(act, source)) is not None]
    return [{"region": region, "handler": name,
             **(_menu(handlers[name], source) if name in handlers else {"menu": None, "menu2": None})}
            for region, name in bound]


def _pictures(test: Node, source: bytes) -> list[str]:
    """The pictures a test of ``"<picture>" == this.actor.getAnimation()`` names: alone, in an ``||``
    chain, or as one part of an ``&&``."""
    test = unwrapped(test)
    if test.type == "binary_expression" and operator(test) in {"||", "&&"}:
        return _pictures(field(test, "left"), source) + _pictures(field(test, "right"), source)
    if test.type != "binary_expression" or operator(test) != "==":
        return []
    left, right = field(test, "left"), field(test, "right")
    named, other = (left, right) if left.type == "string" else (right, left)
    word = literal(named, source) if named.type == "string" else None
    return [word] if isinstance(word, str) and text_of(other, source).endswith(PICTURE) else []


def _branch(node: Node) -> tuple[Node, Node] | None:
    """``(test, what runs when it holds)`` for an ``if``, a ``?:`` or an ``a && b``; ``None`` otherwise."""
    if node.type in {"if_statement", "ternary_expression"}:
        return field(node, "condition"), field(node, "consequence")
    if node.type == "binary_expression" and operator(node) == "&&":
        return field(node, "left"), field(node, "right")
    return None


def _actor_clicks(prototype: Node, source: bytes) -> dict[str, Json]:
    handlers = methods(prototype, source)
    found: dict[str, Json] = {}
    for one in (node for name in CLICK_HANDLERS if name in handlers for node in walk(handlers[name])):
        branch = _branch(one)
        if branch is None:
            continue
        for picture in _pictures(branch[0], source):
            found.setdefault(picture, _menu(branch[1], source))
    return found


@dataclass(frozen=True, eq=False)
class Clicks:
    """``{"regions", "actors"}`` as the module says. Compared and hashed as itself.

    Raises:
        FactNotFound: If no map binds a region or no actor type tests a clicked picture.
    """

    def __call__(self, root: Node, source: bytes) -> Record:
        regions: dict[str, Json] = {}
        actors: dict[str, Json] = {}
        for name, prototype in behaviour_prototypes(root, source).items():
            number = name.rpartition("_")[2]
            if name.startswith(SCENE_PREFIX) and number.isdigit() and (bound := _scene_clicks(prototype, source)):
                regions[number] = bound
            elif name.startswith(ACTOR_PREFIX) and number.isdigit() and (clicked := _actor_clicks(prototype, source)):
                actors[number] = clicked
        if not regions or not actors:
            raise FactNotFound("no map binds a region to a handler, or no actor type tests a clicked picture")
        return {"regions": regions, "actors": actors}
