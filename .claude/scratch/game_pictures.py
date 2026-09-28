"""Named game pictures (assets/data/<id>.png) written under the wiki file names a module draws, with a zip for upload.

    python .claude/scratch/game_pictures.py VERSION OUT_DIR "PREFIX" ID [ID ...]

Writes ``<PREFIX><ID>.png`` for each id the game ships (or ``<PREFIX><NAME>.png``
for an argument ``ID=NAME``), upscaled as the other exports are, and lists the
ids it does not ship.
"""

from __future__ import annotations

import io
import sys
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.cli.resolve import resolve  # noqa: E402
from idleonwikibot.core.extract.manifest import read_manifest  # noqa: E402
from idleonwikibot.core.extract.pak import Pak  # noqa: E402
from idleonwikibot.core.sprites.animate import upscaled  # noqa: E402
from idleonwikibot.core.store.archive import Archive  # noqa: E402
from idleonwikibot.core.store.blobs import ImageCache  # noqa: E402
from idleonwikibot.core.store.entry import Artefact  # noqa: E402
from idleonwikibot.core.store.images import Pictures, picture_source  # noqa: E402


def main() -> None:
    label, out, prefix, ids = sys.argv[1], Path(sys.argv[2]), sys.argv[3], sys.argv[4:]
    out.mkdir(parents=True, exist_ok=True)
    archive = Archive(ROOT / "archive")
    version, _resolved = resolve(archive, label)
    assert version is not None, f"{label} is not an archived capture"
    entry = version.entry
    source = archive.read_bundle(entry.sha256)
    pak = Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label)
    read = picture_source(Pictures(archive, ImageCache(), pak, read_manifest(source)), entry,
                          version.read(Artefact.ASSETS)).read
    written, missing = [], []
    for argument in ids:
        one, _, called = argument.partition("=")
        try:
            data = read(f"assets/data/{one}.png")
        except (KeyError, FileNotFoundError, OSError):
            missing.append(one)
            continue
        name = f"{prefix}{called or one}.png"
        upscaled([Image.open(io.BytesIO(data)).convert("RGBA")])[0].save(out / name)
        written.append(name)
    with zipfile.ZipFile(out / f"{prefix.strip() or 'pictures'}.zip", "w") as bundle:
        for name in written:
            bundle.write(out / name, name)
    print(f"written {len(written)}; not shipped: {missing}")


if __name__ == "__main__":
    main()
