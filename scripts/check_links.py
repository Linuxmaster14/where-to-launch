#!/usr/bin/env python3
"""Opens every link in places.json and prints the ones a person should check."""
import json
import socket
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

FILE = Path(__file__).resolve().parent.parent / "places.json"
AGENT = "Mozilla/5.0 (compatible; where-to-launch link check)"
TIMEOUT = 15
GONE = {404, 410}


def site(url):
    return ".".join((urlsplit(url).hostname or "").split(".")[-2:])


def look(url):
    """Returns (problem, blocked). A block, timeout or server error is not a dead link."""
    try:
        request = urllib.request.Request(url, headers={"User-Agent": AGENT})
        with urllib.request.urlopen(request, timeout=TIMEOUT) as answer:
            if site(answer.url) != site(url):
                return f"now opens {urlsplit(answer.url).hostname}", False
            return None, False
    except urllib.error.HTTPError as error:
        return (f"page not found ({error.code})", False) if error.code in GONE else (None, True)
    except urllib.error.URLError as error:
        gone = isinstance(error.reason, socket.gaierror) and error.reason.errno == socket.EAI_NONAME
        return ("the address no longer exists", False) if gone else (None, True)
    except Exception:
        return None, True


def check_host(places):
    found, checked = [], 0
    for place in places:
        problem, blocked = look(place["url"])
        if blocked:
            break
        checked += 1
        if problem:
            found.append((place, problem))
        time.sleep(0.5)
    return found, checked


def check(places):
    hosts = defaultdict(list)
    for place in places:
        hosts[urlsplit(place["url"]).hostname].append(place)
    with ThreadPoolExecutor(32) as pool:
        results = list(pool.map(check_host, hosts.values()))
    return [item for found, _ in results for item in found], sum(checked for _, checked in results)


if __name__ == "__main__":
    places = json.loads(FILE.read_text(encoding="utf-8"))
    first, checked = check(places)
    # A second look, so one bad moment does not report a working site.
    time.sleep(5)
    found, _ = check([place for place, _ in first])
    print(f"{checked} of {len(places)} links answered, {len(found)} to check", file=sys.stderr)
    if found:
        print("Open each link in a browser before changing or removing the place.\n")
        for place, problem in sorted(found, key=lambda item: item[0]["name"].casefold()):
            print(f"- [ ] [{place['name']}]({place['url']}): {problem}")
