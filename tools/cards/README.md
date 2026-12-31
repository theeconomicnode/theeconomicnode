# Image cards

`card.py` makes the site's social preview card and the chart cards used in posts. Standard library only; PNGs are rendered with headless Chrome or Chromium (found automatically, or set `CHROME=/path/to/chrome`).

```
python3 tools/cards/card.py site static/og/default.png          # site preview card, 1200x630
python3 tools/cards/card.py chart SPEC.json OUT.png             # chart card, 1200x675, plus OUT.alt.txt
python3 tools/cards/card.py discovery SPEC.json OUT.png         # big-number card: {number, sentence, caveat, title, version, url}
# the "number" is the study's most interesting finding: a short figure/comparison (24 characters or fewer) or one plain insight sentence (up to 90 characters, wraps to two lines), never the study name (founder, Dec 31, 2026)
python3 tools/cards/card.py picture SPEC.json OUT.png           # picture card: the post's own numbers as dots or bars
```

## Site preview card

`static/og/default.png` is what Bluesky, Mastodon, X, Slack and search results show when someone shares a link to the site. `build.py` adds the Open Graph and Twitter tags to every page; the image path and its alt text are `og_image` and `og_image_alt` in `site.json`. A page can use its own card by setting `image`, `image_alt` (and `image_width`, `image_height` if not 1200x630) in its header. Study pages will use a study card built from their headline chart once published.

Regenerate the card after a change to the tagline or brand. Fonts follow the site (Iowan Old Style, Palatino, Georgia); machines without them fall back to Liberation or DejaVu Serif, so render the committed copy on a consistent machine (the GitHub Actions runner or this repository's agent environment).

## Chart cards

A card is made from a JSON spec. Every card carries its kind, the source it was drawn from and alt text, so a card can't travel without its context. Bottom left, in grey, a card prints the link to its article and nothing else (founder, December 24, 2026): a study's short address, `theeconomicnode.com/s/<code>`, or the page's own address for anything else. The source's title stays in the spec and in the alt text.

| Field | Meaning |
|---|---|
| `kind` | `research` (a published study, labelled "Study"), `methods-note` (how we work; not a finding), `statistics` (The Week on Chain), `example` (synthetic test data, stamped "not a finding") |
| `chart` | `line` (up to four series over time, each labelled at its end) or `bar` (one series across categories, value at each bar's tip) |
| `title`, `subtitle` | the claim in the study's own wording, and the unit and population |
| `x`, `series` | x values or category labels; `[{"name": ..., "values": [...]}]`, `null` for a gap |
| `unit`, `zero` | suffix for values (`%`, ` BTC`); `zero: false` lets a line chart's axis start above zero |
| `source` | `title`, `url` on theeconomicnode.com, and `version` (required for research) |
| `note` | optional one-line caveat shown under the link |
| `alt` | alt text for the image, under 1,000 characters: what the chart shows and its key values |

The tool refuses a spec with no source or alt text, an unknown kind, more than four series, or text that looks like a Bitcoin address, a transaction id, a price prediction or a claim of "peer review". It does not check that the numbers match the study: cards must be built from a study's published `outputs/` (a rule for the distribution playbook), and the founder approves every card in the post pull request.

`example-chart.json` and `example-bar.json` are synthetic specs; their rendered cards are in `examples/`.

Colours come from the one shared palette, `tools/chart_palette.py` (chart design audit, December 20, 2026): a fixed series order (orange, blue, green, purple), fixed meanings (bitcoin-side quantities orange, dollar and other currencies blue, the rest grey), one colour from light to dark for ordered things (`ordered(n)`), and at most one highlight. All four series colours are at least 3:1 on white and pass the colour-vision checks; values are still printed as text beside the marks. The brighter brand orange is for the wordmark and the top line only.

## Shapes, and text that never gets cut

| Shape | Size | Use |
|---|---|---|
| `wide` (default) | 1200x675 | desktop post images |
| `link` | 1200x630 | a study's discovery card as the link preview (X, Facebook, LinkedIn, Bluesky show 1.91:1 and crop taller images); standing rule, founder Dec 28, 2026: new discovery cards use it, type 40/30/26 px, existing cards stay as they are |
| `phone` | 1080x1350 | pictures shared into feeds read on a phone; no lettering under 32px (about 11px in a feed) |

```
python3 tools/cards/card.py --shape phone chart SPEC.json OUT.png       # or "shape": "phone" in the spec
python3 tools/cards/card.py --shape phone discovery SPEC.json OUT.png
```

A card never cuts text off. Title, subtitle, sentence, caveat and source line shrink a little to fit, down to a floor. If the text still does not fit, a chart label runs past the picture's edge, or (phone shape) any lettering is under the minimum, the tool stops, says which text, and writes no image. Shorten the text in its source and run it again.

`"boundary"` (chart cards, optional): one line straight under the title in normal text size, saying what the chart counts and does not. For charts about coins or amounts: `"This counts coins, not people or purchases."` It is the only text a share image adds to a chart. On the wide shape it must fit on one line. A phone bar card takes at most 7 bars.

A study's own chart (an SVG in `outputs/`) becomes a card through `card.svg_card()` (used by `tools/distribute/package.py`): the drawing with a small margin and the link strip, under the same edge check.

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

## Picture cards (the standard for post graphics since December 23, 2026)

The founder's rule: the graphic is the most interesting part of a post. It shows the study's most interesting finding as a picture, never a conclusion or a caveat in big type, and it need not repeat the post's own sentence: the post text carries the finding and its qualifications (founder, December 23, 2026). A picture card draws the post's own numbers:

- `picture = "dots"`: one or two blocks of 100 dots, `value` of them filled. For "about N of every 100". With `total` (2 to 16) each row is one line of that many dots, for counts such as "8 of 12 years".
- `picture = "bars"`: up to three bars on one shared scale from zero to `scale`. For two figures that are compared. Set `whole = true` (and `scale = 100`) when the figures are parts of a whole ("of every 100"): a grey track then shows the whole. Otherwise no track is drawn.
- `picture = "columns"`: the same comparison as upright bars, two to four of them, the figure in words over each and the label under it. Takes `scale` and `whole` as bars do.
- `picture = "units"`: one small square for each one counted, so "about 74 times a year" is 74 squares. One or two rows, whole figures from 1 to 100, and `each` says what a square is ("Each square is one move a year").

Lesson from the feed tests of December 28, 2026: a card for a model result shows one figure, the post's own claim
("about 10 of every 100 coins"). Two model figures side by side (46 of 100 beside almost none) were read as a forecast
by 2 to 5 of 6 readers in three tries, even with "a model, not a forecast" on the card.

### Layouts: vary them, as long as the picture stays clear (founder, December 24, 2026)

Three cards in a row were the same two bars. The founder's rule, for new graphics and for every study: keep varying the chart design from card to card and from study to study, as long as each one is still clear. The pool of approved layouts is `LAYOUTS` in `card.py`: bars, dots, columns and units. `python3 tools/distribute/postcards.py layout NAME` says which of them fit a card's finding and which to use: one that neither of the two carded posts before it (by send time) nor its study's last card used, when one fits. `postcards.py check` warns on a needless repeat and fails for posts due from January 4, 2027; cards queued and reviewed before the rule stay as they are, and nothing already posted is rebuilt. Every other card rule stands: the finding's own numbers as the picture, one limit line, the fit check, the palette, the article link bottom left.

A layout joins the pool only after six simulated newcomers (`tools/reader_sim/personas.py --n 6`) meet it as a shared picture with no post beside it, on the same sample finding as the bars card, and say it back right with no misread that the layout itself caused; a layout that fails is deleted, not kept for later. The first round (December 24, 2026; sample: amounts of 100 bitcoin or more moved about 74 times a year in 2020–22 and about 17 in 2023–25):

| Layout | Said back right | Misreads the layout caused | Result |
|---|---|---|---|
| bars (the control) | 6 of 6 | none | in the pool |
| columns | 6 of 6 | none | in the pool |
| units | 6 of 6 | none (one reader first took the squares for bitcoin, then read the key) | in the pool |
| a sloping line between two periods | 6 of 6 | 3 of 6, in both of two tries: "a steady, gradual slide" (2), "bitcoin going downhill" (1) | dropped |
| a line through three periods | 5 of 6 | 2 of 6, in both of two tries: read as bitcoin's price rising and crashing | dropped |
| two dots on one line | 5 of 6 | 1 of 6 read the direction backwards; with two currencies, 2 of 6 read "a range" or "a slider" | dropped |
| circles sized by area | 6 of 6 | 1 of 6 took circle size for the amount of bitcoin | dropped |

So on a card shared alone, any line reads as a price chart or as a steady trend, and a shape with size reads as an amount of bitcoin. Do not try those again without a new idea for that misread. Readers who turned amounts into owners did so on every layout, the bars included: that comes from the words, and the limit line is what answers it. A finding that no approved layout fits takes the study's shared chart, as before.

Each row has `label`, `value`, `big` (the figure in words, such as "about 22") and `small` (its unit, such as "of every 100");
`pale = true` draws the earlier or reference row lighter. The card also needs `title` (the finding), `sub` (what was counted)
and `limit` (the one thing the figures cannot show). Post cards are listed in `distribution/postcards.toml` and built with
`python3 tools/distribute/postcards.py build NAME`. Test a new card in the simulated feed before it replaces a card: a
picture that readers do not understand is worse than a plain sentence.

`link` with a `takeaway` in the spec draws variant D (founder Dec 28, 2026): the study's question as the big line, the takeaway line (different from the post text), a dark "Read the full study →" button and the full address. The caveat stays in the alt text and the post, not on the picture. Without a takeaway the `link` shape draws the standard discovery layout. In study.json the optional fields `card_question` (the big hook line, spec key `hook`) and `card_takeaway` (about 30 words) feed it; both must exist, otherwise the standard card is drawn. Card text only: published titles and findings are never touched.

A discovery card's headline is checked by `tools/distribute/package.py`: a short figure or one plain insight sentence, never the study name. When a long headline is used the body sentence and limit line under it carry the precise evidence.
