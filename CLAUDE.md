# CLAUDE.md

A list of places to launch a startup. `places.json` is the data, `index.html` is the site
(one file, no build). README.md defines the data format and
CONTRIBUTING.md the steps; follow both.

## Adding or updating a place
- Change only `places.json`. One object per place, 2-space indent.
- Search by domain and name first. Never list the same link twice; update the existing entry.
- Link to the submit page if there is one, otherwise the homepage.
- Open the link and confirm people can submit or promote a product there.
- Description: one plain sentence about the site, no marketing words.
- Never change an existing `id`.

## Numbers
- Never guess. Use `null` when a value is unknown, including the price.
- Update figures and their `checked_at` date together.
- Never scrape Similarweb, Semrush or Ahrefs. Use only data we may publish, and credit the source.

## Removing a place
- Remove it only if the site is gone or the address now belongs to something else.
- A 403, 429, timeout or 5xx does not mean dead. Check in a browser or try another day.

## Before a pull request
- `python3 scripts/validate.py` passes.
- Never edit `PLACES.md` by hand. `python3 scripts/build_places.py` builds it.
- Open the site locally and check that the list loads.
- One topic per pull request, with a `feat:`, `fix:` or `docs:` title. Never push to `main`.
