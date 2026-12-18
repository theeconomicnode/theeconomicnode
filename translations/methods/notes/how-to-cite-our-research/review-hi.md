# Translation review: /hi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `044775d05cc796ef2dd93bdeea0201697e8f8e332f91c550f3416263ae14701c`; 9396 tokens in, 4384 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi translation is not yet faithful enough to publish as a labelled translation: it leaves F2’s measured decline ambiguous, obscures the comparison between sat-denominated increments, and weakens the distinction between clarifying a finding’s limits and qualifying the finding itself.

## Findings

- **F1** (major, segment 20): “<code>/v1/</code> पते पर डेटा” reads as if <code>/v1/</code> were one specific address. The English applies the immutability guarantee to data at any address with that version path.  
  Proposed fix: जिस वेब पते के पथ में <code>/v1/</code> है, उस पते पर उपलब्ध डेटा कभी नहीं बदलता
- **F2** (critical, segment 22): “बिटकॉइन में गोल राशियों में गिरावट” can mean that the round amounts themselves became smaller. F2 is about round amounts occurring less often, not about their size.  
  Proposed fix: उस अध्ययन का निष्कर्ष F2 यह है कि बिटकॉइन में गोल राशियाँ मिलने की आवृत्ति घटी है। यह निष्कर्ष <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a> पर है।
- **F3** (major, segment 24): “उसकी सीमाएँ स्पष्ट करता है” says a later study clarifies the finding’s existing limits. In the English, qualifying a finding means restricting its scope or adding conditions to how it applies, not merely explaining it more clearly.  
  Proposed fix: स्थिति वर्तमान आकलन है। यदि कोई बाद का अध्ययन वही निष्कर्ष फिर से पाता है, उसका दायरा सीमित करता है या उसके लागू होने की शर्तें जोड़ता है, या उसका खंडन करता है, तो स्थिति बदल जाती है।
- **F4** (major, segment 27): “उससे अध्ययन के समर्थन से अधिक न पढ़ ले” is a literal rendering of “reading more into it” that obscures the point: the reader should not draw an inference from the number that the study does not support.  
  Proposed fix: यदि आप कोई संख्या उद्धृत करते हैं, तो उसके साथ "does not show" पंक्ति भी उद्धृत करना पाठक को उस संख्या से ऐसे निष्कर्ष निकालने से रोकने का सबसे सरल तरीका है जिनका अध्ययन समर्थन नहीं करता।
- **F5** (critical, segment 32): “10,000-sat के चरणों” and “1,000-sat के चरणों” suggest stages in a process. The numbers refer to increments: the study compares how often output amounts are round in dollars with how often they are multiples of each increment.  
  Proposed fix: अध्ययन में पाया गया कि छोटे आउटपुट की राशियों में डॉलर में गोल संख्याएँ 10,000 sats के गुणजों से अधिक बार मिलती हैं, लेकिन 1,000 sats के गुणजों से अधिक बार नहीं।
- **F6** (major, segment 33): “प्रोटोकॉल के विरुद्ध” can read as testing in opposition to the protocols. The English says the protocols were fixed in advance and used as the standard for testing the studies.  
  Proposed fix: हमारे अध्ययनों को पहले से तय प्रोटोकॉल के आधार पर परखा जाता है
- **F7** (major, segment 49): The suggested citation leaves “Cite our research in your paper or article” without the required bracketed Hindi title and leaves the publication type as “Methods note” instead of the fixed Hindi label “पद्धति नोट”.  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [अपने शोध-पत्र या लेख में हमारे शोध का हवाला कैसे दें]. पद्धति नोट. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The study and dataset citation examples, the five-line Python snippet, and its output are referenced but not included in the supplied segments.
