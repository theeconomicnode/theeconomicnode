# Writer step for answer-page texts and study texts (founder, Dec 23, 2026: fix misreads at the point of generation)

Use this as the prompt for any agent that writes or rewrites a question's card, "What the study found", "What it does not establish" or
"How to interpret this finding" (and, with `--kind`, a study finding, 30-second bullet or chart title). It runs BEFORE any reader sees a draft.

## Inputs
The study's own `short_answer`, `does_not_show`, `finding_sentence`, `limitations` and chart captions (the only source of claims and numbers),
and the rules in `NEWCOMER-WRITING.md` ("Answer texts" and "Misread triggers").

## Steps
1. **List the claims.** One line each: what was counted, the years, the figure, the one limit that must travel with it. Nothing outside the study.
2. **Write each section as short sentences, one idea each (25 words at most).** Subject first: say what was counted ("coins", "amounts"), never a person.
3. **Write the three likeliest WRONG readings** of the draft, in the voice of a reader who knows a little Bitcoin. Always consider these seven:
   (a) coins or amounts turned into people (holders, investors, "people waited");
   (b) a finding about a measure turned into a finding about safety, intent or advice;
   (c) a hint read as a result, or "no sign" read as "all is fine";
   (d) the second half of a two-part sentence dropped ("more than X but not more than Y" heard as "more than X");
   (e) "in dollars" heard as a currency people paid in;
   (f) a percent or "N more" heard without its base;
   (g) a size word ("mid-sized", "big") heard as a different size.
4. **Answer each wrong reading in the text itself:** add or move a plain sentence that states the opposite ("These are coins, not people.", "A lock with
   several keys is not a measure of safety."). If a wrong reading cannot be answered in one short sentence, the idea is too big: split the claim or drop it
   to the study page.
5. **Run the free checks:** `python3 tools/newcomer_precheck.py "<text>" --kind answer_part` (long sentences, figures, jargon, misread triggers) and
   `python3 tools/questions.py check` (word limits, every number in the study). Fix every line they print.
6. **Fact review each section alone** against the study before any reader: no section may rely on another to correct a misleading statement.
7. Only then read it, once, with the page profile (`brief_short_little.txt`). Two fix rounds per text remain the cap.
