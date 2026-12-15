#!/usr/bin/env python3
"""
Builds your FINALS submission.zip from your bot folder (the right way) and validates it
under the finals conditions: Atomic rules (Chess960), 1 s per move.

  python make_submission.py               # zips my_bot/ into submission.zip, then validates
  python make_submission.py path/to/bot   # zip a different folder

The zip contains bot.py and your README.md, nothing else: only bot.py runs in
the arena, so your whole bot must be inside that one file (at most 100 KB).
Upload the resulting zip on the finals form shared in the finalists group.
One finals submission per team.
"""

import subprocess
import sys
import zipfile
from pathlib import Path

KIT = Path(__file__).resolve().parent
SKIP_PARTS = {"__pycache__", ".git", ".ipynb_checkpoints", ".DS_Store", "__MACOSX", "venv", ".venv"}


def main():
    # A folder may come first; any options are passed to validate.py (which checks the finals by default).
    args = sys.argv[1:]
    folder_arg = args.pop(0) if args and not args[0].startswith("-") else KIT / "my_bot"
    folder = Path(folder_arg).resolve()
    out = Path.cwd() / "submission.zip"

    if not (folder / "bot.py").is_file():
        sys.exit(f"ERROR: {folder} has no bot.py")

    files = [folder / "bot.py"] + ([folder / "README.md"] if (folder / "README.md").is_file() else [])
    left_out = sorted(
        p.relative_to(folder).as_posix() for p in folder.rglob("*")
        if p.is_file() and p not in files
        and not SKIP_PARTS & set(p.relative_to(folder).parts)
        and not p.name.startswith(".") and p.suffix != ".pyc"
    )
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.name)

    print(f"Created {out.name} with {len(files)} file(s):")
    for p in files:
        print("  ", p.name)
    if left_out:
        print("Not included (only bot.py runs in the arena, so put everything your bot needs into bot.py):")
        for name in left_out:
            print("  ", name)
    print(f"Size: {out.stat().st_size / 1024:.0f} KB\n")
    print("Now validating it exactly as the arena will run it...\n", flush=True)

    code = subprocess.call([sys.executable, str(KIT / "validate.py"), str(out), *args])
    if code == 0:
        print("\nRename submission.zip to your team name (e.g. QueenQuants.zip) and upload it on the finals form")
        print("shared in the finalists group. One finals submission per team.")
    sys.exit(code)


if __name__ == "__main__":
    main()
