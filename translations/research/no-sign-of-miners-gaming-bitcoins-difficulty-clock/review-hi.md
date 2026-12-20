# Translation review: /hi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `5f2c230d806492f8c221c8a0cb3f833dae6b99764bbae2df275564b3d0a08e29`; 32779 tokens in, 9836 out; about $0.08.

## Verdict

Only after the fixes below. The translation changes what the headline says the study found no sign of, drops a limitation from the search description, and changes or obscures several comparisons and result labels.

## Findings

- **F1** (critical, segment 1): “फ़ायदे का संकेत नहीं” says there was no sign of a benefit. The English says there was no sign that miners acted on the incentive. “बिटकॉइन कठिनाई-रीसेट” also leaves the standalone title's subject less clear in Hindi.  
  Proposed fix: बिटकॉइन में माइनिंग की कठिनाई फिर से तय होने का नियम माइनरों को लुभाता है। उन्होंने इसका फ़ायदा उठाने के लिए कोई कदम उठाया हो, इसका कोई संकेत नहीं मिला।
- **F2** (critical, segment 2): “छोटे प्रभाव संभव” drops isolated effects and replaces the study's inability to rule effects out with a statement of possibility. The date range should also clearly bound the finding rather than leave it in the generic present.  
  Proposed fix: 2009 से 2026 के दौरान ऐसा कोई प्रमाण नहीं मिला कि बिटकॉइन माइनरों ने काम धीमा किया या ब्लॉकों का दर्ज समय बदला ताकि कठिनाई के अगले समायोजन से माइनिंग आसान हो जाए। छोटे या इक्का-दुक्का प्रभावों को खारिज नहीं किया जा सकता।
- **F3** (critical, segment 4): “उसका फ़ायदा उठाने का कोई संकेत नहीं” can mean that miners were not seen to succeed in taking advantage of the reset. The English says there was no sign that they acted on the incentive, whether or not they succeeded.  
  Proposed fix: बिटकॉइन में माइनिंग की कठिनाई फिर से तय होने का नियम माइनरों को लुभाता है। उन्होंने इसका फ़ायदा उठाने के लिए कोई कदम उठाया हो, इसका कोई संकेत नहीं मिला।
- **F4** (critical, segment 8): “उल्लेखनीय कमी नहीं हुई” can be read as saying the slowdown was not statistically significant. “Did not meaningfully slow” is about the size of the slowdown that would matter.  
  Proposed fix: Replace “ब्लॉक आने की रफ़्तार में उल्लेखनीय कमी नहीं हुई” with “ब्लॉक आने की रफ़्तार इतनी नहीं घटी कि उसका असर मायने रखे”.
- **F5** (major, segment 28): “दोनों अनुमानित प्रभाव” narrows the chart title from the results of both tests to their point estimates. The chart shows intervals as well as estimates.  
  Proposed fix: दोनों परीक्षणों के नतीजे मायने रखने वाले सबसे छोटे असर से भी काफ़ी नीचे रहे
- **F6** (major, segment 33): “खिसकाव” omits the forward direction of the measure, so the label does not tell readers what a positive value means.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव, पुष्टि वाला आधा हिस्सा:</tspan> +74 सेकंड (+18 से +132 सेकंड)
- **F7** (major, segment 35): “खिसकाव” omits the measure's forward direction. The negative estimate means a shift opposite to that direction.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव, अन्वेषण वाला आधा हिस्सा:</tspan> −48 सेकंड (−103 से +5 सेकंड)
- **F8** (major, segment 39): “खिसकाव” omits the forward direction of the measure, so the label does not tell readers what a positive value means.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव, पुष्टि वाला आधा हिस्सा:</tspan> +74 सेकंड (+18 से +132 सेकंड)
- **F9** (major, segment 41): “खिसकाव” omits the measure's forward direction. The negative estimate means a shift opposite to that direction.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव, अन्वेषण वाला आधा हिस्सा:</tspan> −48 सेकंड (−103 से +5 सेकंड)
- **F10** (major, segment 42): “कोई परीक्षण तब ‘खारिज’ माना जाता है” can mean that the test itself is rejected or invalid. The English shorthand refers to the test's outcome. “अपने पैमाने” also obscures that each estimate is compared with its own threshold, not merely its scale.  
  Proposed fix: Replace the decision sentence with “किसी परीक्षण का नतीजा ‘खारिज’ की श्रेणी में तब आता है जब उसके अंतराल की पूरी रेखा इस डैश वाली रेखा के बाईं ओर रहे।” In the last sentence, use “इसलिए हर बिंदु की तुलना केवल उसी माप के लिए तय सीमा से करें।”
- **F11** (major, segment 52): “आखिरी टाइमस्टैम्प का खिसकाव” does not identify forward movement as the positive direction of the signed quantity in this row.  
  Proposed fix: आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव (सेकंड)
- **F12** (major, segment 58): “आखिरी टाइमस्टैम्प का खिसकाव” does not identify forward movement as the positive direction of the signed quantity in this row.  
  Proposed fix: आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव (सेकंड)
- **F13** (major, segment 67): In standalone alt text, “बिटकॉइन कठिनाई रीसेट” and “कठिनाई अवधि” do not clearly tell a Hindi reader that the chart covers the days between adjustments to Bitcoin's mining difficulty.  
  Proposed fix: Replace the opening through “235 अवधियों का औसत:” with “बिटकॉइन में माइनिंग की कठिनाई के दो समायोजनों के बीच के 14 दिनों का रेखा-चार्ट: हर दिन ब्लॉक उस अवधि के रुझान से कितने धीमे या तेज़ आए, इसका 235 अवधियों का औसत:”
- **F14** (major, segment 68): “परीक्षण का पैमाना” can be read as the test's measurement scale. The 5% line is the test's threshold; it is shown on this descriptive chart only for comparison.  
  Proposed fix: 5% = परीक्षण की तय सीमा, यहाँ केवल तुलना के लिए
- **F15** (major, segment 73): In standalone alt text, “बिटकॉइन कठिनाई रीसेट” and “कठिनाई अवधि” do not clearly tell a Hindi reader that the chart covers the days between adjustments to Bitcoin's mining difficulty.  
  Proposed fix: Replace the opening through “235 अवधियों का औसत:” with “बिटकॉइन में माइनिंग की कठिनाई के दो समायोजनों के बीच के 14 दिनों का रेखा-चार्ट: हर दिन ब्लॉक उस अवधि के रुझान से कितने धीमे या तेज़ आए, इसका 235 अवधियों का औसत:”
- **F16** (major, segment 74): “परीक्षण का पैमाना” can be read as the test's measurement scale. The 5% line is the test's threshold; it is shown on this descriptive chart only for comparison.  
  Proposed fix: 5% = परीक्षण की तय सीमा, यहाँ केवल तुलना के लिए
- **F17** (major, segment 79): “परीक्षण का पैमाना” obscures the distinction between the test's threshold and the scale of the descriptive chart.  
  Proposed fix: 5% पर डैश वाली रेखा परीक्षण की तय सीमा दिखाती है; यहाँ यह केवल तुलना के लिए है।
- **F18** (critical, segment 120): In “आखिरी दिन ... अपने रुझान के 2% के भीतर,” the Hindi makes “अपने” refer to the last day. The comparison is with the period's trend, not a trend calculated for the last day itself.  
  Proposed fix: फिर भी दिसंबर 2009 से अब तक की 470 अवधियों में, रीसेट से पहले के आखिरी दिन ब्लॉक आने में लगा समय डेटा के दोनों हिस्सों में औसतन अवधि के रुझान के 2% के भीतर रहा (एक में −0.8%, दूसरे में +1.6%)।
- **F19** (major, segment 177): “उसके लागू होने की सीमा या शर्तें तय करें” says later evidence must establish the limits or conditions under which a finding applies. “Qualifies” also covers evidence that calls for a caveat without definitively setting those limits.  
  Proposed fix: स्थिति तभी बदलती है जब बाद के प्रमाण किसी निष्कर्ष को दोहराएँ, उसमें कोई सीमा या शर्त जोड़ने का आधार दें, या उसका खंडन करें; यह रिपोर्ट कभी दोबारा नहीं लिखी जाती।
- **F20** (critical, segment 181): “अध्ययन की अवधियों में ... नहीं दिखा” turns the stated interpretation into a report of what was observed. The English states the interpretation itself and separately leaves open whether offsetting behaviour hides smaller or isolated effects.  
  Proposed fix: Replace the clause before the semicolon with “कठिनाई-घड़ी के संबंध में आर्थिक रूप से मायने रखने वाला कोई व्यवस्थित समन्वय नहीं था”. Keep the “अनसुलझा” label and the clause after the semicolon.
- **F21** (critical, segment 237): “आखिरी दिन ब्लॉक औसतन 5.1% धीमे आए (अधिकता का माप)” leaves the comparison behind 5.1% unclear. The number is the subgroup average for last-day excess relative to the preceding trend.  
  Proposed fix: Replace the wording after the block-height parenthesis with “परीक्षण किए गए हिस्से में आखिरी दिन ब्लॉक आने में उससे पहले के दिनों के रुझान से औसतन 5.1% ज़्यादा समय लगा (49 अवधियाँ)।”
- **F22** (major, segment 270): “कृत्रिम परीक्षणों” can suggest that the tests themselves were fabricated. “Synthetic tests” refers to tests using deliberately constructed cases.  
  Proposed fix: Replace “कृत्रिम परीक्षणों” with “परीक्षण के लिए बनाए गए उदाहरणों पर की गई जाँचों”.

## Could not verify

- The rendered charts, whether any chart is marked page-only, and the placement of labels in the published layout.
- Any table cells or page text not included in the supplied segments.
