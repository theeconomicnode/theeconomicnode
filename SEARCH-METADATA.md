# Search metadata: titles, descriptions, indexing, share images

Founder decision, December 11, 2026. The aim is clicks from the readers we want: people looking for empirical answers to economic questions about Bitcoin. That doesn't mean the biggest Bitcoin audience, and a snippet must never sound more conclusive than the evidence. Google treats lengths as guides rather than cut-offs, and it can rewrite titles and snippets.

## Titles
- Write each title for what a searcher is looking for and what the page is actually about. Don't force a generic Bitcoin keyword or the brand into every title.
- Top-level pages (`content/*.html`) carry `"seo_title"` in their front matter, and `python3 build.py --check` fails without it. Generated pages (register, podcast, support, corrections, measures) set it in `build.py`.
- Studies (founder, December 14, 2026): `study.json` `"search_title"` is Google's title, at most 60 characters, no brand: what a searcher types plus what the page is about ("Do large bitcoin UTXOs move faster? Spending by coin size"), never more conclusive than the finding. The headline (`title`) is also at most 60 characters, plain, the same finding. `tools/release_check.py` check 22 fails on either. Share cards and translations keep the headline.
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

## Structured data
Study pages carry ScholarlyArticle + Dataset + BreadcrumbList (Home › Research › study). The article image is the study's own `cards/discovery.png`, the same as its share image.

## Share images
A study's Open Graph and Twitter image is its big-number card `cards/discovery.png` (1200×675). Without one, the site's default card is used.

## Checking it works
Once Search Console access is live (distribution/SETUP.md §14), the monthly report shows clicks, impressions, click rate and position by search, plus pages Google hasn't indexed. Use that rather than guessing to decide which titles and descriptions to rewrite.
