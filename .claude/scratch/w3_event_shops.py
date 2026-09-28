"""Each edition's event shop, from the build it shipped in (read only).

The lineup literal names indexes into `NinjaInfo[39]` (pairs of text and
price); the prices are that build's. Reads OUT/editions.json.

Usage: python w3_event_shops.py OUT
"""
import json
import sys
from pathlib import Path

ed = json.loads(Path(sys.argv[1], "editions.json").read_text(encoding="utf-8"))
prev = None
for label, b in ed.items():
    key = (tuple(b["lineup"]), tuple(b["shop"] or ()))
    if key == prev:
        continue
    prev = key
    shop = b["shop"]
    print(f"== {label}  lineup {b['lineup']}")
    for n, i in enumerate(b["lineup"][0].split() if b["lineup"] else []):
        i = int(i)
        text, price = shop[2 * i], shop[2 * i + 1]
        name, _, desc = text.partition("_@_")
        print(f"   page {n // 4} [{i}] {name.replace('_', ' ')} | {price} | {desc.replace('_', ' ')}")
