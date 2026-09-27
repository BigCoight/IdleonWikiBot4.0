"""Run a draft module against draft data, saving nothing.

`action=scribunto-console` evaluates a module's text sent with the request.
The draft's `mw.loadJsonData('<title>/data.json')` is replaced by a decode of
the draft data, so neither page has to be published to see what a call draws.

    from scratch.draft_module import Draft
    draft = Draft(wiki, "Module:Caverns", lua_text, json_text)
    wikitext = draft.expand("{{#invoke:Caverns|grid|grid=wellOpals|heads=Opal,Cost}}")
"""

from __future__ import annotations

import re

from idleonwikibot.core.wiki.client import Wiki

#: A call to expand: the module and the rest, split below.
CALL = re.compile(r"\{\{#invoke:(\w+)\|(.*)\}\}", re.S)


def split_args(text: str) -> list[str]:
    """``text`` split at the pipes outside links and template calls."""
    parts, depth, start, at = [], 0, 0, 0
    while at < len(text):
        pair = text[at : at + 2]
        if pair in ("[[", "{{"):
            depth += 1
            at += 2
            continue
        if pair in ("]]", "}}"):
            depth -= 1
            at += 2
            continue
        if text[at] == "|" and depth == 0:
            parts.append(text[start:at])
            start = at + 1
        at += 1
    parts.append(text[start:])
    return parts


class Draft:
    """A module's draft text and data, evaluated on the wiki without saving."""

    def __init__(self, wiki: Wiki, title: str, lua: str, data: str) -> None:
        loader = f"mw.loadJsonData('{title}/data.json')"
        if lua.count(loader) != 1:
            raise ValueError(f"the draft does not load {title}/data.json once")
        level = 1
        while f"]{'=' * level}]" in data:
            level += 1
        literal = f"[{'=' * level}[{data}]{'=' * level}]"
        self.wiki, self.title = wiki, title
        self.content = lua.replace(loader, f"mw.text.jsonDecode({literal})")
        self.token = ""

    def expand(self, call: str) -> str:
        """The wikitext `call` returns, from the draft."""
        m = CALL.fullmatch(call.strip())
        if m is None:
            raise ValueError(f"not a module call: {call}")
        function, *rest = split_args(m[2])
        args = {}
        for part in rest:
            key, _, value = part.partition("=")
            args[key.strip()] = value.replace("{{!}}", "|")
        lua_args = ", ".join(f"[ {_lua(key)} ] = {_lua(value)}" for key, value in args.items())
        question = (f"=p.{function}(mw.getCurrentFrame():newChild{{title = 'Draft', "
                    f"args = {{{lua_args}}}}})")
        if not self.token:
            got = self.wiki._call({"action": "query", "format": "json", "meta": "tokens"})
            self.token = got["query"]["tokens"]["csrftoken"]
        got = self.wiki._call({
            "action": "scribunto-console", "format": "json", "title": self.title,
            "content": self.content, "question": question, "token": self.token,
            "clear": "1",
        }, post=True)
        if got.get("type") != "normal":
            raise RuntimeError(f"{call}: {got.get('message') or got}")
        return str(got["print"] + got["return"])


def _lua(text: str) -> str:
    """A Lua long-bracket string holding ``text`` exactly."""
    level = 0
    while f"]{'=' * level}]" in text:
        level += 1
    return f"[{'=' * level}[{text}]{'=' * level}]"
