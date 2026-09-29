"""The Coral Reef's fish and coral pictures from the game's files, named as the wiki files they become.

The cages draw fish ``i`` as animation ``Fishie<i>`` of the actor type that holds
those animations; the reef draws coral ``i``, the one fish ``i`` unlocks, as
``"Reef" + Number2Letter[i + 26] + "1.png"``. Written
as ``Coral Reef Fish <i+1>.gif`` and ``Coral Reef Coral <i+1>.png``, with a zip for
upload.

    python .claude/scratch/coral_pictures.py VERSION OUT_DIR
"""

from __future__ import annotations

import io
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.cli.resolve import resolve  # noqa: E402
from idleonwikibot.core.extract.locate import parse  # noqa: E402
from idleonwikibot.core.extract.manifest import read_manifest  # noqa: E402
from idleonwikibot.core.extract.mbs_resources import read_catalogue  # noqa: E402
from idleonwikibot.core.extract.mbs_types import read_typedefs  # noqa: E402
from idleonwikibot.core.extract.pak import Pak  # noqa: E402
from idleonwikibot.core.sprites.animate import framed, upscaled  # noqa: E402
from idleonwikibot.core.sprites.grid import Grid  # noqa: E402
from idleonwikibot.core.sprites.transparent_gif import save_transparent_gif  # noqa: E402
from idleonwikibot.core.store.archive import Archive  # noqa: E402
from idleonwikibot.core.store.blobs import ImageCache  # noqa: E402
from idleonwikibot.core.store.entry import Artefact  # noqa: E402
from idleonwikibot.core.store.images import Pictures, picture_source  # noqa: E402

FISH = re.compile(r"^Fishie(\d+)$")


def main() -> None:
    label, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    archive = Archive(ROOT / "archive")
    version, _resolved = resolve(archive, label)
    assert version is not None, f"{label} is not an archived capture"
    entry = version.entry
    source = archive.read_bundle(entry.sha256)
    pak = Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label)
    pictures = Pictures(archive, ImageCache(), pak, read_manifest(source))
    read = picture_source(pictures, entry, version.read(Artefact.ASSETS)).read
    assets = read_manifest(source)
    resources = next(one for one in assets if one.id == "assets/data/resources.mbs")
    catalogue = read_catalogue(pak.read(resources), read_typedefs(parse(source)))
    written = []
    for sprite in catalogue.sprites.values():
        for animation in sprite.animations:
            match = FISH.match(animation.name)
            if not match:
                continue
            sheet = Image.open(io.BytesIO(read(f"assets/graphics/1x/sprite-{sprite.id}-{animation.id}.png"))).convert("RGBA")
            frames = upscaled(framed([sheet.crop(box) for box in Grid(animation.across, animation.down).boxes(
                sheet.size, animation.frames)]))
            durations = (list(animation.durations) + [100] * animation.frames)[: animation.frames]
            name = f"Coral Reef Fish {int(match.group(1)) + 1}.gif"
            save_transparent_gif(frames, durations, out / name)
            written.append(name)
    # The reef draws coral i as "Reef" + Number2Letter[i + 26] + "1.png" (lit).
    import json
    attributes = json.loads((ROOT / "generated" / "sections" / label / "_gameattributes.json").read_text(encoding="utf-8"))
    letters = next(one["starts"] for one in attributes if one["key"] == "Number2Letter")
    for index in range(len(letters) - 26):
        try:
            data = read(f"assets/data/Reef{letters[index + 26]}1.png")
        except (KeyError, FileNotFoundError, OSError, StopIteration):
            break
        image = Image.open(io.BytesIO(data)).convert("RGBA")
        name = f"Coral Reef Coral {index + 1}.png"
        upscaled([image])[0].save(out / name)
        written.append(name)
    with zipfile.ZipFile(out / "coral-reef-pictures.zip", "w") as bundle:
        for name in sorted(written):
            bundle.write(out / name, name)
    print("\n".join(sorted(written)))


if __name__ == "__main__":
    main()
