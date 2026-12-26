# Contributing

Fork the repository and clone your fork. Create a branch with `git switch -c add-launch-site`.

Add one object to the array in [places.json](places.json). Use a unique lowercase `id` with hyphens, a short description, and a link to the site or its official submission page. If the site is already listed, update its existing entry.

```json
{
  "id": "example-launch-site",
  "name": "Example Launch Site",
  "url": "https://example.com/",
  "description": "A directory where makers can submit new products.",
  "submission_pricing": "free",
  "traffic": null,
  "domain_rating": {
    "checked_at": "2026-12-26",
    "dr3": 0,
    "dr4": 0
  }
}
```

Set `submission_pricing` to `free`, `free_option` when free and paid options are available, `paid` when payment is required, or `null` when the cost is unknown. Use current Similarweb estimates for `traffic` and leave it `null` if figures are unavailable.

For `domain_rating`, enter the site's [Domain Rating](https://ahrefs.com/seo/glossary/domain-rating) by [Ahrefs](https://ahrefs.com/) as `dr3` and `dr4`, and set `checked_at` to the date you retrieved them. The zeros above are placeholders. Set `domain_rating` to `null` if you don't have both values.

Check the file:

```sh
python3 scripts/validate.py
```

Commit the change and push your branch to your fork.

```sh
git add places.json
git commit -m "feat: add example launch site"
git push -u origin add-launch-site
```

Open a pull request against `main` and briefly describe the site you added or updated.

`PLACES.md` is generated from `places.json` with `python3 scripts/build_places.py`, so leave it out of your pull request.
