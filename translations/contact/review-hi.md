# Translation review: /hi/contact/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ab4ce291ce88a121e0ec76bad7c5f21f2839e9802c60ade0d0c9c8e97d8bf42f`; 12155 tokens in, 2572 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to state more clearly what readers can contact The Economic Node about, who funds the research, and what work the project will not do.

## Findings

- **F1** (major, segment 2): The shared phrase “के लिए” makes the standalone description sound like an invitation to request a study or its data, rather than to contact the project about them. “मीडिया पूछताछ” also leaves unclear that the inquiries come from the media.  
  Proposed fix: किसी प्रकाशित अध्ययन या उसके डेटा, सशुल्क शोध कार्य, शोध के वित्तपोषण या मीडिया की ओर से किसी सवाल या अनुरोध के सिलसिले में The Economic Node से संपर्क करें।
- **F2** (major, segment 6): “शोध अपने खर्च पर चलता है” makes the research itself the subject of “अपने खर्च” and leaves unclear who bears the cost. The English discloses that the project funds its own research.  
  Proposed fix: शोध का खर्च हम खुद उठाते हैं।
- **F3** (major, segment 8): “वह पता चुनें” tells readers to choose an address. The English tells them to choose the relevant line or topic below, not an email address.  
  Proposed fix: नीचे दी गई पंक्तियों में से वह चुनें जो आप पर लागू होती है।
- **F4** (major, segment 12): “हमारे शोध को चुनौती दें” followed by “का उपयोग करें” obscures the action: readers should use the linked route to file a formal objection. The glossary term is “आपत्ति”.  
  Proposed fix: अगर आपको लगता है कि कोई निष्कर्ष गलत है, तो कृपया इसके बजाय <a href="/challenge/">हमारे शोध पर आपत्ति दर्ज करें</a>, ताकि आपकी आपत्ति का प्रकाशित उत्तर मिले।
- **F5** (major, segment 14): “अप्रतिबंधित शोध सहायता” can be read as research support that is not prohibited. In this funding context, “unrestricted” means support without conditions attached.  
  Proposed fix: बिना शर्त शोध सहायता, संस्थागत वित्तपोषण और अनुदान के प्रस्ताव।
- **F6** (major, segment 14): “किसी अध्ययन के प्रकाशित होने को कभी नियंत्रित नहीं करते” leaves the decision not to publish implicit. The English explicitly puts both publishing and withholding a study outside funders’ control.  
  Proposed fix: वित्तपोषक कोई प्रश्न सुझा सकते हैं; पद्धति, निष्कर्ष या किसी अध्ययन को प्रकाशित करने या न करने का फ़ैसला कभी उनके नियंत्रण में नहीं होता।
- **F7** (major, segment 15): “मीडिया पूछताछ” can suggest questioning or investigating the media rather than receiving inquiries from media outlets or reporters.  
  Proposed fix: मीडिया की ओर से सवाल और अनुरोध
- **F8** (major, segment 18): “कीमतें और समय” omits what the times refer to. The English says the page gives delivery times, not appointment times or hours.  
  Proposed fix: कीमतें और काम पूरा करके देने में लगने वाला समय
- **F9** (critical, segment 21): “पहचान या खोज” rules out identifying or searching for people, companies or addresses, but does not clearly rule out tracing them once they are known. The English explicitly excludes tracing.  
  Proposed fix: लोगों, कंपनियों या पतों की पहचान करना या उन्हें ट्रेस करना। हम केवल समग्र आँकड़े प्रकाशित करते हैं।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 18 narrows what readers do not need from The Economic Node, leaves the purpose of the proposed check unclear, and omits the Hindi title of the linked page.

- **F10** (major, segment 18): “हमारे डेटा की ज़रूरत नहीं है” refers only to data, but “You do not need ours” refers back to both data and metrics.  
  Proposed fix: तब आपको हमारे डेटा या मेट्रिक्स की ज़रूरत नहीं है।
- **F11** (major, segment 18): “जिस दावे या माप पर आप भरोसा करते हैं वह टिकता है या नहीं” is a literal rendering of “holds up.” In particular, it is unclear what it means for a measure to “टिकना”; the offer is to test whether it stands up to scrutiny.  
  Proposed fix: यह परख सकते हैं कि जिस दावे या माप पर आप भरोसा करते हैं, वह जाँच में खरा उतरता है या नहीं
- **F12** (major, segment 18): “<a href="/work-with-us/">Work With Us</a>” leaves the linked page title in English only. The glossary requires the English title followed by its Hindi translation in square brackets.  
  Proposed fix: Replace “<a href="/work-with-us/">Work With Us</a> में” with “<a href="/work-with-us/">Work With Us</a> [हमारे साथ काम करें] पेज पर”.

## Minimal-diff review, 2026-12-28

Segments [14, 18, 21] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The changed segments need to preserve the scope of unrestricted research support, make clear that clients need neither The Economic Node’s data nor its metrics, and distinguish tracing from simply locating someone or something.

- **F13** (critical, segment 14): “बिना शर्त शोध सहायता” says the support comes with no conditions of any kind. In this funding context, “unrestricted” means that the support is not earmarked for a particular use.  
  Proposed fix: ऐसी शोध सहायता जिसके इस्तेमाल पर कोई पाबंदी न हो, संस्थागत वित्तपोषण और अनुदानों के प्रस्ताव।
- **F14** (major, segment 18): “हमारे डेटा” narrows “ours” to data, even though it refers to both data and metrics in the preceding question.  
  Proposed fix: तब आपको न हमारे डेटा की ज़रूरत है, न हमारे मेट्रिक्स की।
- **F15** (major, segment 18): “जिस दावे या माप पर आप भरोसा करते हैं वह टिकता है या नहीं” is a literal rendering of “holds up.” Applied to a measure, “टिकता है” does not clearly convey that the measure is being tested to see whether it withstands scrutiny.  
  Proposed fix: यह परख सकते हैं कि जिस दावे या माप पर आप भरोसा करते हैं, वह जाँच में खरा उतरता है या नहीं
- **F16** (major, segment 18): The link label “Work With Us” omits the required bracketed Hindi title, leaving the destination untranslated even though “हमारे साथ काम करें” is already used on this page.  
  Proposed fix: <a href="/work-with-us/">Work With Us [हमारे साथ काम करें]</a>
- **F17** (major, segment 21): “उनका पता लगाना” can read as finding or locating the people, companies, or addresses. “Tracing” also covers following their trail, including that of an address already known.  
  Proposed fix: लोगों, कंपनियों या पतों की पहचान करना या उन्हें ट्रेस करना। हम केवल समग्र आँकड़े प्रकाशित करते हैं।
