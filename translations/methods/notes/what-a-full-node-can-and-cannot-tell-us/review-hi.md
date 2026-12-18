# Translation review: /hi/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `108c0a7d506388bad080c2c01ed65d0d0c35777da5f66a602742ef9806ba1eb7`; 8575 tokens in, 5126 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish the node from the transaction that spends and creates outputs, preserve the cited study title’s comparison, and clarify the references to common control and dollar-denominated size classes.

## Findings

- **F1** (major, segment 10): In “वह कौन-से पिछले आउटपुट खर्च करता है (उसके इनपुट)”, “वह” picks up the full node from the preceding sentence. The transaction, not the node, spends and creates the outputs.  
  Proposed fix: लेनदेन किन पुराने आउटपुटों को खर्च करता है (ये उसके इनपुट हैं), कौन-से नए आउटपुट बनाता है, और इन सभी आउटपुटों की satoshi में सटीक राशियाँ क्या हैं;
- **F2** (critical, segment 14): The translated study title says “जल्दी स्थानांतरित होते हैं” (move quickly or soon), losing the explicit comparison in “move faster.”  
  Proposed fix: [ज़्यादा राशि वाले बिटकॉइन कॉइन अपेक्षाकृत जल्दी स्थानांतरित होते हैं, लेकिन अंतर कम हुआ है]
- **F3** (major, segment 21): “एक साथ नियंत्रित होने” can mean being controlled at the same time. The ownership heuristic groups coins that are probably under the same control, not coins whose control is simultaneous.  
  Proposed fix: अनुभव पर आधारित मोटे नियम उन कॉइनों को एक समूह में रख सकते हैं जिन पर संभवतः एक ही इकाई का नियंत्रण है
- **F4** (major, segment 33): “डॉलर आकार वर्ग” does not clearly say that the category is based on the amount expressed in dollars. That category is one of the three dimensions that define each row.  
  Proposed fix: UTC दिन, लेनदेन के रूप और डॉलर में व्यक्त राशि के वर्ग के हर संयोजन के लिए एक पंक्ति है

## Could not verify

- Whether “how our methods work” in segment 26 is the linked page’s title or descriptive link text. The page title is not supplied, so applicability of the glossary’s bilingual-title rule could not be checked.
