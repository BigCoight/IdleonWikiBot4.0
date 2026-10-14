"""Print each pattern's hits in the 1.22 bundle with context: grep.py WIDTH MAX pattern..."""
import re, sys
from idleonwikibot.core.extract.source import load_bundle
code = load_bundle().data.decode("utf-8", "replace")
width, most = int(sys.argv[1]), int(sys.argv[2])
for pat in sys.argv[3:]:
    hits = [m.start() for m in re.finditer(pat, code)]
    print(f"\n=== {pat}  ({len(hits)} hits)")
    for at in hits[:most]:
        print("  ..." + code[max(0, at - width // 4):at + width].replace("\n", " ") + "...")
