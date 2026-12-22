"""An animated GIF written once: kept by its frames and timing, and copied when the same ones come again.

Working out a GIF's palette frame by frame takes most of a sprite export, and nearly every animation of a new
build is one the build before it had. A kept GIF is the bytes the writer gave for exactly those pixels and
durations, by this code and this version of Pillow. The folder may be deleted at any time.
"""

from __future__ import annotations

import hashlib
import os
import shutil
from collections.abc import Sequence
from pathlib import Path

import PIL
from PIL.Image import Image

from idleonwikibot.core.sprites import transparent_gif
from idleonwikibot.core.store.fingerprint import digest_file, digest_text, place_kept
from idleonwikibot.paths import CACHE_ROOT

#: Where the GIFs are kept, two characters of the key deep.
KEPT = CACHE_ROOT / "gifs"


def _key(images: Sequence[Image], durations: int | Sequence[int]) -> str:
    whole = hashlib.sha256()
    timing = str(durations) if isinstance(durations, int) else ",".join(map(str, durations))
    whole.update(digest_text(PIL.__version__, digest_file(Path(transparent_gif.__file__)), timing).encode())
    for one in images:
        whole.update(f"|{one.size}|".encode())
        whole.update(one.convert("RGBA").tobytes())
    return whole.hexdigest()


def save_transparent_gif(images: Sequence[Image], durations: int | Sequence[int], save_file: Path) -> None:
    """Write the GIF of these frames, as :func:`transparent_gif.save_transparent_gif` does."""
    key = _key(images, durations)
    held = KEPT / key[:2] / f"{key}.gif"
    if held.is_file():
        shutil.copyfile(held, save_file)
        return
    transparent_gif.save_transparent_gif(images, durations, save_file)
    held.parent.mkdir(parents=True, exist_ok=True)
    partial = held.with_name(f"{key}.{os.getpid()}.part")
    shutil.copyfile(save_file, partial)
    place_kept(partial, held)
