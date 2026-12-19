# Translation review: /hi/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `937af577d5e2f501d4d2a518dc77b41b3fad99f4771890ef1944e74d96dd5519`; 9013 tokens in, 2331 out; about $0.02.

## Verdict

Only after the fixes below. The reported percentages should clearly refer to eligible outputs, and the translation should explicitly state that counting change reduces precision.

## Findings

- **F1** (critical, segment 24): “सभी आउटपुट में से” can make the reported percentages read as shares of all on-chain outputs, rather than shares of the eligible outputs in the table described in segment 17.  
  Proposed fix: पात्र आउटपुट में से बैच श्रेणी के लेनदेन वाले आउटपुट का हिस्सा 2013 में 16% से बढ़कर 2021 में 42% हो गया, फिर 2025 में घटकर 30% रह गया।
- **F2** (major, segment 30): “इस चुनाव की कीमत सटीकता है” leaves the direction of the trade-off unclear. The English says that this choice makes the measure less precise.  
  Proposed fix: इस चुनाव से माप की सटीकता घटती है।

## Could not verify

- The table rows and the body of the Python script were not included in the supplied segments.
