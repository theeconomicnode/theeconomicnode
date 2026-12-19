# Image cards

`card.py` makes the site's social preview card and the chart cards used in posts. Standard library only; PNGs are rendered with headless Chrome or Chromium (found automatically, or set `CHROME=/path/to/chrome`).

```
python3 tools/cards/card.py site static/og/default.png          # site preview card, 1200x630
python3 tools/cards/card.py chart SPEC.json OUT.png             # chart card, 1200x675, plus OUT.alt.txt
```

## Site preview card

`static/og/default.png` is what Bluesky, Mastodon, X, Slack and search results show when someone shares a link to the site. `build.py` adds the Open Graph and Twitter tags to every page; the image path and its alt text are `og_image` and `og_image_alt` in `site.json`. A page can use its own card by setting `image`, `image_alt` (and `image_width`, `image_height` if not 1200x630) in its header. Study pages will use a study card built from their headline chart once published.

Regenerate the card after a change to the tagline or brand. Fonts follow the site (Iowan Old Style, Palatino, Georgia); machines without them fall back to Liberation or DejaVu Serif, so render the committed copy on a consistent machine (the GitHub Actions runner or this repository's agent environment).

## Chart cards

A card is made from a JSON spec. Every card carries its kind, the source it was drawn from and alt text, so a card can't travel without its context.

| Field | Meaning |
|---|---|
| `kind` | `research` (a published study, labelled "Study"), `methods-note` (how we work; not a finding), `statistics` (The Week on Chain), `example` (synthetic test data, stamped "not a finding") |
| `chart` | `line` (up to four series over time, each labelled at its end) or `bar` (one series across categories, value at each bar's tip) |
| `title`, `subtitle` | the claim in the study's own wording, and the unit and population |
| `x`, `series` | x values or category labels; `[{"name": ..., "values": [...]}]`, `null` for a gap |
| `unit`, `zero` | suffix for values (`%`, ` BTC`); `zero: false` lets a line chart's axis start above zero |
| `source` | `title`, `url` on theeconomicnode.com, and `version` (required for research) |
| `note` | optional one-line caveat shown under the source |
| `alt` | alt text for the image, under 1,000 characters: what the chart shows and its key values |

The tool refuses a spec with no source or alt text, an unknown kind, more than four series, or text that looks like a Bitcoin address, a transaction id, a price prediction or a claim of "peer review". It does not check that the numbers match the study: cards must be built from a study's published `outputs/` (a rule for the distribution playbook), and the founder approves every card in the post pull request.

`example-chart.json` and `example-bar.json` are synthetic specs; their rendered cards are in `examples/`.

Colours: series follow a fixed order (orange, blue, green, purple), checked for colour-vision deficiency. Orange is below 3:1 contrast on white, so values are always printed as text beside the marks, never left to colour alone.

## Phone versions of chart-page images

A chart card is a 1440px desktop picture; on a phone its lettering shrinks to 5 to 8px (mobile audit, December 19, 2026).
`tools/cards/phone_charts.mjs` photographs each reusable chart as the built study page draws it for a 390px screen
(title, subtitle, plot and source line) into `studies/<slug>/cards/phone/<chart stem>.png`. `build.py` serves it on the
chart pages and `/charts/` below 600px wide; the card stays the link, the download and the share image.

```
python3 build.py && node tools/cards/phone_charts.mjs [slug ...]
```

Run it when a study publishes or one of its charts changes (it needs Node and Playwright, as `tools/monitor/live_ux.mjs`
does). `cards/phone/sources.json` records what each picture was drawn from (the chart's outputs file and its CSV); `build.py`
serves only a current phone version and `--check` warns about a missing or out-of-date one.
