# Search metadata: titles, descriptions, indexing, share images

Founder decision, December 11, 2026. The aim is clicks from the readers we want: people looking for empirical answers to economic questions about Bitcoin. That doesn't mean the biggest Bitcoin audience, and a snippet must never sound more conclusive than the evidence. Google treats lengths as guides rather than cut-offs, and it can rewrite titles and snippets.

## Operating rules (founder, December 18, 2026; frozen)

After the December 18 SEO audit the founder froze these rules. Apply them to every new study and page. SEO is not a continuous on-page exercise: no ongoing tinkering unless Search Console evidence shows a specific problem.

1. **Write for the actual search question.** Plain-language wording plus one relevant technical term where it helps people find the research. No keyword stuffing.
2. **Keep the editorial headline and the search title separate.** The headline serves the reader; the search title can be more literal. Neither overstates the finding.
3. **Keep titles concise.** 60 characters is a house rule, not a Google requirement.
4. **Write accurate descriptions.** Say what the page investigates and what it contributes. No promotional language or unsupported claims.
5. **Keep technical hygiene.** Unique titles, canonical URLs, one H1, valid structured data, a sitemap that matches the indexable pages, and indexing decided by page type.
6. **Link where it genuinely helps.** Link each study to the glossary definitions, methods notes and related research it relies on. Never add links just to raise link counts.
7. **Earn outside authority.** Citations, references and links come from research distribution and DOIs. Never manufacture backlinks, and never turn TEN into an SEO-content operation.
8. **Use Search Console evidence.** Change titles in response to real queries and performance, never guesses or third-party ranking snapshots.

Three qualifications:
- Never force a popular keyword into a title if it makes the research sound broader than it is.
- Don't rewrite published study packages repeatedly for marginal SEO gains, especially where a change needs re-signing. (The three search-title changes of December 18, 2026, done at the founder's choice, are the last for now.)
- Founder exception, December 20, 2026 (newcomer framing): the search titles of the home, Research, About, glossary, charts, chartbook and research program pages were changed once to name money or the economy in place of the field label "Bitcoin economics", and four study search titles lost their specialist terms. Bitcoin stays in every title. The freeze above applies again from here.
- Founder exception, December 20, 2026 (remaining-pages audit, his message of 18:21 UTC: "make sure we optimize current ones and all future generation like this"): a chart page's browser and search title is now the title drawn in the chart itself, in full (at most 80 characters, so the 60-character house rule does not apply to chart pages). Rule 2 (headline and search title kept separate) does not apply to chart pages: a chart has one title. `content/chart-titles.json` is read only for a chart with no drawn title. One change to all chart pages at once; the freeze applies again from here.
- Don't judge progress on clicks alone while the domain is new. Track indexing, impressions, queries and relevant outside citations over time.

What the checks enforce: `tools/release_check.py` check 22 fails a search title over 60 characters, with the brand, ending in a filler word ("…? Evidence") or using promotional or overclaiming words ("proves", "debunks", "shocking"), and a search description with method wording or those words; it warns when a study page links to no glossary definition or methods note. `build.py --check` covers rule 5 (titles, canonicals, JSON-LD, sitemap, robots.txt). It warns when a chart page's title is the cut-off start of a caption or differs from the chart's own title. Rules 1, 2, 6, 7 and 8 stay human judgement. Next performance review: January 15, 2027 (four weeks after the audit), from the Search Console report.

## Titles
- Write each title for what a searcher is looking for and what the page is actually about. Don't force a generic Bitcoin keyword or the brand into every title.
- Top-level pages (`content/*.html`) carry `"seo_title"` in their front matter, and `python3 build.py --check` fails without it. Generated pages (register, podcast, support, corrections, measures) set it in `build.py`.
- Studies (founder, December 14, 2026): `study.json` `"search_title"` is Google's title, at most 60 characters, no brand: what a searcher types plus what the page is about ("Bitcoin: do bigger coins move faster? Spending by size"), never more conclusive than the finding. The headline (`title`) is also at most 60 characters, plain, the same finding. `tools/release_check.py` check 22 fails on either. Share cards and translations keep the headline.
- Name the subject the way searchers do (SEO audit, December 18, 2026). Pair the plain words with the one term people actually type for it, such as "difficulty adjustment", "transaction fees", "UTXO" or "unit of account", when the page is about that thing. Prefer a question the reader would ask. No filler words ("Evidence", "Analysis") just to fill the length.
- The page's own `title` stays as the heading and the text the translations work from. The search title is English search metadata only.

## Descriptions
- About 70 to 160 characters. Say what the page gives the reader, not how it was made.
- **Studies:** `study.json` `"search_description"` is required, and `tools/release_check.py` check 22 fails without it. Write it as **question or finding → key qualification → scope**. Never describe the method (no protocol, timestamps, pre-registration or "tested with"), never claim more than the evidence supports, and only state a period or data range that is true for that study. It replaces the page's description and its Open Graph and Twitter descriptions. Translations keep translating the page's own description.

## Indexing (decided page type by page type)
| Page type | Indexed |
|---|---|
| Studies, register, about, methods, methods notes, measures | Yes |
| Research materials hub, pre-registered protocol, data guide, red-team review, our responses to reviews | Yes: a researcher could search for these |
| Protocol amendments, raw test output, outside AI review rounds, artefact checks, a study's licence file (covered by /licence/) | No: supporting artefacts, still public and linked |
| Thank-you, short links, 404 | No |

The rules are `MATERIAL_RULES` in `build.py`. A study can override any one file in `study.json` `"materials_index": {"<path>.md": true}`. Noindex is not privacy: anything private never goes on the site at all. Every indexable page is in `sitemap.xml`, and `build.py --check` fails if one is missing.

## Machine copies stay out of search results
A study also exists as `press.md`, `ai-context.md`, `study.json`, feeds, citation files and embed snippets. In search results these competed with the study page itself (seen for "Does anyone price in bitcoin?", December 18, 2026). `robots.txt` (`robots_txt()` in `build.py`) tells Googlebot and Bingbot to skip those files; every HTML page, data CSV, chart image, `llms.txt` and the IndexNow key stay crawlable, and AI crawlers keep access to everything. `build.py --check` (`robots_check()`) fails if robots.txt would block a sitemap page or stop blocking the machine copies. Any new machine-readable format a study gains should be one of the skipped file types or get its own rule.

Every `robots.txt` group also carries `Content-Signal: search=yes, ai-input=yes, ai-train=yes` (contentsignals.org): founder decision, December 25, 2026, all uses allowed, because the aim is to be found and cited. `robots_check()` fails if a group lacks it. It states a preference; it does not block or enforce anything.

## Structured data
Study pages carry ScholarlyArticle + Dataset + BreadcrumbList (Home › Research › study). The article image is the study's own `cards/discovery.png`, the same as its share image.

## Share images
A study's Open Graph and Twitter image is its big-number card `cards/discovery.png` (1200×675). Without one, the site's default card is used.

## Checking it works
Once Search Console access is live (distribution/SETUP.md §14), the monthly report shows clicks, impressions, click rate and position by search, plus pages Google hasn't indexed. Use that rather than guessing to decide which titles and descriptions to rewrite.
