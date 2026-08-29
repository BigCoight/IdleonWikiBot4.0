"""Does the rendered rule still say everything the bundle's own bytes say?

Not "is it shorter" and not "does it parse" -- **is anything the game does
missing from the page**. Taken off the parse tree of *that branch* and looked
for in *that branch's* rendered text, so nothing is excused by another rule
happening to mention it.

Three kinds of thing, each of which a reader would be misled by losing:

* every ``_customBlock_X`` the branch calls -- the game's own bonus functions;
* every ``getGameAttribute("Name")`` -- every read of the save or a shipped
  table;
* every string literal, which is how the game keys almost everything.

Numbers are left out on purpose: the rewriter is *meant* to fold `0 | x` into
`floor(x)` and to normalise `.37`, so a missing number is a different question.
"""

from __future__ import annotations

import collections

from tree_sitter import Node

from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.report import RENAME, Decipherer

#: What the rewriter is meant to remove, so its absence is the point rather than
#: a loss. `__cast` and `getBehavior` are Task 33's; the rest are compiler
#: conversions the rewriter has always dropped.
REMOVED = frozenset({
    "__cast", "getBehavior", "asNumber", "asInt", "asBool", "string",
    "parseNum", "toString", "hasOwnProperty", "indexOf", "behaviors",
})

#: Attributes the rewriter renders under another name, by decision rather than
#: by accident. `DNSM` is `cache.DNSM` (decision 65) and reads as its keys.
RENAMED = {"DNSM": "cache.", "DummyNumbersStatManager": "cache."}


def walk(node: Node):  # type: ignore[no-untyped-def]
    yield node
    for child in node.children:
        yield from walk(child)


def wanted(body: Node, source: bytes) -> tuple[set[str], set[str], set[str]]:
    """The calls, the attribute reads and the strings one branch really has."""
    calls: set[str] = set()
    reads: set[str] = set()
    strings: set[str] = set()
    for node in walk(body):
        if node.type == "string":
            text = source[node.start_byte : node.end_byte].decode("utf-8", "replace")
            strings.add(text.strip("\"'"))
        if node.type != "call_expression":
            continue
        callee = node.child_by_field_name("function")
        arguments = node.child_by_field_name("arguments")
        if callee is None:
            continue
        name = source[callee.start_byte : callee.end_byte].decode("utf-8", "replace")
        tail = name.rsplit(".", 1)[-1]
        if tail.startswith("_customBlock_"):
            calls.add(tail.removeprefix("_customBlock_"))
        elif tail == "getGameAttribute" and arguments is not None:
            first = arguments.named_children[0] if arguments.named_children else None
            if first is not None and first.type == "string":
                reads.add(
                    source[first.start_byte : first.end_byte]
                    .decode("utf-8", "replace")
                    .strip("\"'")
                )
    return calls, reads, strings


def main() -> int:
    source = load_bundle().data
    decipherer = Decipherer("1.20b", source)
    lost: dict[str, collections.Counter[str]] = collections.defaultdict(
        collections.Counter
    )
    examples: dict[str, list[str]] = collections.defaultdict(list)
    checked = 0
    for function, _count in decipherer.names():
        for branch in decipherer.keys(function):
            rendered = decipherer.decipher(function, branch.key).formula
            checked += 1
            calls, reads, strings = wanted(branch.body, source)
            for label, tokens in (
                ("a bonus function the rule calls", calls - REMOVED),
                ("a read of the save or a shipped table", reads),
                ("a string the game keys on", strings),
            ):
                for token in tokens:
                    if token in REMOVED or _shown(token, rendered):
                        continue
                    lost[label][token] += 1
                    if len(examples[label]) < 8:
                        examples[label].append(f"{function}.{branch.key}: {token!r}")
    print(f"{checked} rules compared against the bundle's own bytes")
    for label in (
        "a bonus function the rule calls",
        "a read of the save or a shipped table",
        "a string the game keys on",
    ):
        counter = lost[label]
        print(f"  {sum(counter.values()):5}  {label} missing from the page")
        for one in examples[label][:5]:
            print(f"           {one}")
        if counter:
            print(f"           most often: {counter.most_common(4)}")
    return 0


def _shown(token: str, rendered: str) -> bool:
    """Whether the page shows this token, under whatever name it shows it."""
    if token in rendered:
        return True
    # A call the project deliberately shortens --  is shown as
    #  -- is shown, under the name the page uses for it.
    shortened = RENAME.get(token)
    if shortened is not None and shortened in rendered:
        return True
    # A call this project deliberately shortens -- `GetTalentNumber` is shown as
    # `Talent` -- is shown, under the name the page uses for it.
    shortened = RENAME.get(token)
    if shortened is not None and shortened in rendered:
        return True
    prefix = RENAMED.get(token)
    return prefix is not None and prefix in rendered


if __name__ == "__main__":
    raise SystemExit(main())
