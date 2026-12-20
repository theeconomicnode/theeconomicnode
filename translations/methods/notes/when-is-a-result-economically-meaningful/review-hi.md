# Translation review: /hi/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `aa8a690856d9ef435e8b4c2c06ab78733bdafa77cff3a0748cf41ae78da5800f`; 8601 tokens in, 4623 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish how a test detects an effect from how its detection capability is assessed, and state unambiguously what the resampling intervals do not measure.

## Findings

- **F1** (major, segment 2): “हम डेटा देखने से पहले तय करते हैं” omits “our studies,” leaving unclear that the description is about how the project sets these quantities in its studies.  
  Proposed fix: सांख्यिकीय रूप से वास्तविक परिणाम काफ़ी क्यों नहीं है: हम अपने अध्ययनों में डेटा देखने से पहले कैसे तय करते हैं कि मायने रखने वाला सबसे छोटा प्रभाव कितना है और परीक्षण क्या पहचान सकता है।
- **F2** (major, segment 10): “हम क्या नहीं जानते” means “what we don’t know.” In the English, “what we don’t” refers back to “understand”: the result can establish a gap in understanding even when the facts themselves are known.  
  Proposed fix: या यह ठोस रूप से स्थापित करना चाहिए कि हम क्या नहीं समझते
- **F3** (major, segment 23): “पहचानने की क्षमता का आकलन अलग-अलग आधारों पर किया जाता है” says the capability is assessed on different grounds. The English says detection itself works differently depending on the design.  
  Proposed fix: अलग-अलग डिज़ाइनों में प्रभाव का पता लगाने का तरीका अलग होता है, और प्रोटोकॉल बताता है कि कौन-सा तरीका लागू होता है:
- **F4** (critical, segment 24): In “कोई आँकड़ा खास महीनों पर कितना निर्भर है, नमूना लेने से पैदा हुई अनिश्चितता नहीं,” the final phrase dangles. It is unclear that the intervals themselves do not describe sampling uncertainty, rather than that the figure does not depend on that uncertainty.  
  Proposed fix: इसके अंतराल महीनों के पुनर्प्रतिचयन (resampling) से निकाले जाते हैं। वे बताते हैं कि कोई आँकड़ा खास महीनों पर कितना निर्भर है; वे नमूना लेने से पैदा होने वाली अनिश्चितता नहीं दर्शाते।
- **F5** (major, segment 27): “ये संख्याएँ पढ़ने का मार्गदर्शन करती हैं” reads as guidance on reading the study, rather than on interpreting its results.  
  Proposed fix: ये संख्याएँ परिणामों की व्याख्या करने में मदद करती हैं;
- **F6** (major, segment 27): “भी एक वैध परिणाम है” makes the judgment that a result is not informative enough to publish sound like another research result. The English identifies it as an acceptable outcome of the editorial decision.  
  Proposed fix: "परिणाम प्रकाशन के लिए पर्याप्त जानकारी नहीं देता" भी एक स्वीकार्य संपादकीय निर्णय है।

## Could not verify

Nothing listed.
