# Translations

Spanish (`es`, `/es/...`), Brazilian Portuguese (`pt-BR`, `/pt/...`), Simplified Chinese (`zh-Hans`, `/zh/...`), Japanese (`ja`, `/ja/...`), Korean (`ko`, `/ko/...`), and since Dec 16, 2026 (founder) Turkish (`tr`, `/tr/...`), Vietnamese (`vi`, `/vi/...`), Hindi (`hi`, `/hi/...`), Indonesian (`id`, `/id/...`) and German (`de`, `/de/...`) versions of published studies, methods notes and some site pages. The English page is authoritative; every translated page says so at the top and links back to it.

## The rule

A translation is published only when, for the current English text:

1. **every segment is translated** and none is out of date (a changed English sentence makes its translation stale, and the translated page is withdrawn until it is redone);
2. **the mechanical check passes**: every number written in digits has the same value (written the way the language writes numbers), links, emphasis and inline code are unchanged, the title and description fit search limits, and nothing calls AI review "peer review";
3. **the outside AI review** (OpenAI Batch API at half price, brief `tools/translate/brief-translation.md`) has read that exact text, and every critical or major finding is either fixed (which triggers a new review) or declined with a reason.

`build.py` enforces this: a translation that fails any step is simply not built, and the English page shows no link to it. There is no way to publish an unchecked translation by mistake.

## Files

```
translations/
  GLOSSARY.md                       fixed terms and number style for both languages
  <english path>/                   e.g. research/<slug>/ or methods/notes/<name>/
    <lang>.json                     one {"kind", "en", "tr"} pair per segment (es, pt-BR, zh-Hans, ja, ko, tr, vi, hi, id, de)
    review-<lang>.json, .md         the outside review of that language's current text (written by CI)
  _home/                            the language landing pages (/es/, /pt/, /zh/, /ja/, /ko/)
    source.html                     their English text (title and description in the first-line comment)
    <lang>.json, review-<lang>.*    translated and reviewed like any page (path /_home/)
  _batch.json                       only while a review batch is pending on a branch (never on main)
```

**Language landing pages (founder, Dec 15, 2026).** Each language has a landing page at its own folder (`/es/`, `/pt/`, `/zh/`, `/ja/`, `/ko/`, `/tr/`, `/vi/`, `/hi/`, `/id/`, `/de/`) in place of a translation of the English homepage, which changes too often to keep reviewed. Its fixed text is `_home/source.html`, translated and reviewed like any page (`translate.py prepare /_home/`); build.py puts it inside the homepage's header and footer and adds the list of that language's live pages (studies, then methods notes) from their own reviewed titles and descriptions, so a new translation appears there as soon as it is live, without another review. A landing page is published once its own text is reviewed and its language has at least one live page; it links to the English homepage with hreflang, and the homepage links back. Editing `source.html` restarts all its reviews, like any English edit.

**Site pages (founder, Dec 16, 2026).** The research register (`/research/`), About (`/about/`) and Get new research (`/subscribe/`) are translated like any page (`translate.py prepare /about/`; `translation.SITE_PAGES`), each in its own pull request, and `translate.py todo` lists them when their English changes. Contact, the media kit, Terms, Privacy and the methods page stay in English, and so do the pages added on Dec 16, 2026: the data page (`/data/`), the charts pages and chartbook (`/charts/`, `/chartbook/`), the research programme (`/releases/`) and the research index (`/research-index/`). They are reference lists that change with every publication, so a translation would go offline each time (site audit, Dec 16, 2026; the founder can ask for any of them). Parts of these pages that change with every publication are marked `<!--tr-keep-->` in build.py and are neither translated nor reviewed: the register's lists of studies and methods notes (`<!--tr-keep:list-->`) show each page that is live in the reader's language with its own reviewed title and description, linked to the translation, and every other page in English, labelled as such; About's "where things stand" count and per-study record appear in English. So a new publication never takes these translations offline, while an edit to their fixed text does, as on any page. On every translated page, links to our pages that are live in the same language (the header's Research, About and Subscribe, the logo once the landing page is live) go to those translations; there is still no visible language switch. **Widened Dec 19, 2026 (founder, "add every remaining page to the nightly translation queue"):** `SITE_PAGES` now also lists methods, measures, timestamps, data, independence, challenge, contact, privacy, terms, licence, media kit, support, podcast, AI, verify, open questions and extraction, so every page's footer language menu can show a reviewed translation; until a page's translation is built the menu links a labeled Google machine translation for that language, which disappears by itself when it lands. Left out because their text changes daily or is generated: `/releases/`, `/charts/` and chart pages, `/chartbook/`, `/research-index/`, `/corrections/`, `/thank-you/`. Translate in the order `todo` prints, after the English settles.

Charts that are inline SVG get their labels translated (each `<text>` is a segment). Data, code, downloadable files and the site navigation stay in English. Translated pages are not part of a study's Zenodo deposit or its release check, so adding or fixing a translation never changes a study's version or DOI.

## Per publication, the day after (founder rules, Dec 10, 2026)

Every page is translated after its English version is published, in its own pull request, never in the publication pull request. A scheduled task runs once a day at 1:41 PM New York (founder, Dec 17, 2026: after the nightly review batch is back and after the morning release, so fixes and new pages both reach that night's review; it checks for work first and stops when there is none; standing prompt in project files research/tasks/standing/translations.md):

1. **Open translation pull requests first.** For each open pull request from a `claude/translations-*` branch whose reviews have come back: fix findings that point to a real error, and decline repeats, reversals of earlier fixes and fixes that break the title or description limits by adding `"responses": {"F2": "rejected: <reason>"}` to `review-<lang>.json`. The reviewer cannot see its earlier rounds, so it tends to repeat and reverse itself. **At most 3 review rounds per translation** (`review.py` enforces it); a translation still blocked after round 3 is dropped from the pull request and retried later. When `translate.py check --strict` passes and CI is green, the agent merges the pull request (merge rule below).
2. **New publications.** `python3 tools/translate/translate.py todo` lists published pages with missing or out-of-date translations, and translations merged while review findings were still open ("blocked"; they stay offline until each finding is fixed or declined in a new pull request). For each page, on a branch `claude/translations-<page>`, run `translate.py prepare <path>` and fill every empty `"tr"` in every language (ten since Dec 16, 2026) (keep `"en"` and HTML tags untouched; follow `GLOSSARY.md`, and keep the house voice of `distribution/VOICE.md`: the English's meaning and calm, plain register, with no added flourish, hype or softening). `translate.py check` must show no FAIL. Open one pull request per page: "Translations: <title>".
   **Backfill.** `todo` lists a page's missing languages separately when the page already has translations in other languages (the five languages added Dec 16, 2026). After the work above, each run takes at most one backfill page, the one `todo` names as next (landing and site pages first, then studies, then methods notes), on a branch `claude/translations-<page>-backfill`, in the missing languages only. One page per run keeps the extra reviews (about $0.10 to $0.40 per language per page) inside the review key's monthly spend limit.
3. Reviews run without anyone, once a night (founder rule, Dec 12, 2026, to cut cost): pull request runs only do the free checks; at 04:00 UTC (11 PM New York) the *Translation review* workflow submits one batch per open `claude/translations-*` pull request whose branch does not change the English (only approved English, already on main, is reviewed), collects the results hourly and commits `review-<lang>.json/.md` to the branch. The next round goes out in the next night's batch, so several fixes in one day cost one round. A manual run with `submit: true` sends early when a page cannot wait: send it once, after the day's last English and translation edit, and edit nothing on that page until the batch is collected, because a translation changed while its batch is out is paid for and its review thrown away (Dec 13, 2026: eight early submits in four hours, ten reviews discarded). Each pull request sends only the translations it changes itself (`review.py submit --changed-since origin/main`), so parallel translation pull requests never pay for the same review twice. The brief and glossary go first in every request with one explicit prompt-cache breakpoint, so only that fixed part is written to OpenAI's cache and the page text is billed at the plain input rate (before Dec 11, 2026 every request was written to the cache in full at 1.25 times the input price and never read).

Cost: about $0.01 to $0.05 per language per round for a methods note at batch prices; study #1 (5,800 words) cost $0.66 for round 1 in all five languages (measured Dec 11, 2026). Measured Dec 16, 2026 over every review so far: a release costs about $0.20 to $0.36 per language across its rounds, so about $2 to $3.60 per release in ten languages, about $35 to $60 a month at four releases a week.

**Finish the English before translating (founder, Dec 11, 2026, to cut cost).** Any change to a translated page's English restarts every language's review at round 1 (about $2 to $3 for a study in ten languages) and takes its translations offline until they pass again. So: make every planned English edit before the translation pull request opens; after translations exist, edit a published page's English only for a correction or a change that cannot wait, and group several edits into one change rather than a series. Edits made inside `<!--en-only-->` blocks do not affect translations. **Trivial edits keep their reviews (founder, Dec 17, 2026, to cut cost).** When a segment's English changes only in spelling (British to US forms), in link or image addresses, or in spacing, its translation is carried over with the new addresses (`translation.carry_tr`) and stays online with its review; `prepare` moves the review to the new text and records it under `carried_over` in `review-<lang>.json`. Any other change, including a changed word, number or formatting, still makes the translation stale. **English-edit guard:** the translation check on every pull request (`translate.py impact --base origin/main`) lists the translations the branch would take offline and the rough cost of reviewing them again, so edits get grouped before they merge. It never fails a pull request: a correction may need the edit.

**Merge rule (founder, Dec 10, 2026):** agents may merge their own pull requests for site, tools, translations and fixes once every check passes. New studies are merged only after the founder says "approve" in chat on the HTML preview. Never merge a pull request that queues distribution posts (`distribution/queue/`); the publisher treats a merge as the founder's approval.

If the English page is corrected later, its translations go offline automatically and the next scheduled run redoes the changed sentences.

## When a language finds readers (founder rule, Dec 11, 2026)

- **Upgrade at about 1,000 visits a month.** When a language's pages reach roughly 1,000 visits a month (GoatCounter), its translations move to a stronger translation model and get a native-speaker review once a quarter, on top of the rule above.
- **Traffic check in mid-March 2027.** Per-language traffic is reviewed about three months after launch; a language that is barely read is dropped (its pages come down; English stays authoritative).

## Keeping readers in their language (founder, Dec 16, 2026)

A reader should never feel they have left their language. `build.py` (`add_lang_support`) writes `/lang.js` from
`tools/translate/lang.js`, with each language's notice text (`NOTICE` in `translation.py`) and the pages live in it:

- **Translated pages** point their links at pages live in the same language (`localize_links`, at build); links to our
  pages that are not are marked `hreflang="en"`. Visiting a translated page remembers its language in the reader's own
  browser (localStorage, no cookie).
- **English pages**, for a reader with a remembered language: links to pages live in that language open in it.
- **A discreet notice** on English pages, in the reader's language (remembered, else the browser's language when it is
  one of ours and comes before English): a link to our reviewed translation when the page has one; otherwise
  "not yet available" with a one-click Google machine translation, labelled as not reviewed by us, with the English
  original as the official version. On Google's translated copy, a label says so and links back to the original. The ×
  hides the notice for that language for good. Never an automatic redirect, and no language switch in the header.
- **Counts**: GoatCounter events `lang/<dir>/untranslated/<path>` (and `#machine` when used) show which untranslated
  pages readers in each language reach, as a guide to what to translate next.
- `build.py --check` (`lang_check`) requires `lang.js`, the visit counter and the right `<html lang>` on every site page.
