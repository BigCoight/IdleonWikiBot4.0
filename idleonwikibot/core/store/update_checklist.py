"""The update-day checklist of one build, kept beside the build's other update files.

``generated/updates/<label>/checklist.json`` holds what was ticked and when. Only
the steps nothing can measure are stored -- the three publishes, and a step the
maintainer marks by hand. The rest are measured each time the page is drawn (the
archive, ``not_yet_read.json``, the fact histories, ``git status``), so a step
done outside the app reads as done, and one undone reads as undone.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from idleonwikibot.core.store import generated_files
from idleonwikibot.paths import GENERATED_ROOT

#: Where every build's update files go.
UPDATES_ROOT = GENERATED_ROOT / "updates"
CHECKLIST_FILE = "checklist.json"


@dataclass(frozen=True, slots=True)
class Step:
    """One step of an update day."""

    key: str
    title: str
    #: True where the app measures the step rather than storing a tick.
    measured: bool


#: The steps, in the order they are done.
STEPS = (
    Step("captured", "Captured", measured=True),
    Step("tables", "New tables labelled or set aside", measured=True),
    Step("facts", "Facts captured", measured=True),
    Step("changelog", "Changelog published", measured=False),
    Step("subjects", "Subjects published", measured=False),
    Step("images", "Images uploaded", measured=False),
    Step("committed", "Committed", measured=True),
)
KEYS = frozenset(one.key for one in STEPS)


@dataclass
class Checklist:
    """The ticks stored for one build: step key to the time it was ticked."""

    label: str
    ticked: dict[str, str] = field(default_factory=dict)


def path_for(label: str, root: Path = UPDATES_ROOT) -> Path:
    return root / label / CHECKLIST_FILE


def load(label: str, root: Path = UPDATES_ROOT) -> Checklist:
    """The build's stored ticks; none when nothing is stored yet."""
    path = path_for(label, root)
    if not generated_files.exists(path):
        return Checklist(label)
    held = json.loads(generated_files.read_bytes(path))
    return Checklist(label, {str(k): str(v) for k, v in held.get("ticked", {}).items()})


def save(checklist: Checklist, root: Path = UPDATES_ROOT) -> Path:
    path = path_for(checklist.label, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps({"label": checklist.label, "ticked": checklist.ticked}, indent=1)
    path.write_text(text + "\n", encoding="utf-8")
    return path


def mark(label: str, key: str, done: bool, root: Path = UPDATES_ROOT) -> Checklist:
    """Tick or untick one step and store the result.

    Raises:
        KeyError: For a key that is not a step.
    """
    if key not in KEYS:
        raise KeyError(f"{key!r} is not a checklist step; the steps are {sorted(KEYS)}")
    checklist = load(label, root)
    if done:
        checklist.ticked[key] = datetime.now().isoformat(timespec="seconds")
    else:
        checklist.ticked.pop(key, None)
    save(checklist, root)
    return checklist


__all__ = [
    "CHECKLIST_FILE",
    "KEYS",
    "STEPS",
    "UPDATES_ROOT",
    "Checklist",
    "Step",
    "load",
    "mark",
    "path_for",
    "save",
]
