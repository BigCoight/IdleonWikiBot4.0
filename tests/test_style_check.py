"""A stylesheet's breakpoint other than 850 px, and a colour outside a var(), are reported."""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.wiki import style_check


def test_a_breakpoint_and_a_loose_colour_are_reported(tmp_path: Path) -> None:
    (tmp_path / "Template_X_styles.css").write_text(
        "a { color: var(--note, #1f9fb0); }\n"
        "b { color: #d9534f; } /* #fff in a note */\n"
        "@media screen and (max-width: 850px) { c { color: var(--base-2, #202020); } }\n"
        "@media screen and (max-width: 720px) { d { color: red; } }\n",
        encoding="utf-8",
    )
    assert style_check.problems(tmp_path) == [
        "Template_X_styles.css:2: colour #d9534f outside a var()",
        "Template_X_styles.css:4: breakpoint 720px, not 850px",
    ]
