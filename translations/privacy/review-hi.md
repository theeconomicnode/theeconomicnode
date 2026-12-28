# Translation review: /hi/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d199024b7b060cb80dd5c5536b8ba36eca87c3f032adbbb98378135c62e644ae`; 14520 tokens in, 4231 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes how the description characterizes the YouTube app’s use of Google data and leaves several privacy commitments open to misreading.

## Findings

- **F1** (major, segment 2): “पाठकों … का क्या इकट्ठा करता है” does not clearly say that the information is about those people. “Google डेटा कैसे लेता है” describes how the app obtains data, not how it uses data, and “YouTube ऐप” drops the fact that it is The Economic Node’s app.  
  Proposed fix: The Economic Node पाठकों, सब्सक्राइबरों और हमसे पत्राचार करने वालों के बारे में कौन-सी जानकारी इकट्ठा करता है (बहुत कम), उस जानकारी को कौन संसाधित करता है और हमारा YouTube ऐप Google डेटा का इस्तेमाल कैसे करता है।
- **F2** (major, segment 4): “गुमनाम विज़िट गिनती” can be read as a count of anonymous visits only. The English says the counts themselves are anonymous.  
  Proposed fix: विज़िट की गिनती, बिना किसी की पहचान दर्ज किए
- **F3** (critical, segment 8): “IP पते नहीं रखता या विज़िटरों की प्रोफ़ाइल नहीं बनाता” puts “या” between two denials, making them read as alternatives. The English rules out both storing IP addresses and building visitor profiles.  
  Proposed fix: हम <a href="https://www.goatcounter.com/">GoatCounter</a> से विज़िट गिनते हैं। यह न कुकी का इस्तेमाल करता है, न IP पते संग्रहीत करता है, न ही साइट पर आने वाले लोगों की प्रोफ़ाइल बनाता है।
- **F4** (major, segment 10): “हमारे अनूदित पन्नों के लिंक” can mean links on the translated pages, rather than links that lead to pages for which a translation exists. This changes where the saved language preference applies.  
  Proposed fix: ताकि किसी ऐसे पन्ने का लिंक खोलने पर, जिसका हमने अनुवाद किया है, वह पन्ना उसी भाषा में खुले।
- **F5** (major, segment 10): “जो हमारा समीक्षित अनुवाद देता है” says the note provides the translation. The English says the note offers the translation as an option, before the reader chooses whether to open it.  
  Proposed fix: अगर आपके ब्राउज़र की भाषा उन भाषाओं में है जिनमें हम अनुवाद करते हैं, तो किसी अंग्रेज़ी पन्ने पर एक छोटा नोट दिख सकता है। उसमें हमारा समीक्षित अनुवाद खोलने का विकल्प हो सकता है या, जहाँ ऐसा अनुवाद उपलब्ध नहीं है, वहाँ Google का मशीन अनुवाद खोलने का विकल्प।
- **F6** (major, segment 16): “Lightning” is left unexplained on first use. In “बिटकॉइन या Lightning भुगतान”, a reader unfamiliar with it could take Lightning to be a separate currency rather than a network for bitcoin payments.  
  Proposed fix: बिटकॉइन या Lightning (बिटकॉइन भुगतान का एक नेटवर्क) के ज़रिए किया गया भुगतान आपके अपने वॉलेट से भुगतान पन्ने पर दिखाए गए पते पर जाता है।
- **F7** (major, segment 18): “हमारे शोध को चुनौती” and “चुनौती पन्ना” do not clearly identify a research objection and the page that explains how it is handled. The glossary term is “आपत्ति”.  
  Proposed fix: अगर आप <a href="mailto:research@theeconomicnode.com">research@theeconomicnode.com</a> पर ईमेल भेजते हैं, तो हम आपके संदेश और पते का इस्तेमाल केवल जवाब देने के लिए करते हैं और, अगर आप हमारे शोध पर आपत्ति उठाते हैं, तो उस आपत्ति को हमारे <a href="/challenge/">आपत्ति पन्ने</a> पर बताए गए तरीके से सँभालने के लिए करते हैं।
- **F8** (major, segment 20): “नाम उनके अपने सार्वजनिक खुलासों से लिया जा सकता है” describes where a company’s name can be obtained. The English says when the project may name the company: on the basis of the company’s own public disclosures.  
  Proposed fix: सार्वजनिक कंपनियों का नाम उनके अपने सार्वजनिक खुलासों के आधार पर बताया जा सकता है।
- **F9** (critical, segment 24): “यह विज़िटरों को साइन इन नहीं कराता” can mean that the app does not require visitors to sign in, while leaving open that it signs them in optionally. The English says the app does not sign visitors in at all.  
  Proposed fix: यह ऐप साइट पर आने वाले लोगों के लिए साइन-इन की सुविधा नहीं देता
- **F10** (major, segment 25): “सीमित उपयोग की आवश्यकताएँ” reads as a generic description of use restrictions rather than the named “Limited Use” requirements in Google’s policy.  
  Proposed fix: The Economic Node, Google APIs से मिली जानकारी का उपयोग और हस्तांतरण <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a> के अनुसार करता है और उसमें दी गई Limited Use (सीमित उपयोग) की आवश्यकताओं का भी पालन करता है।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [8] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The privacy notice should make clear that GoatCounter records the site a visitor came from, not just a site that mentions or recommends the page.

- **F11** (major, segment 8): “रेफ़र करने वाली साइट” can be read as a site that mentions or recommends the page. Here “the referring site” means the site from which the visitor arrived.  
  Proposed fix: Replace “रेफ़र करने वाली साइट” with “वह साइट जहाँ से विज़िटर इस पन्ने पर आया”.
