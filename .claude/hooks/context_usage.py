"""Tell the model how much of its context window it is using.

A hook (UserPromptSubmit and PostToolUse) reads the session's transcript, takes
the token counts of the most recent API response and returns them as
``additionalContext``. The figure is the one the status line shows:
``input + cache_creation + cache_read`` over the window, output excluded.

It speaks on every prompt, then after a tool only when the use reaches a new
step (each 10 %, each 5 % from 40 %), so a long run of tools stays quiet.

The window is 1,000,000 tokens (every model these sessions run has gone past
200k); ``CLAUDE_CONTEXT_WINDOW`` overrides it. Fields are read with patterns,
not a JSON decode, so every value keeps its type.
"""

from __future__ import annotations

import json
import os
import re
import tempfile
from pathlib import Path

WINDOW = int(os.environ.get("CLAUDE_CONTEXT_WINDOW", "1000000"))
STOP_AT = 50
TAIL_BYTES = 4_000_000
COUNTS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")


def text_field(source: str, key: str) -> str:
    """A string field of a JSON object, read without decoding the whole object."""
    found = re.search(rf'"{key}"\s*:\s*"((?:[^"\\]|\\.)*)"', source)
    return found.expand(r"\1").encode().decode("unicode_escape") if found else ""


def count_field(source: str, key: str) -> int:
    """The first whole-number field of that name in ``source``, or 0."""
    found = re.search(rf'"{key}"\s*:\s*(\d+)', source)
    return int(found.expand(r"\1")) if found else 0


def used_tokens(transcript: Path) -> int | None:
    """Context tokens of the last real API response in the transcript."""
    with transcript.open("rb") as handle:
        handle.seek(0, os.SEEK_END)
        handle.seek(max(0, handle.tell() - TAIL_BYTES))
        lines = handle.read().decode("utf-8", errors="replace").splitlines()
    for line in reversed(lines):
        usage = line.find('"usage"')
        if usage < 0 or '"type":"assistant"' not in line or "<synthetic>" in line:
            continue
        return sum(count_field(line[usage:], key) for key in COUNTS)
    return None


def step(percent: float) -> int:
    """The reporting step a percentage falls in."""
    return int(percent // 5) * 5 if percent >= 40 else int(percent // 10) * 10


def main() -> None:
    with open(0, encoding="utf-8", closefd=False) as stdin:
        given = stdin.read()
    event = text_field(given, "hook_event_name")
    transcript = Path(text_field(given, "transcript_path") or "-")
    if not transcript.is_file():
        return
    tokens = used_tokens(transcript)
    if tokens is None:
        return
    percent = 100 * tokens / WINDOW
    seen = Path(tempfile.gettempdir()) / f"claude-context-{text_field(given, 'session_id') or 'none'}"
    last = int(seen.read_text()) if seen.is_file() else -1
    now = step(percent)
    if event != "UserPromptSubmit" and now == last:
        return
    seen.write_text(str(now))
    text = (f"Context used: {percent:.0f}% ({tokens // 1000}k of {WINDOW // 1000}k tokens), "
            f"measured from the last API response. Tasks stop at {STOP_AT}%.")
    answer: dict[str, dict[str, str]] = {"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}
    print(json.dumps(answer))


if __name__ == "__main__":
    main()
