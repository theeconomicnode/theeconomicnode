# Translation review: /hi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `91105e02707a8bea5d2120ec1c821a3d6777e2c5d282f43e41406aa351ec6368`; 37235 tokens in, 14919 out; about $0.11.

## Verdict

Only after the fixes below. The Hindi needs to distinguish convergence in spending rates from convergence in coin sizes, preserve the limits of the 2026 check, and state the fitted ratios and test criteria unambiguously.

## Findings

- **F1** (major, segment 2): “आकार बताता है” blurs prediction with determination, and “कहीं तेज़ घूमे” can describe speed of movement rather than a much higher turnover rate.  
  Proposed fix: क्या बिटकॉइन कॉइन के आकार से उसके खर्च होने की आवृत्ति का अनुमान लगाया जा सकता है? 2014–2025 में बड़े कॉइन की टर्नओवर दर कहीं अधिक थी, लेकिन यह अंतर लगभग 54 गुना से घटकर 2023–25 में 6.5 गुना रह गया।
- **F2** (critical, segment 8): “तेज़ी से घटा है” describes how quickly the gap narrowed. The finding is that it narrowed by a large amount relative to 2014–19.  
  Proposed fix: लेकिन 2014–19 के बाद से यह अंतर बहुत घट गया है।
- **F3** (critical, segment 11): “लगभग 39 गुना अधिक बार” allows an additive reading. The reported multiple is the ratio of the two spending rates, not the excess over the smaller rate.  
  Proposed fix: रखी गई राशि के अनुपात में, 2014–2025 में 100 BTC या उससे बड़े कॉइन में रखे बिटकॉइन की खर्च दर 1,000–10,000 sats के कॉइन में रखे बिटकॉइन की खर्च दर की लगभग 39 गुनी थी।
- **F4** (critical, segment 12): “आठों आकारों के बीच एक रेखा” does not make clear that one line is fitted to all eight bands. The resulting 54-fold ratio can be mistaken for a direct comparison of the two end bands.  
  Proposed fix: आठों आकार-वर्गों पर एक ही रेखा फ़िट करने पर, 2014–19 में सबसे बड़े कॉइन में रखे बिटकॉइन की अनुमानित खर्च दर सबसे छोटे कॉइन में रखे बिटकॉइन की दर की लगभग 54 गुनी थी।
- **F5** (critical, segment 17): “प्रत्यक्ष नियम” presents the rule as directly established rather than apparent. The distinction matters because the size relationship is not invariant.  
  Proposed fix: पहली नज़र में दिखने वाला नियम: बड़े कॉइन अधिक बार खर्च होते हैं
- **F6** (critical, segment 19): “भाग उस वर्ग में औसत दिन रखा बिटकॉइन” does not clearly identify the denominator as the band’s average daily holdings during the year.  
  Proposed fix: इसके लिए किसी आकार-वर्ग से एक साल में खर्च हुए बिटकॉइन की राशि को उसी साल उस वर्ग में रखे गए बिटकॉइन की औसत दैनिक राशि से भाग देते हैं।
- **F7** (critical, segment 20): “आठों वर्ग आकार के क्रम में बैठे” leaves unclear what was ranked, and “सबसे बड़ा वर्ग … 39 गुना अधिक बार खर्च हुआ” makes the class itself the thing spent and obscures the rate ratio.  
  Proposed fix: पूरी अवधि में आठों वर्गों की खर्च दर आकार के क्रम में बढ़ी: सबसे बड़े वर्ग की दर सबसे छोटे वर्ग की दर की लगभग 39 गुनी थी।
- **F8** (major, segment 22): “एक-कॉइन भेजों” can be read as payments that send one coin. The restriction is to simple transactions that use one coin as an input.  
  Proposed fix: 2023–25 में, केवल उन सबसे सरल लेनदेन को देखने पर जिनमें एक ही कॉइन इनपुट था, छोटे कॉइन खर्च के समय बड़े कॉइन से अधिक पुराने नहीं रहे।
- **F9** (critical, segment 23): “अंतर बंद हुआ” says the gap disappeared. The article reports a substantially smaller gap, not its elimination.  
  Proposed fix: साल दर साल: बीच के आकारों की खर्च दर घटी, अंतर कम हुआ
- **F10** (major, segment 24): “गहरे खाने तेज़ हैं” attributes speed to the cells instead of saying what their shade encodes.  
  Proposed fix: गहरे खाने अधिक खर्च दर दिखाते हैं
- **F11** (major, segment 25): “गहरे खाने तेज़ हैं” does not identify the encoded rate, and “100+ BTC 2022 में 106.8 पर चरम पर था” can make the values sound like BTC amounts rather than annual turnover for the 100+ BTC band.  
  Proposed fix: Use “गहरे खाने अधिक टर्नओवर दिखाते हैं।” and “100+ BTC वाले वर्ग का सालाना टर्नओवर 2022 में 106.8 पर पहुँचा, जो उसका सबसे ऊँचा स्तर था; 2023 से यह 12.7 से 19.1 के बीच रहा है।”
- **F12** (major, segment 37): “गहरे खाने तेज़ हैं” does not identify the encoded rate, and “100+ BTC 2022 में 106.8 पर चरम पर था” can make the values sound like BTC amounts rather than annual turnover for the 100+ BTC band.  
  Proposed fix: Use “गहरे खाने अधिक टर्नओवर दिखाते हैं।” and “100+ BTC वाले वर्ग का सालाना टर्नओवर 2022 में 106.8 पर पहुँचा, जो उसका सबसे ऊँचा स्तर था; 2023 से यह 12.7 से 19.1 के बीच रहा है।”
- **F13** (major, segment 49): “मोटे तौर पर उतने ही गुना तेज़ी” does not clearly say that each step darker represents approximately the same multiplicative increase over the preceding shade.  
  Proposed fix: रंग एक स्तर गहरा होने पर खर्च दर पिछले स्तर की तुलना में लगभग उसी गुणक से बढ़ती है।
- **F14** (critical, segment 53): “तेज़ी से” shifts the emphasis to speed; “2023–25 कहीं छोटा है” can refer to the period’s length; and “सबसे ऊँची और सबसे नीची अवधि के बीच का अंतर” fails to say what the 6–11 multiple compares. It compares the largest and smallest period estimates of the size gap.  
  Proposed fix: बारह सालों को तीन अवधियों में बाँटने पर आख़िरी अवधि में आकार-वर्गों की खर्च दरों का अंतर बहुत घट जाता है। […] पहली दो अवधियों का क्रम पलट जाता है, लेकिन दोनों तरीक़ों में 2023–25 का अंतर कहीं कम है। कुछ महीनों से इन आँकड़ों में होने वाले बदलाव को ध्यान में रखने पर भी, आकार-वर्गों के अंतर का सबसे बड़ा अवधि-वार अनुमान सबसे छोटे अनुमान का लगभग 6 से 11 गुना रहता है।
- **F15** (major, segment 74): “उस आकार में बहुत बदलाव” and “आकार … पास-पास हैं” suggest that the coin sizes themselves changed or converged. “हर कदम गुणा करता है” does not explain the scale.  
  Proposed fix: दूर-दूर के बिंदु बताते हैं कि उस आकार-वर्ग की खर्च दर में बड़ा बदलाव आया। पैमाने पर मान जोड़ के बजाय गुणक के हिसाब से बढ़ते हैं: 1, 3, 10, 30, 100। 2023–25 (गहरे बिंदु) में अलग-अलग आकार-वर्गों की खर्च दरें पहले की तुलना में कहीं अधिक करीब हैं।
- **F16** (critical, segment 78): “बनने के तुरंत बाद” is stronger than “soon after they were created.” Also, “जिसका वर्णन … एक्सचेंज और कस्टोडियन के वॉलेट में करते हैं” makes the wallets sound like the location of the description, not of the hypothetical internal movement.  
  Proposed fix: “बहुत बड़े कॉइन का बनने के कुछ ही समय बाद खर्च हो जाना इसका एक बड़ा हिस्सा था।” Use “बहुत बड़े कॉइन की तेज़ आवाजाही एक्सचेंजों और कस्टोडियनों के अपने वॉलेटों के बीच होने वाली उस आंतरिक आवाजाही जैसी हो सकती है, जिसका वर्णन <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> और अन्य ने किया है।”
- **F17** (major, segment 79): “तुरंत” implies immediate re-spending, whereas “quick” means it happened after a short interval.  
  Proposed fix: सबसे बड़े कॉइन: जल्द दोबारा खर्च होने की गतिविधि में उछाल
- **F18** (critical, segment 93): “इन कॉइन ने आधे से अधिक खर्च किया” treats the coins as spenders and fails to state the denominator. The conclusion contrasts their share of the BTC spent from the 100+ BTC band with their unestablished contribution to that band’s spending rate.  
  Proposed fix: इसलिए उस अवधि में 100 BTC या उससे बड़े कॉइन से खर्च हुए कुल बिटकॉइन का आधे से अधिक हिस्सा इन कॉइन से आया। लेकिन डेटा से यह स्थापित नहीं होता कि उस वर्ग की खर्च दर में इनका योगदान कम से कम आधा था।
- **F19** (critical, segment 95): “कॉइन के आकार एक-दूसरे के करीब आए” says the coin sizes converged. In context it was their turnover rates that converged.  
  Proposed fix: 2022 के बाद अलग-अलग आकार-वर्गों की खर्च दरें एक-दूसरे के करीब आईं, और यह बदलाव सिर्फ़ सबसे बड़े वर्गों तक सीमित नहीं था।
- **F20** (critical, segment 96): “बड़े और छोटे कॉइन करीब आए” does not identify what converged. The chart compares turnover rates, not the coins or their values.  
  Proposed fix: बड़े और छोटे कॉइन की खर्च दरें करीब आईं
- **F21** (major, segment 98): “ऊपर से नीचे का फ़िट किया गया अंतर” can be read as a vertical distance on the chart rather than the fitted turnover ratio of the largest to the smallest band.  
  Proposed fix: फ़िट के आधार पर सबसे बड़े वर्ग के टर्नओवर का सबसे छोटे वर्ग के टर्नओवर से अनुपात क्रमशः 54 गुना, 38 गुना और 6.5 गुना है।
- **F22** (major, segment 107): “ऊपर से नीचे का फ़िट किया गया अंतर” does not identify the two bands whose fitted turnover rates the numbers compare.  
  Proposed fix: फ़िट के आधार पर सबसे बड़े वर्ग का टर्नओवर बनाम सबसे छोटे वर्ग का: 2014–19 में 54×, 2020–22 में 38×, 2023–25 में 6.5×।
- **F23** (major, segment 108): “ऊपर से नीचे का फ़िट किया गया अंतर” can be read as a vertical distance on the chart rather than the fitted turnover ratio of the largest to the smallest band.  
  Proposed fix: फ़िट के आधार पर सबसे बड़े वर्ग के टर्नओवर का सबसे छोटे वर्ग के टर्नओवर से अनुपात क्रमशः 54 गुना, 38 गुना और 6.5 गुना है।
- **F24** (major, segment 117): “ऊपर से नीचे का फ़िट किया गया अंतर” does not identify the two bands whose fitted turnover rates the numbers compare.  
  Proposed fix: फ़िट के आधार पर सबसे बड़े वर्ग का टर्नओवर बनाम सबसे छोटे वर्ग का: 54×, 38×, 6.5×।
- **F25** (major, segment 118): “पैमाने पर हर कदम गुणा करता है” does not explain that the chart uses multiplicative steps.  
  Proposed fix: पैमाने पर हर अगले कदम का मान पिछले मान को एक गुणक से गुणा करने पर मिलता है।
- **F26** (critical, segment 120): “राशि लगभग 2.7 से 4.6 गुना बढ़ी” can express the increment rather than the new level relative to the old one. “व्याख्या करता है” also sounds like a causal explanation, which this accounting comparison explicitly disclaims.  
  Proposed fix: 0.001 से 1 BTC के कॉइन में रखी गई राशि पहले की लगभग 2.7 से 4.6 गुनी हो गई। लेखे में उनकी खर्च दर की गिरावट का लगभग आधा या उससे ज़्यादा हिस्सा रखी गई राशि में इसी बढ़ोतरी से आता है।
- **F27** (critical, segment 122): “छोटे उफान” refers to the size of a spike; “short burst” refers to its duration. “व्यस्त अवधि में कोई वापसी नहीं हुई” can also suggest something that did not occur during the earlier period rather than a rate that did not return to its earlier level.  
  Proposed fix: Use “यह पैटर्न को नए सिरे से परखने के बजाय सिर्फ़ यह दिखाती है कि खर्च दर उस व्यस्त अवधि के स्तर पर नहीं लौटी।” and “यह जाँच एक वर्ग का स्तर देखती है, सभी आकार-वर्गों का पैटर्न नहीं, और साल के भीतर थोड़े समय के लिए खर्च दर में आए उछाल की संभावना को खारिज नहीं कर सकती।”
- **F28** (major, segment 135): “किसी आकार-वर्ग को कौन रखता है या वह क्यों चलता है” makes the band itself the thing held or moved. “व्यस्त दिखने वाले वर्ग” also suggests merely apparent activity where the English refers to a band with a high measured rate.  
  Proposed fix: Use “हम यह नहीं बता सकते कि किसी आकार-वर्ग के कॉइन किसके पास हैं या वे क्यों चलते हैं, और हम किसी की पहचान करने की कोशिश नहीं करते।” and “ऊँची खर्च दर वाले वर्ग में भी बहुत से ऐसे कॉइन हो सकते हैं जो कभी नहीं चलते।”
- **F29** (critical, segment 146): “बनने के तुरंत बाद” claims immediate spending, stronger than “soon after they were created.”  
  Proposed fix: सबसे बड़े कॉइन की सबसे व्यस्त अवधि में एक ऐसा उछाल आया, जब बहुत बड़े कॉइन बनने के कुछ ही समय बाद खर्च हुए।
- **F30** (critical, segment 147): “तेज़ी से घटा” puts the emphasis on speed rather than magnitude. “यह भी सीमित करता है” suggests that the study limits the contribution itself, not that it estimates a bound on the contribution.  
  Proposed fix: यह दिखाता है कि 2023–25 में आकार-वर्गों की खर्च दरों का अंतर बहुत घट गया। यह इस बात की ऊपरी सीमा भी तय करता है कि 2020–22 के शिखर में सबसे बड़े कॉइन का कितना योगदान हो सकता था।
- **F31** (major, segment 155): “unspent transaction output” is left untranslated in the core definition. It is not inline code or a name exempted from the glossary requirements for “transaction” and “output.”  
  Proposed fix: (तकनीकी तौर पर, ऐसा लेनदेन आउटपुट जिसे अभी खर्च नहीं किया गया है।)
- **F32** (major, segment 159): “इस्तेमाल कर ले” and “इस्तेमाल होने” omit that the transaction uses up the entire coin, not just that it uses the coin in some way.  
  Proposed fix: कोई कॉइन तब खर्च माना जाता है जब कोई लेनदेन उसे पूरा इस्तेमाल कर लेता है, भले ही बिटकॉइन भेजने वाले के अपने वॉलेट में जाए या चेंज के रूप में लौट आए। हम मापते हैं कि कितने कॉइन पूरी तरह इस्तेमाल हुए, न कि लोगों ने क्या खरीदा या बेचा।
- **F33** (critical, segment 183): “जेनेसिस से अब तक” can make stock sound like one total through the present instead of a running total through each day. “ढलान का 7 गुना का exp” obscures the order of operations, “अंतिम-वर्ग अनुपात” suggests only the last band, “10,000 BTC या उससे अधिक पर बने” obscures the amount at creation, and “किसी आबादी से नमूने का नहीं” leaves the statistical caveat incomplete.  
  Proposed fix: Use “हर वर्ग का दैनिक स्टॉक जेनेसिस से उस दिन तक के कुल निर्माण में से उसी दिन तक का कुल खर्च घटाकर निकाला जाता है”; “फ़िट के आधार पर सबसे बड़े और सबसे छोटे वर्ग के टर्नओवर का अनुपात (exp(7 × b1–b8 में ln टर्नओवर की ढलान))”; “दोनों छोर के वर्गों के सीधे देखे गए अनुपात b8/b1”; “बनते समय जिन कॉइन की राशि 10,000 BTC या उससे अधिक थी, उन्हें हटाने से”; and “अंतराल बताते हैं कि नतीजे विशेष महीनों के प्रति कितने संवेदनशील हैं; वे किसी सांख्यिकीय समष्टि से नमूना लेने की अनिश्चितता नहीं दर्शाते।”
- **F34** (major, segment 185): “आकार का ढाल” does not clearly name a trend with size, “अतिवादी-कॉइन” mislabels the exceptionally large coins, and “निर्माण, ढाल बनी रहती है” can be read as a statement about what happens after coins are created instead of what remains after adjustment for transaction construction.  
  Proposed fix: Use “आकार के साथ टर्नओवर बढ़ने के रुझान को समर्थन मिला; अवधि पर निर्भरता को समर्थन मिला; अत्यधिक बड़े कॉइन हटाने के असर वाली परिकल्पना को समर्थन नहीं मिला; 2026 के आँकड़े 2023–25 के अनुरूप हैं।” and “P009b (लेनदेन की बनावट का समायोजन करने पर भी खर्च के समय कॉइन की उम्र का आकार से संबंध बना रहता है)”.
- **F35** (major, segment 196): “सरल एक-इनपुट भेजों के भीतर” does not clearly identify the comparison subset as simple transactions with one input.  
  Proposed fix: और एक इनपुट वाले सरल लेनदेन में 4.40 गुना (2.89–7.16), 2014–2025।
- **F36** (major, segment 197): “निर्माण-समायोजित उम्र का अंतर” does not say that the adjustment is for how transactions are constructed, and can be taken as an adjustment for coin creation.  
  Proposed fix: लेनदेन की बनावट का समायोजन करने पर, खर्च के समय की उम्र का अंतर 2014–2022 में 9.63 गुना से घटकर 2023–2025 में 1.98 गुना रह गया (अनुपात 0.21, 95% अंतराल 0.15–0.30)।
- **F37** (major, segment 200): “फ़िट किया गया ऊपर-से-नीचे टर्नओवर अनुपात” leaves the numerator and denominator unclear in a standalone finding.  
  Proposed fix: फ़िट के आधार पर सबसे बड़े वर्ग के टर्नओवर का सबसे छोटे वर्ग के टर्नओवर से अनुपात 53.9 (2014–19), 38.5 (2020–22) और 6.5 (2023–25) था; अधिकतम ÷ न्यूनतम 8.3 (5.9–11.3)।
- **F38** (critical, segment 201): “10,000 BTC या उससे अधिक पर बने” does not clearly specify the amount of each coin at creation, and “100+ BTC के खर्च किए गए मूल्य” blurs the denominator. The 54% is a share of BTC value spent from the 100+ BTC band, not a share of coins.  
  Proposed fix: 2020–22 में 100+ BTC वाले वर्ग से खर्च हुए कुल बिटकॉइन का 54% उन कॉइन से आया जिनकी राशि बनते समय 10,000 BTC या उससे अधिक थी (हर कॉइन को बराबर भार देने पर औसत उम्र 0.7 दिन)।
- **F39** (major, segment 228): “आकार का ढाल” does not clearly identify the tested trend as turnover increasing with coin size.  
  Proposed fix: H1 2014–2025 में आकार के साथ टर्नओवर बढ़ने का रुझान: टर्नओवर b8 ÷ b1 की निचली 95% सीमा ≥ 2 और Spearman ρ ≥ 0.7
- **F40** (critical, segment 231): “≥ 2 से भिन्न” reads as a difference of at least 2 units. The criterion is multiplicative: the lower 95% bound of the ratio of the largest to the smallest period estimate must be at least 2.  
  Proposed fix: H2 अवधि पर निर्भरता: हर अवधि के लिए सबसे बड़े और सबसे छोटे वर्ग के टर्नओवर का फ़िट किया गया अनुपात = exp(7 × b1–b8 में ln टर्नओवर की ढलान)। इन अवधि-वार अनुपातों के अधिकतम ÷ न्यूनतम की निचली 95% सीमा ≥ 2 हो।
- **F41** (critical, segment 232): “अंतिम-वर्ग अनुपात” suggests a ratio for the last band alone. The three observed ratios compare the two end bands and are explicitly not the fitted statistic tested.  
  Proposed fix: दोनों छोर के वर्गों के सीधे देखे गए टर्नओवर अनुपात b8 ÷ b1 (इस परीक्षण में इस्तेमाल किया गया सांख्यिकीय माप नहीं): 65.8, 114.5, 8.6
- **F42** (major, segment 234): “अतिवादी-कॉइन” misnames the test, and “10,000 BTC या उससे अधिक पर बने” fails to say clearly that the threshold is each coin’s amount at creation.  
  Proposed fix: H3 अत्यधिक बड़े कॉइन हटाने का असर: बनते समय जिन कॉइन की राशि 10,000 BTC या उससे अधिक थी, उन्हें हटाने से स्टॉक की सावधानीपूर्ण सीमा पर 2020–22 का b8 टर्नओवर ≥ 50% घटता है; अगर दूसरी सीमा पर भी गिरावट &lt; 50% हो, तो परिकल्पना समर्थित नहीं है।
- **F43** (major, segment 240): “10,000 BTC या उससे अधिक पर बने” obscures the cohort definition, and “निर्माण को 1,000-ब्लॉक के बिन तक … की तारीख़ देते हैं” does not clearly convey that the records locate creation only within a bin, not at an exact date.  
  Proposed fix: बनते समय जिन कॉइन की राशि 10,000 BTC या उससे अधिक थी, उनसे खर्च हुए बिटकॉइन की मासिक राशि सटीक है। उनका स्टॉक केवल तय सीमाओं के भीतर ज्ञात है, क्योंकि पूरी ब्लॉकचेन के रिकॉर्ड बनने का समय केवल 1,000 ब्लॉक के समूह तक और खर्च होने का समय केवल महीने तक बताते हैं।
- **F44** (critical, segment 242): “100+ BTC का हर दिन-अंत होल्डिंग गिनता है” can be read with “हर” meaning “every.” It obscures the methodological contrast: fractional days in the original bounds versus end-of-day holdings in the turnover denominator.  
  Proposed fix: मूल सीमाओं की गणना में दिन के अंश गिने जाते हैं, जबकि 100+ BTC वर्ग के टर्नओवर के भाजक में हर दिन के अंत में रखी गई राशि गिनी जाती है।
- **F45** (major, segment 243): “निर्माण जाँच” can be read as a check of coin creation. The specified block range is for the transaction-construction check.  
  Proposed fix: लेनदेन की बनावट की जाँच: ब्लॉक 276,000–931,000 (2014–2025)
- **F46** (critical, segment 244): “लगभग एक सप्ताह तक स्टॉक में बैठे दिखते हैं” can read as a typical duration. The English gives an upper limit: up to about a week.  
  Proposed fix: इसलिए एक ही बिन के भीतर बने और दोबारा खर्च हुए कॉइन स्टॉक में अधिक से अधिक लगभग एक सप्ताह तक बने हुए दिखाई देते हैं।
- **F47** (critical, segment 248): The coin definition uses “ट्रांज़ैक्शन” and “स्क्रिप्ट” instead of the fixed “लेनदेन” and unchanged “script.” The comma list can make the genesis output and two duplicates sound additional to the three exceptions. The age formula’s “खर्च हुए कॉइन से भाग” fails to specify that the divisor is the count of spent coins.  
  Proposed fix: Use “कॉइनबेस समेत किसी भी लेनदेन का खर्च करने योग्य आउटपुट, जिसकी राशि 1,000 sats या उससे अधिक हो”; “script प्रकार nulldata”; “कॉइनबेस के शुरुआती तीन आउटपुट, जिन्हें कभी खर्च नहीं किया जा सकता—जेनेसिस आउटपुट और 2010 के दो दोहराए गए कॉइनबेस आउटपुट (कुल 150 BTC)—10–100 BTC वर्ग के स्टॉक में बने रहते हैं”; and “2014–2025 में खर्च हुए कॉइन की उम्र ब्लॉकों में जोड़ें, उस योग को खर्च हुए कॉइन की संख्या से भाग दें, और फिर प्रति दिन 144 ब्लॉक से भाग दें।”
- **F48** (critical, segment 250): “कोई ऋणात्मक वर्ग-दिन नहीं” can make a day or band-day sound negative in itself. The stop rule is that no band’s reconstructed stock may be negative on any day.  
  Proposed fix: T0: ब्लॉक 979,414 पर पुनर्निर्मित स्टॉक जारी मात्रा के 99.9% से 100% के बीच हो और किसी भी दिन किसी भी आकार-वर्ग का स्टॉक ऋणात्मक न हो; वरना रुकें: पास (99.9996%)।
- **F49** (major, segment 282): “निर्माण जाँच” can be mistaken for a check of coin creation. P009b checks whether differences in how transactions are built account for the age pattern.  
  Proposed fix: लेनदेन की बनावट की जाँच (P009b)
- **F50** (major, segment 290): “सरल एक-इनपुट भेजों के भीतर” does not clearly identify which transactions are included in this test.  
  Proposed fix: H2: एक इनपुट वाले सरल लेनदेन में R की निचली 95% सीमा ≥ 2
- **F51** (critical, segment 295): “समर्थित (कमज़ोर पड़ता हुआ)” can mean the evidence or support is weakening. The test supports the predicted weakening of the age gap.  
  Proposed fix: समर्थित (उम्र का अंतर घटा)
- **F52** (critical, segment 296): “ढाल निर्माण के बाद भी बनी रहती है” turns a pre-set result class about surviving adjustment for transaction construction into a temporal claim about what happens after construction.  
  Proposed fix: पहले से तय परिणाम वर्ग: <b>लेनदेन की बनावट का समायोजन करने पर भी खर्च के समय कॉइन की उम्र का आकार से संबंध बना रहता है</b>। Use “2023–2025 में एक इनपुट वाले सरल लेनदेन में R = 0.78।”
- **F53** (critical, segment 298): “तेज़ी से घटा” puts the emphasis on speed rather than magnitude, and “यह भी सीमित करता है” suggests the study limits the contribution itself rather than estimating a bound.  
  Proposed fix: यह दिखाता है कि 2023–25 में आकार-वर्गों की खर्च दरों का अंतर बहुत घट गया। यह इस बात की ऊपरी सीमा भी तय करता है कि 2020–22 के शिखर में सबसे बड़े कॉइन का कितना योगदान हो सकता था।
- **F54** (critical, segment 299): “स्व-चर्निंग” leaves the cited classification unexplained, and “पेवॉल वाले डैशबोर्ड नहीं खोजे गए” can mean the dashboards were not found rather than that their contents were not searched. The latter is a limit of the literature search.  
  Proposed fix: Use “लगभग एक घंटे के भीतर दोबारा भेजे गए कॉइन की आवाजाही को एक ही इकाई के भीतर की आवाजाही मानते हैं” and “पेवॉल वाले डैशबोर्डों में खोज नहीं की गई थी।”
- **F55** (major, segment 308): “निर्माण जाँच P009b” does not make clear that the frozen check concerns transaction construction, not coin creation.  
  Proposed fix: लेनदेन की बनावट की जाँच P009b
- **F56** (critical, segment 309): “ढाल निर्माण के बाद भी बनी रहती है” misstates the recorded outcome as persistence after a construction event rather than after statistical adjustment.  
  Proposed fix: पूर्ण (12 दिसंबर 2026, 19:08 UTC): लेनदेन की बनावट का समायोजन करने पर भी खर्च के समय कॉइन की उम्र का आकार से संबंध बना रहता है।
- **F57** (major, segment 316): In “मशीन-पठनीय आउटपुट (data/p009c_correction.json) का सुधार रिकॉर्ड,” the filename attaches to the output. It names the separate correction record, not the original output.  
  Proposed fix: P009c के मशीन-पठनीय आउटपुट के लिए सुधार रिकॉर्ड (data/p009c_correction.json): यह एक अलग फ़ाइल है, न कि परीक्षण का दोबारा रन या मूल परिणाम की जगह लेने वाला कोई पुष्टिकरण परिणाम।
- **F58** (major, segment 318): “तकनीकी-कलाकृति समीक्षा” means review of a technical work of art, not of the technical materials produced by the research.  
  Proposed fix: तकनीकी सामग्री की समीक्षा, AI रेड टीम, संस्करण 1.0 की पद्धतियों की बाहरी AI समीक्षा
- **F59** (major, segment 319): “हर निष्कर्ष का उत्तर दिया गया” can refer to the study’s conclusions. Here “every finding” means each point raised by the outside AI review.  
  Proposed fix: पूर्ण (10–11 दिसंबर 2026); इस संस्करण की बाहरी AI समीक्षा (12 दिसंबर 2026) में उठाए गए हर बिंदु का जवाब दिया गया।
- **F60** (major, segment 322): “खर्च हुए कॉइन की जोड़ी गई उम्र” is unclear about the released field: it is the sum of the spent coins’ ages, not an age attached to each coin.  
  Proposed fix: खर्च हुए कॉइन की उम्र का योग

## Could not verify

- The rendered charts and linked materials were not supplied, so the chart labels and accessibility text could be compared only against the English segments, not against the underlying visuals or files.
