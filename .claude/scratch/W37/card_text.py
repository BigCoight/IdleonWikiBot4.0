"""Each card's name, Max Level and foot text from a saved render. Reads only.

    python .claude/scratch/W37/card_text.py renders/<file>.html
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path


def plain(text: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()


def main(path: str) -> int:
    page = Path(path).read_text(encoding="utf-8")
    for card in re.split(r'<div class="gt-item', page)[1:]:
        name = re.search(r'gt-name">(.*?)</span>', card)
        top = re.search(r'Max Level</span><span class="gt-value">(.*?)</span></span>', card)
        foot = re.search(r'gt-costs">(.*)$', card, re.S)
        print(f"{plain(name.group(1)) if name else '?':24} max={plain(top.group(1)) if top else '-':6} | "
              f"{plain(foot.group(1))[:260] if foot else ''}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
