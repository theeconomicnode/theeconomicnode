# Translation review: /hi/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0a3de5ff513d0f93adf77f26e31df92c80884e77ebe167e9e60ea44eb8655727`; 8229 tokens in, 4348 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish amounts that are round from amounts that have been rounded, preserve the scope of a narrower confirmation, and state the null-result rule clearly.

## Findings

- **F1** (major, segment 2): “तय नियम” leaves out that these rules determine the result classification. The list “प्रकाशित शून्य परिणाम (null), अधिक सीमित दावे” also leaves it unclear whether the narrower claims are published.  
  Proposed fix: पहले से तय निर्णय नियम, शून्य परिणामों (null) और अधिक सीमित दावों का प्रकाशन, और इनका महत्व।
- **F2** (critical, segment 11): “लेकिन सवाल में जितना पूछा गया था उससे अधिक सीमित रूप में” leaves the restriction implicit. The English explicitly says the prediction holds only in the narrower form.  
  Proposed fix: <b>पुष्ट, अधिक सीमित:</b> पूर्वानुमान सही निकलता है, लेकिन केवल उस रूप में जो सवाल के दायरे से अधिक सीमित है।
- **F3** (critical, segment 18): “2023 से यह तेज़ी से घटा है” describes how fast the gap shrank. “Has narrowed sharply since 2023” describes the size of the reduction over that period, not a measured rate of change.  
  Proposed fix: (2023 से इस अंतर में बड़ी कमी आई है)
- **F4** (critical, segment 20): “डॉलर में अधिक बार गोल होती हैं” and “गोल पाई गईं” can be read as describing amounts that were rounded. The study compares how often the observed amounts are already round when expressed in each currency; it does not observe an act of rounding.  
  Proposed fix: हमारे अध्ययन <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई bitcoin में कीमत तय करता है?] में पूछा गया कि क्या छोटी ऑन-चेन राशियों में अब डॉलर में राउंड राशियों का अनुपात bitcoin में राउंड राशियों के अनुपात से अधिक है। उत्तर इस पर निर्भर करता है कि “bitcoin में राउंड” किसे माना जाता है। 10,000 sats के ठीक गुणजों को bitcoin में राउंड मानने पर, 2025 में छोटे आउटपुट में डॉलर में राउंड राशियाँ bitcoin में राउंड राशियों से अधिक आम थीं। लेकिन bitcoin के लिए 1,000 sats के गुणजों का अधिक बारीक पैमाना लेने पर, bitcoin में राउंड राशियाँ अब भी डॉलर में राउंड राशियों से अधिक आम थीं।
- **F5** (major, segment 26): “शून्य परिणाम” omits the fixed label “(null)”. Also, “इतने बड़े प्रभाव को नहीं पकड़ सकता था जो मायने रखता” can read as referring to an effect of some previously stated size. The rule is about whether the test could detect an effect large enough to matter.  
  Proposed fix: <b>कमज़ोर परीक्षण को शून्य परिणाम (null) कहना।</b> अगर परीक्षण ऐसे प्रभाव का पता नहीं लगा सकता था जो मायने रखने के लिए पर्याप्त बड़ा हो, तो परिणाम “बता नहीं सकते” है, “कोई प्रभाव नहीं” नहीं (<a href="/methods/notes/when-is-a-result-economically-meaningful/">हम कैसे तय करते हैं कि कोई परिणाम आर्थिक रूप से सार्थक है या नहीं</a>)।

## Could not verify

Nothing listed.
