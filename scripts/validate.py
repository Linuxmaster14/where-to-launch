#!/usr/bin/env python3
"""Checks places.json: format, required fields, and repeated ids or links."""
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

FILE = Path(__file__).resolve().parent.parent / "places.json"
REQUIRED = {"id", "name", "url", "description", "submission_pricing", "traffic"}
OPTIONAL = {"domain_rating"}
PRICING = {"free", "free_option", "paid", None}
TRAFFIC = {"checked_at", "target_url", "monthly_visits", "global_rank", "country_rank"}
RATING = {"checked_at", "dr3", "dr4"}


def is_text(value):
    return isinstance(value, str) and value.strip() != ""


def is_url(value):
    try:
        return is_text(value) and not re.search(r"\s", value) and bool(re.match(r"https?://", value)) and bool(urlsplit(value).hostname)
    except ValueError:
        return False


def is_date(value):
    try:
        return isinstance(value, str) and date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def is_count(value, least=0):
    return type(value) is int and value >= least


def same_link(url):
    parts = urlsplit(url)
    return parts.hostname.removeprefix("www."), parts.path.rstrip("/"), parts.query


def check_keys(value, required, optional=frozenset()):
    missing, unknown = required - value.keys(), value.keys() - required - optional
    if missing:
        yield f"missing {', '.join(sorted(missing))}"
    if unknown:
        yield f"unknown field {', '.join(sorted(unknown))}"


def check_traffic(traffic):
    if not isinstance(traffic, dict):
        yield "traffic must be an object or null"
        return
    yield from (f"traffic: {problem}" for problem in check_keys(traffic, TRAFFIC))
    if not is_date(traffic.get("checked_at")):
        yield "traffic.checked_at must be a date such as 2026-12-26"
    if not is_url(traffic.get("target_url")):
        yield "traffic.target_url must be a link"
    visits, rank, country = (traffic.get(key) for key in ("monthly_visits", "global_rank", "country_rank"))
    if visits is not None and not is_count(visits):
        yield "traffic.monthly_visits must be a whole number or null"
    if rank is not None and not is_count(rank, 1):
        yield "traffic.global_rank must be a whole number or null"
    if country is not None and not (
        isinstance(country, dict)
        and country.keys() == {"country_code", "rank"}
        and re.fullmatch(r"[A-Z]{2}", str(country["country_code"]))
        and is_count(country["rank"], 1)
    ):
        yield 'traffic.country_rank must be null or look like {"country_code": "US", "rank": 1}'


def check_rating(rating):
    if not isinstance(rating, dict):
        yield "domain_rating must be an object or null"
        return
    yield from (f"domain_rating: {problem}" for problem in check_keys(rating, RATING))
    if not is_date(rating.get("checked_at")):
        yield "domain_rating.checked_at must be a date such as 2026-12-26"
    for key in ("dr3", "dr4"):
        if type(rating.get(key)) not in (int, float) or not 0 <= rating[key] <= 100:
            yield f"domain_rating.{key} must be a number from 0 to 100"


def check_place(place):
    yield from check_keys(place, REQUIRED, OPTIONAL)
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(place.get("id"))):
        yield "id must be lowercase words joined by hyphens"
    if not is_text(place.get("name")):
        yield "name must be text"
    if not is_url(place.get("url")):
        yield "url must start with http:// or https://"
    if place.get("description") is not None and not is_text(place["description"]):
        yield "description must be text or null"
    pricing = place.get("submission_pricing")
    if not (pricing is None or isinstance(pricing, str)) or pricing not in PRICING:
        yield "submission_pricing must be free, free_option, paid or null"
    if place.get("traffic") is not None:
        yield from check_traffic(place["traffic"])
    if place.get("domain_rating") is not None:
        yield from check_rating(place["domain_rating"])


def check(text):
    try:
        places = json.loads(text)
    except json.JSONDecodeError as error:
        return [f"not valid JSON: {error}"], 0
    if not isinstance(places, list):
        return ["the file must be a list of places"], 0
    problems, ids, links = [], {}, {}
    for number, place in enumerate(places, 1):
        if not isinstance(place, dict):
            problems.append(f"entry {number}: must be an object")
            continue
        label = str(place.get("id") or f"entry {number}")
        problems += [f"{label}: {problem}" for problem in check_place(place)]
        if label in ids:
            problems.append(f"{label}: this id is used twice")
        ids[label] = True
        if is_url(place.get("url")):
            link = same_link(place["url"])
            if link in links:
                problems.append(f"{label}: same link as {links[link]}")
            links.setdefault(link, label)
    if not problems and text != json.dumps(places, indent=2, ensure_ascii=False) + "\n":
        problems.append("formatting: use 2-space indent, one field per line and a final newline")
    return problems, len(places)


if __name__ == "__main__":
    problems, count = check(FILE.read_text(encoding="utf-8"))
    if problems:
        sys.exit("places.json needs changes:\n" + "\n".join(f"- {problem}" for problem in problems))
    print(f"places.json: {count} places, all good")
