"""A 1.22 Version whose code facts are read from this checkout's fact code, not the stored section."""
import gzip
import pathlib

#: The 1.22 bundle, by its hash in the main checkout's archive.
BUNDLE = "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/archive/bundles/49a106e5ea60.js.gz"
from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.facts.misc.star_sign_keys import STAR_SIGN_KEYS
from idleonwikibot.repos.version import Version

#: The facts this branch changes.
CHANGED = (STAR_SIGN_KEYS,)


def fresh_version(root: str) -> Version:
    version = Version("1.22", pathlib.Path(root))
    source = gzip.decompress(pathlib.Path(BUNDLE).read_bytes())
    records, refused = read_facts(parse(source), source, CHANGED)
    assert not refused, refused
    for fact in CHANGED:
        version.facts_read[fact.name] = fact.gives.model_validate(records[fact.name])
    return version
