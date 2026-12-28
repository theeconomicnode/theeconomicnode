# Translation review: /hi/terms/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `df3e85ced84d3fc4a7bc76bf8be83a3c4f1b72739d5467df5f73dffe2d994a91`; 12344 tokens in, 1784 out; about $0.02.

## Verdict

Only after the fixes below. The Hindi needs to state explicitly who must receive credit, whose decisions the disclaimer refers to, and what the site cannot guarantee. The heading and link for objections to research also need the glossary term.

## Findings

- **F1** (major, segment 5): “श्रेय देकर” requires attribution but does not say who must receive it. The English makes crediting The Economic Node a condition of reusing the text and charts.  
  Proposed fix: अगर आप हमें श्रेय दें, तो आप हमारे पाठ और चार्ट दोबारा इस्तेमाल कर सकते हैं। हमारा डेटा आप हमसे पूछे बिना दोबारा इस्तेमाल कर सकते हैं।
- **F2** (critical, segment 10): “आपके लिए फ़ैसले” means decisions made for you, not decisions you make. This obscures whose decisions the disclaimer covers.  
  Proposed fix: हमारे शोध का उपयोग करके आप जो फ़ैसले करते हैं, वे आपके अपने हैं।
- **F3** (critical, segment 12): “इनमें से किसी की गारंटी नहीं दे सकते” can refer to the site, research, data and code. In the English, “either” refers specifically to accuracy and availability.  
  Proposed fix: हम इन्हें सटीक और उपलब्ध रखने का प्रयास करते हैं, लेकिन न तो इनके सटीक होने की गारंटी दे सकते हैं, न ही इनके उपलब्ध रहने की।
- **F4** (major, segment 17): “चुनौतियाँ” reads as general challenges or difficulties. The heading refers to objections to the research, for which the glossary specifies “आपत्ति”.  
  Proposed fix: लिंक और आपत्तियाँ
- **F5** (major, segment 18): “उसे चुनौती दें” reads as a general or confrontational challenge rather than an invitation to raise an objection to a study.  
  Proposed fix: अगर आपको लगता है कि कोई अध्ययन गलत है, तो कृपया <a href="/challenge/">उस पर आपत्ति दर्ज करें</a>।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [10, 12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The Hindi must make clear that neither accuracy nor availability is guaranteed.

- **F6** (critical, segment 12): “दोनों की गारंटी नहीं दे सकते” can mean that accuracy and availability cannot both be guaranteed, leaving open the possibility that one is. “Can't guarantee either” rules out each guarantee separately.  
  Proposed fix: हम इन्हें सही और उपलब्ध रखने का प्रयास करते हैं, लेकिन न तो इनके सही होने की गारंटी दे सकते हैं, न इनके उपलब्ध होने की।
