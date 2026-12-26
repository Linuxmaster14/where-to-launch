#!/usr/bin/env python3
"""Builds PLACES.md from places.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

HEAD = """# All launch and promotion sites

All {count} entries from [places.json](places.json), sorted by DR3, then DR4 (highest first), then global rank (best first), then estimated monthly visits (highest first). Entries without a value come last.
Traffic estimates cover the measured domain. A dash indicates an unavailable figure.

Domain Rating by [Ahrefs](https://ahrefs.com/).

| Site | Global rank | Estimated monthly visits | DR3 | DR4 |
| --- | ---: | ---: | ---: | ---: |
"""


def figures(place):
    rating = place.get("domain_rating") or {}
    traffic = place.get("traffic") or {}
    return rating.get("dr3"), rating.get("dr4"), traffic.get("global_rank"), traffic.get("monthly_visits")


def sort_key(place):
    dr3, dr4, rank, visits = figures(place)
    order = [(value is None, sign * (value or 0)) for value, sign in ((dr3, -1), (dr4, -1), (rank, 1), (visits, -1))]
    return order, place["name"].casefold()


def row(place):
    dr3, dr4, rank, visits = figures(place)
    name = re.sub(r"([\\`*_\[\]|<>])", r"\\\1", place["name"])
    url = place["url"].replace("|", "%7C").replace(")", "%29")
    cells = ["—" if value is None else f"{value:,}" for value in (rank, visits, dr3, dr4)]
    return f"| [{name}]({url}) | {' | '.join(cells)} |\n"


def build(places):
    return HEAD.format(count=len(places)) + "".join(map(row, sorted(places, key=sort_key)))


if __name__ == "__main__":
    places = json.loads((ROOT / "places.json").read_text(encoding="utf-8"))
    (ROOT / "PLACES.md").write_text(build(places), encoding="utf-8")
    print(f"PLACES.md: {len(places)} entries")
