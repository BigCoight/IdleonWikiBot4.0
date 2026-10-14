"""Read-only: where in the bundle and sections each given string occurs (count, first contexts)."""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from idleonwikibot.core.extract.source import load_bundle
b = load_bundle().data.decode("utf-8", "replace")
secs = {f.stem: f.read_text(encoding="utf-8") for f in pathlib.Path(sys.argv[1]).glob("*.json")}
for s in sys.argv[2:]:
    pat = re.compile(re.escape(s).replace(r"\ ", r"[ _]"), re.I)
    hits = [m.start() for m in pat.finditer(b)]
    sec = [k for k, t in secs.items() if pat.search(t)]
    ctx = [b[max(0, h - 70):h + 50].replace("\n", " ") for h in hits[:2]]
    print(f"{s!r}: bundle {len(hits)}, sections {sec[:5]}")
    for c in ctx: print("    ", c)
