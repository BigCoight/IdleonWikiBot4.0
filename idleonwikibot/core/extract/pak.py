"""The packed asset blob that sits beside the bundle.

``app.asar`` holds the code and a handful of loose files, but almost none of the
game's assets: ``assets/data`` has one image in it. Everything else is packed end
to end into ``distBuild/static/game/lib/default.pak``, and the asset manifest's
``position``/``length`` fields are offsets into exactly that file -- its size
matches the end of the last packed asset to the byte, which is what identifies it.

Two files are read out of it in practice, and both are name tables:
``assets/data/resources.mbs``, which gives the numbered sprites, backgrounds and
sounds their names, and ``assets/data/scenes.mbs``, which does the same for the
numbered maps.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.manifest import Asset
from idleonwikibot.core.extract.source import AsarArchive, GameInstall, find_game

#: Where the blob lives inside app.asar.
PAK_PATH = ("distBuild", "static", "game", "lib", "default.pak")

#: The resource table, which is what any of this is for.
RESOURCES = "assets/data/resources.mbs"

#: The scene table, which names the 318 files called after a number alone.
SCENES = "assets/data/scenes.mbs"


class PakError(ExtractionError):
    """The packed asset blob could not be read."""


@dataclass(frozen=True)
class Pak:
    """The packed blob, with the manifest that says what is where in it."""

    data: bytes
    origin: str

    def matches(self, assets: list[Asset]) -> bool:
        """Whether this blob is the one that manifest describes.

        The packed assets are laid end to end, so the blob is exactly as long as
        the last one reaches -- which is what identifies it in the first place.
        Worth checking rather than assuming: extracting an older bundle while a
        newer game is installed would otherwise read every asset at the wrong
        offset and hash whatever happened to be there.
        """
        end = max(
            (a.position + (a.length or 0) for a in assets if a.position is not None),
            default=0,
        )
        return end == len(self.data)

    def read(self, asset: Asset) -> bytes:
        """One asset's bytes.

        Raises:
            PakError: If the asset is not packed, or does not fit in the blob.
                Either means the manifest and the blob disagree, and a silently
                truncated read would be decoded as a corrupt file much later.
        """
        if asset.position is None or asset.length is None:
            raise PakError(
                f"{asset.id} is not packed -- it ships as a loose file, so there "
                f"is nothing to read out of {self.origin}."
            )
        end = asset.position + asset.length
        if end > len(self.data):
            raise PakError(
                f"{asset.id} runs to byte {end:,}, past the end of {self.origin} "
                f"at {len(self.data):,}. The blob does not match the manifest."
            )
        return self.data[asset.position : end]


def load_pak(game: GameInstall | None = None, path: Path | None = None) -> Pak:
    """Read the packed blob out of the game's archive.

    Args:
        game: A located install. Found automatically when not given.
        path: An explicit ``default.pak``, skipping the archive entirely.

    Raises:
        PakError: If the blob is not in the archive.
    """
    if path is not None:
        return Pak(data=path.read_bytes(), origin=str(path))
    install = game or find_game()
    archive = AsarArchive(install.asar)
    try:
        data = archive.read(*PAK_PATH)
    except KeyError as missing:
        raise PakError(
            f"No packed asset blob in {install.asar.name}: {missing}. The game's "
            "layout may have changed."
        ) from None
    return Pak(data=data, origin=f"{install.asar}!/{'/'.join(PAK_PATH)}")


def resource_table(assets: list[Asset], pak: Pak) -> bytes:
    """The raw ``resources.mbs`` bytes, still gzipped.

    Raises:
        PakError: If the manifest does not list the resource table.
    """
    return _packed(
        assets,
        pak,
        RESOURCES,
        "the numbered sprites, backgrounds and sounds cannot be named",
    )


def scene_table(assets: list[Asset], pak: Pak) -> bytes:
    """The raw ``scenes.mbs`` bytes, still gzipped.

    Raises:
        PakError: If the manifest does not list the scene table.
    """
    return _packed(assets, pak, SCENES, "the numbered maps cannot be named")


def _packed(assets: list[Asset], pak: Pak, path: str, cost: str) -> bytes:
    """One named file's bytes out of the blob.

    Raises:
        PakError: If the manifest does not list it. Named files are looked up
            rather than indexed because the manifest's order is the game's, and a
            table that has moved should read as absent rather than as whatever
            now sits where it used to be.
    """
    for asset in assets:
        if asset.id == path:
            return pak.read(asset)
    raise PakError(f"The asset manifest does not list {path}, so {cost}.")
