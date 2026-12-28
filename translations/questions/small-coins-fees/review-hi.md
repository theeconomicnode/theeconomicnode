# Translation review: /hi/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `dc907eb1020d7e3b4ddd16bf4fcaa80c43a06d44836ae9d88a8c45a509520b01`; 11983 tokens in, 5565 out; about $0.04.

## Verdict

Only after the fixes below. The Hindi must distinguish fees assigned to coins in the analysis from fees actually paid or borne. The complete English description is also needed to finish its translation.

## Findings

- **F1** (critical, segment 2): “सिक्कों के हिस्से Bitcoin के लगभग 57% शुल्क आए” can read as fees received by the coins. The English reports an allocation made in the analysis, not who received or paid the fees.  
  Proposed fix: विश्लेषण में, 2025 के लिए Bitcoin के कुल शुल्क का लगभग 57% उन सिक्कों (बिटकॉइन के अलग-अलग टुकड़ों) को आवंटित किया गया जिनमें 0.01 बिटकॉइन से कम था। उस साल कुल बिटकॉइन में उन सिक्कों का हिस्सा आधे प्रतिशत से कम था।
- **F2** (major, segment 6): “खर्च होने का इंतज़ार करता है” does not give the required first-use gloss. A Hindi reader can take “खर्च होना” to mean making a purchase rather than moving bitcoin on the chain.  
  Proposed fix: सिक्का बिटकॉइन का एक अलग टुकड़ा है, जो अभी खर्च नहीं हुआ है (यहाँ ‘खर्च होना’ यानी चेन (ब्लॉकचेन) पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो)।
- **F3** (critical, segment 8): “पहले से तय पाँच वर्षों” says that the five years were selected in advance. The English attaches “in advance” to “tested”; it does not explicitly say that the years were selected in advance.  
  Proposed fix: पहले से जाँचे गए पाँच वर्षों में से हर एक के लिए, हर शुल्क को उन सिक्कों के मूल्य के अनुपात में बाँटा गया जो उस लेनदेन में खर्च हुए थे।
- **F4** (critical, segment 8): “सिक्कों के हिस्से … शुल्क आए” can suggest fees received rather than fees assigned. Both percentages are shares of fees allocated to the specified coins.  
  Proposed fix: 2018 में कुल शुल्क का लगभग 16% और 2025 में लगभग 57% उन सिक्कों को आवंटित किया गया जिनमें 0.01 बिटकॉइन से कम था।
- **F5** (critical, segment 10): “शुल्क कहाँ सौंपे गए” suggests that the fees were handed over somewhere. The limitation distinguishes how fees were allocated in the analysis from who actually bore them.  
  Proposed fix: शुल्क एक लेनदेन का होता है, इसलिए उसे सिक्कों के मूल्य के अनुपात में बाँटने से पता चलता है कि हिसाब में शुल्क का कौन-सा हिस्सा किन सिक्कों को आवंटित हुआ, न कि शुल्क का भार किसने उठाया।
- **F6** (major, segment 12): “सिक्के के आकार के हिसाब से शुल्क कहाँ पड़ते हैं” can read as where fees are actually levied, and “आकार” can suggest physical size. The sentence is about how the analysis allocates fees according to how much bitcoin is in each coin.  
  Proposed fix: इसे सिक्कों में बिटकॉइन की मात्रा के हिसाब से शुल्क के बँटवारे के तौर पर समझें, न कि इस निष्कर्ष के तौर पर कि छोटे धारकों ने ज़्यादा शुल्क चुकाया।
- **F7** (critical, segment 13): “छोटे सिक्के मूल्य से कहीं ज़्यादा शुल्क उठाते हैं” makes the coins bear the fees and can imply that the fees exceed the coins’ value in absolute terms. The comparison is between the share of total fees assigned to small coins and their share of total bitcoin.  
  Proposed fix: [Bitcoin के कुल शुल्क का छोटे सिक्कों को आवंटित हिस्सा कुल बिटकॉइन में उनके हिस्से से कहीं ज़्यादा है]

## Could not verify

- Segment 2: The English description ends mid-sentence at “That shows where”, and the Hindi omits that fragment. The rest of the English sentence is needed to translate and verify it.
- Segment 8: The supplied text does not resolve whether “five years tested in advance” means earlier testing or advance selection of the years to be tested. The proposed fix follows the literal wording.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Hindi should make clear that the percentages are shares of the total fee amount, not counts of fees, and clarify what the paid analysis offer covers.

- **F8** (critical, segment 2): In the standalone description, “लगभग 57% शुल्क गिने गए” can read as counting individual fees. The 57% is a share of the total fee amount assigned to coins containing less than 0.01 bitcoin.  
  Proposed fix: 2025 में Bitcoin की कुल शुल्क राशि का लगभग 57% हिस्सा गणना में उन सिक्कों को आवंटित किया गया जिनमें 0.01 बिटकॉइन से कम था, जबकि उस साल कुल बिटकॉइन की मात्रा में इन सिक्कों का हिस्सा आधे प्रतिशत से कम था।
- **F9** (critical, segment 8): “लगभग 16% शुल्क गिने गए और 2025 में लगभग 57%” can be read as shares of the number of fees. Both percentages refer to shares of the total fee amount after allocation by coin value.  
  Proposed fix: गणना में कुल शुल्क राशि का लगभग 16% हिस्सा 2018 में और लगभग 57% हिस्सा 2025 में उन सिक्कों को आवंटित किया गया जिनमें 0.01 बिटकॉइन से कम था।
- **F10** (major, segment 13): “डेटा को किसी और तरह बाँटकर” makes the offer sound like a different way of dividing up the data. A different cut can instead mean testing a different selection from the same data.  
  Proposed fix: क्या आप चाहेंगे कि हम इसे किसी दूसरी अवधि के लिए या उसी डेटा का कोई अलग हिस्सा लेकर परखें?
- **F11** (major, segment 15): “अंतिम दायरा और शुल्क लिखित में तय किए जाते हैं” says the terms are set in writing, but does not make clear that they are agreed in writing.  
  Proposed fix: काम के अंतिम दायरे और शुल्क पर लिखित रूप से सहमति होती है।
- **F12** (major, segment 15): “आकार” does not tell a standalone reader that the link leads to options for different scopes of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">विश्लेषण के अलग-अलग विकल्प और प्रश्नों के उदाहरण देखें</a>
