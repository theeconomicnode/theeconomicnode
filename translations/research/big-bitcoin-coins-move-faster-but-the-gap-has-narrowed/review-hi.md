# Translation review: /hi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `260b589fef8c9e0cff7c16e4cef69c03c1cb1e7277cb4ea122c15ce7ea1e3113`; 37705 tokens in, 11360 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi translation drops a qualifier from the headline comparison, obscures parts of the turnover and stock calculations, and blurs several distinctions about what was tested and what the records can establish.

## Findings

- **F1** (critical, segment 2): “54 गुना” drops “about” and presents the earlier ratio as exact.  
  Proposed fix: पर अंतर लगभग 54 गुना से घटकर 2023–25 में 6.5 गुना रह गया।
- **F2** (critical, segment 8): “तेज़ी से घटा है” describes the speed of the decline. Here “narrowed sharply” describes how much the gap narrowed; it does not establish the speed of the decline.  
  Proposed fix: लेकिन 2014–19 के बाद से यह अंतर बहुत घट गया है।
- **F3** (major, segment 11): “सौ मिलियनवाँ हिस्सा” is an unnatural rendering of the unit definition and makes the denominator difficult to parse.  
  Proposed fix: (बिटकॉइन को सौ मिलियन बराबर हिस्सों में बाँटें तो हर हिस्सा एक sat है।)
- **F4** (critical, segment 18): “बने और खर्च हुए हर कॉइन को जोड़कर” can mean adding only coins that were both created and spent, or adding creations and spends together. Neither gives the daily holdings described in the English.  
  Proposed fix: इसलिए हम पहले ब्लॉक से हर दिन तक बनाए गए कॉइन की कुल राशि में से उस दिन तक खर्च हुए कॉइन की कुल राशि घटाकर जानते हैं कि उस दिन हर वर्ग में कितना बिटकॉइन रखा था।
- **F5** (major, segment 19): “औसत दिन रखे गए बिटकॉइन” is opaque: the denominator is the average daily amount held, not the holdings on a representative day.  
  Proposed fix: इसके लिए किसी आकार-वर्ग से एक साल में खर्च हुए बिटकॉइन की कुल राशि को उसी साल उस वर्ग में रखे गए बिटकॉइन की औसत दैनिक राशि से भाग देते हैं।
- **F6** (critical, segment 20): In “इस माप पर वे ऐसे नहीं हैं। यह हमारा पूर्वानुमान था,” the nearest antecedent of “यह” is the observed result. The prediction that failed was that the big coins would be the quiet ones, not that they would be active.  
  Proposed fix: नकद के उदाहरण से लगता है कि बड़े कॉइन कम बार खर्च होंगे। हमने डेटा खोलने से पहले यही पूर्वानुमान लिखा था। इस माप पर वह ग़लत निकला: कॉइन जितना बड़ा था, उसकी खर्च दर उतनी ही ऊँची थी।
- **F7** (major, segment 21): “आकार का मज़बूत अंतर” reads as a difference in coin sizes themselves. The heading is about the large difference in spending rates between size bands.  
  Proposed fix: आकार-वर्गों की खर्च दरों में बड़ा अंतर, साल दर साल
- **F8** (major, segment 54): “आकार का अंतर घटा” suggests that the coin sizes themselves drew closer. The chart shows their spending rates drawing closer.  
  Proposed fix: 2022 के बाद आकार-वर्गों की खर्च दरों का अंतर घटा
- **F9** (major, segment 76): “सबसे बड़े … 74 से गिरकर 17 पर आ गए” makes the coins, rather than their spending rate, the subject of the decline. The last sentence’s “आकार का अंतर” likewise reads as a gap in coin sizes rather than in spending rates.  
  Proposed fix: सबसे छोटे कॉइन, 1,000 से 10,000 sats, की खर्च दर साल में एक बार से कम थी और बढ़कर लगभग दो बार हो गई। सबसे बड़े कॉइन, 100 BTC या उससे अधिक, की खर्च दर 2014–19 में साल में 44 बार और 2020–22 में 74 बार थी, जो घटकर साल में 17 बार रह गई। यही मुख्य निष्कर्ष है। 2014–2025 में बड़े कॉइन अधिक बार खर्च हुए। लेकिन वे कितनी अधिक बार खर्च हुए, इसमें बहुत बदलाव आया। इसलिए आकार-वर्गों की खर्च दरों का अंतर इस प्रणाली की कोई स्थिर विशेषता नहीं है।
- **F10** (major, segment 78): “अपने वॉलेटों के बीच” narrows the cited mechanism to transfers between wallets. The English describes internal shuffling in exchanges’ and custodians’ wallets, without restricting it to inter-wallet transfers.  
  Proposed fix: बहुत बड़े कॉइन की तेज़ आवाजाही एक्सचेंजों और कस्टोडियनों के वॉलेटों में होने वाली उस आंतरिक आवाजाही जैसी हो सकती है जिसका वर्णन <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> और अन्य ने किया है।
- **F11** (critical, segment 93): “सप्ताह और महीने की तारीख़ वाले रिकॉर्ड” does not convey that the records resolve times only to the week or month. That limited precision is why holdings cannot be pinned down for coins re-spent within hours.  
  Proposed fix: रिकॉर्ड में समय की जानकारी केवल सप्ताह और महीने के स्तर पर है, इसलिए कुछ ही घंटों में दोबारा खर्च हुए कॉइन की होल्डिंग ठीक-ठीक आँकना कठिन है।
- **F12** (major, segment 125): “18.0, जिसे परीक्षण तक अलग रखा गया था” attaches the holdout to the reported value. It was the 2026 data through December 8 that were held out.  
  Proposed fix: 100 BTC या उससे बड़े कॉइन के वार्षिक टर्नओवर का लॉलीपॉप चार्ट: 2014-19 में 43.7, 2020-22 में 74.4, 2023-25 में 16.8 और 2026 में 8 दिसंबर तक 18.0। इस आख़िरी अवधि के डेटा परीक्षण तक अलग रखे गए थे।
- **F13** (major, segment 128): “18.0, जिसे परीक्षण तक अलग रखा गया था” attaches the holdout to the reported value rather than to the 2026 data through December 8.  
  Proposed fix: 100 BTC या उससे बड़े कॉइन के वार्षिक टर्नओवर का लॉलीपॉप चार्ट: 2014-19 में 43.7, 2020-22 में 74.4, 2023-25 में 16.8 और 2026 में 8 दिसंबर तक 18.0। इस आख़िरी अवधि के डेटा परीक्षण तक अलग रखे गए थे।
- **F14** (critical, segment 142): “इनमें से कुछ किसने किया” changes the scope of the limitation: the breakdown cannot identify who was behind either change, not merely who was behind some unspecified part.  
  Proposed fix: इस विश्लेषण से यह नहीं पता चलता कि इन दोनों में से किसी भी बदलाव के पीछे कौन था। इसलिए यह सवाल खुला है कि क्या बदलाव अलग-अलग धारकों के व्यवहार को दर्शाता है।
- **F15** (major, segment 144): “कामकाजी बैलेंस” can suggest business or operating balances. “Working balances” refers back to balances kept for making payments, as opposed to savings.  
  Proposed fix: इसलिए केवल कॉइन के आकार से भुगतान के लिए रखी राशि को बचत के लिए रखी राशि से अलग नहीं किया जा सकता, और दोनों के बीच संबंध को स्थिर मानने वाला विश्लेषण भ्रामक होगा।
- **F16** (major, segment 146): “आकार के अंतर को … एक आँकड़े के रूप में बताया” reads as a previously reported difference in coin sizes, not in their spending rates.  
  Proposed fix: हमने पहले 2014 से 2025 के लिए आकार-वर्गों की खर्च दरों का अंतर एक ही आँकड़े में बताया था।
- **F17** (major, segment 172): The linked methods note is given only as “हम नतीजे देखने से पहले अपने परीक्षण क्यों तय कर देते हैं।” The glossary requires the English title to remain when citing the project’s own page, with the translation in square brackets.  
  Proposed fix: <b>हम कैसे काम करते हैं, इससे परिचित नहीं हैं?</b> <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results.</a> [हम नतीजे देखने से पहले अपने परीक्षण क्यों तय कर देते हैं।]
- **F18** (critical, segment 185): “आकार के साथ रुझान बना रहता है” does not identify which trend survives. After the paragraph opens by discussing turnover, this can be read as saying P009b adjusted and retested turnover. The surviving gradient is in age at spending.  
  Proposed fix: P009b (लेनदेन की बनावट का समायोजन करने पर भी, कॉइन का आकार बढ़ने के साथ खर्च के समय उसकी औसत उम्र घटने का रुझान बना रहता है)
- **F19** (major, segment 198): “सेवा ट्रांसफ़र” can mean transfers of a service. “Service transfers” here means coin transfers carried out by services.  
  Proposed fix: सेवाओं द्वारा किए गए ट्रांसफ़र, चेंज, कॉइन चयन और शुल्क संभावित तंत्र हैं।
- **F20** (critical, segment 248): “हर वर्ग और UTC दिन के लिए, बनाए गए कुल कॉइन और sats घटा खर्च किए गए” omits the cumulative time reference. It can be read as net creation during that day, not stock through that day.  
  Proposed fix: <b>स्टॉक:</b> हर वर्ग और UTC दिन के लिए, उस दिन तक बनाए गए कॉइन की कुल संख्या और sats की कुल राशि में से उस दिन तक खर्च हुए कॉइन की संख्या और sats की राशि घटाकर निकाला गया शेष।
- **F21** (major, segment 248): “कॉइन की ब्लॉकों में जोड़ी गई उम्र” obscures the numerator: the ages are measured in blocks and then summed.  
  Proposed fix: <b>खर्च के समय औसत उम्र A:</b> 2014–2025 में खर्च हुए सभी कॉइन की उम्र, ब्लॉकों में मापकर, जोड़ें। इस योग को खर्च हुए कॉइन की संख्या से और फिर प्रति दिन 144 ब्लॉक से भाग दें।
- **F22** (critical, segment 296): The pre-set outcome label “उम्र का आकार से संबंध बना रहता है” allows any relationship, including one in the opposite direction. The result is that the gradient of decreasing mean age with increasing size survives the adjustment.  
  Proposed fix: पहले से तय परिणाम वर्ग: <b>लेनदेन की बनावट का समायोजन करने पर भी, कॉइन का आकार बढ़ने के साथ खर्च के समय उसकी औसत उम्र घटने का रुझान बना रहता है</b>।
- **F23** (major, segment 299): “यूरोपीय सेंट्रल बैंक और … IMF के $100 के नोट के वर्णन” can attribute the account of the $100 bill to both institutions. The English cites the European Central Bank separately; the account of the $100 bill is the IMF’s.  
  Proposed fix: बैंकनोट का यह पैटर्न <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">यूरोपीय सेंट्रल बैंक</a> के काम और <a href="https://www.imf.org/en/publications/fandd/issues/2019/06/what-makes-the-us-100-bill-so-popular-currency">IMF</a> के $100 के नोट के वर्णन पर आधारित है।
- **F24** (critical, segment 309): “उम्र का आकार से संबंध बना रहता है” weakens the audit result from a surviving directional gradient to the survival of any relationship.  
  Proposed fix: पूर्ण (12 दिसंबर 2026, 19:08 UTC): लेनदेन की बनावट का समायोजन करने पर भी, कॉइन का आकार बढ़ने के साथ खर्च के समय उसकी औसत उम्र घटने का रुझान बना रहता है
- **F25** (major, segment 312): “खुलने पर चरण A” leaves the reader wondering what was opened, and in this audit trail can be mistaken for the opening of the data. “At opening” locates the first prior-research check at the start of the work.  
  Proposed fix: पूर्व शोध की जाँच: काम की शुरुआत में चरण A, अवधि परीक्षण से पहले चरण B, और अध्ययन के योगदान की अंतिम जाँच
- **F26** (major, segment 322): The lack of a separator in “2026-12-09) फ़्रीज़ किया गया P009c आउटपुट” makes it possible to read the daily table as the frozen output. The table, frozen output, and separate label correction are distinct materials.  
  Proposed fix: <b>डेटा (CC0):</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#data">आकार-वर्ग के अनुसार दैनिक तालिका</a> (बनाए और खर्च किए गए कॉइन और sats, खर्च हुए कॉइन की उम्र का योग, 2009-01-03 से 2026-12-09); फ़्रीज़ किया गया P009c आउटपुट, ठीक उसी रूप में जैसा रन ने लिखा था; और उसके H3 लेबलों के सुधार का रिकॉर्ड, एक अलग फ़ाइल में (परीक्षण दोबारा नहीं चलाया गया)।
- **F27** (major, segment 345): “सरल भाषा का शीर्ष मानक” reads as a highest or top-ranked writing standard. The standard applies to the top section of the page.  
  Proposed fix: <span class="muted">कारण: पेज की शुरुआत के लिए सरल भाषा का मानक (लगभग 120 शब्द, और जहाँ संभव हो वहाँ कोई वाक्य 35 शब्दों से लंबा न हो)।</span>
- **F28** (major, segment 358): “चेतावनी” means a warning. The revision log says that no caveat qualifying the analysis changed.  
  Proposed fix: नहीं। केवल लेख की शब्दावली बदली; किसी संख्या, निष्कर्ष, सीमा या चार्ट में बदलाव नहीं हुआ।

## Could not verify

- The rendered charts and tables, including content and labels not present in the supplied segments.
- The contents of linked pages and files, including the official title of the methods note linked in segment 172; the proposed fix preserves the English wording supplied for that link.
