"""Archive one W task: its board row to the archive with a status, brief and prompt to done/.

    archive_task.py W70 "status text"
"""
import subprocess
import sys
from pathlib import Path

number, status = sys.argv[1], sys.argv[2]
root = Path(r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude")
state = root / "MASTER_STATE.md"
board = state.read_text(encoding="utf-8").split("\n")
at = next(i for i, line in enumerate(board) if line.startswith(f"| {number} |"))
row = board.pop(at)
state.write_text("\n".join(board), encoding="utf-8")
cells = row.split(" | ")
cells[1] = cells[1].replace("](tasks/", "](../tasks/done/")
cells[2] = cells[2].replace("](prompts/", "](../prompts/done/")
cells[6] = status
archive = root / "archive" / "finished-tasks.md"
archive.write_text(archive.read_text(encoding="utf-8").rstrip("\n") + "\n" + " | ".join(cells) + "\n", encoding="utf-8")
for kind in ("tasks", "prompts"):
    for one in (root / kind).glob(f"{number}-*.md"):
        subprocess.run(["git", "mv", str(one), str(root / kind / "done" / one.name)], check=True)
print("archived", number)
