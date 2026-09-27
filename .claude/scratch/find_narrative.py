"""Flag documentation lines that tell a story instead of stating a rule."""
from __future__ import annotations
import pathlib, re, sys

SIGNALS = [
    r"\*\*",                       # bolded claim in Lua
    r"[Mm]easured", r"[Cc]hecked", r"[Cc]ounted",
    r"across the wiki", r"on this wiki", r"of the \d",
    r"not guessed", r"not chosen", r"not invented", r"rather than invented",
    r"on purpose", r"[Ii]t has to be", r"\bwould\b",
    r"\b\d{1,3},\d{3}\b",          # 2,461
    r"\b\d+ of \d+\b",             # 48 of 48
    r"\ball \d+\b", r"\bevery one of the \d+",
    r"used to\b", r"\bin 20\d\d\b", r"\btoday\b",
    r"\bnobody\b", r"\banybody\b", r"\bsomebody\b",
    r"is noise", r"\bnoise\b",
    r"which is not it", r"identifies nothing", r"says nothing",
    r"\bwe \b", r"\bour\b", r"\bours\b", r"\btheirs\b",
]
PATTERN = re.compile("|".join(SIGNALS))

def doc_lines(path: pathlib.Path):
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".lua":
        for n, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("--"):
                yield n, line
    else:
        for block in re.finditer(r"<noinclude>(.*?)</noinclude>", text, re.S):
            start = text[: block.start(1)].count("\n") + 1
            for i, line in enumerate(block.group(1).splitlines()):
                yield start + i, line

total = 0
for path in sorted(pathlib.Path("wiki").iterdir()):
    if path.suffix not in (".lua", ".wiki"):
        continue
    hits = [(n, line.strip()) for n, line in doc_lines(path) if PATTERN.search(line)]
    if hits:
        total += len(hits)
        print(f"\n### {path.name}  ({len(hits)})")
        for n, line in hits:
            print(f"  {n}: {line}")
print(f"\nTOTAL {total}")
