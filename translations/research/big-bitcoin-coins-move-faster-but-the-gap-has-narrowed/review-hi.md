# Translation review: /hi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `04ccb1294a1959ee6e732e0dec2ccc691c75c679dcde44183842d2de3b06b641`; 40327 tokens in, 10484 out; about $0.09.

## Verdict

Only after the fixes below. The title and several chart descriptions need to distinguish spending frequency from movement speed, and the methods explanation must distinguish summing bitcoin amounts from counting coins. The remaining fixes clarify comparisons, result labels and a disclosure about the corrected output.

## Findings

- **F1** (major, segment 1): “तेज़ चलते हैं” can read as a claim about how quickly bitcoin moves once sent, rather than how often large coins are spent.  
  Proposed fix: बड़े बिटकॉइन कॉइन छोटे कॉइन से ज़्यादा बार खर्च होते हैं, लेकिन यह अंतर घटा है
- **F2** (major, segment 2): “कितनी बार चलेगा” leaves the event being counted unclear, and “टर्नओवर” on its own can mean business revenue to a Hindi reader. The standalone description should identify the comparison as one of spending rates.  
  Proposed fix: क्या बिटकॉइन कॉइन के आकार से अंदाज़ा लगाया जा सकता है कि उस आकार के कॉइन कितनी बार खर्च होते हैं? 2014–2025 में बड़े कॉइन छोटे कॉइन से कहीं ज़्यादा बार खर्च हुए, लेकिन खर्च दरों का अंतर लगभग 54 गुना से घटकर 2023–25 में 6.5 गुना रह गया।
- **F3** (major, segment 4): “तेज़ चलते हैं” can be read as movement speed rather than spending frequency.  
  Proposed fix: बड़े बिटकॉइन कॉइन छोटे कॉइन से ज़्यादा बार खर्च होते हैं, लेकिन यह अंतर घटा है
- **F4** (major, segment 11): “खर्च दर के लगभग 39 गुने की दर” makes the comparison hard to follow, and “सौ मिलियनवाँ हिस्सा” obscures the definition of the unit used for the smaller coins.  
  Proposed fix: <b>बड़े कॉइन अधिक बार खर्च होते हैं:</b> 2014–2025 में, रखी गई राशि के हिसाब से, 100 BTC या उससे बड़े कॉइन में रखे बिटकॉइन की खर्च दर 1,000–10,000 sats के कॉइन में रखे बिटकॉइन की दर की लगभग 39 गुनी थी। (एक बिटकॉइन में 100 मिलियन sats होते हैं।)
- **F5** (major, segment 17): “ऊपर से दिखने वाला नियम” is a literal rendering that can mean a rule visible from above, and “अधिक चलते हैं” leaves the frequency comparison unclear.  
  Proposed fix: पहली नज़र में दिखने वाला नियम: बड़े कॉइन ज़्यादा बार खर्च होते हैं
- **F6** (critical, segment 18): “बने कुल कॉइन में से ... खर्च हुए कॉइन घटाकर” reads as subtracting coin counts. The calculation in this passage gives the amount of bitcoin held, which requires summing the bitcoin amounts in the coins created and spent.  
  Proposed fix: इसलिए पहले ब्लॉक से लेकर हर दिन तक, हर वर्ग में बने कॉइन की कुल बिटकॉइन राशि से खर्च हुए कॉइन की कुल बिटकॉइन राशि घटाकर हम जानते हैं कि उस दिन उस वर्ग में कितना बिटकॉइन रखा था।
- **F7** (major, segment 24): “हर कॉइन आकार ... खर्च हुआ” makes the size itself what was spent, and “अधिक टर्नओवर” replaces the plain explanation of what darker cells mean with an unexplained term.  
  Proposed fix: 2014 से 2025 तक और 2026 में 8 दिसंबर तक: हर आकार के बिटकॉइन कॉइन में रखी राशि के अनुपात में सालाना खर्च की दर; गहरे खाने ऊँची दर दिखाते हैं।
- **F8** (major, segment 25): “टर्नओवर का हीटमैप” and “गहरे खाने अधिक टर्नओवर दिखाते हैं” do not explain the measure to a standalone reader. “बीच के आकार ... फीके पड़ते हैं” also assigns the colour change to the sizes rather than their cells.  
  Proposed fix: आठ आकार-वर्गों के बिटकॉइन कॉइन में रखी राशि के अनुपात में सालाना खर्च की दर: 2014 से 2025 तक और 2026 में 8 दिसंबर तक। 2026 की दर को पूरे साल की दर के रूप में दिखाया गया है। गहरे खाने ऊँची दर दिखाते हैं। 100 BTC या उससे बड़े कॉइन 12 पूरे सालों में से 8 में सबसे सक्रिय वर्ग थे और कभी तीसरे स्थान से नीचे नहीं गए। 2020 से बीच के आकारों (0.01 से 1 BTC) के खाने हल्के पड़ते हैं, जबकि सबसे छोटे आकारों के खाने थोड़े गहरे होते हैं। 100+ BTC वर्ग की सालाना दर 2022 में अपने सबसे ऊँचे स्तर 106.8 पर पहुँची और 2023 से 12.7 से 19.1 के बीच रही।
- **F9** (major, segment 37): “टर्नओवर का हीटमैप” and “गहरे खाने अधिक टर्नओवर दिखाते हैं” leave the colour scale unexplained in plain Hindi. “बीच के आकार ... फीके पड़ते हैं” refers to the cells, not the sizes themselves.  
  Proposed fix: आठ आकार-वर्गों के बिटकॉइन कॉइन में रखी राशि के अनुपात में सालाना खर्च की दर: 2014 से 2025 तक और 2026 में 8 दिसंबर तक। 2026 की दर को पूरे साल की दर के रूप में दिखाया गया है। गहरे खाने ऊँची दर दिखाते हैं। 100 BTC या उससे बड़े कॉइन 12 पूरे सालों में से 8 में सबसे सक्रिय वर्ग थे और कभी तीसरे स्थान से नीचे नहीं गए। 2020 से बीच के आकारों (0.01 से 1 BTC) के खाने हल्के पड़ते हैं, जबकि सबसे छोटे आकारों के खाने थोड़े गहरे होते हैं। 100+ BTC वर्ग की सालाना दर 2022 में अपने सबसे ऊँचे स्तर 106.8 पर पहुँची और 2023 से 12.7 से 19.1 के बीच रही।
- **F10** (major, segment 49): “उतने ही गुना अधिक खर्च दर” leaves the comparison point unclear. Each darker step represents roughly the same multiplier relative to the preceding shade.  
  Proposed fix: हर अगला गहरा रंग पिछले रंग की तुलना में खर्च की दर में लगभग एक ही गुणक की बढ़ोतरी दिखाता है।
- **F11** (major, segment 55): “हर कॉइन आकार ... खर्च हुआ” makes the size itself the thing being spent and obscures what the chart measures.  
  Proposed fix: तीन अवधियों में हर आकार के बिटकॉइन कॉइन की सालाना खर्च दर, उस आकार के कॉइन में रखी राशि के अनुपात में
- **F12** (major, segment 56): “प्रति वर्ष टर्नओवर का डॉट प्लॉट” leaves a standalone reader to infer what the dots measure from two untranslated technical terms.  
  Proposed fix: बिंदुओं वाला चार्ट तीन अवधियों में अलग-अलग आकार के बिटकॉइन कॉइन की सालाना खर्च दर दिखाता है, उन कॉइन में रखी राशि के अनुपात में। 2023–25 में सभी आकारों के बिंदु पहले से कहीं अधिक पास-पास हैं।
- **F13** (major, segment 65): “प्रति वर्ष टर्नओवर का डॉट प्लॉट” does not explain what the dots measure to a standalone reader.  
  Proposed fix: बिंदुओं वाला चार्ट तीन अवधियों में अलग-अलग आकार के बिटकॉइन कॉइन की सालाना खर्च दर दिखाता है, उन कॉइन में रखी राशि के अनुपात में। 2023–25 में सभी आकारों के बिंदु पहले से कहीं अधिक पास-पास हैं।
- **F14** (critical, segment 76): The conclusion “आकार का अंतर इस प्रणाली की कोई स्थिर विशेषता नहीं है” says the difference in coin sizes is not fixed. The finding is that the difference in spending rates between sizes is not fixed.  
  Proposed fix: लेकिन बड़े कॉइन कितनी अधिक बार खर्च हुए, यह समय के साथ बहुत बदला। इसलिए अलग-अलग आकार के कॉइन की खर्च दरों का अंतर इस प्रणाली की कोई स्थिर विशेषता नहीं है।
- **F15** (major, segment 78): “अकेले सबसे व्यस्त साल” does not clearly distinguish ranking individual years from ranking whole periods. One of the listed years, 2016, is outside the busiest period.  
  Proposed fix: (सालों को अलग-अलग देखें तो सबसे व्यस्त साल 2022, 2016 और 2021 थे)।
- **F16** (major, segment 97): “हर कॉइन आकार ... खर्च हुआ” makes the size itself the thing being spent and obscures what the chart measures.  
  Proposed fix: तीन अवधियों में हर आकार के बिटकॉइन कॉइन की सालाना खर्च दर, उस आकार के कॉइन में रखी राशि के अनुपात में
- **F17** (major, segment 98): “तीन युगों ... टर्नओवर का स्लोप चार्ट, लॉग पैमाना” is opaque standalone, and “100 BTC या उससे बड़े कॉइन 43.7, 74.4, 16.8” leaves the numbers looking like counts rather than rates.  
  Proposed fix: रेखाओं वाला चार्ट तीन अवधियों में अलग-अलग आकार के बिटकॉइन कॉइन की खर्च दर दिखाता है। पैमाने पर बराबर कदम दर को एक ही गुणक से बढ़ाते हैं। रखी गई राशि के अनुपात में, 100 BTC या उससे बड़े कॉइन की सालाना खर्च दर क्रम से 43.7, 74.4 और 16.8 थी; सबसे छोटे कॉइन की दर 0.66, 0.65 और 1.95 थी। 2023-25 में रेखाएँ पास आती हैं। सभी आकारों पर फ़िट की गई रेखा से सबसे बड़े और सबसे छोटे वर्ग की दरों का अनुमानित अनुपात क्रम से 54 गुना, 38 गुना और 6.5 गुना था।
- **F18** (major, segment 108): “तीन युगों ... टर्नओवर का स्लोप चार्ट, लॉग पैमाना” is opaque standalone, and the bare lists after the coin sizes do not identify the numbers as spending rates.  
  Proposed fix: रेखाओं वाला चार्ट तीन अवधियों में अलग-अलग आकार के बिटकॉइन कॉइन की खर्च दर दिखाता है। पैमाने पर बराबर कदम दर को एक ही गुणक से बढ़ाते हैं। रखी गई राशि के अनुपात में, 100 BTC या उससे बड़े कॉइन की सालाना खर्च दर क्रम से 43.7, 74.4 और 16.8 थी; सबसे छोटे कॉइन की दर 0.66, 0.65 और 1.95 थी। 2023-25 में रेखाएँ पास आती हैं। सभी आकारों पर फ़िट की गई रेखा से सबसे बड़े और सबसे छोटे वर्ग की दरों का अनुमानित अनुपात क्रम से 54 गुना, 38 गुना और 6.5 गुना था।
- **F19** (major, segment 125): “प्रति वर्ष टर्नओवर का लॉलीपॉप चार्ट” does not tell a standalone Hindi reader what the values measure.  
  Proposed fix: बिंदुओं पर खत्म होती रेखाएँ दिखाती हैं कि 100 BTC या उससे बड़े बिटकॉइन कॉइन में रखी राशि के अनुपात में सालाना खर्च की दर क्या थी: 2014-19 में 43.7, 2020-22 में 74.4, 2023-25 में 16.8 और 2026 में 8 दिसंबर तक 18.0। इस आख़िरी अवधि का डेटा परीक्षण तक अलग रखा गया था।
- **F20** (major, segment 128): “प्रति वर्ष टर्नओवर का लॉलीपॉप चार्ट” does not tell a standalone Hindi reader what the values measure.  
  Proposed fix: बिंदुओं पर खत्म होती रेखाएँ दिखाती हैं कि 100 BTC या उससे बड़े बिटकॉइन कॉइन में रखी राशि के अनुपात में सालाना खर्च की दर क्या थी: 2014-19 में 43.7, 2020-22 में 74.4, 2023-25 में 16.8 और 2026 में 8 दिसंबर तक 18.0। इस आख़िरी अवधि का डेटा परीक्षण तक अलग रखा गया था।
- **F21** (critical, segment 144): “यूरो बैंकनोट के मूल्य का लगभग 80%” can be read as a share of an individual note’s value. It is a share of the total value of euro banknotes. “बड़े नोट” should refer to denomination, not physical size.  
  Proposed fix: 2019 में यूरो बैंकनोटों के कुल मूल्य का लगभग 80% यूरो क्षेत्र के भीतर भुगतान के लिए इस्तेमाल नहीं हुआ, और ऊँचे मूल्यवर्ग के नोट बड़े पैमाने पर बचत के रूप में रखे गए।
- **F22** (critical, segment 146): “आकार के अंतर” and “अंतर खुद बदला” imply that coin sizes themselves changed. The paragraph is about the changing gap in spending rates between size bands.  
  Proposed fix: हमने पहले 2014 से 2025 तक अलग-अलग आकार के कॉइन की खर्च दरों का अंतर एक ही आँकड़े में बताया था। अलग-अलग अवधियों को देखने पर पता चला कि खर्च दरों का यह अंतर भी बदला।
- **F23** (major, segment 153): “नोट जितना बड़ा” can mean the physical dimensions of a banknote rather than its denomination. “बचे हुए बदले (change)” also obscures that change is the remainder returned in a transaction.  
  Proposed fix: Replace “नोट जितना बड़ा होता है, उसके मूल्य-भंडार के रूप में रखे जाने की संभावना उतनी ही अधिक होती है” with “नोट का मूल्यवर्ग जितना ऊँचा होता है, उसे मूल्य बचाकर रखने के साधन के रूप में इस्तेमाल किए जाने की संभावना उतनी ही अधिक होती है” and “बचे हुए बदले (change)” with “लौटाई गई बची राशि (चेंज)”.
- **F24** (critical, segment 194): “सख़्ती से बढ़ता हुआ” can be read as a strongly increasing trend, but the English specifies a strict ordering: each next band exceeded the previous one. “शर्तों सहित” also makes the status sound conditional rather than qualified by a limitation.  
  Proposed fix: <span class="fmeta"><a href="#finding-F3">निष्कर्ष 4</a> · अवलोकन · <b>सीमाओं सहित</b></span><br>हर साल सबसे छोटे वर्ग का टर्नओवर सबसे कम था और सबसे बड़े वर्ग का उससे अधिक था। आकार के क्रम में हर अगले वर्ग का टर्नओवर पिछले वर्ग से अधिक केवल 2016, 2017 और 2019 में था (अन्वेषणात्मक)।
- **F25** (major, segment 197): “शर्तों सहित” suggests the interpretation applies under specified conditions. “Qualified” marks an interpretation whose strength is limited by the evidence.  
  Proposed fix: <b>सीमाओं सहित</b>
- **F26** (major, segment 298): “अधिक संपन्न क्लस्टर किए गए एजेंटों का वेग अधिक है” reads as a claim about the agents’ own speed. The cited result concerns the rate at which their coins moved.  
  Proposed fix: ने चार अन्य ब्लॉकचेन पर पाया कि डेटा में समूह बनाकर पहचाने गए एजेंटों में, अधिक संपन्न एजेंटों के कॉइन की आवाजाही की दर अधिक थी।
- **F27** (major, segment 315): “कोई प्रतिस्थापन पुष्टिकारक परिणाम नहीं” is an opaque calque in a disclosure. The separate file corrects the machine-readable record; it does not replace the confirmation result.  
  Proposed fix: यह एक अलग फ़ाइल है। इसके लिए परीक्षण दोबारा नहीं चलाया गया, और यह पुष्टि वाले परिणाम की जगह नहीं लेती।

## Could not verify

- Segment 241: “outside review” could mean an external review, as “बाहरी समीक्षा” assumes, or that the post-run check was outside the scope of review. If the latter is intended, use “समीक्षा के दायरे से बाहर”.
