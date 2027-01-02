# Translation review: /hi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9a30792a4b763af323e11eeb9e7d3ef08d08f18263c2e75f333e68c7f5396a96`; 47761 tokens in, 21519 out; about $0.31.

## Verdict

Only after the fixes below. The Hindi sometimes blurs the distinction between how often coins were spent and how much bitcoin was spent. It also changes some statistical labels, comparison limits, and descriptions of the correction. The standalone texts need to name Bitcoin and make clear what was measured.

## Findings

- **F1** (critical, segment 2): “छोटे सिक्के … अधिक खर्च हुए” can mean that a greater amount was spent, rather than that coins were spent more often. The standalone description also does not identify the small coins as pieces of bitcoin.  
  Proposed fix: हाल में कम राशि वाले बिटकॉइन सिक्के 2013–16 में उसी उम्र के सिक्कों की तुलना में अधिक बार खर्च हुए। कुल मिलाकर कम बिटकॉइन खर्च हुआ; इस गिरावट का कितना हिस्सा सिक्कों की उम्र से समझ में आता है, यह तय नहीं है।
- **F2** (major, segment 5): “चेन” is not glossed on first use, even though it is used to explain what a spend is.  
  Proposed fix: क्योंकि किसी सिक्के (बिटकॉइन का एक अलग टुकड़ा) के खर्च होने की हर घटना चेन (बिटकॉइन के सार्वजनिक लेनदेन रिकॉर्ड) पर दर्ज है। यहाँ खर्च होने का मतलब चेन पर आगे भेजा जाना है, ज़रूरी नहीं कि किसी को भुगतान किया गया हो।
- **F3** (major, segment 6): “उसमें से खर्च धीमा … पड़ा” can read as a claim about people's expenditures, rather than a slowdown in movement of the bitcoin that already existed.  
  Proposed fix: इसलिए हमने जाँचा। पहले से मौजूद बिटकॉइन के खर्च होने की दर घटी ज़रूर, लेकिन खर्च होना बंद नहीं हुआ। और छोटे सिक्के अधिक बार खर्च हुए।
- **F4** (critical, segment 12): “अधिक खर्च हुए हैं” does not distinguish more frequent spends from a greater amount spent. The distinction matters because the next clause reports a decrease in the amount.  
  Proposed fix: हाल में कम राशि वाले बिटकॉइन सिक्के 2013–16 में उसी उम्र के सिक्कों की तुलना में अधिक बार खर्च हुए हैं, हालाँकि कुल मिलाकर कम बिटकॉइन खर्च हुआ है। इसका कारण तय नहीं है।
- **F5** (critical, segment 13): “लगभग उतना … जितना कुल बिटकॉइन मौजूद था” allows a figure above or below the total; “nearly all” places it below the total.  
  Proposed fix: 2016–17 में एक साल में खर्च हुई बिटकॉइन की मात्रा उस समय मौजूद कुल बिटकॉइन से बस थोड़ी कम थी; हाल में यह कुल मात्रा की लगभग दो-तिहाई रही है।
- **F6** (critical, segment 21): “पहले से कम” means less than before, not less than ever. It weakens the comparison in the claim readers are asked to question.  
  Proposed fix: जब आप पढ़ें कि बिटकॉइन पहले के किसी भी समय से कम आगे भेजा जा रहा है, तो पूछिए कि कहीं सिक्के बस पुराने तो नहीं हो गए।
- **F7** (major, segment 22): “वॉलेट की नकदी” sounds like cash in a Bitcoin wallet in this article. The analogy starts with an ordinary cash wallet and only later switches to Bitcoin wallets.  
  Proposed fix: अपने पैसे के बारे में सोचिए। आपके बटुए की नकदी बार-बार इधर-उधर जाती है। जिस बचत को आपने सालों से नहीं छुआ, वह अपनी जगह रहती है। अगर आपके पैसे का ज़्यादा हिस्सा पुरानी बचत बन जाता, तो कुल मिलाकर आपके पैसे की आवाजाही घट जाती, भले ही आप बटुए की नकदी ठीक पहले की तरह खर्च करते।
- **F8** (critical, segment 23): “अधिक खर्च होते हैं” can mean a larger amount, not more often. The standalone chart title also leaves “छोटे सिक्के” unidentified.  
  Proposed fix: दो साल पुराने कम राशि वाले बिटकॉइन सिक्के अब 2013–16 की तुलना में अधिक बार खर्च होते हैं
- **F9** (major, segment 24): “सिक्के के आकार” can suggest physical size. The standalone chart text should identify Bitcoin and make clear that the groups are based on the amount in each coin.  
  Proposed fix: बिटकॉइन सिक्कों की राशि के अनुसार: 2013–16 की तुलना में सिक्के कितनी ज़्यादा बार खर्च हुए
- **F10** (critical, segment 25): “हर सिक्का … साल में कितनी बार अधिक खर्च हुआ” sounds like repeated spending of the same individual coin. “प्रति सिक्का लगभग +0.18 प्रति वर्ष” also leaves out what is counted: additional spends.  
  Proposed fix: 2014 से 2026 का रेखा चार्ट। यह दिखाता है कि बिटकॉइन सिक्कों के हर राशि-वर्ग में प्रति सिक्का सालाना खर्च की दर 2013–16 में उसी उम्र के सिक्कों की दर से कितनी अधिक थी। 0.01 बिटकॉइन से कम वाले सिक्कों के लिए यह अंतर 2018 से शून्य से ऊपर है: 2023–25 में प्रति सिक्का प्रति वर्ष लगभग +0.18 बार। बड़ी राशि वाले सिक्कों के लिए अंतर शून्य के आसपास या उससे नीचे है।
- **F11** (critical, segment 30): “हर सिक्का … कितनी बार अधिक खर्च हुआ” implies repeated spends of an individual coin; the figure is a difference in annual spend counts per coin within each size group.  
  Proposed fix: 2014 से 2026 का रेखा चार्ट। यह दिखाता है कि बिटकॉइन सिक्कों के हर राशि-वर्ग में प्रति सिक्का सालाना खर्च की दर 2013–16 में उसी उम्र के सिक्कों की दर से कितनी अधिक थी। 0.01 बिटकॉइन से कम वाले सिक्कों के लिए यह अंतर 2018 से शून्य से ऊपर है: 2023–25 में प्रति सिक्का प्रति वर्ष लगभग +0.18 बार। बड़ी राशि वाले सिक्कों के लिए अंतर शून्य के आसपास या उससे नीचे है।
- **F12** (critical, segment 35): “2018 के बाद हर साल” excludes 2018; “every year from 2018 on” includes it.  
  Proposed fix: छोटे सिक्कों की रेखा 2018 से हर साल शून्य से ऊपर है (2025 में प्रति सिक्का प्रति वर्ष +0.21 बार)।
- **F13** (critical, segment 42): “प्रति सिक्का खर्च” and “वास्तविक खर्च” read as amounts or expenses, not a count of spends. “जो … सिक्कों ने … किया” also makes the coins the spenders.  
  Proposed fix: प्रति सिक्का सालाना खर्च होने की संख्या: वास्तविक दर में से 2013–16 में उसी उम्र के सिक्कों की दर घटाकर।
- **F14** (critical, segment 45): “लगभग 60 खर्च” and “लगभग 47” can be read as expenses rather than counts of spending events. “सीधी मंदी” can suggest an economic downturn rather than a straightforward slowdown in the measured rate.  
  Proposed fix: एक-एक सिक्का गिनने पर पता चला कि पहले से मौजूद सिक्के पहले की तुलना में कम बार खर्च हुए: 2016–17 में हर 100 सिक्कों पर सालाना लगभग 60 बार, और 2023–25 में लगभग 47 बार। पहली नज़र में यह खर्च होने की दर में सीधी गिरावट लगती है। लेकिन सिक्के पुराने भी हुए, और पुराने सिक्के कम बार आगे भेजे जाते हैं।
- **F15** (critical, segment 46): “सिक्के … बिटकॉइन का लगभग 21% थे” makes the coins themselves the percentage. The percentage is the share of the amount of bitcoin contained in those coins, not a share of the coin count.  
  Proposed fix: पहले से मौजूद सिक्कों में शामिल कुल बिटकॉइन की मात्रा का लगभग 21% हिस्सा 2016 में चार साल या उससे अधिक पुराने सिक्कों में था; 2025 में यह हिस्सा 39% था।
- **F16** (critical, segment 49): “लगभग 100” loses the direction of “nearly 100”: the figure was just below 100, not an approximation that could be above it.  
  Proposed fix: मौजूद हर 100 बिटकॉइन में से 2016–17 में एक साल में 100 से कुछ कम खर्च हुए, और 2023–25 में लगभग 67।
- **F17** (critical, segment 54): “लगभग 100” loses the below-100 comparison in “nearly 100.”  
  Proposed fix: मौजूद हर 100 बिटकॉइन में से 2016–17 में एक साल में 100 से कुछ कम खर्च हुए, और 2023–25 में लगभग 67।
- **F18** (major, segment 59): “वह है जो अकेले पुराने सिक्कों से बनता” does not identify what the dashed line represents. “दो-पाँचवें से लेकर लगभग पूरे” also leaves the reader to infer what the endpoints are fractions of.  
  Proposed fix: टूटी हुई धूसर रेखा वह दर दिखाती है जो सिर्फ़ सिक्कों के पुराने होने से मिलती, अगर हर उम्र के सिक्के 2013–16 जितनी ही बार खर्च हुए होते। उस स्थिति में सिर्फ़ सिक्कों का पुराना होना गिरावट के लगभग आधे हिस्से को समझाता, हालाँकि यह हिस्सा गिरावट के दो-पाँचवें से लेकर लगभग पूरी गिरावट तक हो सकता है।
- **F19** (major, segment 70): “बिना किसी के चुने” can mean that nobody selected the coins, rather than that nobody chose for them to grow older. “आदतों को … अंदर ले आती है” obscures the point that the comparison incorporates the habits of the reference period.  
  Proposed fix: खर्च की दर में गिरावट की बात करें, तो खोए हुए सिक्के समय के साथ पुराने होते जाते हैं; इसमें किसी का फ़ैसला नहीं होता। और 2013–16 को तुलना का आधार बनाने पर उस दौर के खर्च के तौर-तरीके भी तुलना में शामिल हो जाते हैं।
- **F20** (critical, segment 73): “नए सिक्के जल्दी खर्च होते हैं” drops “tend to” and turns a tendency into an unqualified statement.  
  Proposed fix: नए सिक्के आम तौर पर जल्दी खर्च होते हैं; पुराने सिक्के कम ही आगे भेजे जाते हैं।
- **F21** (major, segment 77): “सिक्के हिलाना” and “वॉलेटों के बीच की चाल” sound like physical movement or a maneuver, not transfers recorded between wallets. This obscures the limitation that these events count without a payment.  
  Proposed fix: <b>सिक्के, लोग नहीं।</b> सिक्के आगे भेजना किसी को भुगतान करने के बराबर नहीं है। एक ही मालिक के अपने वॉलेटों के बीच सिक्के भेजना, चेंज और कई सिक्कों को एक साथ जोड़ना, सब गिने जाते हैं।
- **F22** (major, segment 79): “एक कमज़ोर जीत” frames a narrow pass on a statistical check as a weak victory, rather than a result that barely met the criterion.  
  Proposed fix: <b>जाँच मुश्किल से पार हुई, और यह ब्लाइंड परीक्षण नहीं था।</b>
- **F23** (major, segment 83): “क्या शुल्क की स्थितियाँ बदलती हैं कि वे कब हिलते हैं?” can ask whether fees change when the coins move in the sense of determining their timing. The English asks whether fee conditions differ when the coins are moved.  
  Proposed fix: किस तरह के लेनदेन में छोटे सिक्के पहले से अधिक बार खर्च होते हैं, और जब ऐसे सिक्के आगे भेजे जाते हैं, तो क्या शुल्क की स्थितियाँ बदलती हैं?
- **F24** (major, segment 89): “बिटकॉइन … हाथ बदलता है” is a literal idiom that assigns the action to bitcoin. Here it needs to convey a change of ownership in the outside measure, without equating it with the study's count of on-chain moves.  
  Proposed fix: क्या यह उन <dfn>वेग</dfn> (velocity) के आँकड़ों जैसा ही है (यानी बिटकॉइन का मालिकाना कितनी तेज़ी से बदलता है) जो मुझे दूसरी जगह दिखाई देते हैं?
- **F25** (critical, segment 94): “लगभग एक हफ़्ते के भीतर तक तय हुआ” can refer to the time taken to determine a date rather than the precision of the dating. “अनिर्णायक” also substitutes the glossary term for “inconclusive” for “unresolved.”  
  Proposed fix: पहली गणना में सिक्कों के बनने का समय मोटे तौर पर ही तय किया गया था; इसमें लगभग एक हफ़्ते तक का अंतर हो सकता था। […] हर अवधि की शुरुआत में कौन-से सिक्के मौजूद थे, इसकी सटीक गिनती से पुराने सिक्कों से समझाया गया हिस्सा लगभग तीन-चौथाई से घटकर लगभग आधा रह गया, और नतीजा तय नहीं हो सका। दोनों गणनाएँ प्रकाशित हैं।
- **F26** (major, segment 101): “[अनुवाद]” is a placeholder, not the required Hindi title. “हर सिक्का-आकार कितना हिलता है” also makes it sound as though the size itself moves.  
  Proposed fix: <b>संदर्भ देता है:</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़ी राशि वाले बिटकॉइन सिक्के अधिक खर्च हुए, लेकिन हाल में यह अंतर कम हुआ]। वह अध्ययन मापता है कि हर राशि-वर्ग के सिक्कों की आवाजाही कितनी है। यह अध्ययन पहले से मौजूद सिक्कों की उम्र को हर उम्र में उनके खर्च होने की दर से अलग करके देखता है और पाता है कि समान उम्र पर छोटे सिक्के अधिक बार खर्च हुए।
- **F27** (major, segment 105): “अपनी उम्र के अनुमान से” can mean that the coins' ages were estimated incorrectly, rather than that the spend frequency exceeded the prediction based on age. “[अनुवाद]” leaves the cited title untranslated.  
  Proposed fix: क्या 2022 के बाद सबसे कम राशि वाले सिक्कों की आवाजाही में बढ़ोतरी वही बदलाव है जो छोटे सिक्कों के उनकी उम्र के आधार पर अनुमानित दर से अधिक बार खर्च होने में दिखता है? <span class="muted">साथ में <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़ी राशि वाले बिटकॉइन सिक्के अधिक खर्च हुए, लेकिन हाल में यह अंतर कम हुआ]।</span>
- **F28** (critical, segment 118): “÷ वही मूल्य” can make the numerator and denominator the same. The denominator is the starting value of those outputs, not the value spent during the quarter.  
  Proposed fix: 4 × तिमाही की शुरुआत में मौजूद आउटपुट से उस तिमाही में खर्च हुआ मूल्य ÷ तिमाही की शुरुआत में उन आउटपुट का कुल मूल्य।
- **F29** (critical, segment 118): “352,633 BTC … जो निर्धारित जारी-मात्रा से ऊपर हैं” attaches the issuance comparison to the already-spent BTC, not to each published stock total. “लोडर-सुधारित सहयोगी” reads like a person rather than a companion analysis.  
  Proposed fix: इसलिए 2010 से हर प्रकाशित स्टॉक में पहले ही खर्च हो चुके 352,633 BTC शामिल हैं, और हर ऐसे स्टॉक का कुल उस समय तक जारी होने वाली निर्धारित मात्रा से अधिक है। इन खर्चों को घटाने वाले वैकल्पिक विश्लेषण में, जिसमें लोडर सुधारा गया, ये नतीजे मिले:
- **F30** (critical, segment 118): “बाकी आकारों में बड़े वाले” makes +0.22 a comparison to the physically larger size class. The benchmark is the higher residual of the other two classes. “अनिर्णायक” also mislabels the unresolved results.  
  Proposed fix: “बाकी दो आकार-वर्गों के अवशेषों में से बड़े अवशेष से अंतर +0.22 (+0.14 से +0.33)” लिखें। H1, H2 और चार-तिमाही बूटस्ट्रैप वाले परिणाम में “अनिर्णायक” की जगह “तय नहीं” लिखें।
- **F31** (major, segment 118): “निष्कर्ष 11” conflates a review point with a study finding. “sats” also first appears in this segment without the required unit gloss.  
  Proposed fix: “एक बाहरी समीक्षा (समीक्षा-बिंदु 11)” लिखें। “1,000 sats या अधिक” के पहले प्रयोग के बाद जोड़ें: “(एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है)”।
- **F32** (critical, segment 120): “अंतराल 25% की सीमा तक फैला है” says the interval reaches the threshold, rather than spanning it. “बड़े आउटपुट शून्य से अलग नहीं पहचाने जा सके” makes the objects rather than their estimated differences indistinguishable from zero. “अनिर्णायक” is not the glossary label for “unresolved.”  
  Proposed fix: बड़ी राशि वाले आउटपुट के लिए अनुमानित अंतर शून्य से अलग नहीं पहचाना जा सका); मूल्य पर आधारित दोनों नतीजे तय नहीं हैं (मूल्य-वेग की गिरावट का लगभग आधा हिस्सा सिक्कों के पुराने होने से समझ में आता है, लेकिन अंतराल आधे से काफ़ी नीचे से काफ़ी ऊपर तक जाता है; स्थिर-मिश्रण वेग लगभग 18% कम है, और अंतराल में 25% की सीमा के दोनों ओर के मान आते हैं)।
- **F33** (critical, segment 121): “अनिर्णायक” defines the wrong protocol outcome label: the glossary assigns it to “inconclusive,” not “unresolved.”  
  Proposed fix: हमारे शब्द: “समर्थित”, “तय नहीं” और “समर्थित नहीं” वे परिणाम-श्रेणियाँ हैं जो प्रोटोकॉल ने गणना से पहले तय की थीं।
- **F34** (critical, segment 124): “0.042 है, जो अनिर्णायक पढ़ी जाती” both substitutes a different outcome label and makes it unclear that the outcome would be unresolved under the alternative block length, not under the frozen rule.  
  Proposed fix: चार-तिमाही ब्लॉक के साथ निचली सीमा 0.042 है; उस विकल्प में नतीजा “तय नहीं” होता।
- **F35** (major, segment 124): “खिड़की … निकालता है” obscures that the code resamples quarters from the 2020–22 period. “बाहरी समीक्षा निष्कर्ष 3” also presents a numbered review point as a finding.  
  Proposed fix: मुख्य कोड उसी रैंडम सीड वाले लूप में 2020–22 की अवधि से भी पुनःनमूने लेता है (बाहरी समीक्षा का बिंदु 3); सिर्फ़ तीन निर्दिष्ट अवधियों से पुनःनमूने लेने वाली जाँच में v1 के अंतराल 0.01 से कम बदले।
- **F36** (critical, segment 125): “कुछ ठोस बदलता है” means something concrete changes, not necessarily something material. This changes the condition for issuing a new version.  
  Proposed fix: तिमाही सीमाओं, पिछले आउटपुट और पूरे स्नैपशॉट का नोड-स्तर का मिलान अभी बाकी है; अगर इस मिलान से कोई अहम बदलाव सामने आता है, तो नया संस्करण जारी होगा।
- **F37** (major, segment 128): “आउटपुट की गति” suggests the speed of an output. The limitation concerns the fact that outputs were moved, not how fast they moved.  
  Proposed fix: <b>आउटपुट का आगे भेजा जाना, आर्थिक हस्तांतरण नहीं;</b> UTXO की उम्र, रखने की अवधि नहीं; केवल पहले से मौजूद स्टॉक।
- **F38** (critical, segment 131): “बाकी दो आकार-वर्गों में बड़े वाले से” points to the larger output size. The +0.22 gap is to the higher residual of the other two size classes.  
  Proposed fix: बाकी दो आकार-वर्गों के अवशेषों में से बड़े अवशेष से अंतर +0.22 था (+0.14 से +0.33)।
- **F39** (critical, segment 132): “आउटपुट उसके मूल्य में … 21% … थे” blurs the share of the stock's value with the share of outputs.  
  Proposed fix: पहले से मौजूद स्टॉक के कुल मूल्य का 2016 में 21% और 2025 में 39% हिस्सा चार साल या उससे अधिक पुराने आउटपुट में शामिल था।
- **F40** (critical, segment 133): “अनिर्णायक” is the fixed term for a different outcome. “सीमा … खंडित हुई” also makes the threshold itself sound like the claim being refuted.  
  Proposed fix: स्थिति के लिए <b>तय नहीं</b> लिखें। नियम और नतीजा इस तरह दें: “समर्थन की शर्त थी कि अंतराल की निचली सीमा कम से कम 0.5 हो। न नतीजे ने यह शर्त पूरी की, न उसने आधे के अनुमान का खंडन किया। 27 में से 12 विनिर्देशों में अनुमान आधा या उससे अधिक था।”
- **F41** (critical, segment 134): “अनिर्णायक” substitutes the inconclusive label. “ठोस गिरावट” suggests a concrete or demonstrable fall rather than a fall large enough to matter.  
  Proposed fix: स्थिति के लिए <b>तय नहीं</b> लिखें। अंतिम खंड: “न &quot;मायने रखने वाली गिरावट नहीं हुई&quot; (कम से कम 0.75), न &quot;मायने रखने वाली गिरावट हुई&quot;—इनमें से कोई भी निष्कर्ष स्थापित नहीं हुआ है।”
- **F42** (critical, segment 135): “0.54 (अनिर्णायक)” uses the glossary's term for “inconclusive,” not the protocol's unresolved label.  
  Proposed fix: 0.54 (तय नहीं)
- **F43** (critical, segment 137): “काम बताता है” strengthens “work … suggests.” In the same limitation, “गति” and “वॉलेटों के बीच की चाल” obscure the distinction between recorded moves and economic transfers.  
  Proposed fix: यह पहले से मौजूद सिक्कों पर लागू होता है, बिटकॉइन की सारी आवाजाही पर नहीं। सिक्के आगे भेजना किसी को भुगतान करने के बराबर नहीं है: एक ही मालिक के अपने वॉलेटों के बीच सिक्के भेजना, चेंज और कई सिक्कों को एक साथ जोड़ना, सब गिने जाते हैं। एक्सचेंजों तक सिक्कों का पता लगाने वाले शोध से संकेत मिलता है कि चेन पर ज़्यादातर आवाजाही इसी तरह की है:
- **F44** (major, segment 141): “नया यह था कि उसे और किन तरीकों से चलाया गया और अंतराल” is grammatically unclear about what was new in the final run, an important distinction for the disclosure.  
  Proposed fix: अंतिम गणना में सिर्फ़ गणना के दूसरे तरीके और अंतराल नए थे।
- **F45** (critical, segment 145): “अगले छोटे बैंड” can mean a narrower band or one with smaller amounts. The fallback comes from the next younger age band.  
  Proposed fix: आधार स्टॉक के 0.5% से कम हिस्से वाले उम्र-वर्ग के लिए अगली कम उम्र वाले वर्ग का हेज़र्ड लिया जाता है (मुख्य आधार अवधि में ऐसा 8+ साल वाले वर्ग के लिए होता है)।
- **F46** (critical, segment 146): “अंतिम … बिन के समय … से पैमाने पर रखता है” does not convey that the frozen test scales the last quarter using the duration up to the last bin, while spending is counted through a later date.  
  Proposed fix: <b>अंतिम तिमाही:</b> फ़्रीज़ किए गए परीक्षण में अंतिम तिमाही की दर को अंतिम 1,000-ब्लॉक बिन के समय (6 दिसंबर 2026) तक की अवधि के आधार पर समायोजित किया गया है, हालाँकि उस तिमाही के खर्च 11 दिसंबर तक गिने गए हैं। चार्ट और ऊपर की 2026 पंक्ति में अवधि 11 दिसंबर तक ली गई है (संस्करण 2.1)। 2026 के आँकड़े केवल वर्णन के लिए हैं।
- **F47** (critical, segment 147): “0.01 से 1 BTC से कम” is ambiguous about the lower end of the middle class. It starts at 0.01 BTC, inclusive, and excludes 1 BTC.  
  Proposed fix: <b>आकार-वर्ग (H3):</b> 0.01 BTC से कम; 0.01 BTC या अधिक, लेकिन 1 BTC से कम; 1 BTC या अधिक। वर्ग आउटपुट के अपने मूल्य से तय होता है।
- **F48** (major, segment 152): “लोडर-सुधारित सहयोगी” sounds like a person, not the published companion data and analysis produced with the corrected loader.  
  Proposed fix: सुधारे गए लोडर से तैयार अलग डेटा और नतीजे
- **F49** (critical, segment 161): “निचली 95% सीमा” is unclear that the bound is the lower end of the 95% interval. “बिंदु” does not identify the point estimate governing robustness, and “अनिर्णायक” changes the outcome label.  
  Proposed fix: समर्थित अगर 95% अंतराल की निचली सीमा ≥ 0.5; समर्थित नहीं अगर ऊपरी सीमा &lt; 0.5; अन्यथा नतीजा तय नहीं। नतीजा मज़बूत अगर 27 में से कम से कम 18 विनिर्देशों में बिंदु-अनुमान ≥ 0.5।
- **F50** (critical, segment 162): “अनिर्णायक” is not the protocol label “unresolved.”  
  Proposed fix: 0.54 (0.39–0.96); 12/27; <b>तय नहीं</b>, मज़बूत नहीं
- **F51** (critical, segment 164): “ठोस गिरावट” can mean a demonstrable fall, not a fall large enough to matter. “अनिर्णायक” substitutes a different outcome label.  
  Proposed fix: H2: स्थिर-मिश्रण मूल्य-वेग, 2023–25 ÷ 2016–17। “मायने रखने वाली गिरावट नहीं हुई” अगर निचली सीमा ≥ 0.75; “मायने रखने वाली गिरावट हुई” अगर ऊपरी सीमा &lt; 0.75; अन्यथा नतीजा तय नहीं।
- **F52** (critical, segment 165): “केवल बिंदु” does not say that 27/27 refers only to point estimates, not intervals. “अनिर्णायक” changes the outcome label.  
  Proposed fix: 0.82 (0.68–0.99); 27/27 (केवल बिंदु-अनुमान); <b>तय नहीं</b>
- **F53** (critical, segment 167): “अन्यथा अनिर्णायक” substitutes “inconclusive” for the protocol's “otherwise unresolved” branch.  
  Proposed fix: अन्यथा नतीजा तय नहीं
- **F54** (major, segment 171): “खिड़की के आँकड़े” obscures that these are averages for comparison periods. “तिमाहियों को … दोबारा नमूना लेने” is unclear that the resampled units are pairs of quarters, not outputs.  
  Proposed fix: हर तुलना-अवधि के आँकड़े उसकी तिमाहियों के औसत हैं: आधार अवधि 2013–16 में 16 तिमाहियाँ, 2016–17 में 8 और 2023–25 में 12। डेटा में 1,000 sats या अधिक का हर आउटपुट है, कोई नमूना नहीं। अंतराल तिमाहियों के दो-दो वाले ब्लॉकों से लिए गए 2,000 पुनःनमूनों पर आधारित हैं और बताते हैं कि कोई आँकड़ा किन तिमाहियों को शामिल किया गया है, इस पर कितना निर्भर है। शुरुआती अवधि में केवल 8 तिमाहियाँ हैं, इसलिए उसके हर पुनःनमूने में चार ब्लॉक लिए जाते हैं।
- **F55** (major, segment 172): “खिड़की के अनुसार” is an unexplained literal rendering of “by window” in a table title. The categories are time periods.  
  Proposed fix: अवधि के अनुसार मूल्य-वेग (तिमाही की सटीक शुरुआत के आधार पर)
- **F56** (major, segment 173): “खिड़की” does not identify the column as the comparison period.  
  Proposed fix: अवधि
- **F57** (critical, segment 180): “एक साल भर चले एक स्टॉक” loses the distinction between annualizing quarterly rates and following the same starting stock for a year. “तेज़ी से चलने वाले आउटपुट” does not convey that the newly created outputs were spent soon after creation.  
  Proposed fix: हर अवधि के आँकड़े वार्षिकीकृत तिमाही दरों के औसत हैं; वे एक ही स्टॉक को पूरे साल देखकर नहीं निकाले गए हैं। पहली गणना के प्रॉक्सी से उन्हीं अवधियों के मान 1.85 और 1.06 निकले। तिमाही शुरू होने के ठीक बाद बने और जल्दी खर्च हो गए आउटपुट को गिनने से प्रॉक्सी ने दर का स्तर लगभग दोगुना कर दिया।
- **F58** (critical, segment 184): “तिमाही-शुरुआत की सदस्यता” and “बीच में पड़ने वाला बिन” obscure the issue that triggered the correction: whether outputs belonged to the starting stock when their bin straddled the quarter boundary. “अनिर्णायक” also gives the wrong result label.  
  Proposed fix: 13 दिसंबर 2026: बाहरी समीक्षा study-16-v1-r1 (17 समीक्षा-बिंदु; बिंदु 11: कौन-से आउटपुट तिमाही की शुरुआत में मौजूद थे)। शुरुआती जाँच में तिमाही की शुरुआत के दोनों ओर फैले बिन को हटाने पर H1 का मान 0.52 हो गया। […] परिणाम: H1 और H2 तय नहीं; H3 समर्थित।
- **F59** (critical, segment 185): “352,633 BTC … जो निर्धारित जारी-मात्रा से ऊपर हैं” puts the issuance comparison on the spent BTC rather than each published total. “एक लोडर-सुधारित सहयोगी” sounds like a person. “एक्सपोज़र उसके खर्च से तीन दिन पहले” can imply the observation period ended before the spending itself began, rather than three days before the spending cutoff.  
  Proposed fix: 2010 से हर प्रकाशित स्टॉक में पहले ही खर्च हो चुके 352,633 BTC (2,887 आउटपुट) शामिल हैं, और हर ऐसे स्टॉक का कुल उस समय तक जारी होने वाली निर्धारित मात्रा से अधिक है। फ़्रीज़ किया गया आउटपुट बिना बदलाव रखा गया है; उसके साथ सुधारे गए लोडर से तैयार अलग डेटा और नतीजे प्रकाशित हैं। […] अंतिम तिमाही में दर निकालने के लिए ली गई अवधि, उस तिमाही के खर्च गिनने की अंतिम तारीख़ से तीन दिन पहले समाप्त हो गई थी।
- **F60** (critical, segment 187): “उनके तेज़ खर्च के साथ” obscures that the first run counted both the mistakenly included coins and their spending soon after creation. “लगभग तीन-चौथाई” is left dangling, and “अनिर्णायक” changes the result label.  
  Proposed fix: तीन महीने की अवधि शुरू होने के ठीक बाद बने कुछ सिक्के ऐसे गिने गए जैसे वे उसकी शुरुआत में पहले से मौजूद थे। बनने के कुछ ही समय बाद उनका खर्च होना भी गिन लिया गया। इससे खर्च की दर में गिरावट बड़ी दिखी और पुराने सिक्कों से समझाया गया हिस्सा भी अधिक साफ़ दिखा: लगभग तीन-चौथाई। जब हमने ठीक-ठीक गिना कि हर अवधि की शुरुआत में कौन-से सिक्के मौजूद थे, तो अनुमानित हिस्सा घटकर लगभग आधा रह गया और नतीजा तय नहीं हो सका।
- **F61** (major, segment 192): “खर्च-वेग सिक्कों की गति है” suggests speed instead of recorded coin movement. “भीतरी चालें” suggests maneuvers rather than intermediaries moving coins internally; that matters to the reason coin age is not holding time.  
  Proposed fix: उनके नतीजे इस पृष्ठ की दो सावधानियों का समर्थन करते हैं: खर्च-वेग सिक्कों की आवाजाही मापता है, आर्थिक हस्तांतरण नहीं; और सिक्के की उम्र यह नहीं बताती कि किसी ने बिटकॉइन कितने समय तक रखा। स्टॉक का बड़ा हिस्सा बिचौलियों के पास है, और उनके अपने खातों या वॉलेटों के बीच सिक्कों की आवाजाही से उम्र शून्य से शुरू हो सकती है या बनी रह सकती है, ऐसे कारणों से जिनका बचत से संबंध नहीं है।
- **F62** (critical, segment 195): “12 साल के निचले स्तर” does not clearly say it was the lowest level in 12 years. “हिलाए गए” also makes the outside measure sound like physical motion rather than recorded movement.  
  Proposed fix: “12 साल में अपने सबसे निचले स्तर पर पहुँच गया था” लिखें। माप का वर्णन: “उस माप में एक साल में आगे भेजे गए कुल बिटकॉइन की मात्रा को मौजूद कुल बिटकॉइन की मात्रा से भाग दिया जाता है।”
- **F63** (critical, segment 196): “नए सिक्के जल्दी खर्च होते हैं” drops the qualification “tend to.” Later, “पुराने सिक्के कम खर्च होते हैं” obscures that the preceding question is about frequency.  
  Proposed fix: “नए सिक्के आम तौर पर जल्दी खर्च होते हैं; पुराने सिक्के कम ही आगे भेजे जाते हैं।” बाद में “पुराने सिक्के कम बार खर्च होते हैं” लिखें।
- **F64** (critical, segment 197): “उन सिक्कों के दसवें हिस्से के मूल्य” can refer to the value of a tenth of the coins by count, rather than a tenth of their combined bitcoin amount. “खर्च होगा” turns the conditional annualized example into a future prediction.  
  Proposed fix: फिर हम मापते हैं कि उन सिक्कों में मौजूद कुल बिटकॉइन का कितना हिस्सा उन तीन महीनों में खर्च हुआ, और उसे सालाना दर में बदलते हैं। उदाहरण के लिए, अगर तिमाही में उनकी कुल बिटकॉइन राशि का दसवाँ हिस्सा खर्च होता है, तो सालाना दर 0.4 है। अगर यही रफ़्तार बनी रहती, तो एक साल में उनकी कुल बिटकॉइन राशि का 40% खर्च होता।
- **F65** (major, segment 198): “छोटे सिक्के” leaves the standalone heading sounding like a claim about ordinary coins rather than pieces of bitcoin.  
  Proposed fix: कम राशि वाले बिटकॉइन सिक्के पहले से अधिक बार खर्च होते हैं
- **F66** (critical, segment 199): “लगभग 60 खर्च थे” reads as a number of expenses, not a per-coin count rate.  
  Proposed fix: 2016–17 में हर 100 सिक्कों पर सालाना लगभग 60 बार सिक्के खर्च हुए, और 2023–25 में लगभग 47 बार (गिनती पर आधारित दरें 0.60 और 0.47, outputs/yearly.csv की वार्षिक “count_all” शृंखला के औसत)।
- **F67** (critical, segment 200): “एक अतिरिक्त खर्च” can be read as an extra expense. “0.01 से 1 BTC से कम” also leaves the middle class's inclusive lower bound unclear.  
  Proposed fix: यानी हर पाँच या छह सिक्कों पर साल में लगभग एक बार ज़्यादा किसी सिक्के का खर्च होना। […] 0.01 BTC या अधिक लेकिन 1 BTC से कम वाले सिक्के (-0.04, दायरा -0.13 से +0.04) और 1 BTC या अधिक वाले सिक्के (-0.07, दायरा -0.16 से +0.03) कोई ऐसा बदलाव नहीं दिखाते जिसे हम शून्य से अलग बता सकें।
- **F68** (critical, segment 201): “बाकी दो में से बड़े वाले से” points to the larger coin size rather than the higher estimated difference among the other two groups. “अपनी उम्र से अकेले अनुमानित से कम से कम साल में” makes the unit and benchmark hard to parse.  
  Proposed fix: छोटे सिक्कों का अंतर बाकी दोनों आकार-वर्गों के अनुमानित अंतरों में से बड़े अंतर से प्रति सिक्का प्रति वर्ष +0.22 बार अधिक था (दायरा +0.14 से +0.33)। […] जाँच की दूसरी शर्त यह थी कि सभी आकारों के सिक्के एक साथ, एक-एक करके गिनने पर, केवल उनकी उम्र से अनुमानित दर की तुलना में प्रति सिक्का प्रति वर्ष कम से कम 0.05 बार अधिक खर्च हों।
- **F69** (major, segment 201): “छोटे सिक्के अलग तरह से व्यवहार करते हैं” assigns behavior to coins instead of identifying what was observed: a different pattern in how often they were spent.  
  Proposed fix: इससे पता चलता है कि छोटे सिक्कों के खर्च होने का पैटर्न अलग है। इससे उसका कारण पता नहीं चलता।
- **F70** (critical, segment 203): “चार या अधिक साल पुराने सिक्के … बिटकॉइन का लगभग 21% थे” does not clearly distinguish the amount of bitcoin in those coins from their share of the coin count.  
  Proposed fix: इन्हीं सालों में सिक्के पुराने हुए: पहले से मौजूद सिक्कों में शामिल कुल बिटकॉइन की मात्रा का लगभग 21% हिस्सा 2016 में चार साल या उससे अधिक पुराने सिक्कों में था; 2025 में यह हिस्सा 39% था।
- **F71** (critical, segment 204): “सिक्के अब अधिक बिटकॉइन के हिस्से हैं” reverses the relationship: it is the coins that contain more bitcoin, not the coins that are parts of a greater number of bitcoin.  
  Proposed fix: चार साल या उससे अधिक समय से खर्च न हुए सिक्कों में अब अधिक बिटकॉइन है
- **F72** (critical, segment 206): “सिक्कों में सारे बिटकॉइन का हिस्सा” leaves the percentage's denominator unclear in standalone alt text. The denominator is all bitcoin, not just the bitcoin in these older coins.  
  Proposed fix: 2012 से 2026 का परतदार पट्टियों वाला चार्ट। कुल बिटकॉइन की मात्रा में चार साल या उससे अधिक समय से खर्च न हुए सिक्कों का हिस्सा 2016 में 21% से बढ़कर 2025 में 39% हो गया। आँकड़े सिक्कों के हैं, लोगों के नहीं।
- **F73** (critical, segment 214): “सिक्कों में सारे बिटकॉइन का हिस्सा” obscures that 21% and 39% are shares of all bitcoin by amount.  
  Proposed fix: 2012 से 2026 का परतदार पट्टियों वाला चार्ट। कुल बिटकॉइन की मात्रा में चार साल या उससे अधिक समय से खर्च न हुए सिक्कों का हिस्सा 2016 में 21% से बढ़कर 2025 में 39% हो गया। आँकड़े सिक्कों के हैं, लोगों के नहीं।
- **F74** (major, segment 232): “सिक्कों में रखे गए” suggests a person's act of storing bitcoin. The measure allocates the value of existing bitcoin across coins of different ages.  
  Proposed fix: पहले से मौजूद बिटकॉइन के कुल मूल्य में हर उम्र के सिक्कों का हिस्सा।
- **F75** (critical, segment 236): “उत्तर अनिर्णायक है” substitutes the label for “inconclusive” for the protocol's “unresolved” label.  
  Proposed fix: यह दायरा आधे से काफ़ी नीचे तक जाता है, इसलिए उत्तर <b>तय नहीं</b> है।
- **F76** (critical, segment 237): “यह भी अनिर्णायक है” uses the wrong outcome label. The 25% criterion is also better expressed as the cutoff chosen for a material fall, not as a general claim about what matters.  
  Proposed fix: अंतिम गणना से पहले, लेकिन मोटे अनुमान देखने के बाद, हमने 25% या अधिक की गिरावट को मायने रखने वाली गिरावट की श्रेणी में रखा था। दायरे में इससे बड़ी गिरावट से लेकर लगभग कोई गिरावट नहीं होने तक के मान हैं, इसलिए यह नतीजा भी <b>तय नहीं</b> है।
- **F77** (major, segment 239): The standalone chart title “सिक्कों का पुराना होना खर्च की गिरावट…” does not name Bitcoin and can read as a claim about ordinary coins and expenditures.  
  Proposed fix: बिटकॉइन सिक्कों का पुराना होना, खर्च हुई बिटकॉइन की मात्रा में गिरावट के 37% से 60% हिस्से को समझा सकता है
- **F78** (major, segment 240): “27 समूहनों में” is not clear Hindi for 27 ways of grouping the coins. The standalone chart text also leaves the type of coin and spending unidentified.  
  Proposed fix: बिटकॉइन सिक्कों को समूहों में बाँटने के 27 तरीकों में, खर्च हुई बिटकॉइन की मात्रा में गिरावट का वह हिस्सा जो सिक्कों के पुराने होने से समझ में आ सकता है
- **F79** (major, segment 241): “खर्च हुए बिटकॉइन की गिरावट” can sound like a fall in the value of the bitcoin already spent, rather than a fall in the amount moved. “पड़े रहने” leaves the measurable criterion implicit.  
  Proposed fix: खर्च हुई बिटकॉइन की मात्रा में गिरावट का वह हिस्सा, जो सिक्कों के ज़्यादा समय तक खर्च न होने से समझ में आ सकता है।
- **F80** (major, segment 247): “खर्च हुए बिटकॉइन की गिरावट” does not clearly identify the measured decline as a reduction in the amount spent. “पड़े रहने” leaves the measurable criterion implicit.  
  Proposed fix: खर्च हुई बिटकॉइन की मात्रा में गिरावट का वह हिस्सा, जो सिक्कों के ज़्यादा समय तक खर्च न होने से समझ में आ सकता है।
- **F81** (major, segment 253): “तीन न्यूनतम सिक्का-आकार, जो मुश्किल से अलग हैं” says the size cutoffs themselves barely differ. The point is that changing the minimum size makes little difference to the estimate.  
  Proposed fix: हर बिंदु एक गणना है: तीन अलग आधार अवधियों और तीन अलग न्यूनतम सिक्का-राशियों के संयोजन चलाए गए। न्यूनतम राशि बदलने से नतीजे में बहुत कम फ़र्क पड़ा।
- **F82** (major, segment 264): “पहले छह महीनों को साथ रखने” can be read as grouping calendar months. This is an age band for coins under six months old.  
  Proposed fix: छह महीने से कम उम्र के सिक्कों को एक समूह में रखने पर यह हिस्सा 47% से 51% है।
- **F83** (major, segment 266): “पुराने सिक्के” leaves the standalone heading unidentified as Bitcoin and can read as ordinary coin expenditure.  
  Proposed fix: पुराने बिटकॉइन सिक्कों में से पहले की तुलना में ज़्यादा बिटकॉइन खर्च होता है
- **F84** (critical, segment 267): “चार से आठ साल पुराने सिक्कों का … उनके बिटकॉइन का” obscures the denominator of the yearly percentages. They are shares of the bitcoin amount in that age group, not shares of the coin count.  
  Proposed fix: चार से आठ साल पुराने सिक्कों में मौजूद बिटकॉइन की मात्रा का 2013–16 में सालाना लगभग 2% और 2022–25 में सालाना लगभग 22% खर्च हुआ (ये अवधियाँ परीक्षण में इस्तेमाल हुई अवधियों से थोड़ी अलग हैं)।
- **F85** (major, segment 269): “सिक्के … इंतज़ार में थे” attributes waiting to the coins and obscures the measured criterion: they had not been spent for four to eight years.  
  Proposed fix: चार से आठ साल से खर्च न हुए बिटकॉइन सिक्कों की कुल राशि में से एक साल में खर्च हुआ हिस्सा
- **F86** (major, segment 296): “उनके रखे गए मूल्य” reads as a value someone held or set aside. The denominator is the value contained in the coins of that age.  
  Proposed fix: हर उम्र-वर्ग में सालाना खर्च हुए बिटकॉइन के मूल्य को उस वर्ग के सिक्कों में शामिल कुल बिटकॉइन के मूल्य से भाग दिया गया है।
- **F87** (critical, segment 299): “2018 के बाद हर साल” excludes 2018. The bold chart title also leaves “छोटे सिक्के” unqualified and “अधिक खर्च” ambiguous between a higher amount and more frequent spending.  
  Proposed fix: शीर्षक: <b>दो साल पुराने कम राशि वाले बिटकॉइन सिक्के अब 2013–16 की तुलना में अधिक बार खर्च होते हैं।</b> बाद में: “वह 2014, 2015 और 2017 में शून्य से नीचे है, और 2018 से हर साल शून्य से ऊपर है (2025 में +0.21)।”
- **F88** (major, segment 300): “वह जो पुराने सिक्के बनाते” sounds as though old coins produce something. It does not state that the dashed line is a counterfactual rate based on the age mix and unchanged rates at each age.  
  Proposed fix: टूटी हुई धूसर रेखा पहली तुलना दिखाती है, जिसमें सिर्फ़ सिक्कों की उम्र का मिश्रण बदलता है: अगर हर उम्र के सिक्के 2013–16 जितनी ही बार खर्च हुए होते, तो दर यह होती।
- **F89** (major, segment 303): “बिना किसी के चुने” can mean that nobody chose the coins. “पुराने सिक्के नए दिखने” can suggest the coins look like newly issued bitcoin rather than looking younger in the age measurement.  
  Proposed fix: खर्च की दर में गिरावट की बात करें, तो खोए हुए सिक्के बिना किसी के ऐसा तय किए समय के साथ पुराने होते जाते हैं। जब बिटकॉइन रखने वाली कोई बड़ी संस्था अपने ही सिक्के आगे भेजती है, तो पुराने सिक्के रिकॉर्ड में कम उम्र के दिखते हैं।
- **F90** (major, segment 306): “लोग अधिक बचा रहे हैं या रोक रहे हैं” can suggest deliberate withholding rather than saving or keeping more bitcoin. “बिटकॉइन के कितनी बार हिलने से” also obscures the distinction between observed movement and an inference about holding habits.  
  Proposed fix: जब कम बिटकॉइन आगे भेजा जाता है, तो अक्सर इसका मतलब यह निकाला जाता है कि लोग ज़्यादा बचत कर रहे हैं या ज़्यादा बिटकॉइन अपने पास रख रहे हैं। […] बिटकॉइन कितनी बार आगे भेजा जाता है, इसके आधार पर उसे रखने की आदतों के बारे में कोई दावा करने से पहले पुराने सिक्कों के असर को ध्यान में रखना ज़रूरी है।
- **F91** (critical, segment 307): “पहले से कम” weakens “less than ever” to a comparison with an unspecified earlier time.  
  Proposed fix: जब आप पढ़ें कि बिटकॉइन पहले के किसी भी समय से कम आगे भेजा जा रहा है, तो पूछिए कि कहीं सिक्के बस पुराने तो नहीं हो गए।
- **F92** (major, segment 308): “गति में मंदी” can refer to the speed of individual transfers rather than a reduction in movement. “वॉलेटों के बीच की चाल” obscures the concrete example of a move that counts without changing ownership.  
  Proposed fix: व्यापक बात किसी भी तरह के पैसे पर लागू होती है: उसकी आवाजाही में कमी का मतलब निकालते समय सावधानी रखनी चाहिए। […] किसी सिक्के के खर्च होने का मतलब हमेशा यह नहीं कि पैसे का मालिक बदल गया: एक ही मालिक के अपने वॉलेटों के बीच सिक्के भेजना भी खर्च में गिना जाता है।
- **F93** (critical, segment 310): “धारक अपने सिक्कों पर बैठे हैं” is a literal rendering of an idiom about holding. “एक अनिर्णायक आधे” then makes the fraction itself sound inconclusive, rather than saying that the estimate fell to about half and the result remained unresolved.  
  Proposed fix: हमने इस सवाल से शुरुआत की कि क्या बिटकॉइन की कम आवाजाही से पता चलता है कि धारक अपने सिक्के अपने पास ही रख रहे हैं। पहली गणना में लगा कि गिरावट का ज़्यादातर हिस्सा सिक्कों के पुराने होने से आया। हर अवधि की शुरुआत में मौजूद सिक्कों को ठीक-ठीक गिनने पर अनुमान घटकर लगभग आधा रह गया, और नतीजा तय नहीं हो सका। सुधार के बाद भी छोटे सिक्कों का नतीजा कायम रहा।
- **F94** (major, segment 320): “डेटा ब्लॉकचेन से पढ़ा गया” drops “on” and no longer identifies the displayed value as a date.  
  Proposed fix: ब्लॉकचेन से डेटा पढ़ने की तारीख़
- **F95** (major, segment 331): “एक लोडर-सुधारित सहयोगी … अपने आउटपुट के साथ” sounds like a collaborator rather than a separate version of the data with its run output.  
  Proposed fix: सुधारे गए लोडर से तैयार अलग डेटा (2009 में हुए खर्च घटाए गए; संस्करण 2.1) और उस डेटा पर चलाई गई गणना के नतीजे
- **F96** (major, segment 333): “लोडर-सुधारित सहयोगी पर” does not identify the second input to the script as data.  
  Proposed fix: यह फ़्रीज़ किए गए परीक्षण को प्रकाशित कुल आँकड़ों पर, सुधारे गए लोडर से तैयार अलग डेटा पर और पहली गणना के डेटा पर चलाता है, और हर गणना के आउटपुट का मिलान उसके प्रकाशित आउटपुट से करता है।
- **F97** (major, segment 348): “केवल संकरे रूप में” does not make clear that the reviewer required narrower scope. “17 निष्कर्ष” can be mistaken for 17 research findings rather than 17 points raised in review.  
  Proposed fix: पूरा (13 दिसंबर 2026): “केवल अधिक सीमित रूप में”, 17 समीक्षा-बिंदु; उत्तर प्रकाशित
- **F98** (critical, segment 350): “H1, H2 अनिर्णायक” substitutes a different result label for “H1, H2 unresolved.”  
  Proposed fix: पूरा (13 दिसंबर 2026): H1, H2 तय नहीं; H3 समर्थित
- **F99** (major, segment 352): “9 और 6 निष्कर्ष” makes the counts sound like study findings, not points raised by the two reviews.  
  Proposed fix: पूरा (13 दिसंबर 2026): दोनों ने 2009 की लोडर त्रुटि पाई; क्रमशः 9 और 6 समीक्षा-बिंदु; उत्तर प्रकाशित; संस्करण 2.1 में सुधारा गया
- **F100** (critical, segment 354): “अगर यह कुछ ठोस बदलता है” substitutes a concrete change for a material change as the trigger for a new version.  
  Proposed fix: अभी नहीं किया गया है। अगर इस मिलान से कोई अहम बदलाव सामने आता है, तो नया संस्करण जारी होगा।
- **F101** (major, segment 360): “मूल्य खर्च-वेग” does not clearly identify the measure as a spending rate based on value, as distinct from the count rate in the next label.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">पहले से मौजूद स्टॉक की मूल्य-आधारित खर्च दर</a> <span class="muted">(संस्करण 1)</span>
- **F102** (major, segment 361): “गिनती खर्च-वेग” does not clearly identify the measure as based on the number of outputs spent, not the bitcoin amount.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">पहले से मौजूद स्टॉक में खर्च हुए आउटपुट की गिनती पर आधारित दर</a> <span class="muted">(संस्करण 1)</span>

## Could not verify

- Segment 135: The English wording appears to place bin-start dating after exact quarter-start dating, but the surrounding English assigns 0.74 to the bin-start proxy and 0.54 to the exact quarter-start correction. The Hindi follows the local sentence; the source needs to clarify the direction before that clause is changed.
- Segments 270, 278 and 286: The English “jumps by ten” does not specify whether adjacent gridlines differ by a factor of ten or by a fixed increment. The Hindi explicitly says tenfold (“दस गुना”). The rendered axis is needed to verify that choice.
- Segments 182 and 234: The destination titles for “What survives the alternatives” and “Older coins explain part of the slowdown” are not supplied under those names, so I could not verify how the Hindi references should match the displayed titles.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. The changed segments need corrections to the time comparison, several chart measures, and the wording of the statistical checks before publication as a labelled translation.

- **F103** (major, segment 2): “पुराने सिक्के बताते हैं” makes older coins sound like evidence that tells us why, rather than a possible explanation. “मौजूद बिटकॉइन” also drops the distinction that this was bitcoin that already existed.  
  Proposed fix: क्या बिटकॉइन के पुराने सिक्कों से यह समझा जा सकता है कि पहले से मौजूद बिटकॉइन की कम मात्रा क्यों खर्च होती है? यह तय नहीं है: 2023–25 में बिटकॉइन के छोटे सिक्के उतनी ही उम्र के सिक्कों की तुलना में अधिक बार खर्च हुए, जितनी बार वे 2013–16 में खर्च होते थे।
- **F104** (critical, segment 13): “लगभग 100 तक” loses the direction of “nearly 100,” which is below 100, and can read as an upper limit rather than the observed rate. “जिसमें कुछ” does not clearly identify the bitcoin, rather than the spending, as what was spent repeatedly.  
  Proposed fix: पहले से मौजूद हर 100 बिटकॉइन पर सालाना खर्च 2016–17 में 100 से थोड़ा कम और 2023–25 में लगभग 63 था (बिटकॉइन की कुछ मात्रा एक से अधिक बार खर्च हुई)।
- **F105** (critical, segment 23): “जो कभी उसी उम्र के थे” attaches “once” to the coins’ age. The English compares how often like-aged coins were spent in the past.  
  Proposed fix: उतनी ही उम्र के सिक्के पहले जितनी बार खर्च होते थे, बिटकॉइन के छोटे सिक्के उससे अधिक बार खर्च हुए
- **F106** (major, segment 24): “हर रेखा सिक्के का एक आकार दिखाती है” can read as saying the line depicts the size or shape of an individual coin. Each line represents a group defined by the amount of bitcoin in its coins.  
  Proposed fix: हर रेखा बिटकॉइन की मात्रा के हिसाब से सिक्कों का एक समूह दिखाती है
- **F107** (major, segment 25): “रेखा चार्ट, 2014 से 2026, कि” leaves the chart description without a clear predicate. “सिक्के … शून्य से ऊपर हैं” then leaves the reader to infer that zero and +0.18 refer to a difference in annual spending frequency per coin, not to the coins or their amounts.  
  Proposed fix: 2014 से 2026 का रेखा चार्ट। यह बिटकॉइन की मात्रा के हिसाब से सिक्कों के हर समूह के लिए दिखाता है कि 2013–16 में उतनी ही उम्र के सिक्कों की तुलना में प्रति सिक्का साल में कितनी अधिक बार खर्च हुआ। 0.01 बिटकॉइन से कम मात्रा वाले सिक्कों के लिए यह अंतर 2018 से शून्य से ऊपर था और 2023–25 में प्रति सिक्का सालाना लगभग +0.18 था। बड़े सिक्कों के लिए अंतर 2017 में सबसे अधिक था और 2022 से शून्य के करीब या उससे नीचे था।
- **F108** (major, segment 30): “रेखा चार्ट, 2014 से 2026, कि” leaves the chart description without a clear predicate. “सिक्के … शून्य से ऊपर हैं” then leaves the reader to infer that zero and +0.18 refer to a difference in annual spending frequency per coin, not to the coins or their amounts.  
  Proposed fix: 2014 से 2026 का रेखा चार्ट। यह बिटकॉइन की मात्रा के हिसाब से सिक्कों के हर समूह के लिए दिखाता है कि 2013–16 में उतनी ही उम्र के सिक्कों की तुलना में प्रति सिक्का साल में कितनी अधिक बार खर्च हुआ। 0.01 बिटकॉइन से कम मात्रा वाले सिक्कों के लिए यह अंतर 2018 से शून्य से ऊपर था और 2023–25 में प्रति सिक्का सालाना लगभग +0.18 था। बड़े सिक्कों के लिए अंतर 2017 में सबसे अधिक था और 2022 से शून्य के करीब या उससे नीचे था।
- **F109** (major, segment 49): In standalone alt text, “गिरता हुआ” is attached to the chart rather than the spending rate, and “इसका कुछ हिस्सा” can point to the last spending figure rather than the decline. “जिसमें कुछ” also leaves unclear what was spent more than once.  
  Proposed fix: 2012 से 2026 का रेखा चार्ट, जिसमें सालाना खर्च की दर घटती दिखती है। पहले से मौजूद हर 100 बिटकॉइन पर सालाना खर्च 2016–17 में लगभग 99 और 2023–25 में लगभग 63 था (बिटकॉइन की कुछ मात्रा एक से अधिक बार खर्च हुई)। पुराने सिक्के इस गिरावट के कुछ हिस्से की व्याख्या कर सकते हैं।
- **F110** (major, segment 54): In standalone alt text, “गिरता हुआ” is attached to the chart rather than the spending rate, and “इसका कुछ हिस्सा” can point to the last spending figure rather than the decline. “जिसमें कुछ” also leaves unclear what was spent more than once.  
  Proposed fix: 2012 से 2026 का रेखा चार्ट, जिसमें सालाना खर्च की दर घटती दिखती है। पहले से मौजूद हर 100 बिटकॉइन पर सालाना खर्च 2016–17 में लगभग 99 और 2023–25 में लगभग 63 था (बिटकॉइन की कुछ मात्रा एक से अधिक बार खर्च हुई)। पुराने सिक्के इस गिरावट के कुछ हिस्से की व्याख्या कर सकते हैं।
- **F111** (major, segment 113): “हम पते कभी नहीं बेचते” can be read as a promise about postal addresses, not the email addresses collected for the newsletter.  
  Proposed fix: हम ईमेल पते कभी नहीं बेचते।
- **F112** (major, segment 124): “चलता-ब्लॉक” obscures the name of the resampling method, “2 के ब्लॉक” does not specify that the unit is quarters, and “खिड़की … निकालता है” sounds like the code produces a time window rather than drawing samples for it. “बाहरी समीक्षा निष्कर्ष 3” also blurs a reviewer’s point with a research finding.  
  Proposed fix: <b>अंतरालों को कैसे पढ़ें:</b> तिमाहियों पर सर्कुलर मूविंग-ब्लॉक बूटस्ट्रैप (हर ब्लॉक में 2 तिमाहियाँ), 2,000 पुनर्नमूने, पर्सेंटाइल अंतराल। मुख्य कोड उसी रैंडम सीड वाले लूप में 2020–22 की समय-खिड़की के लिए भी नमूने लेता है (बाहरी समीक्षा की टिप्पणी 3); केवल तीन निर्दिष्ट समय-खिड़कियों के लिए नमूने लेने वाली जाँच में v1 के अंतराल 0.01 से कम बदले। शुरुआती समय-खिड़की में हर ड्रॉ में दो तिमाहियों वाले केवल चार ब्लॉक मिलते हैं, और आधार तथा शुरुआती समय-खिड़कियों में 2016 शामिल है।
- **F113** (critical, segment 124): “डेटा हर आउटपुट है” does not clearly state the coverage distinction: the intervals show dependence on particular quarters, but the underlying data include every output.  
  Proposed fix: ये अंतराल दिखाते हैं कि नतीजे कुछ खास तिमाहियों पर निर्भर हैं; डेटा में हर आउटपुट शामिल है।
- **F114** (critical, segment 124): “0.042 है, जो तय नहीं पढ़ी जाती” does not convey that using four-quarter blocks would leave the result unresolved. “फ़्रीज़ किए गए दो-तिमाही ब्लॉक” also makes it sound as though the blocks themselves were frozen, rather than the rule selecting their length.  
  Proposed fix: H3 ब्लॉक की लंबाई पर निर्भर है: शर्त (a) की निचली सीमा एक-तिमाही ब्लॉक के साथ 0.063, फ़्रीज़ किए गए नियम के दो-तिमाही ब्लॉक के साथ 0.052 और चार-तिमाही ब्लॉक के साथ 0.042 है। चार-तिमाही ब्लॉक लेने पर नतीजा तय नहीं होता। शर्त (b) की निचली सीमा 0.135 और 0.140 के बीच रहती है।
- **F115** (critical, segment 132): “आउटपुट उसके मूल्य में … 21% … थे” does not clearly say that 21% and 39% are shares of the stock’s value contained in those outputs, rather than shares of the outputs themselves.  
  Proposed fix: <span class="fmeta"><a href="#finding-F2">निष्कर्ष 2</a> · अवलोकन · <b>समर्थित</b></span><br>पहले से मौजूद स्टॉक का मूल्य-भारित खर्च-वेग 2016–17 में औसतन लगभग 0.99 प्रति वर्ष और 2023–25 में 0.63 रहा; उस स्टॉक के मूल्य का 21% 2016 में और 39% 2025 में चार या अधिक साल पुराने आउटपुट में था (2009 में खर्च हुए सिक्कों को हटाने पर क्रमशः 19% और 37%)।
- **F116** (major, segment 145): “आधार हेज़र्ड और मिश्रण … स्टॉक और खर्च को जोड़ते हैं” makes the parameters the agents and can imply adding stock to spending. The stock and spending data are each pooled across the base quarters to calculate the parameters.  
  Proposed fix: <b>संदर्भ पैरामीटर:</b> आधार हेज़र्ड और मिश्रण निकालने के लिए आधार की सभी तिमाहियों के स्टॉक के आँकड़े एक साथ लिए जाते हैं और खर्च के आँकड़े अलग से एक साथ लिए जाते हैं।
- **F117** (major, segment 201): “बाकी दो में से बड़े वाले” reads as the larger coin-size group. The English “the larger of the other two” is ambiguous in isolation: it could mean the group with the higher measured rate. The distinction affects what +0.22 is compared with.  
  Proposed fix: Name the comparator explicitly after checking the result table. If it is the higher measured rate, use “छोटे सिक्कों की सालाना दर बाकी दो आकार-वर्गों की दरों में से अधिक वाली दर से +0.22 अधिक थी, दायरा +0.14 से +0.33।” If it is the largest size group, use “छोटे सिक्कों की सालाना दर सबसे बड़े आकार-वर्ग की दर से +0.22 अधिक थी, दायरा +0.14 से +0.33।”
- **F118** (critical, segment 201): “अपनी उम्र से अकेले अनुमानित से कम से कम साल में 0.05 अधिक बार” obscures both the age-only baseline and the minimum annual excess. “चार तिमाहियों की गणनाओं” can also mean calculations for four separate quarters rather than resampling runs of four consecutive quarters.  
  Proposed fix: जाँच में यह भी ज़रूरी था कि सभी आकारों के सिक्कों को एक साथ, एक-एक करके गिनने पर, प्रति सिक्का सालाना खर्च होने की दर केवल उम्र के आधार पर अनुमानित दर से कम से कम 0.05 अधिक हो। यह शर्त मुश्किल से पूरी हुई: इस दर-अंतर के दायरे की निचली सीमा 0.052 थी। अगर दायरा निकालने के लिए हम लगातार दो तिमाहियों के समूहों की जगह लगातार चार तिमाहियों के समूह लेते, तो निचली सीमा 0.042 होती और नतीजा तय नहीं होता।
- **F119** (major, segment 201): “उन्हें हिलाना” suggests physically moving or shaking coins, not moving bitcoin on the chain. “ये डेटा इन्हें अलग नहीं कर सकते” also obscures the limitation: the data do not let the authors distinguish among the hypotheses.  
  Proposed fix: हो सकता है कि शुल्क की वजह से अलग-अलग समय पर इन सिक्कों को चेन पर आगे भेजना सस्ता या महँगा पड़ता हो। या हो सकता है अब अलग तरह के छोटे सिक्के बन रहे हों। इन आँकड़ों से हम इन संभावनाओं के बीच फ़र्क नहीं कर सकते।
- **F120** (critical, segment 203): “उन सभी सिक्कों के कुल मूल्य” can be read as their market value. The 0.99 and 0.63 ratios compare quantities of bitcoin, not monetary valuations.  
  Proposed fix: बिटकॉइन की मात्रा के हिसाब से देखें, तो 2016–17 में पहले से मौजूद सिक्कों से हर साल लगभग उतना बिटकॉइन खर्च हुआ जितना उन सभी सिक्कों में कुल मिलाकर था (0.99 गुना)। 2023–25 में यह मात्रा उस कुल के तीन-पाँचवें हिस्से से कुछ अधिक थी (0.63 गुना)।
- **F121** (major, segment 239): “खर्च हुए बिटकॉइन की गिरावट” can read as a fall in bitcoin’s price or value. The title concerns a fall in the amount of bitcoin spent.  
  Proposed fix: बिटकॉइन के सिक्कों का पुराना होना खर्च हुए बिटकॉइन की मात्रा में आई गिरावट के 37% से 60% हिस्से की व्याख्या कर सकता है
- **F122** (major, segment 240): “खर्च हुए बिटकॉइन की गिरावट” leaves the declining quantity unclear, and “उम्र के तीन समूहनों में” can be read as three age groups rather than three ways of grouping by age.  
  Proposed fix: सिक्कों को उम्र के हिसाब से बाँटने के तीन तरीकों में, खर्च हुए बिटकॉइन की मात्रा में आई गिरावट का वह हिस्सा जिसकी व्याख्या पुराने सिक्कों से हो सकती है
- **F123** (major, segment 241): “खर्च हुए बिटकॉइन की गिरावट” does not make clear in standalone alt text that the percentages refer to a drop in the amount spent, not to a drop in bitcoin’s value.  
  Proposed fix: बिंदु चार्ट: सिक्कों को उम्र के अनुसार समूहों में बाँटने के तीन तरीके, हर तरीके के लिए नौ गणनाएँ। हर बिंदु 37% और 60% के बीच है। यह खर्च हुए बिटकॉइन की मात्रा में आई गिरावट का वह हिस्सा है जिसकी व्याख्या सिक्कों के अधिक समय तक बिना खर्च हुए रहने से हो सकती है।
- **F124** (major, segment 247): “खर्च हुए बिटकॉइन की गिरावट” does not make clear in standalone alt text that the percentages refer to a drop in the amount spent, not to a drop in bitcoin’s value.  
  Proposed fix: बिंदु चार्ट: सिक्कों को उम्र के अनुसार समूहों में बाँटने के तीन तरीके, हर तरीके के लिए नौ गणनाएँ। हर बिंदु 37% और 60% के बीच है। यह खर्च हुए बिटकॉइन की मात्रा में आई गिरावट का वह हिस्सा है जिसकी व्याख्या सिक्कों के अधिक समय तक बिना खर्च हुए रहने से हो सकती है।
- **F125** (critical, segment 299): “जो कभी उसी उम्र के थे” makes the earlier period a statement about when the comparison coins were that age, not about how often like-aged coins used to be spent. “हर रेखा एक सिक्का-आकार है” also obscures that each line represents a group of coins.  
  Proposed fix: <b>उतनी ही उम्र के सिक्के पहले जितनी बार खर्च होते थे, बिटकॉइन के छोटे सिक्के उससे अधिक बार खर्च हुए।</b> हर रेखा बिटकॉइन की मात्रा के हिसाब से सिक्कों का एक समूह दिखाती है।
- **F126** (critical, segment 300): “अकेले पुराने सिक्के … समझाते” leaves the condition implicit in the headline calculation, while “वह जो पुराने सिक्के बनाते” sounds as if older coins would create something. The dashed line shows a counterfactual spending rate with age-specific spending held at the earlier rates.  
  Proposed fix: अगर केवल सिक्कों की उम्र बदली होती, तो उसी से गिरावट का लगभग आधा हिस्सा समझ में आता (दायरा 39% से 96%)। नारंगी रेखा असल दर दिखाती है। टूटी हुई ग्रे रेखा पहली तुलना दिखाती है: अगर हर उम्र के सिक्के 2013–16 में जितनी बार खर्च होते थे, उतनी ही बार खर्च होते रहते, तो केवल सिक्कों के पुराने होने पर खर्च की दर क्या होती। हल्की ग्रे रेखा दूसरी तुलना दिखाती है: अलग-अलग उम्र के सिक्कों का अनुपात 2013–16 जैसा रखा गया, लेकिन हर उम्र के सिक्कों के खर्च होने की दर बदलने दी गई।

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Hindi rendering of the cited title drops the study period and changes the comparison, and the surrounding text obscures the distinction between how much coins move and how often they are spent at a given age.

- **F127** (critical, segment 101): The bracketed Hindi title omits «2014–25». It also adds «छोटे सिक्कों से» and renders «were spent more» as «ज़्यादा बार खर्च हुए», making the comparison explicitly about frequency and against small coins when the English title specifies neither.  
  Proposed fix: [2014–25 में बड़े बिटकॉइन सिक्के ज़्यादा खर्च हुए, लेकिन हाल के वर्षों में यह अंतर कम रहा]
- **F128** (major, segment 101): «हर सिक्का-आकार कितना हिलता है» makes the size itself move, rather than describing how much the coins of each size move. «हर उम्र पर खर्च» can also read as expenditure at each age rather than as coins being spent at that age.  
  Proposed fix: वह अध्ययन मापता है कि हर आकार के सिक्कों की कितनी आवाजाही होती है। यह अध्ययन पहले से मौजूद सिक्कों की उम्र और हर उम्र में सिक्कों के खर्च होने को अलग-अलग देखता है। इसमें पाया गया कि समान उम्र में छोटे सिक्के अधिक बार खर्च हुए।
- **F129** (major, segment 105): «सबसे छोटे सिक्का-आकारों के हिलने» makes the sizes themselves move rather than the coins in those size groups. «अपनी उम्र के अनुमान से» reads as an estimate of the coins’ age; the English instead uses their age to predict how often they would be spent.  
  Proposed fix: क्या 2022 के बाद सबसे छोटे आकार के बिटकॉइन सिक्कों की आवाजाही में हुई बढ़ोतरी और छोटे सिक्कों का उनकी उम्र के आधार पर लगाए गए अनुमान से अधिक बार खर्च होना एक ही बदलाव है?
- **F130** (critical, segment 105): The bracketed Hindi title omits «2014–25». It also adds «छोटे सिक्कों से» and turns «were spent more» into the explicit frequency claim «ज़्यादा बार खर्च हुए».  
  Proposed fix: [2014–25 में बड़े बिटकॉइन सिक्के ज़्यादा खर्च हुए, लेकिन हाल के वर्षों में यह अंतर कम रहा]
