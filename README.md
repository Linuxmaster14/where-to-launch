<div align="center">

<a href="https://linuxmaster14.github.io/where-to-launch/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.webp">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme/hero-light.webp">
    <img alt="Where to Launch: places to launch and promote your startup, shown as a sortable list" src="assets/readme/hero-light.webp">
  </picture>
</a>

<br>

A curated JSON directory with traffic estimates and Domain Rating where available.

[![Places](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FLinuxmaster14%2Fwhere-to-launch%2Fmain%2Fplaces.json&query=%24.length&label=Places&color=ff5a1f)](places.json)
[![GitHub stars](https://img.shields.io/github/stars/Linuxmaster14/where-to-launch?style=flat&logo=github&label=Stars&color=171717)](https://github.com/Linuxmaster14/where-to-launch)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-171717)](#contributing)

[Live site](https://linuxmaster14.github.io/where-to-launch/) · [Recommended sites](#recommended-sites) · [Full directory](PLACES.md) · [Data](places.json) · [Contributing](#contributing)

</div>

## Find the right place

<table>
<tr>
<td width="50%" valign="top">

<a href="https://linuxmaster14.github.io/where-to-launch/?pricing=free&amp;min_dr3=60">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/filters-dark.webp">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme/filters-light.webp">
    <img alt="Filters for price, global rank, monthly visits and Domain Rating" src="assets/readme/filters-light.webp">
  </picture>
</a>

**[Filter the list](https://linuxmaster14.github.io/where-to-launch/?pricing=free&min_dr3=60)** by price, traffic and Domain Rating.

</td>
<td width="50%" valign="top">

<a href="https://linuxmaster14.github.io/where-to-launch/?q=reddit">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/groups-dark.webp">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme/groups-light.webp">
    <img alt="The Reddit row opened to show its subreddits" src="assets/readme/groups-light.webp">
  </picture>
</a>

**[Browse communities](https://linuxmaster14.github.io/where-to-launch/?q=reddit)** that share one site, such as Reddit.

</td>
</tr>
</table>

## Recommended sites

| Site | Global rank | Estimated monthly visits | DR3 | DR4 | Good fit for |
| --- | ---: | ---: | ---: | ---: | --- |
| [Product Hunt](https://www.producthunt.com/) | 12,128 | 5,700,000 | 92 | 91 | Broad launches to early adopters. |
| [AppSumo](https://sell.appsumo.com/) | 36,346 | 1,400,000 | 83 | 11 | Selling software through deals. |
| [RapidAPI Hub](https://rapidapi.com) | 40,680 | 905,600 | 84 | 78 | API marketplace listings. |
| [Toolify](https://www.toolify.ai/submit) | 59,075 | 979,000 | 73 | 66 | Paid AI tool listing. |
| [Inc42](https://inc42.com/startup-submission/) | 68,610 | 915,600 | 82 | 78 | Indian startup press. |
| [Peerlist Launchpad](https://peerlist.io/launchpad) | 110,505 | 439,600 | 78 | 73 | Developer and designer projects. |
| [BetaList](https://betalist.com) | 146,676 | 274,200 | 77 | 72 | Finding beta users (paid). |
| [OpenSourceAlternative](https://opensourcealternative.to) | 194,198 | 199,700 | 48 | 36 | Open-source alternatives. |
| [Uneed](https://www.uneed.best/) | 203,612 | 201,100 | 77 | 74 | General launches, free queue. |
| [DevHunt](https://devhunt.org) | 370,668 | 106,900 | 72 | 68 | Developer tools. |
| [PeerPush](https://peerpush.com) | — | — | 80 | 78 | Post-launch discovery. |
| [Hacker News (Show HN)](https://news.ycombinator.com/show) | — | — | 91 | 89 | Technical projects. |
| [Indie Hackers](https://www.indiehackers.com/products) | — | — | 82 | 76 | Indie products and founders. |
| [AlternativeTo](https://alternativeto.net) | — | — | 83 | 80 | Software alternative searches. |
| [G2](https://www.g2.com/) | — | — | 91 | 91 | B2B software listings. |
| [SourceForge](https://sourceforge.net) | — | — | 93 | 91 | Software and open source. |
| [Reddit r/SideProject](https://www.reddit.com/r/SideProject) | — | — | 95 | 94 | Maker feedback. |

Traffic estimates cover the measured domain. A dash indicates an unavailable figure.

Domain Rating by [Ahrefs](https://ahrefs.com/).

## Data format

The dataset lives in [places.json](places.json).

<details>
<summary><strong>All fields</strong></summary>

| Field | Meaning |
| --- | --- |
| `id` | Stable identifier for the entry. |
| `name` | Display name. |
| `url` | Link to the place where you can launch or promote a product. |
| `description` | Short description of the opportunity. |
| `submission_pricing` | Cost of submitting a product. |
| `domain_rating.dr3` | DR3 value from 0 to 100. |
| `domain_rating.dr4` | DR4 value from 0 to 100. |
| `domain_rating.checked_at` | Date the DR values were retrieved, in `YYYY-MM-DD` format. |
| `traffic.checked_at` | Date the traffic figures were retrieved, in `YYYY-MM-DD` format. |
| `traffic.target_url` | Website covered by the traffic figures. |
| `traffic.monthly_visits` | Estimated visits in the latest reported month when checked. |
| `traffic.global_rank` | The website's worldwide traffic rank. |
| `traffic.country_rank` | Rank in the country shown by the provider, with a two-letter `country_code` and a numeric `rank`. |

</details>

Use `null` for unavailable values. Set `traffic` to `null` when no traffic data is available. To refresh an entry, update its traffic figures and `checked_at` together.

## Source

Traffic estimates and rankings come from [Similarweb](https://www.similarweb.com/).

## Domain Rating

[Domain Rating (DR)](https://ahrefs.com/seo/glossary/domain-rating) is Ahrefs' 0–100, logarithmic measure of the strength of a website's backlink profile. It applies to the whole domain, so pages on a shared host such as Reddit or GitHub get the host's rating.

Domain Rating by [Ahrefs](https://ahrefs.com/), used under the [Domain Rating license](https://ahrefs.com/legal/domain-rating-license).

## Contributing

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

Commit the change and push your branch to your fork.

```sh
git add places.json
git commit -m "feat: add example launch site"
git push -u origin add-launch-site
```

Open a pull request against `main` and briefly describe the site you added or updated.
