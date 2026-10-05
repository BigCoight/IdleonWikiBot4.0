"""A small Lua scanner: comments blanked, string contents masked, function
spans by block keywords, and balanced-brace reads. Enough to find each
T.draw call, its spec, its columns and the cells its rows carry."""
from __future__ import annotations

import re
from dataclasses import dataclass, field


def lex(src: str) -> tuple[str, str]:
    """(code, mask): code has comments blanked; mask also blanks string bodies.

    Both keep every character's position and every newline."""
    code, mask = list(src), list(src)
    i, n = 0, len(src)

    def blank(a: int, b: int, both: bool) -> None:
        for k in range(a, b):
            if src[k] != "\n":
                mask[k] = " "
                if both:
                    code[k] = " "

    def long_close(at: int) -> tuple[int, int] | None:
        m = re.match(r"\[(=*)\[", src[at:])
        if not m:
            return None
        close = "]" + m.group(1) + "]"
        end = src.find(close, at + len(m.group(0)))
        end = n if end < 0 else end + len(close)
        return len(m.group(0)), end

    while i < n:
        c = src[i]
        if src.startswith("--", i):
            lc = long_close(i + 2)
            if lc:
                blank(i, lc[1], True)
                i = lc[1]
            else:
                j = src.find("\n", i)
                j = n if j < 0 else j
                blank(i, j, True)
                i = j
        elif c in "'\"":
            j = i + 1
            while j < n and src[j] != c:
                j += 2 if src[j] == "\\" else 1
            blank(i + 1, j, False)
            i = j + 1
        elif c == "[" and re.match(r"\[=*\[", src[i:]):
            lc = long_close(i)
            assert lc
            blank(i + lc[0], lc[1] - lc[0], False)
            i = lc[1]
        else:
            i += 1
    return "".join(code), "".join(mask)


WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
OPEN = {"function", "if", "do", "repeat"}
CLOSE = {"end", "until"}


@dataclass
class Func:
    name: str
    start: int
    end: int
    local: bool
    calls: set[str] = field(default_factory=set)


def functions(mask: str) -> list[Func]:
    """Every function definition, with its span (start of `function` to its `end`)."""
    found: list[Func] = []
    stack: list[tuple[str, int, int | None]] = []  # (keyword, pos, func index)
    for m in WORD.finditer(mask):
        w = m.group(0)
        prev = mask[m.start() - 1] if m.start() else " "
        if prev == ".":
            continue  # a field (one.end) is not a keyword
        if w in OPEN:
            idx = None
            if w == "function":
                before = mask[max(0, m.start() - 80):m.start()]
                after = mask[m.end():m.end() + 80]
                named = re.match(r"\s*([A-Za-z_][\w.:]*)\s*\(", after)
                assigned = re.search(r"([A-Za-z_][\w.\[\]'\"]*)\s*=\s*$", before)
                local = bool(re.search(r"local\s+$", before))
                if named:
                    name = named.group(1)
                elif assigned:
                    name = assigned.group(1)
                    local = bool(re.search(r"local\s+" + re.escape(name) + r"\s*=\s*$", before))
                else:
                    name = "<anon>"
                found.append(Func(name, m.start(), -1, local))
                idx = len(found) - 1
            stack.append((w, m.start(), idx))
        elif w in CLOSE:
            if stack:
                _, _, idx = stack.pop()
                if idx is not None:
                    found[idx].end = m.end()
    return found


def balanced(mask: str, at: int) -> int:
    """The index just after the bracket closing the one at `at`."""
    pairs = {"{": "}", "(": ")", "[": "]"}
    depth = 0
    for k in range(at, len(mask)):
        ch = mask[k]
        if ch in pairs:
            depth += 1
        elif ch in ")}]":
            depth -= 1
            if depth == 0:
                return k + 1
    return len(mask)


def fields(code: str, mask: str, start: int, end: int) -> list[tuple[str | None, str, int]]:
    """Top-level entries of the table constructor spanning [start, end):
    (key or None, expression text, position)."""
    out: list[tuple[str | None, str, int]] = []
    depth, item = 0, start + 1
    k = start + 1
    while k < end - 1:
        ch = mask[k]
        if ch in "{([":
            k = balanced(mask, k)
            continue
        if ch in ",;" and depth == 0:
            out.append(_entry(code, item, k))
            item = k + 1
        k += 1
    tail = code[item:end - 1]
    if tail.strip():
        out.append(_entry(code, item, end - 1))
    return out


def _entry(code: str, a: int, b: int) -> tuple[str | None, str, int]:
    text = code[a:b]
    m = re.match(r"\s*(?:([A-Za-z_]\w*)|\[\s*(['\"])(.*?)\2\s*\])\s*=(?!=)", text)
    if m:
        key = m.group(1) or m.group(3)
        return key, text[m.end():].strip(), a + m.end()
    m = re.match(r"\s*\[([^\]]*)\]\s*=(?!=)", text)
    if m:
        return "[" + m.group(1).strip() + "]", text[m.end():].strip(), a + m.end()
    return None, text.strip(), a
