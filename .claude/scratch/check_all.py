"""Run subject_check.py for every W6 subject, regenerating each notes page; print one line per table.

    python .claude/scratch/check_all.py SCRATCH
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from stage1_all import SUBJECTS  # noqa: E402


def main() -> None:
    scratch = sys.argv[1]
    for subject in SUBJECTS + ["alchemy"]:
        done = subprocess.run([sys.executable, str(HERE / "subject_check.py"), subject, scratch],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        lines = [line for line in (done.stdout + done.stderr).splitlines()
                 if " rows " in line or " notes " in line or "Error" in line or "refused" in line]
        print(f"== {subject} (exit {done.returncode})")
        for line in lines:
            print("   " + line[:170])


if __name__ == "__main__":
    main()
