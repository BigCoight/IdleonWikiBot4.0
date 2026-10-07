"""DRAFT: Divinity's two plain tables declared, and the data page they publish.

Run from the worktree root:
    python .claude/scratch/W34/draft/divinity.py <sections-root>
Writes draft/Divinity-data.json."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, ".")
sys.path.insert(0, str(Path(__file__).parent))
from api import Subject, Table, col  # noqa: E402

from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402
from idleonwikibot.repos.world5.divinity_offering_cost_repo import DivinityOfferingCostRepo  # noqa: E402
from idleonwikibot.repos.world5.divinity_style_repo import DivinityStyleRepo  # noqa: E402


class Divinity(Subject):
    """Publishes Module:Divinity/data.json; notes go on Data:Divinity Notes."""

    styles = Table(
        DivinityStyleRepo, key="name", caption="Styles",
        columns=[
            col.picture("Style", file="Divinity Style {name}.png", size=57),
            col.amount("Level Requirement", "level_required", id="level"),
            col.text("Description", "desc", id="text"),
        ],
    )
    offerings = Table(
        DivinityOfferingCostRepo, key="divines_pleased", caption="Sacrifice Costs", collapsible=True,
        columns=[
            col.number("Divines Pleased Before", "divines_pleased", id="pleased"),
            col.spread("costs", heads="odds", head=lambda odds: f"{odds * 100:g}%", kind=col.amount),
        ],
    )


if __name__ == "__main__":
    source = Source.for_version(Version("1.22", Path(sys.argv[1])))
    payload = Divinity.publish(source, "1.22")
    out = Path(__file__).parent / "Divinity-data.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out, len(payload["styles"]), "styles,", len(payload["offerings"]), "offerings")
    print(json.dumps(payload["_tables"], indent=1)[:1500])
    print(json.dumps(payload["styles"][:2], indent=1))
    print(json.dumps(payload["offerings"][:1]))
