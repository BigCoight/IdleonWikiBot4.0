"""Runtime values produced by evaluating game code.

Almost everything the bundle returns is a plain list, dict, string or number, so
those are represented as themselves. The one exception is the Haxe ``StringMap``,
which the compiled bundle constructs as ``new l()`` and then fills in through a
``.h`` backing object::

    var a = new l();
    a.h["1"] = "+{_Base_HP";

``HaxeMap`` models that, and reference semantics fall out of Python for free --
which matters, because the item definitions alias maps into each other and then
rebind the variable::

    a.h.common = b;   // `a` keeps a reference to the old map
    b = new l();      // the name `b` is rebound; `a.h.common` is unaffected
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from idleonwikibot.core.extract.evaluated import Evaluated, HostValue
from idleonwikibot.core.extract.game_values import Json


class MapReserved(HostValue):
    """Haxe's `__map_reserved`: an empty object every key of which is absent.

    Bound only for a bundle from the older exporter -- see
    :mod:`extract.old_exporter`. Any member read is `null`.
    """

    __slots__ = ()


class HaxeMap(HostValue):
    """A Haxe ``StringMap``: an object whose entries live on a ``.h`` dict."""

    __slots__ = ("h",)

    def __init__(self) -> None:
        self.h: dict[str, Evaluated] = {}

    def __repr__(self) -> str:
        return f"HaxeMap({self.h!r})"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, HaxeMap) and self.h == other.h

    def __hash__(self) -> int:  # pragma: no cover - maps are not used as keys
        raise TypeError("HaxeMap is unhashable")


def to_json(value: Evaluated) -> Json:
    """Convert an evaluated value into something ``json.dump`` accepts.

    Haxe maps collapse to their backing dict, so a section that was built with
    ``new l()`` serialises identically to one that returned an object literal.
    """
    if isinstance(value, HaxeMap):
        return {key: to_json(item) for key, item in value.h.items()}
    if isinstance(value, dict):
        return {str(key): to_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [to_json(item) for item in value]
    if isinstance(value, float) and value.is_integer():
        # 1e3 and 2e5 are pervasive in the bundle and mean integers everywhere
        # they appear. Emitting 1000 rather than 1000.0 keeps the JSON readable
        # and stops spurious diffs between versions.
        return int(value)
    if value is None or isinstance(value, int | float | str):
        return value
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def json_of(value: Evaluated) -> Json:
    """An evaluated value as JSON, each number as it was worked out (:func:`to_json` writes a whole float as
    a whole number); a Haxe map is its backing dict.

    Raises:
        TypeError: For a stand-in or a call, which JSON cannot hold.
    """
    if value is None or isinstance(value, bool | int | float | str):
        return value
    if isinstance(value, HaxeMap):
        return json_of(value.h)
    if isinstance(value, Mapping):
        return {str(key): json_of(item) for key, item in value.items()}
    if isinstance(value, Sequence):
        return [json_of(item) for item in value]
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")
