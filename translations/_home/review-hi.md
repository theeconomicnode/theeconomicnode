# Translation review: /hi/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `605428f4df8250f90fa2535612701fe542b43c3502627a0bff988eac143728bb`; 4871 tokens in, 1345 out; about $0.01.

## Verdict

Only after the fixes below. The Hindi adds an explicit coverage endpoint that the English does not state and omits the English titles of two pages cited by name.

## Findings

- **F1** (critical, segment 4): “2009 से अब तक” explicitly says the record covers transactions up to the present. “Dating back to 2009” specifies how far back the record goes without stating an endpoint.  
  Proposed fix: बिटकॉइन के सार्वजनिक ब्लॉकचेन पर 2009 से ऑन-चेन लेनदेन का सत्यापन-योग्य रिकॉर्ड उपलब्ध है।
- **F2** (major, segment 10): “हमारे बारे में” and “नया शोध पाएँ” replace the cited page titles “About us” and “Get new research.” The glossary requires retaining the English titles and adding the Hindi translations in square brackets.  
  Proposed fix: Use <a href="/about/">About us [हमारे बारे में]</a> and <a href="/subscribe/">Get new research [नया शोध पाएँ]</a>.

## Could not verify

Nothing listed.
