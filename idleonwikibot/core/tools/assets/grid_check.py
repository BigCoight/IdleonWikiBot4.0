"""Look at each sprite sheet and type its grid, instead of editing TOML by hand.

The one thing about a sprite sheet the game does not ship is how it divides into
frames, so somebody has to look. `sprites/audit.py` says which cuts it is unsure
about and `overrides/sprites/sprite_grids.toml` is where the answers go, but filling that
in means finding a picture, counting, and then finding the right block in a file
of seventy-six -- three chances to put the right number in the wrong place.

This shows the sheet with the grid drawn on it. Type ``6x5``, watch the lines
move, and press Enter; the entry is written for you. Nothing is inferred and
nothing is guessed: the number that gets written is the one that was typed over
a picture of the thing it describes, which is what
``overrides/sprites/sprite_grids.toml`` asks for and cannot check.

    python -m idleonwikibot.core.tools.assets.grid_check --version 1.20a

Keys: **Enter** accepts, **Tab**/**s** skips, **Backspace** goes back, **Esc**
leaves. Skipping is not a refusal -- the stub stays blank and the sheet comes
round again next time.

Refusing a grid rather than taking it is deliberate. A grid that does not divide
the sheet exactly, or that cannot hold the frame count, produces a monster
sliced down the middle, and that looks like a real animation until somebody
opens it.
"""

from __future__ import annotations

import argparse
import io
import re
import tkinter as tk
from dataclasses import dataclass
from pathlib import Path
from tkinter import font as tkfont
from typing import Any

from PIL import Image, ImageDraw, ImageTk

from idleonwikibot import paths
from idleonwikibot.core.sprites.audit import choose
from idleonwikibot.core.sprites.grid import candidates
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.images import Pictures, picture_source
from idleonwikibot.core.store.sprites.find import Sheet, sheets
from idleonwikibot.repos._core.overrides import path_of

#: The file the answers go into.
GRIDS = path_of("sprite_grids")

#: ``6x5``, ``6 x 5``, ``6,5``. Typing is the input method, so the parse is
#: forgiving about everything except the two numbers.
TYPED = re.compile(r"^\s*(\d+)\s*[x,\s]\s*(\d+)\s*$", re.IGNORECASE)

#: How large the sheet may be drawn. Sheets run to 900px and a window taller
#: than the screen cannot be answered.
MAX_WIDTH, MAX_HEIGHT = 900, 620

LINE = "#e2483d"
PAST_LAST = "#2b6cb0"


@dataclass
class Job:
    """One sheet to look at."""

    sheet: Sheet
    picture: Image.Image
    suggested: tuple[int, int] | None
    options: list[tuple[int, int]]
    name: str

    @property
    def stem(self) -> str:
        return Path(self.sheet.path).stem


def blank_stubs(text: str) -> list[str]:
    """The sheet stems whose entry is still ``0 x 0``, in the file's own order.

    The file is read as text rather than through the loader because the order is
    the point: it is worst-first, so working down it is working down the doubt,
    and a mapping would lose that.
    """
    found = []
    for block in text.split("[[grid]]")[1:]:
        stem = re.search(r'sheet\s*=\s*"([^"]+)"', block)
        columns = re.search(r"columns\s*=\s*(\d+)", block)
        rows = re.search(r"rows\s*=\s*(\d+)", block)
        if stem and columns and rows and int(columns.group(1)) == int(rows.group(1)) == 0:
            found.append(stem.group(1))
    return found


def fill_in(text: str, stem: str, columns: int, rows: int, note: str) -> str:
    """Write one answer into the file, leaving everything else alone.

    Edited as text so the comments above each entry survive -- they carry what
    the detector thought and why it was unsure, which is the context for
    anybody re-reading the decision later. A parse-and-rewrite would drop all of
    it.

    Raises:
        KeyError: If no entry names this sheet. Better than appending a second
            one and leaving the file with two answers for one picture.
    """
    parts = text.split("[[grid]]")
    for index, block in enumerate(parts[1:], start=1):
        if re.search(rf'sheet\s*=\s*"{re.escape(stem)}"', block) is None:
            continue
        block = re.sub(r"columns\s*=\s*\d+", f"columns = {columns}", block, count=1)
        block = re.sub(r"rows\s*=\s*\d+", f"rows = {rows}", block, count=1)
        block = re.sub(
            r'note\s*=\s*"[^"]*"', f'note = "{note}"', block, count=1
        )
        parts[index] = block
        return "[[grid]]".join(parts)
    raise KeyError(f"No entry in {GRIDS.name} names {stem!r}.")


def divides(picture: Image.Image, frames: int, columns: int, rows: int) -> str:
    """Why this grid cannot be used, or ``""`` where it can.

    The same three checks the override file is held to at the point of use, said
    in time to stop somebody typing the number rather than after the animation
    is written.
    """
    width, height = picture.size
    if columns < 1 or rows < 1:
        return "a grid needs at least one column and one row"
    if width % columns:
        return f"{columns} columns do not divide {width} pixels evenly"
    if height % rows:
        return f"{rows} rows do not divide {height} pixels evenly"
    if columns * rows < frames:
        return f"{columns}x{rows} is {columns * rows} cells and the animation has {frames}"
    return ""


def overlay(picture: Image.Image, frames: int, columns: int, rows: int) -> Image.Image:
    """The sheet with the grid drawn on it, scaled to fit the window.

    Cells past the last frame are drawn in a second colour. Those are the ones
    that have to be empty for the grid to be right, so showing which they are
    turns the check into looking rather than counting.
    """
    shown = picture.copy().convert("RGBA")
    width, height = shown.size
    if columns >= 1 and rows >= 1 and not (width % columns or height % rows):
        cell = (width // columns, height // rows)
        draw = ImageDraw.Draw(shown)
        for index in range(columns * rows):
            row, column = divmod(index, columns)
            box = (
                column * cell[0],
                row * cell[1],
                (column + 1) * cell[0] - 1,
                (row + 1) * cell[1] - 1,
            )
            draw.rectangle(box, outline=PAST_LAST if index >= frames else LINE)
    scale = min(MAX_WIDTH / shown.width, MAX_HEIGHT / shown.height, 1.0)
    if scale < 1.0:
        shown = shown.resize(
            (max(1, int(shown.width * scale)), max(1, int(shown.height * scale))),
            Image.Resampling.NEAREST,
        )
    return shown


def gather(version: str, archive_root: Path | None, every: bool) -> list[Job]:
    """The sheets to look at, in the order the override file lists them."""
    archive = Archive(archive_root) if archive_root else Archive()
    captured = archive.by_label(version)
    source = picture_source(
        Pictures(archive, ImageCache()), captured.entry, captured.read(Artefact.ASSETS)
    )
    wanted = None if every else set(blank_stubs(GRIDS.read_text(encoding="utf-8")))
    order = blank_stubs(GRIDS.read_text(encoding="utf-8"))
    jobs: list[Job] = []
    for sheet in sheets(captured):
        stem = Path(sheet.path).stem
        if wanted is not None and stem not in wanted:
            continue
        picture = Image.open(io.BytesIO(source.read(sheet.path))).convert("RGBA")
        found = choose(picture, sheet.frames, sheet.height_of_monster)
        jobs.append(
            Job(
                sheet=sheet,
                picture=picture,
                suggested=(found.columns, found.rows) if found else None,
                options=[(g.columns, g.rows) for g in candidates(picture, sheet.frames)],
                name=sheet.display_name or sheet.monster,
            )
        )
    rank = {stem: index for index, stem in enumerate(order)}
    jobs.sort(key=lambda job: rank.get(job.stem, len(rank)))
    return jobs


class Review:
    """The window: a sheet, a grid drawn on it, and a box to type the grid in."""

    def __init__(self, jobs: list[Job], grids: Path) -> None:
        self.jobs = jobs
        self.grids = grids
        self.at = 0
        self.answered = 0
        self.root = tk.Tk()
        self.root.title("sprite grids")
        bold = tkfont.nametofont("TkDefaultFont").copy()
        bold.configure(weight="bold", size=11)
        self.heading = tk.Label(self.root, font=bold, anchor="w", justify="left")
        self.heading.pack(fill="x", padx=12, pady=(10, 0))
        self.detail = tk.Label(self.root, anchor="w", justify="left", fg="#555555")
        self.detail.pack(fill="x", padx=12, pady=(2, 8))
        self.canvas = tk.Label(self.root)
        self.canvas.pack(padx=12)
        row = tk.Frame(self.root)
        row.pack(fill="x", padx=12, pady=10)
        tk.Label(row, text="columns x rows:").pack(side="left")
        self.entry = tk.Entry(row, width=10, font=bold)
        self.entry.pack(side="left", padx=(6, 12))
        self.status = tk.Label(row, anchor="w", justify="left")
        self.status.pack(side="left", fill="x", expand=True)
        self.entry.bind("<KeyRelease>", lambda _e: self.draw())
        self.root.bind("<Return>", lambda _e: self.accept())
        self.root.bind("<Escape>", lambda _e: self.root.destroy())
        self.root.bind("<Tab>", lambda _e: self.skip())
        self.root.bind("<BackSpace>", self.back)
        self.show()

    # -- the current sheet ------------------------------------------------
    @property
    def job(self) -> Job:
        return self.jobs[self.at]

    def typed(self) -> tuple[int, int] | None:
        match = TYPED.match(self.entry.get())
        return (int(match.group(1)), int(match.group(2))) if match else None

    def show(self) -> None:
        if self.at >= len(self.jobs):
            self.root.destroy()
            return
        job = self.job
        width, height = job.picture.size
        self.heading.config(
            text=f"{job.name}   ({self.at + 1} of {len(self.jobs)})"
        )
        others = [f"{c}x{r}" for c, r in job.options if (c, r) != job.suggested]
        self.detail.config(
            text=(
                f"{job.stem}  ·  {width}x{height}  ·  {job.sheet.frames} frames  ·  "
                f"key {job.sheet.monster}\n"
                + (
                    f"the detector chose {job.suggested[0]}x{job.suggested[1]}"
                    if job.suggested
                    else "the detector found no grid"
                )
                + (f"; {', '.join(others)} would also divide it" if others else "")
            )
        )
        self.entry.delete(0, "end")
        if job.suggested:
            self.entry.insert(0, f"{job.suggested[0]}x{job.suggested[1]}")
        self.entry.focus_set()
        self.entry.selection_range(0, "end")
        self.draw()

    def draw(self) -> None:
        job = self.job
        grid = self.typed()
        columns, rows = grid if grid else (0, 0)
        shown = overlay(job.picture, job.sheet.frames, columns, rows)
        self.photo = ImageTk.PhotoImage(shown)
        self.canvas.config(image=self.photo)
        if grid is None:
            self.status.config(text="type it as 6x5", fg="#555555")
            return
        wrong = divides(job.picture, job.sheet.frames, columns, rows)
        self.status.config(
            text=wrong or "Enter to write it down", fg="#b03030" if wrong else "#2f7a3f"
        )

    # -- what the keys do -------------------------------------------------
    def accept(self) -> None:
        job, grid = self.job, self.typed()
        if grid is None:
            return
        columns, rows = grid
        if divides(job.picture, job.sheet.frames, columns, rows):
            return
        agrees = job.suggested == grid
        note = (
            "counted off the sheet in grid-check; "
            + ("the detector agreed" if agrees else "the detector had it wrong")
        )
        text = self.grids.read_text(encoding="utf-8")
        self.grids.write_text(
            fill_in(text, job.stem, columns, rows, note), encoding="utf-8"
        )
        self.answered += 1
        self.at += 1
        self.show()

    def skip(self) -> str:
        self.at += 1
        self.show()
        return "break"

    def back(self, _event: Any = None) -> str:
        if self.entry.get():
            return ""
        self.at = max(0, self.at - 1)
        self.show()
        return "break"

    def run(self) -> None:
        self.root.mainloop()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20a", help="A captured label.")
    parser.add_argument("--archive-root", type=Path, default=paths.ARCHIVE_ROOT)
    parser.add_argument(
        "--all",
        action="store_true",
        help="Every sheet, not only the ones still waiting for an answer.",
    )
    args = parser.parse_args(argv)

    if not GRIDS.is_file():
        print(f"no {GRIDS}")
        return 1
    jobs = gather(args.version, args.archive_root, args.all)
    if not jobs:
        print("nothing waiting -- every stub is filled in")
        return 0
    print(f"{len(jobs):,} sheets to look at. Enter accepts, Tab skips, Esc leaves.")
    review = Review(jobs, GRIDS)
    review.run()
    print(f"{review.answered:,} written to {GRIDS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
