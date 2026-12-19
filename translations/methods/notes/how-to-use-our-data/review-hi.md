# Translation review: /hi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7ec522449cff554cef8fe08735fd026903f6332abcd0c6ec925ebf36afe82818`; 9485 tokens in, 4050 out; about $0.03.

## Verdict

Only after the fixes below. The calculation needs to make clear that only usd_bg is halved, and the wording about reproducing findings should distinguish recalculating published results from writing conclusions anew.

## Findings

- **F1** (major, segment 2): “प्रकाशित निष्कर्ष को कुछ पंक्तियों में दोबारा बनाएँ” reads as creating the conclusion again, rather than reproducing it by calculating from the data.  
  Proposed fix: प्रकाशित निष्कर्ष की गणना कुछ पंक्तियों में दोहराएँ
- **F2** (major, segment 5): “प्रकाशित निष्कर्ष को कुछ पंक्तियों में कैसे दोबारा बनाएँ” obscures that the guide shows how to reproduce the published finding from the data.  
  Proposed fix: प्रकाशित निष्कर्ष की गणना कुछ पंक्तियों में कैसे दोहराएँ
- **F3** (critical, segment 11): “(<code>usd_near</code> घटा <code>usd_bg</code> का आधा)” can be read as halving the difference. The English halves only <code>usd_bg</code> before subtracting it.  
  Proposed fix: पहले <code>usd_near</code> में से <code>usd_bg</code> का आधा घटाएँ, फिर नतीजे को <code>n</code> से भाग दें।
- **F4** (major, segment 25): “सबसे आसान तरीका” means the easiest way, but the English says the quickest way.  
  Proposed fix: इन दो नियमों को छोड़ देना ऐसी संख्याएँ पाने का सबसे तेज़ तरीका है जो अध्ययन से मेल नहीं खातीं।
- **F5** (major, segment 26): “प्रकाशित निष्कर्ष को दोबारा बनाएँ” frames the task as creating the conclusion again rather than reproducing a published finding.  
  Proposed fix: प्रकाशित निष्कर्ष को पुनरुत्पादित करें
- **F6** (major, segment 27): “तीनों संख्याओं को दोबारा बनाता है” says each example makes the numbers again rather than yielding the same three values.  
  Proposed fix: नीचे दिए गए हर उदाहरण से वही तीनों संख्याएँ मिलती हैं।
- **F7** (major, segment 44): “आप कोई परिणाम दोबारा बनाएँ” obscures that readers should report a discrepancy when they repeat the calculation and get a different answer.  
  Proposed fix: यदि आपको डेटा में कोई समस्या मिले, या किसी परिणाम की गणना दोहराने पर आपको अलग उत्तर मिले, तो <a href="/challenge/">हमें बताएँ</a>: पुष्ट त्रुटि को तारीख़ वाले नए संस्करण में सुधारा जाता है।

## Could not verify

Nothing listed.
