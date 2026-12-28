#!/usr/bin/env python3
"""Prints which places were added and removed since an older version tag."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def section(title, places):
    if not places:
        return ""
    rows = "".join(f"- [{place['name']}]({place['url']})\n" for place in sorted(places, key=lambda place: place["name"].casefold()))
    return f"\n## {title} ({len(places)})\n\n{rows}"


def notes(new, old):
    text = f"{len(new)} places to launch and promote a product.\n"
    if old is None:
        return text
    old_ids, new_ids = {place["id"] for place in old}, {place["id"] for place in new}
    text += section("Added", [place for place in new if place["id"] not in old_ids])
    return text + section("Removed", [place for place in old if place["id"] not in new_ids])


if __name__ == "__main__":
    new = json.loads((ROOT / "places.json").read_text(encoding="utf-8"))
    tag = sys.argv[1] if len(sys.argv) > 1 else ""
    old = json.loads(subprocess.check_output(["git", "show", f"{tag}:places.json"], cwd=ROOT)) if tag else None
    print(notes(new, old), end="")
