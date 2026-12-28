# Translation review: /hi/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `479177e33f0cc84c977293b01ea66a312efc8399c3ee5e1fa0af58295eb38810`; 12644 tokens in, 1371 out; about $0.04.

## Verdict

Only after the fixes below. The title narrows the page to studies, and the wording about corrections does not clearly identify the study page as one of the two places where dated corrections appear.

## Findings

- **F1** (major, segment 1): “Bitcoin शोध अध्ययन” reads as “Bitcoin research studies,” narrowing the English “Research” to studies even though the index also covers guides and methods notes.  
  Proposed fix: शोध
- **F2** (major, segment 25): “अध्ययन पर” can be read as “about the study,” obscuring the requirement that dated corrections appear on the study’s own page as well as on the corrections page.  
  Proposed fix: <b>सुधार,</b> तारीख़ के साथ, अध्ययन के अपने पृष्ठ और सुधार पृष्ठ, दोनों पर।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 10, 12, 29] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segments 10 and 12 omit what the methods notes and guides are for, segment 4 obscures who receives credit, and segment 29 needs to state clearly what the public ledger records.

- **F3** (major, segment 4): “उनका श्रेय देते हैं” reads as giving credit for the data and earlier work, without saying that the data sources and earlier work are acknowledged.  
  Proposed fix: और इस्तेमाल किए गए आँकड़ों के स्रोतों और पहले के काम को श्रेय देते हैं।
- **F4** (major, segment 10): “इसमें कोई निष्कर्ष नहीं हैं” preserves only the final sentence. The translation omits that the notes explain how the research is done, including its tools, procedures and their limits.  
  Proposed fix: शोध कैसे किया जाता है: औज़ार, प्रक्रियाएँ और उनकी सीमाएँ। इसमें कोई निष्कर्ष नहीं हैं।
- **F5** (major, segment 12): “इसमें कोई निष्कर्ष नहीं हैं” preserves only the final sentence. The translation omits the guide's purpose and all four uses: citing, reusing, embedding and reproducing.  
  Proposed fix: हम जो प्रकाशित करते हैं, उसका इस्तेमाल कैसे करें: उसका संदर्भ दें, उसे दोबारा इस्तेमाल करें, उसे एम्बेड करें और नतीजों को दोबारा प्राप्त करें। इसमें कोई निष्कर्ष नहीं हैं।
- **F6** (major, segment 29): “का फ़िंगरप्रिंट, उसकी असली तारीख़ें, और यह बताता है” leaves it grammatically unclear that the fingerprint and dates are both recorded in the ledger. “रन” also leaves the timing reference unexplained, whereas segments 8 and 21 identify it as running the analysis.  
  Proposed fix: हमारे सार्वजनिक प्रोटोकॉल बहीखाते में हर प्रकाशित अध्ययन के प्रोटोकॉल का फ़िंगरप्रिंट और उसकी वास्तविक तारीख़ें दर्ज हैं। उसमें यह भी दर्ज है कि उस प्रोटोकॉल का Bitcoin टाइमस्टैम्प विश्लेषण चलाने से पहले लगाया गया था या बाद में।
