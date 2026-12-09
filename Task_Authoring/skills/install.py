#!/usr/bin/env python3
"""Link the Task_Authoring skills into <workspace>/.claude/skills, so /create-goal, /create-scenario and the other commands work.

    python3 -I Task_Authoring/skills/install.py               link every skill folder that holds a SKILL.md
    python3 -I Task_Authoring/skills/install.py --dry-run     show what would change
    python3 -I Task_Authoring/skills/install.py --uninstall   remove the links this script made

Each link is relative (.claude/skills/<name> -> ../../Task_Authoring/skills/<name>), so the workspace
can be moved or cloned. Everything is checked before anything is changed: a name already taken by
something else, or a .claude folder that is itself a link, stops the run with nothing touched. It
never removes or replaces an entry it did not create, and it leaves the official review skills
(claude/install.py) alone. Standard library only.
"""

import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINK_PREFIX = Path("..") / ".." / "Task_Authoring" / "skills"


class Refused(Exception):
    """Something is in the way; nothing was changed."""


def skills_in(source):
    found = []
    for definition in sorted(Path(source).glob("*/SKILL.md")):
        name = definition.parent.name
        head = definition.read_text(encoding="utf-8")[:2000]
        declared = re.search(r"^name:\s*(\S+)\s*$", head, re.M)
        if not declared or declared.group(1) != name:
            raise Refused(f"{definition}: the front matter must say 'name: {name}'")
        found.append(name)
    if not found:
        raise Refused(f"no skills found under {source}")
    return found


def _ours(link, source_dir):
    try:
        return link.is_symlink() and link.resolve() == source_dir.resolve()
    except (OSError, RuntimeError):
        return False


def install(workspace=None, dry_run=False, uninstall=False):
    """-> summary dict. Raises Refused before changing anything."""
    workspace = Path(workspace).resolve() if workspace else HERE.parent.parent
    source = workspace / "Task_Authoring" / "skills"
    target = workspace / ".claude" / "skills"
    names = skills_in(source)
    for folder in (target.parent, target):
        if folder.is_symlink():
            raise Refused(f"{folder} is a link; skills are only registered in a real folder inside the workspace")
        if folder.exists() and not folder.is_dir():
            raise Refused(f"{folder} exists and is not a folder")
    add, remove, kept = [], [], []
    for name in names:
        link = target / name
        if _ours(link, source / name):
            (remove if uninstall else kept).append(name)
        elif link.exists() or link.is_symlink():
            if not uninstall:
                raise Refused(f"{link} already exists and was not made by this script; nothing was changed")
        elif not uninstall:
            add.append(name)
    stale = []
    if target.is_dir():
        for link in sorted(target.iterdir()):
            text = os.readlink(link) if link.is_symlink() else ""
            if text.startswith(str(LINK_PREFIX) + os.sep) and not link.exists():
                stale.append(link.name)             # a skill of ours that has since been removed or renamed
    if not dry_run:
        if add:
            target.mkdir(parents=True, exist_ok=True)
        for name in add:
            (target / name).symlink_to(LINK_PREFIX / name, target_is_directory=True)
        for name in remove + stale:
            (target / name).unlink()
    return {"workspace": str(workspace), "skills": names, "linked": add, "already_linked": kept,
            "removed": remove, "stale_removed": stale, "dry_run": dry_run}


def main(argv):
    unknown = [a for a in argv if a not in ("--dry-run", "--uninstall")]
    if unknown:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        summary = install(dry_run="--dry-run" in argv, uninstall="--uninstall" in argv)
    except (Refused, OSError) as problem:
        print(f"Skill registration failed: {problem}", file=sys.stderr)
        return 1
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
