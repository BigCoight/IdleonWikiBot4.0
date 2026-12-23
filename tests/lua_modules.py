"""A wiki module mirror (``wiki/Module_*.lua``) run in Lua 5.1, as the wiki runs it.

The wiki's own library is stood in for by ``fixtures/lua/mw.lua``: ``mw.html``, page texts and
JSON pages, a frame whose ``preprocess`` leaves wikitext as it is. What a test reads is the
wikitext the module returns.
"""

from __future__ import annotations

from collections.abc import Mapping
from importlib import import_module
from pathlib import Path
from typing import Protocol, cast

from idleonwikibot.core.extract.game_values import Json

HERE = Path(__file__).parent
WIKI = HERE.parent / "wiki"


class _Runtime(Protocol):
    def execute(self, code: str) -> object: ...


class _Lua(Protocol):
    def LuaRuntime(self) -> _Runtime: ...


def literal(value: Json) -> str:
    """A JSON value as Lua source."""
    if value is None:
        return "nil"
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, str):
        return '"' + "".join(f"\\{byte:03d}" for byte in value.encode()) + '"'
    if isinstance(value, Mapping):
        return "{" + ",".join(f"[{literal(key)}]={literal(one)}" for key, one in value.items()) + "}"
    if isinstance(value, list):
        return "{" + ",".join(literal(one) for one in value) + "}"
    return repr(value)


def invoke(module: str, function: str, args: Mapping[str, str], *, first: str = "", title: str = "",
           pages: Mapping[str, str] | None = None, data: Mapping[str, Json] | None = None) -> str:
    """``{{#invoke:<module>|<function>|<first>|<args>}}`` on the page ``title``.

    Args:
        module: The module's title without ``Module:``.
        function: The function called.
        args: The call's named arguments.
        first: The call's first unnamed argument.
        title: The page being drawn.
        pages: The texts of the pages it may read, by title.
        data: The JSON pages it may load, by title.
    """
    lua = cast(_Lua, import_module("lupa.lua51")).LuaRuntime()
    lua.execute((HERE / "fixtures" / "lua" / "mw.lua").read_text(encoding="utf-8"))
    lua.execute(f"PAGES, DATA, CURRENT = {literal(dict(pages or {}))}, {literal(dict(data or {}))}, {literal(title)}")
    for file in WIKI.glob("Module_*.lua"):
        named = literal("Module:" + file.stem.removeprefix("Module_"))
        lua.execute(f"package.preload[{named}] = function() return dofile({literal(file.as_posix())}) end")
    lua.execute(f"ARGS = {literal(dict(args))}; ARGS[1] = {literal(first)}")
    said = lua.execute(f"return require({literal('Module:' + module)})[{literal(function)}](FRAME(ARGS))")
    if not isinstance(said, str):
        raise TypeError(f"Module:{module}'s {function} returned no text: {said!r}")
    return said
