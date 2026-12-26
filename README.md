# Where to Launch

A curated JSON directory of places to launch and promote your startup, with traffic estimates and Domain Rating where available.

The dataset lives in [places.json](places.json). Browse the [full directory](PLACES.md) for all launch and promotion sites.

## Recommended sites

| Site | Global rank | Estimated monthly visits | Good fit for |
| --- | ---: | ---: | --- |
| [ModDB](https://www.moddb.com/) | 6,416 | 7,300,000 | Indie games and mods looking for visibility with a gaming community. |
| [TechCrunch](https://techcrunch.com/got-a-tip/) | 9,165 | 8,600,000 | Newsworthy startup milestones pitched to a technology newsroom for possible coverage. |
| [Product Hunt](https://www.producthunt.com/) | 12,128 | 5,700,000 | Broad product launches aimed at early adopters. |
| [AppSumo](https://sell.appsumo.com/) | 36,346 | 1,400,000 | Production-ready software seeking paying customers through a reviewed deal campaign. |
| [RapidAPI Hub](https://rapidapi.com) | 40,680 | 905,600 | API products looking for marketplace discovery and optional monetization. |
| [Toolify](https://www.toolify.ai/submit) | 59,075 | 979,000 | AI tools with a budget for a paid directory listing. |
| [Inc42](https://inc42.com/startup-submission/) | 68,610 | 915,600 | Indian startups pitching for editorial coverage in their startup ecosystem. |
| [Peerlist Launchpad](https://peerlist.io/launchpad) | 110,505 | 439,600 | Weekly launches for projects aimed at developers and designers. |
| [BetaList](https://betalist.com) | 146,676 | 274,200 | Early-stage startups looking for beta users. Submission is paid. |
| [OpenSourceAlternative](https://opensourcealternative.to) | 194,198 | 199,700 | Self-hostable open-source tools positioned as alternatives to proprietary software. |
| [Uneed](https://www.uneed.best/) | 203,612 | 201,100 | General product launches with a free queue and optional date selection. |
| [DevHunt](https://devhunt.org) | 370,668 | 106,900 | Developer tools. Basic listings are free and scheduled launches cost $49. |
| [PeerPush](https://peerpush.com) | — | — | Ongoing discovery after launch, with a free submission queue. |
| [Hacker News (Show HN)](https://news.ycombinator.com/show) | — | — | Technical projects people can try and discuss with the makers. |
| [Indie Hackers](https://www.indiehackers.com/products) | — | — | Indie products shared with a community of founders and bootstrappers. |
| [AlternativeTo](https://alternativeto.net) | — | — | Software people can discover while searching for alternatives. |
| [G2](https://www.g2.com/) | — | — | Eligible B2B software listings managed across G2, Capterra, GetApp, and Software Advice in one dashboard. |
| [SourceForge](https://sourceforge.net) | — | — | Software and open-source projects that benefit from a browsable listing. |
| [Reddit r/SideProject](https://www.reddit.com/r/SideProject) | — | — | Sharing a side project and asking other makers for feedback. |

Traffic estimates cover the measured domain. A dash indicates an unavailable figure.

## Data format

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
