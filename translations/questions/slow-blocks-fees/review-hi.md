# Translation review: /hi/questions/slow-blocks-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `703d6d2e2a773191231018c97f3e7e9c974d13fa9bb43976c9c6b3b019676943`; 11943 tokens in, 3433 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to distinguish how often blocks were made from how long they took to make, make clear that the study compared fee rates rather than users’ total fees, and state what the analysis adjusted for.

## Findings

- **F1** (major, segment 1): In the standalone title, “ब्लॉक धीमे बनने” can suggest that individual blocks took longer to assemble, rather than that Bitcoin produced blocks less often.  
  Proposed fix: क्या Bitcoin के शुल्क तब बढ़ते हैं जब ब्लॉक कम बार बनते हैं?
- **F2** (major, segment 2): “जगह की प्रति इकाई सामान्य शुल्क” leaves the kind of space unclear in the standalone description, and “सामान्य शुल्क” can read as a standard charge rather than the typical fee observed.  
  Proposed fix: 2016 से 2024 के बीच, जब Bitcoin ने कम ब्लॉक (लेनदेन के समूह) बनाए, तब ब्लॉक में जगह की प्रति इकाई के शुल्क का सामान्य स्तर ज़्यादा था। हम यह तय नहीं कर सके कि ऐसा क्यों हुआ।
- **F3** (major, segment 5): “ब्लॉक धीमे बनने” can refer to the time taken to assemble individual blocks. The question is about blocks being made less often.  
  Proposed fix: क्या Bitcoin के शुल्क तब बढ़ते हैं जब ब्लॉक कम बार बनते हैं?
- **F4** (major, segment 6): “खर्च होने का इंतज़ार करता है” makes the coin sound as if it is waiting and leaves “खर्च” open to the everyday reading of making a payment. The first use needs to explain that it means moving the coin on the chain, not necessarily paying anyone.  
  Proposed fix: सिक्का बिटकॉइन का एक अलग टुकड़ा है, जिसे अभी खर्च नहीं किया गया है (यहाँ खर्च होने का मतलब है चेन, यानी ब्लॉकों की शृंखला, पर आगे भेजा जाना; यह ज़रूरी नहीं कि भुगतान हो)।
- **F5** (critical, segment 8): “रोज़ 10% कम ब्लॉक” can read as 10% fewer blocks on every individual day. The comparison uses the number of blocks per day over two-week periods. “सामान्य शुल्क” also risks making the typical observed fee rate sound like a standard charge.  
  Proposed fix: दो हफ़्ते की अवधियों में, प्रति दिन ब्लॉकों की संख्या 10% कम होने के साथ ब्लॉक में जगह की प्रति इकाई के शुल्क का सामान्य स्तर लगभग एक तिहाई ज़्यादा था।
- **F6** (critical, segment 8): “यह वह नहीं जो किसी उपयोगकर्ता ने चुकाया” can sound like a claim that no user paid the stated fee. The limitation is that the comparison measures fees per unit of space, not the total fee a user paid.  
  Proposed fix: यह तुलना ब्लॉक में जगह की प्रति इकाई के शुल्क की है, किसी उपयोगकर्ता के चुकाए कुल शुल्क की नहीं।
- **F7** (critical, segment 10): “बिटकॉइन की कीमत में बदलाव का समायोजन किया” can mean that the study adjusted the price change itself. The English says the analysis adjusted for that change and no other factor.  
  Proposed fix: विश्लेषण में केवल बिटकॉइन की कीमत में बदलाव को ध्यान में रखकर समायोजन किया गया था, इसलिए माँग में बदलाव से इस पैटर्न का कुछ हिस्सा समझाया जा सकता है।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [10, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation preserves the study’s uncertainty, but the wording needs to distinguish what the study adjusted for, what data a follow-up could examine, and what the commissioned work includes.

- **F8** (major, segment 10): “बिटकॉइन की कीमत में बदलाव के लिए समायोजन किया” can read as an adjustment made to change the price. The price change was the only factor the study adjusted for.  
  Proposed fix: विश्लेषण में केवल बिटकॉइन की कीमत में हुए बदलाव को ध्यान में रखकर समायोजन किया गया। इसलिए माँग में बदलाव से इस पैटर्न की कुछ हद तक व्याख्या हो सकती है।
- **F9** (major, segment 13): “डेटा को किसी और तरह बाँटकर” implies that the data must be divided differently. A different cut can instead mean selecting a different part of the data.  
  Proposed fix: क्या आप चाहेंगे कि यही जाँच किसी दूसरी अवधि के लिए या डेटा के किसी दूसरे हिस्से पर की जाए?
- **F10** (major, segment 14): “सार्वजनिक Bitcoin ब्लॉकचेन पर … विश्लेषण करते हैं” can imply that the analysis is performed on the blockchain itself rather than using its public records.  
  Proposed fix: हम सार्वजनिक Bitcoin ब्लॉकचेन के डेटा का विश्लेषण करते हैं। हर विश्लेषण एक प्रश्न पर केंद्रित होता है।
- **F11** (major, segment 14): “पद्धति पर एक छोटा नोट” paraphrases the name of the deliverable instead of using the fixed label “पद्धति नोट”.  
  Proposed fix: इसके साथ एक छोटा पद्धति नोट, डेटा और कोड दिए जाते हैं।
- **F12** (major, segment 15): “लिखित में तय किए जाते हैं” says the scope and fee are set in writing but does not make clear that both parties agree to them.  
  Proposed fix: काम के अंतिम दायरे और शुल्क पर लिखित सहमति होती है।
- **F13** (major, segment 15): “आकार” does not tell readers that “sizes” refers to options for the scope of commissioned work, not physical dimensions or document length.  
  Proposed fix: <a href="/work-with-us/">काम के दायरे के विकल्प और सवालों के उदाहरण देखें</a>
