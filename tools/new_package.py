#!/usr/bin/env python3
"""Copy the blank template into a new folder. Never overwrites a file.

  python3 tools/new_package.py ../my-project --name "My Project"
"""
import argparse
import datetime
import re
import shutil
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "template"
NAME = "[[fill: project name]]"
VERSION = "KIT_VERSION"


def kit_version():
    found = re.search(r"(?m)^## (v\d+\.\d+\.\d+)", (TEMPLATE.parent / "CHANGELOG.md").read_text(encoding="utf-8"))
    return found.group(1) if found else "unknown"


def make(target, name=None):
    target = target.resolve()
    if target == TEMPLATE.parent or TEMPLATE.parent in target.parents:
        raise ValueError("choose a folder outside this kit")
    sources = [p for p in sorted(TEMPLATE.rglob("*")) if p.is_file() and "__pycache__" not in p.parts]
    clashes = [p.relative_to(TEMPLATE).as_posix() for p in sources if (target / p.relative_to(TEMPLATE)).exists()]
    if clashes:
        raise FileExistsError("these files already exist there: " + ", ".join(clashes))
    for p in sources:
        to = target / p.relative_to(TEMPLATE)
        to.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, to)
        if to.suffix == ".md":
            text = to.read_text(encoding="utf-8")
            new = text.replace(VERSION, kit_version()).replace(NAME, name or NAME)
            if new != text:
                to.write_text(new, encoding="utf-8", newline="\n")
    (target / "knowledge" / "cards").mkdir(parents=True, exist_ok=True)
    return len(sources)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Copy the blank build package into a new folder.")
    ap.add_argument("folder", type=Path)
    ap.add_argument("--name", help="the project's name")
    args = ap.parse_args(argv)
    try:
        count = make(args.folder, args.name)
    except (ValueError, FileExistsError) as err:
        print(f"Nothing copied: {err}")
        return 1
    print(f"Copied {count} files to {args.folder}. Today is {datetime.date.today()}; use that form for dates.")
    print("Next: fill every '[[fill: ...]]', add cards, then run tools/check_package.py --index in that folder.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
