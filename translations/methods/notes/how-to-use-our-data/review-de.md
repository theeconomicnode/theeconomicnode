# Translation review: /de/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a7d1bc130c8370d1609a0bc5b013531fc580d4c1b9fbfadd4c73de92dc275bfc`; 9115 tokens in, 1894 out; about $0.02.

## Verdict

Only after the fixes below. The translation changes a measured property of transaction outputs into a rounding operation and broadens the scope of the AI explanation.

## Findings

- **F1** (major, segment 8): “lassen Sie sich von einem KI-Assistenten alles erklären” adds “alles” (“everything”), making the AI explanation sound more comprehensive than the English “ask an AI assistant to explain it.”  
  Proposed fix: <a href="/methods/notes/asking-an-ai-about-a-study/">bitten Sie einen KI-Assistenten, Ihnen die Studie zu erklären</a>
- **F2** (critical, segment 27): “2,0 % auf 10.000 sats gerundet” implies that the amounts were rounded to a 10.000-sat increment. The finding counts outputs whose original amounts were already multiples of 10.000 sats.  
  Proposed fix: Der erste Befund der Studie lautet: „Unter den kleinen Outputs (unter 100 $) in einfachen Transaktionen im Jahr 2025 hatten 3,9 % einen runden Dollarbetrag (zufallsbereinigt), und 2,0 % waren Vielfache von 10.000 sats.“

## Could not verify

- The code examples mentioned in the text were not supplied, so their contents and outputs could not be checked.
