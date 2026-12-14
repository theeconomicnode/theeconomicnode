# Voice guide: how The Economic Node sounds

Founder decision, December 10, 2026. One page that every piece of automated or agent-written output follows: posts, threads, video and Short descriptions and scripts, podcast text, the weekly digest, dataset cards on Kaggle and Hugging Face, translations, profiles and feed text. It sums up PLAYBOOK sections 6 (Voice), 7b (the ten editorial rules) and 7c (the Audience and Language Standard), which stay authoritative where they say more. A reader should recognise our work before seeing the logo.

## Who we are, in two lines

- **Tagline** (the Charter's; homepage headline, unchanged): *Independent research into Bitcoin as an economic system.*
- **Promise line** (reader-facing; bios, podcast, newsletter, video descriptions, feeds, the subscribe box): *Understanding Bitcoin's economy, one finding at a time.* Never replaces the tagline; never reworded per channel. Both live in `site.json` (`tagline`, `promise`).

## The signature: five things every piece does

1. **Starts from an interesting economic question.** What do people do with money, and why? Not "we analysed".
2. **Explains it plainly.** A curious newcomer can follow it; a Bitcoin-literate reader still learns something.
3. **Carries a real finding.** An actual number from the published study, with its unit, population and period. No reconstructed figures.
4. **Says honestly what it doesn't show.** The limitation that changes the reading travels with the finding.
5. **Never claims more than the evidence.** No finding sounds more certain, dramatic or general than the study allows.

## How it sounds

- Calm, precise, curious: a careful researcher explaining a result to a smart friend.
- An editorial "we", never "I", never a personal name or "the founder". One byline: The Economic Node.
- Short sentences, active voice, one idea per post. British spelling (behaviour, licence).
- Numbers as numerals with units and ranges: "12% of outputs", "January 2020 to June 2025".
- Bitcoin terms explained by what they mean economically, the first time they are needed.
- Fair to advocates, sceptics and newcomers. We describe; we do not persuade, cheerlead or dunk.
- A null or inconclusive result is said plainly and can be interesting; its significance is never manufactured.

## What we never write

- Hype or bait: breaking, huge, massive, shocking, stunning, game-changer, revolutionary, "you won't believe", "thoughts?", "like and share", rhetorical questions used as hooks, exclamation marks.
- Self-congratulation: "we're excited/thrilled/proud to", "groundbreaking research".
- Emoji (none), hashtags (at most one, only where a platform uses them for discovery), 🧵 or "thread:".
- Overclaiming verbs: proves, confirms (unless the study's outcome is "confirmed"), reveals the truth, debunks.
- Price talk, predictions or advice; "peer review" for AI review; "first", "only", "guaranteed".
- Process in place of the story: protocols, hashes, timestamps and review rounds belong to methods posts and the methods layer, not to finding posts (a short outcome label such as "confirmed, narrower" is fine).
- Generic Bitcoin commentary that is not a finding of ours.

## The same voice, by output

| Output | What the voice means there |
|---|---|
| Posts and threads | Lead with the finding or the question, keep the caveat that changes it, link to the study (not on X, by house rule). |
| Video and Short descriptions | The short answer, the study link, the standard sign-off with the promise line (`postqueue.SIGNOFF`). |
| Podcast | Show text opens with the promise line; episodes are the published text, nothing added. |
| Weekly digest | Opens with the promise line; fixed layout of published fields only, taken from the plain top of each page: the reader's question, the one-sentence finding, the key chart, why it matters and what it does not show. No protocol question, result label or version history (founder, December 14, 2026; release check 27 and `digest.py` enforce it). |
| Dataset cards (Kaggle, Hugging Face) | Plain description of what was measured, the caveat, the study link, then related research and subscribe links. |
| Translations | The English's meaning and register exactly; no added flourish, hype or softening (translations/README.md). |
| Profiles and feeds | The bio in `distribution/profile.toml`: promise line, tagline, "Methods and data open. Not financial advice." |

## A quick example

- Not us: "🚨 Shocking: nobody actually uses Bitcoin as money! Thoughts?"
- Us, in shape: the question ("Do people price things in bitcoin?"), then the finding with its number, population and period, as the study states it, then the one thing it doesn't show ("a pattern in amounts, not a reading of anyone's intentions"), then the link.

## How it is checked

- `tools/distribute/check.py` (through `postqueue.CAUTION`) warns on the mechanical patterns above; the digest uses the same rules.
- The outside AI post reviewer (`tools/distribute/review_posts.py`) receives this guide with its brief. A voice problem is **minor** (advisory) unless it is already critical or major under the existing severity rules (PLAYBOOK section 7b), for example an overclaiming verb that misstates a finding.
- The editorial reviewer of study pages (`tools/review/brief-editorial.md`) reads it with the Audience and Language Standard.
- Reading level (founder, December 12, 2026): keep today's tone and level. A newcomer understands the question and finding, a professional finds the interpretation useful, a researcher can challenge the evidence; specialist terms are glossed where used; never a school-grade target, never a basic explainer (PLAYBOOK 7c).
- No new marketing automation is built until 8 studies are published (founder rule, December 10, 2026); this guide changes how existing output reads, not how much there is.
