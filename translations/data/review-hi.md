# Translation review: /hi/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `517af935ca735ad18e77016d820a195d8585be58125d611cd93705cd3b673f0a`; 26764 tokens in, 13004 out; about $0.09.

## Verdict

Only after the fixes below. Several Hindi passages change what was measured, which values enter a calculation, or what an open question asks. Two study titles also misstate their findings. The English column definitions that end mid-sentence need the complete source before their final clause can be verified.

## Findings

- **F1** (major, segment 2): “हर एक प्रश्न” does not say that each dataset comes with its own research question.  
  Proposed fix: अर्थशास्त्र और सांख्यिकी की कक्षाओं के लिए बिटकॉइन की अर्थव्यवस्था पर मुफ़्त CC0 डेटासेट। हर डेटासेट के साथ उसका प्रश्न, हर कॉलम की व्याख्या और Python व R कोड है।
- **F2** (critical, segment 8): “मूल्य से कहीं ज़्यादा शुल्क उठाते हैं” can mean that the fees exceed the coins’ own value or that the coins themselves bear the cost. The finding compares shares of total fees and total value. This is also the first use of “सिक्के,” with no gloss to rule out physical coins or whole bitcoins.  
  Proposed fix: Replace the bracketed translation with “[बिटकॉइन के छोटे सिक्कों (यानी उसके अलग-अलग छोटे हिस्सों) के लिए गिना गया कुल शुल्क का हिस्सा, कुल मूल्य में उनके हिस्से से कहीं ज़्यादा था]”. Keep the linked English title unchanged.
- **F3** (major, segment 9): “शुल्क में अपने हिस्से से ज़्यादा उठाते हैं” suggests that the coins bear fees and does not make clear that their share of total value is the benchmark.  
  Proposed fix: <strong>प्रश्न।</strong> क्या 0.01 बिटकॉइन से कम मूल्य वाले सिक्कों का कुल शुल्क में हिस्सा, कुल मूल्य में उनके हिस्से से ज़्यादा है?
- **F4** (major, segment 10): “खर्च हुए ट्रांज़ैक्शन आउटपुट” uses a non-glossary term for transaction and leaves “खर्च हुए” unexplained at first use. Readers may take it to mean that a payment occurred.  
  Proposed fix: <strong>क्या मापा गया।</strong> सिक्के (लेनदेन के वे आउटपुट जो खर्च हुए, यानी चेन [ब्लॉकचेन] पर आगे भेजे गए, ज़रूरी नहीं कि किसी को भुगतान किया गया हो), मूल्य वर्ग के अनुसार। हर लेनदेन का शुल्क उसमें खर्च हुए सिक्कों के बीच उनके मूल्य के अनुपात में बाँटा गया; हर कैलेंडर वर्ष के लिए एक अनुपात।
- **F5** (major, segment 29): “सौंपे गए शुल्क” reads as fees handed to the coins, rather than allocated for the analysis. “सिक्के चलाती हैं” can suggest putting currency into circulation rather than moving existing coins.  
  Proposed fix: बिटकॉइन पर छोटे सिक्कों के हिस्से में गिने गए शुल्क का कितना भाग एक्सचेंजों और उन दूसरी सेवाओं के लेनदेन से आता है जो कई लोगों के लिए सिक्के आगे भेजती हैं?
- **F6** (major, segment 30): “छोटे सिक्कों को सौंपे गए शुल्क का हिस्सा” can mean a portion of the fees already assigned to small coins. The question is what happens to the small-coin share of all fees.  
  Proposed fix: जैसे-जैसे माइनरों को जारी किए जाने वाले नए बिटकॉइन की मात्रा घटती जाती है, क्या कुल शुल्क का वह हिस्सा बढ़ता है या घटता है जो छोटे सिक्कों के लिए गिना जाता है?
- **F7** (major, segment 33): “कई कुंजियों का नाम लेता है” reads as if the lock speaks or uses key names. The question is whether several keys are listed in the lock, not whether every listed key is required.  
  Proposed fix: <strong>प्रश्न।</strong> क्या बड़े बिटकॉइन सिक्कों में ऐसा लॉक ज़्यादा बार मिलता है जिसमें कई कुंजियाँ दर्ज होती हैं?
- **F8** (major, segment 34): “एक सिक्के के खर्च” can be read as an expense of one coin. The parenthesis identifies a transaction that spends exactly one coin.  
  Proposed fix: <strong>क्या मापा गया।</strong> एक इनपुट वाले लेनदेन के इनपुट (ऐसे लेनदेन जिनमें एक ही सिक्का खर्च हुआ), सिक्के के आकार वर्ग और अवधि के अनुसार।
- **F9** (major, segment 63): “मल्टीसिग लॉक में चले जाते हैं” presents the coins as moving on their own. The source asks whether more coins are moved into those locks.  
  Proposed fix: किसी बहुचर्चित बिटकॉइन चोरी या वॉलेट की खामी के बाद, क्या किसी तय आकार के ज़्यादा सिक्के मल्टीसिग लॉक में भेजे जाते हैं, और क्या यह बदलाव बना रहता है?
- **F10** (major, segment 64): “मल्टीसिग लॉक में आकार के पैटर्न” can refer to the size of the locks. The pattern concerns how often multisig locks occur at different coin sizes.  
  Proposed fix: बिटकॉइन में अलग-अलग आकार के सिक्कों पर मल्टीसिग लॉक मिलने का जो पैटर्न दिखता है, उसका कितना हिस्सा उन एक्सचेंजों और दूसरी सेवाओं से आता है जो कई लोगों के लिए सिक्के रखती हैं?
- **F11** (major, segment 67): “उचित से बाद के समय” is not an intelligible comparison in Hindi. The question is whether the recorded times are later than expected.  
  Proposed fix: <strong>प्रश्न।</strong> क्या दो हफ़्ते की अवधि के आख़िर के आसपास वाले ब्लॉकों में अपेक्षा से बाद का समय दर्ज होता है?
- **F12** (major, segment 87): “दो हफ़्ते के रीसेट” can suggest a reset that lasts two weeks. “ब्लॉक या टाइमस्टैम्प का समय ... रखते हैं” also obscures the distinction between when pools produce blocks and what times they record on them.  
  Proposed fix: क्या हर दो हफ़्ते में होने वाले रीसेट के आसपास अलग-अलग माइनिंग पूल अपने ब्लॉक बनाने का समय या उन पर दर्ज टाइमस्टैम्प अलग-अलग ढंग से तय करते हैं, और क्या ये फ़र्क़ पूरे नेटवर्क के औसत में छिप जाते हैं?
- **F13** (critical, segment 92): “हर ब्लॉक की शुल्क दर के ... प्रतिशतक का अवधि माध्यिका” makes it sound as if each block has one fee rate, or as if the three percentiles are pooled into one median. Each percentile comes from transaction fee rates within a block and is then summarized separately across the period. The first use of “sats” also lacks its required gloss.  
  Proposed fix: <strong>क्या मापा गया।</strong> पूरी कठिनाई अवधियाँ (हर अवधि में 2,016 ब्लॉक); प्रति दिन ब्लॉकों की संख्या; हर ब्लॉक के सभी लेनदेन की शुल्क दरों के 10वें, 50वें और 90वें प्रतिशतक, जिनमें से हर एक की अलग माध्यिका उस अवधि के ब्लॉकों पर ली गई (दर की इकाई: sats प्रति वर्चुअल बाइट; एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है); लगातार अवधियों के बीच लॉग बदलाव।
- **F14** (critical, segment 99): “कठिनाई अवधि की संख्या” reads as a count of difficulty periods. The value identifies which difficulty period it is.  
  Proposed fix: कठिनाई अवधि की क्रम संख्या (ब्लॉक ऊँचाई ÷ 2,016)
- **F15** (critical, segment 103): “पहले से आख़िरी ब्लॉक के टाइमस्टैम्प तक” names only the final timestamp clearly. The denominator is the elapsed time between the timestamps of the first and last blocks.  
  Proposed fix: प्रति दिन ब्लॉक: 2,015 अंतराल ÷ पहले और आख़िरी ब्लॉक के टाइमस्टैम्प के बीच की अवधि (दिनों में)
- **F16** (major, segment 105): “प्राथमिक पूर्णता परिभाषा” can be read as a criterion for a complete or valid block rather than the study’s main criterion for counting a block as full.  
  Proposed fix: अवधि के उन ब्लॉकों का हिस्सा जिनका वज़न ≥ 3,998,000 WU है (ब्लॉक को भरा हुआ मानने की मुख्य परिभाषा)
- **F17** (major, segment 109): “हर ... ब्लॉक एक अलग माइनर” and “वे सब एक माइनर” do not make clear that these are alternative attribution assumptions used to compute the bounds, not identified miners.  
  Proposed fix: अवधि के ब्लॉकों का, पहचाने गए माइनिंग पूल के अनुसार, हर्फ़िंडाल सूचकांक: निचली सीमा (बिना टैग वाले या किसी पूल से न मिल पाए हर ब्लॉक को अलग माइनर का मानकर) और ऊपरी सीमा (ऐसे सभी ब्लॉकों को एक ही माइनर का मानकर)।
- **F18** (major, segment 111): “हर ... ब्लॉक एक अलग माइनर” and “वे सब एक माइनर” do not make clear that these are alternative attribution assumptions used to compute the bounds, not identified miners.  
  Proposed fix: अवधि के ब्लॉकों का, पहचाने गए माइनिंग पूल के अनुसार, हर्फ़िंडाल सूचकांक: निचली सीमा (बिना टैग वाले या किसी पूल से न मिल पाए हर ब्लॉक को अलग माइनर का मानकर) और ऊपरी सीमा (ऐसे सभी ब्लॉकों को एक ही माइनर का मानकर)।
- **F19** (critical, segment 113): “पहले से आख़िरी ब्लॉक के दिन तक” does not clearly identify the first block’s day as the starting observation. The change is between the daily closes on the two blocks’ respective days.  
  Proposed fix: पहले ब्लॉक के दिन और आख़िरी ब्लॉक के दिन के BTC/USD बंद भावों के बीच का लॉग बदलाव (कीमत उपलब्ध न होने पर मान खाली है)
- **F20** (critical, segment 115): “हर ब्लॉक की शुल्क दर के ... प्रतिशतक की माध्यिका” can be read as one median of the three percentiles, rather than a separate across-block median for each percentile of within-block transaction fee rates.  
  Proposed fix: हर ब्लॉक में लेनदेन की शुल्क दरों के 10वें, 50वें और 90वें प्रतिशतक; हर प्रतिशतक की अलग माध्यिका अवधि के उन ब्लॉकों पर ली गई जिनमें कम से कम दो लेनदेन थे। इकाई: sats प्रति वर्चुअल बाइट।
- **F21** (critical, segment 117): “हर ब्लॉक की शुल्क दर के ... प्रतिशतक की माध्यिका” can be read as one median of the three percentiles, rather than a separate across-block median for each percentile of within-block transaction fee rates.  
  Proposed fix: हर ब्लॉक में लेनदेन की शुल्क दरों के 10वें, 50वें और 90वें प्रतिशतक; हर प्रतिशतक की अलग माध्यिका अवधि के उन ब्लॉकों पर ली गई जिनमें कम से कम दो लेनदेन थे। इकाई: sats प्रति वर्चुअल बाइट।
- **F22** (critical, segment 119): “हर ब्लॉक की शुल्क दर के ... प्रतिशतक की माध्यिका” can be read as one median of the three percentiles, rather than a separate across-block median for each percentile of within-block transaction fee rates.  
  Proposed fix: हर ब्लॉक में लेनदेन की शुल्क दरों के 10वें, 50वें और 90वें प्रतिशतक; हर प्रतिशतक की अलग माध्यिका अवधि के उन ब्लॉकों पर ली गई जिनमें कम से कम दो लेनदेन थे। इकाई: sats प्रति वर्चुअल बाइट।
- **F23** (major, segment 122): “अनुपयोगी” means unusable or of no use, not simply unused. “उससे ऊपर के लेनदेन” also does not say that those transactions offer rates above the observed minimum.  
  Proposed fix: जब शुल्क दर अपने देखे गए सबसे निचले स्तर पर होती है, तो ब्लॉकों में कितनी जगह खाली रहती है, और उससे ऊपर की दर वाले लेनदेन किस दर पर शुल्क की पेशकश करते हैं?
- **F24** (critical, segment 124): “बड़े सिक्के ज़्यादा खर्च हुए, पर हाल में कम” omits the 2014–25 period and the Bitcoin subject. It also suggests that spending of large coins fell in absolute terms, rather than that their spending-frequency gap with smaller coins narrowed.  
  Proposed fix: Replace the bracketed translation with “[2014–25 में बड़े बिटकॉइन सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन हाल की अवधि में यह अंतर घट गया]”. Keep the linked English title unchanged.
- **F25** (critical, segment 127): “1 जनवरी 2026 से 8 दिसंबर 2026 अलग रखे गए” leaves the object of the holdout unstated and can read as though the dates themselves were set aside. The data from that interval were held out.  
  Proposed fix: <strong>अवधि।</strong> 1 जनवरी 2014 से 31 दिसंबर 2025 तक के प्रवाह तीन अवधियों में (2014–19, 2020–22, 2023–25); 1 जनवरी 2026 से 8 दिसंबर 2026 तक के डेटा अलग रखे गए।
- **F26** (major, segment 141): “खर्च करने वाले ब्लॉक” makes the block the spender, and “आउटपुट पर ... का योग” obscures that one height difference is calculated for each spent output.  
  Proposed fix: खर्च हुए उन आउटपुट में से हर एक के लिए, जिस ब्लॉक में वह खर्च हुआ उसकी ऊँचाई में से उस ब्लॉक की ऊँचाई घटाई जाती है जिसमें वह बना था। इन अंतरों का योग।
- **F27** (major, segment 143): “खर्च ... सौंपा जाता है ... जिसे वह इस्तेमाल करता है” can read as allocating a monetary expense to an output. The event is counted in the original size band of the output consumed by the transaction.  
  Proposed fix: उस दिन खर्च हुए वे आउटपुट जो उस वर्ग में बने थे, और उनका मूल्य। खर्च होने की घटना उसी वर्ग में गिनी जाती है जिसमें खर्च हुआ आउटपुट बना था।
- **F28** (major, segment 145): “खर्च ... सौंपा जाता है ... जिसे वह इस्तेमाल करता है” can read as allocating a monetary expense to an output. The event is counted in the original size band of the output consumed by the transaction.  
  Proposed fix: उस दिन खर्च हुए वे आउटपुट जो उस वर्ग में बने थे, और उनका मूल्य। खर्च होने की घटना उसी वर्ग में गिनी जाती है जिसमें खर्च हुआ आउटपुट बना था।
- **F29** (major, segment 147): “बिटकॉइन ... जम गया” suggests that the funds froze or became immobile. The question concerns the increase in the bitcoin amount contained in this size range.  
  Proposed fix: 2020 के बाद 0.001 से 1 BTC वाले सिक्कों में बिटकॉइन की कुल मात्रा पहले की तुलना में इतनी ज़्यादा क्यों बढ़ी?
- **F30** (major, segment 148): “सिक्के ... तेज़ हुए” and “उन्हें चलने दिया” leave it unclear whether the question is about spending turnover or faster transaction processing.  
  Proposed fix: क्या 2022 के बाद सबसे छोटे सिक्कों के खर्च होने की रफ़्तार इसलिए बढ़ी कि शुल्क की स्थितियों में उन्हें आगे भेजना संभव हो गया, या इसकी वजह उनके बनने का तरीका था?
- **F31** (major, segment 152): “खर्च की गति” can be read as how fast a spend is processed, rather than an annual spending rate. “0.01 से 1 BTC से कम” also makes the middle size class harder to parse.  
  Proposed fix: <strong>क्या मापा गया।</strong> हर कैलेंडर तिमाही की शुरुआत में मौजूद 1,000 sats या उससे ज़्यादा के लेनदेन आउटपुट; मूल्य (sats) और संख्या के आधार पर अलग-अलग भारित, खर्च होने की वार्षिक दरें; आउटपुट बनने के समय से गिने गए उम्र के वर्ग; राशि के वर्ग: 0.01 BTC से कम, 0.01 BTC या उससे अधिक लेकिन 1 BTC से कम, और 1 BTC या उससे अधिक।
- **F32** (critical, segment 153): “2020–22 दर्ज” says the period was recorded rather than reported. “2026 से 11 दिसंबर तक” makes the cutoff look like an interval from the year 2026 to an undated December 11, rather than marking the 2026 data through December 11 as descriptive.  
  Proposed fix: <strong>अवधि।</strong> 2012 से 2026 की तिमाहियाँ; आधार अवधि 2013–16; शुरुआती अवधि 2016–17; बाद की अवधि 2023–25; 2020–22 के परिणाम भी दिए गए हैं; 2026 के आँकड़े 11 दिसंबर तक के हैं और वर्णनात्मक हैं।
- **F33** (major, segment 167): “sats दशक 0 से 2” reads as decades of time. Here the classes group output values in sats by powers of ten.  
  Proposed fix: Replace “1,000 sats से कम (0-2: sats दशक 0 से 2)” with “1,000 sats से कम (0-2: sats में मूल्य की दस की घातों पर आधारित श्रेणियाँ 0 से 2)”.
- **F34** (major, segment 177): “2009 में हुए खर्च घटा दिए गए हैं” can read as deducting economic expenditures, rather than removing the output spends recorded in 2009. “तय जारी होने की मात्रा” also obscures that the benchmark is scheduled bitcoin issuance.  
  Proposed fix: Use “वही समेकित आँकड़े, उन्हीं बिन-स्तर की फ़ाइलों से तैयार किए गए हैं, लेकिन 2009 में आउटपुट खर्च होने की घटनाएँ घटा दी गई हैं।” and “इसमें दर्ज बिटकॉइन का स्टॉक अब जारी करने की तय मात्रा से अधिक नहीं है।” Keep the remaining disclosure unchanged.
- **F35** (major, segment 190): “sats दशक 0 से 2” reads as decades of time. Here the classes group output values in sats by powers of ten.  
  Proposed fix: Replace “1,000 sats से कम (0-2: sats दशक 0 से 2)” with “1,000 sats से कम (0-2: sats में मूल्य की दस की घातों पर आधारित श्रेणियाँ 0 से 2)”.
- **F36** (critical, segment 200): “क्या शुल्क की स्थितियाँ उनके चलने का समय बदलती हैं?” asks whether fee conditions cause the coins to move at a different time. The English asks whether fee conditions change when the coins move, without proposing that causal direction.  
  Proposed fix: किस तरह के लेनदेन में छोटे सिक्के पहले से ज़्यादा बार खर्च होते हैं, और जब वे सिक्के आगे भेजे जाते हैं, तो क्या शुल्क की स्थितियाँ बदलती हैं?
- **F37** (major, segment 203): “क्या कुछ बिटकॉइन में तय होता है” omits the thing being set: prices. The translated title does not make the question clear on its own.  
  Proposed fix: Replace the bracketed translation with “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]”. Keep the linked English title unchanged.
- **F38** (major, segment 204): “20.00 डॉलर जैसी डॉलर कीमतों में तय लगे” does not clearly present 20.00 dollars as an example of the observed amounts that look as though they were priced in dollars.  
  Proposed fix: <strong>प्रश्न।</strong> क्या 2025 में छोटे सिक्कों की राशियाँ ऐसी दिखीं मानो कीमत डॉलर में तय की गई हो, जैसे 20.00 डॉलर, या मानो बिटकॉइन में तय की गई हो?
- **F39** (critical, segment 205): “डॉलर में गोल हिस्सा (संयोग घटाकर)” can mean that the share itself was rounded in dollars. It is the share of outputs whose dollar value is near a round amount, adjusted for chance. “coinbase नहीं” also lacks the required first-use gloss.  
  Proposed fix: <strong>क्या मापा गया।</strong> 1,000 sats या उससे ज़्यादा के लेनदेन आउटपुट (OP_RETURN वाले आउटपुट और coinbase लेनदेन के आउटपुट शामिल नहीं हैं; coinbase ब्लॉक का पहला लेनदेन है, जिसमें माइनर का पुरस्कार दर्ज होता है)। जिन आउटपुट का डॉलर मूल्य गोल राशियों के करीब है, उनका अनुपात (संयोग से ऐसे मिलने वाले आउटपुट के अनुमानित अनुपात को घटाकर); और उन आउटपुट का अनुपात जिनकी राशि 10,000 या 1,000 sats का गुणज है।
- **F40** (critical, segment 218): “10,000 से ऊपर के कॉलमों” excludes the 10,000 column. The English sum includes it.  
  Proposed fix: Replace “10,000 से ऊपर के कॉलमों का योग” with “10,000 वाले कॉलम और उससे बड़ी इकाइयों के सभी कॉलमों का योग”.
- **F41** (critical, segment 220): “10,000 से ऊपर के कॉलमों” excludes the 10,000 column. The English sum includes it.  
  Proposed fix: Replace “10,000 से ऊपर के कॉलमों का योग” with “10,000 वाले कॉलम और उससे बड़ी इकाइयों के सभी कॉलमों का योग”.
- **F42** (critical, segment 222): “10,000 से ऊपर के कॉलमों” excludes the 10,000 column. The English sum includes it.  
  Proposed fix: Replace “10,000 से ऊपर के कॉलमों का योग” with “10,000 वाले कॉलम और उससे बड़ी इकाइयों के सभी कॉलमों का योग”.
- **F43** (critical, segment 224): “10,000 से ऊपर के कॉलमों” excludes the 10,000 column. The English sum includes it.  
  Proposed fix: Replace “10,000 से ऊपर के कॉलमों का योग” with “10,000 वाले कॉलम और उससे बड़ी इकाइयों के सभी कॉलमों का योग”.
- **F44** (critical, segment 226): “10,000 से ऊपर के कॉलमों” excludes the 10,000 column. The English sum includes it.  
  Proposed fix: Replace “10,000 से ऊपर के कॉलमों का योग” with “10,000 वाले कॉलम और उससे बड़ी इकाइयों के सभी कॉलमों का योग”.
- **F45** (critical, segment 228): “10,000 से ऊपर के कॉलमों” excludes the 10,000 column. The English sum includes it.  
  Proposed fix: Replace “10,000 से ऊपर के कॉलमों का योग” with “10,000 वाले कॉलम और उससे बड़ी इकाइयों के सभी कॉलमों का योग”.
- **F46** (critical, segment 232): “शुद्ध डॉलर हिस्सा” can be read as a share of dollar value. The formula calculates a chance-adjusted share of outputs, not a share of dollars.  
  Proposed fix: उन डॉलर स्तरों से 3–5% दूर के तुलना-दायरों में आने वाले आउटपुट (ये दायरे लगभग दोगुने चौड़े हैं)। इनका उपयोग संयोग के लिए समायोजन में किया जाता है: डॉलर में गोल राशियों के करीब आने वाले आउटपुट का समायोजित अनुपात = (usd_near − usd_bg / 2) / n
- **F47** (critical, segment 234): “1, 2, 2.5 या 5 × 10ⁿ डॉलर” can be read as applying the power-of-ten multiplier only to 5. The closing “0.50 डॉलर से” also leaves unclear that 0.50 dollars is the lowest reference level.  
  Proposed fix: उस दिन के बंद भाव पर, 0.50 डॉलर से शुरू होने वाले (1, 2, 2.5 या 5) × 10ⁿ डॉलर के स्तरों के ±1% (लॉग पैमाने पर सममित) के भीतर आने वाले आउटपुट
- **F48** (major, segment 236): “बिटकॉइन गोल-करने का परीक्षण” sounds like a test that rounds bitcoin amounts itself. The question is whether a test for detecting round amounts gives the same result when its criterion scales with the amount.  
  Proposed fix: अगर बिटकॉइन में गोल राशियाँ पहचानने की जाँच का मानदंड राशि के आकार के साथ बदले, तो क्या वही नतीजा मिलता है?

## Could not verify

- The English in segments 218, 220, 222, 224, 226 and 228 ends at “adds bt”. The rest of the 1,000-sats definition cannot be checked from the supplied text.
- The target heading for “Validation” in segment 177 was not supplied, so the exact wording of that cross-reference could not be checked.

## Minimal-diff review, 2026-12-28

Segments [2, 6, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 126, 130, 150, 154, 155, 162, 166, 176, 178, 180, 182, 185, 187, 188, 190, 204, 206, 208, 210, 214, 216, 230, 240, 253, 266, 267, 268, 281, 283, 285, 287, 289, 291] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The Hindi needs to preserve the date and comparison in the large-coin finding, make several measurement definitions unambiguous, and correct wording that obscures what the research questions ask.

- **F49** (major, segment 9): The link replaces the English title instead of retaining it and appending the Hindi in brackets. It also renders “tiny coins” as “छोटे सिक्के,” losing the distinction from “small coin” in segment 10.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [क्या बिटकॉइन के नए हस्ताक्षरों की लागत बहुत छोटे बिटकॉइन सिक्कों में मौजूद मूल्य से ज़्यादा होती?]
- **F50** (major, segment 11): “अव्ययित ट्रांज़ैक्शन आउटपुट” uses a non-glossary term for transaction and does not explain a coin as a separate piece of bitcoin. In the second measurement, “आकार और वर्ग” makes “shape” sound like another size category rather than a separate classification by form.  
  Proposed fix: <strong>क्या मापा गया।</strong> सिक्के (बिटकॉइन के अलग-अलग हिस्से, यहाँ वे लेनदेन आउटपुट जो अब तक खर्च नहीं हुए), आउटपुट के प्रकार और मूल्य वर्ग के हिसाब से; हर सिक्के की लागत एक अतिरिक्त इनपुट के लिए तय शुल्क पर आँकी गई। दर्ज आउटपुट राशियाँ, उनके स्वरूप और मूल्य वर्ग के हिसाब से।
- **F51** (major, segment 68): “लेनदेन बड़े हस्ताक्षर लेकर चलें” and “शुल्क और लेनदेन बनाने का तरीका कैसे प्रतिक्रिया देते” are literal calques that obscure the question about how fees and transaction construction would change under the stated condition.  
  Proposed fix: अगर लेनदेन में बड़े हस्ताक्षर होते, तो शुल्क और लेनदेन बनाने के तरीके में क्या बदलाव आता?
- **F52** (major, segment 69): “सिक्कों को नए हस्ताक्षरों में ले जाने” reads as moving coins into the signatures themselves. The question is about the one-time cost, for each coin, of moving it so that it is secured under the new signatures.  
  Proposed fix: पुराने सिक्कों को नए हस्ताक्षरों के तहत लाने के लिए उन्हें स्थानांतरित करने में हर सिक्के पर एक बार कितना खर्च आता?
- **F53** (major, segment 126): “किसी दिए आकार” can be read as physical size rather than the amount of bitcoin in a coin, and “मल्टीसिग लॉक” leaves the standalone question dependent on unexplained jargon.  
  Proposed fix: बिटकॉइन की किसी बहुचर्चित चोरी या वॉलेट की किसी बहुचर्चित खामी के बाद, क्या बिटकॉइन की किसी तय मात्रा वाले ज़्यादा सिक्के ऐसे लॉक में भेजे जाते हैं जिन्हें खोलने के लिए एक से ज़्यादा हस्ताक्षर चाहिए, और क्या यह बदलाव बना रहता है?
- **F54** (major, segment 130): “जितना होना चाहिए उससे बाद के समय” compares a quantity with a later time. The English compares the time recorded on a block with the time that should have been recorded.  
  Proposed fix: <strong>प्रश्न।</strong> क्या दो हफ़्ते की अवधि खत्म होने के करीब बने ब्लॉकों में उस समय से बाद का समय दर्ज होता है जो दर्ज होना चाहिए?
- **F55** (major, segment 150): “अपने ब्लॉक या टाइमस्टैम्प का समय अलग तरह से रखते हैं” blurs two distinct possibilities: choosing when to produce a block and choosing what timestamp to record on it.  
  Proposed fix: क्या हर दो हफ़्ते पर होने वाले रीसेट के आसपास अलग-अलग माइनिंग पूल अपने ब्लॉक बनाने का समय या उन पर दर्ज टाइमस्टैम्प अलग ढंग से तय करते हैं, ऐसे तरीकों से जो पूरे नेटवर्क के औसत में नहीं दिखते?
- **F56** (major, segment 155): “प्रतिशतक ब्लॉक वेट पर लिए गए” can be read as percentiles of block weight. The percentiles are of fee rates, with weight as the basis for calculating them within each block.  
  Proposed fix: शुल्क दर sats प्रति वर्चुअल बाइट में है; हर ब्लॉक के भीतर उसके भार के आधार पर शुल्क दर के प्रतिशतक निकाले गए, कॉइनबेस लेनदेन को छोड़कर
- **F57** (major, segment 166): “टाइमस्टैम्प के बीच के दिनों की अवधि” can be read as counting the intervening calendar days. The denominator is the elapsed time between the two timestamps, expressed in days.  
  Proposed fix: प्रति दिन ब्लॉक: 2,015 अंतराल ÷ पहले और आख़िरी ब्लॉक के टाइमस्टैम्प के बीच की अवधि (दिनों में)
- **F58** (major, segment 185): “न्यूनतम सीमा” can suggest a prescribed fee floor, and “उससे ऊपर के लेनदेन” does not clearly say that the transactions are above the floor in fee rate. The floor is the lowest observed rate.  
  Proposed fix: जब शुल्क दर देखी गई सबसे कम दर पर होती है, तो ब्लॉक की कितनी जगह खाली रह जाती है, और उससे ऊँची शुल्क दर वाले लेनदेन क्या पेश करते हैं?
- **F59** (critical, segment 187): The Hindi title drops “2014–25” and does not identify the coins as bitcoin. “ज़्यादा खर्च हुए” can mean a larger amount was spent rather than more frequent spending, and “हाल में उतना नहीं” does not clearly say that the difference between large and small coins narrowed.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़े बिटकॉइन सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन हाल के वर्षों में यह अंतर कम था]
- **F60** (major, segment 206): “वर्ग में बने थे” does not clearly say that the outputs belonged to the value band when created. “जिसे वह इस्तेमाल करता है” also makes the spend the user of the output and loses the meaning of “uses up.”  
  Proposed fix: उस दिन खर्च हुए वे आउटपुट जो बनते समय इस मूल्य वर्ग में थे (हर खर्च उसी आउटपुट के मूल्य वर्ग में गिना जाता है जो उस लेनदेन में इस्तेमाल होकर समाप्त हो जाता है), और उनका मूल्य
- **F61** (major, segment 208): “वर्ग में बने थे” does not clearly say that the outputs belonged to the value band when created. “जिसे वह इस्तेमाल करता है” also makes the spend the user of the output and loses the meaning of “uses up.”  
  Proposed fix: उस दिन खर्च हुए वे आउटपुट जो बनते समय इस मूल्य वर्ग में थे (हर खर्च उसी आउटपुट के मूल्य वर्ग में गिना जाता है जो उस लेनदेन में इस्तेमाल होकर समाप्त हो जाता है), और उनका मूल्य
- **F62** (major, segment 210): “सिक्कों में रखी मात्रा” suggests someone stored bitcoin in these coins. The question concerns how much bitcoin the coins in that size range contained, without implying a holding decision.  
  Proposed fix: 2016 और 2025 के बीच 0.001 से 1 BTC के सिक्कों में शामिल बिटकॉइन की कुल मात्रा इतनी क्यों बढ़ी?
- **F63** (major, segment 216): “2020–22 की रिपोर्ट” can refer to a separate report. The English says that results for 2020–22 are reported.  
  Proposed fix: 2020–22 के नतीजे दिए गए हैं; 2026 में 11 दिसंबर तक के आँकड़े वर्णनात्मक हैं
- **F64** (major, segment 230): “sats के दस की घात वाले वर्ग” can be read as classes containing only exact powers of ten rather than ranges defined by powers of ten. “0.01 से 1 BTC से कम” also leaves the lower and upper bounds awkwardly attached.  
  Proposed fix: आउटपुट का अपना मूल्य: शून्य मूल्य; 1,000 sats से कम (0-2: sats में दस की घातों के आधार पर बने वर्ग 0 से 2); 1,000–9,999 sats (3); 10,000–99,999 (4); 100,000–999,999 (5, 0.01 BTC से कम); कम से कम 0.01 BTC, लेकिन 1 BTC से कम (6-7); 1 BTC या ज़्यादा (8+)
- **F65** (major, segment 240): “आउटपुट खर्च होने की घटनाएँ घटा दी गई हैं” can suggest that only a count of events was subtracted. The correction deducts the contribution of the 2009 spends from the aggregate.  
  Proposed fix: वही समग्र आँकड़ा, जो उन्हीं बिन-स्तर की फ़ाइलों से बना है, लेकिन उसमें से 2009 में खर्च हुए आउटपुट का योगदान घटा दिया गया है।
- **F66** (major, segment 253): “sats के दस की घात वाले वर्ग” can be read as classes containing only exact powers of ten rather than ranges defined by powers of ten. “0.01 से 1 BTC से कम” also leaves the lower and upper bounds awkwardly attached.  
  Proposed fix: आउटपुट का अपना मूल्य: शून्य मूल्य; 1,000 sats से कम (0-2: sats में दस की घातों के आधार पर बने वर्ग 0 से 2); 1,000–9,999 sats (3); 10,000–99,999 (4); 100,000–999,999 (5, 0.01 BTC से कम); कम से कम 0.01 BTC, लेकिन 1 BTC से कम (6-7); 1 BTC या ज़्यादा (8+)
- **F67** (major, segment 267): “20.00 डॉलर जैसी डॉलर कीमतों में तय लगीं” is a calque that obscures the role of 20.00 dollars as an example of what an amount apparently set in dollars would look like.  
  Proposed fix: <strong>प्रश्न।</strong> क्या 2025 में छोटी राशियाँ डॉलर में तय की हुई लगती थीं (मिसाल के लिए, 20.00 डॉलर), या बिटकॉइन में?
- **F68** (major, segment 268): “ट्रांज़ैक्शन आउटपुट” departs from the glossary. “संयोग घटाकर” does not identify what is subtracted: the share expected by chance. “10,000 या 1,000 sats के गुणज वाला हिस्सा” can read as one combined share rather than the two shares defined separately in the column descriptions.  
  Proposed fix: <strong>क्या मापा गया।</strong> 1,000 sats या उससे ज़्यादा के लेनदेन आउटपुट (OP_RETURN और कॉइनबेस आउटपुट को छोड़कर); डॉलर में राउंड राशि वाले आउटपुट का अनुपात, उसमें से संयोग से अपेक्षित अनुपात घटाने के बाद; और अलग-अलग, 10,000 sats और 1,000 sats के गुणज वाली राशियों के अनुपात।
- **F69** (major, segment 281): “सबसे बड़ी गोल बिटकॉइन इकाई” does not make clear that the output amount must be a multiple of the named unit but not of any larger unit in the list.  
  Proposed fix: ऐसे आउटपुट जिनकी राशि ठीक उतने sats वाली इकाई का गुणज है, लेकिन सूची की किसी बड़ी इकाई का गुणज नहीं है (1,000; 10,000; 100,000; 1,000,000; 10,000,000; 100,000,000)।
- **F70** (major, segment 283): “सबसे बड़ी गोल बिटकॉइन इकाई” does not make clear that the output amount must be a multiple of the named unit but not of any larger unit in the list.  
  Proposed fix: ऐसे आउटपुट जिनकी राशि ठीक उतने sats वाली इकाई का गुणज है, लेकिन सूची की किसी बड़ी इकाई का गुणज नहीं है (1,000; 10,000; 100,000; 1,000,000; 10,000,000; 100,000,000)।
- **F71** (major, segment 285): “सबसे बड़ी गोल बिटकॉइन इकाई” does not make clear that the output amount must be a multiple of the named unit but not of any larger unit in the list.  
  Proposed fix: ऐसे आउटपुट जिनकी राशि ठीक उतने sats वाली इकाई का गुणज है, लेकिन सूची की किसी बड़ी इकाई का गुणज नहीं है (1,000; 10,000; 100,000; 1,000,000; 10,000,000; 100,000,000)।
- **F72** (major, segment 287): “सबसे बड़ी गोल बिटकॉइन इकाई” does not make clear that the output amount must be a multiple of the named unit but not of any larger unit in the list.  
  Proposed fix: ऐसे आउटपुट जिनकी राशि ठीक उतने sats वाली इकाई का गुणज है, लेकिन सूची की किसी बड़ी इकाई का गुणज नहीं है (1,000; 10,000; 100,000; 1,000,000; 10,000,000; 100,000,000)।
- **F73** (major, segment 289): “सबसे बड़ी गोल बिटकॉइन इकाई” does not make clear that the output amount must be a multiple of the named unit but not of any larger unit in the list.  
  Proposed fix: ऐसे आउटपुट जिनकी राशि ठीक उतने sats वाली इकाई का गुणज है, लेकिन सूची की किसी बड़ी इकाई का गुणज नहीं है (1,000; 10,000; 100,000; 1,000,000; 10,000,000; 100,000,000)।
- **F74** (major, segment 291): “सबसे बड़ी गोल बिटकॉइन इकाई” does not make clear that the output amount must be a multiple of the named unit but not of any larger unit in the list.  
  Proposed fix: ऐसे आउटपुट जिनकी राशि ठीक उतने sats वाली इकाई का गुणज है, लेकिन सूची की किसी बड़ी इकाई का गुणज नहीं है (1,000; 10,000; 100,000; 1,000,000; 10,000,000; 100,000,000)।

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The Kaggle note should make clear that the notebook recreates the study’s charts, not that it simply repeats them.

- **F75** (major, segment 70): “अध्ययन के चार्ट दोहराने वाले नोटबुक के साथ” can be read as saying the notebook repeats or redisplays the existing charts. “Reproduces” means the notebook generates the charts again.  
  Proposed fix: (अध्ययन के चार्ट फिर से बनाने वाली एक नोटबुक के साथ)
