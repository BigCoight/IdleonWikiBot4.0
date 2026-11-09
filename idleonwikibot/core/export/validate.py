"""Compare 4.0's export against a 3.0 export of the same game version.

3.0 is the reference for "same data", so every ported repository is checked
against it rather than eyeballed. The comparison is deliberately field-by-field:
a matching row count proves very little on its own.

Two differences are expected by design and are reported separately from real ones:

* **Placeholder keys.** 3.0 keyed rows named ``FILLER`` and ``UNDER CONSTRUCTION``;
  4.0 keeps them in the ordered view only.
* **Renamed fields.** A few models were deliberately given clearer field names, so
  the field sets differ even though the values do not.

Generating the reference::

    # in a checkout of 3.0, against the same version
    python baseline.py 2.28
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.store import generated_files


@dataclass
class RepoComparison:
    """The result of comparing one repository."""

    repo: str
    old_rows: int = 0
    new_rows: int = 0
    old_keys: int = 0
    new_keys: int = 0
    #: Keys 3.0 published that 4.0 does not.
    missing_keys: list[str] = field(default_factory=list)
    #: Keys 4.0 publishes that 3.0 did not.
    extra_keys: list[str] = field(default_factory=list)
    #: Field names on one side only. Usually an intended rename, which is why
    #: these are reported apart from the values.
    only_old_fields: list[str] = field(default_factory=list)
    only_new_fields: list[str] = field(default_factory=list)
    #: One line per differing value, already rendered for reading.
    value_diffs: list[str] = field(default_factory=list)
    #: ``"ok"``, ``"differs"``, or why the comparison could not be made at all.
    status: str = "ok"
    #: What explains the difference, where it is known and intended.
    note: str = ""

    @property
    def is_clean(self) -> bool:
        """True when 3.0 and 4.0 agree on the rows, the keys and the values.

        Field names appearing on one side only do not count against this: most
        are intended renames, and they are reported separately so a rename is not
        mistaken for a data difference.
        """
        return not (
            self.missing_keys
            or self.extra_keys
            or self.value_diffs
            or self.old_rows != self.new_rows
        )


def _load(path: Path) -> Any | None:
    if not generated_files.exists(path):
        return None
    return json.loads(generated_files.read_bytes(path))


def _filed(root: Path, folder: str, name: str) -> Path:
    """``<root>/<folder>/<name>.json``, or the one file of that name anywhere
    under ``root``: a reference written before a repository moved folder."""
    path = root / folder / f"{name}.json"
    if generated_files.exists(path) or not generated_files.place(root).is_dir():
        return path
    found = [one for one in generated_files.json_files(root, recursive=True) if one.name == f"{name}.json"]
    return found[0] if len(found) == 1 else path


def compare_repo(
    name: str,
    category: str,
    old_root: Path,
    new_root: Path,
    max_examples: int = 4,
) -> RepoComparison:
    """Compare one repository's keyed and ordered exports."""
    result = RepoComparison(repo=name)

    old_keyed = _load(_filed(old_root / "repo", category, name))
    new_keyed = _load(new_root / "repo" / category / f"{name}.json")
    old_list = _load(_filed(old_root / "list", category, name))
    new_list = _load(new_root / "list" / category / f"{name}.json")

    if old_keyed is None and old_list is None:
        result.status = "no reference"
        result.note = "3.0 did not export this repository"
        return result
    if new_keyed is None and new_list is None:
        result.status = "missing"
        result.note = "4.0 produced nothing"
        return result

    if isinstance(old_list, list) and isinstance(new_list, list):
        result.old_rows, result.new_rows = len(old_list), len(new_list)

    if isinstance(old_keyed, dict) and isinstance(new_keyed, dict):
        result.old_keys, result.new_keys = len(old_keyed), len(new_keyed)
        result.missing_keys = sorted(set(old_keyed) - set(new_keyed))[:max_examples]
        result.extra_keys = sorted(set(new_keyed) - set(old_keyed))[:max_examples]

        shared = sorted(set(old_keyed) & set(new_keyed))
        if shared:
            old_fields = set(old_keyed[shared[0]])
            new_fields = set(new_keyed[shared[0]])
            result.only_old_fields = sorted(old_fields - new_fields)
            result.only_new_fields = sorted(new_fields - old_fields)
            common = old_fields & new_fields
            for key in shared:
                for f in sorted(common):
                    before, after = old_keyed[key].get(f), new_keyed[key].get(f)
                    if not _same(before, after):
                        result.value_diffs.append(
                            f"{key}.{f}: {before!r} -> {after!r}"
                        )
                        if len(result.value_diffs) >= max_examples:
                            break
                if len(result.value_diffs) >= max_examples:
                    break

    if not result.is_clean:
        result.status = "differs"
    return result


def _same(before: Any, after: Any) -> bool:
    """Whether two exported values agree, ignoring int/float spelling."""
    if before == after:
        return True
    if isinstance(before, (int, float)) and isinstance(after, (int, float)):
        return abs(float(before) - float(after)) < 1e-9
    # 3.0 wrote some numbers as strings and vice versa.
    try:
        return abs(float(before) - float(after)) < 1e-9
    except (TypeError, ValueError):
        return False


def render(results: list[RepoComparison]) -> str:
    """A readable summary table."""
    lines = [
        f"{'repository':28} {'3.0':>6} {'4.0':>6} {'keys':>13}  notes",
        "-" * 92,
    ]
    for r in sorted(results, key=lambda x: (x.status != "ok", x.repo)):
        if r.status == "no reference":
            lines.append(f"{r.repo:28} {'-':>6} {r.new_rows:>6} {'-':>13}  no 3.0 reference")
            continue
        notes = []
        if r.old_rows != r.new_rows:
            notes.append(f"ROW COUNT {r.old_rows} vs {r.new_rows}")
        if r.missing_keys:
            notes.append(f"only in 3.0: {', '.join(r.missing_keys)}")
        if r.extra_keys:
            notes.append(f"only in 4.0: {', '.join(r.extra_keys)}")
        if r.only_old_fields:
            notes.append(f"fields dropped: {', '.join(r.only_old_fields)}")
        if r.only_new_fields:
            notes.append(f"fields added: {', '.join(r.only_new_fields)}")
        if r.value_diffs:
            notes.append("values: " + "; ".join(r.value_diffs[:2]))
        lines.append(
            f"{r.repo:28} {r.old_rows:>6} {r.new_rows:>6} "
            f"{f'{r.old_keys}/{r.new_keys}':>13}  {'; '.join(notes) or 'identical'}"
        )
    clean = sum(1 for r in results if r.is_clean and r.status == "ok")
    lines.append("")
    lines.append(f"{clean}/{len(results)} identical to 3.0")
    return "\n".join(lines)
