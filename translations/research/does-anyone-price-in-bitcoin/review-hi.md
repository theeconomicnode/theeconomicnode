# Translation review: /hi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `65bf734a9f3091a012488dc4d89d9b85a922bfee3a349da1ee3f8f422551c461`; 40151 tokens in, 12568 out; about $0.10.

## Verdict

Only after the fixes below. The Hindi translation needs corrections to several descriptions of the rounding measures, comparisons and limitations, as well as to standalone chart text that is harder to interpret than the English.

## Findings

- **F1** (major, segment 2): In the standalone description, “डॉलर में गोल हैं” reads like a literal description of shape, while “हर ब्लॉक पर” can suggest that the predictions were tested separately on each block rather than on the full dataset.  
  Proposed fix: बिटकॉइन की छोटी राशियाँ अब किस मुद्रा में गोल संख्याओं जैसी दिखती हैं—डॉलर में या बिटकॉइन में? 2010 से अब तक के सभी ब्लॉकों के डेटा पर उन भविष्यवाणियों को परखा गया जिन्हें डेटा खोलने से पहले अंतिम रूप दिया गया था।
- **F2** (major, segment 8): “बिटकॉइन में गोल गिनने की मुख्य इकाइयों” sounds like a set of denominations for counting bitcoin, not the increments used to decide whether a recorded amount is round in bitcoin. The distinction is needed to understand the standalone finding.  
  Proposed fix: <b>बिटकॉइन नेटवर्क पर दर्ज छोटी राशियाँ अब डॉलर में गोल संख्याओं जैसी अधिक बार दिखती हैं, बनिस्बत इसके कि वे बिटकॉइन में गोलाई मापने के मुख्य अंतरालों के ठीक गुणज हों। इसकी मुख्य वजह यह है कि बिटकॉइन में गोल राशियाँ पहले से कहीं कम आम हो गई हैं।</b>
- **F3** (major, segment 11): The definition “एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है” is inserted after “राशियों का हिस्सा,” interrupting the link between the measured share and its two period averages. The expression for the unit is also difficult to parse.  
  Proposed fix: सरल लेनदेनों (जिनसे एक या दो राशियाँ निकलती हैं) में दर्ज छोटी राशियों ($100 से कम) में से 1,000 sats के ठीक गुणज वाली राशियों का हिस्सा 2015–19 में औसतन 21.5% और 2022–26 में औसतन 6.7% था। एक sat एक बिटकॉइन के सौ मिलियन बराबर हिस्सों में से एक है।
- **F4** (major, segment 17): “छोटे आउटपुट ... का वह हिस्सा जो गोल राशि है” grammatically makes the share itself a round amount. The standalone chart text should say which outputs are being counted as round.  
  Proposed fix: सरल लेनदेनों में $100 से कम राशि वाले आउटपुट में से गोल राशि वाले आउटपुट का हिस्सा, साल के अनुसार, 2014–2026 (2026 में 9 दिसंबर तक)
- **F5** (major, segment 19): “ठोस नारंगी रेखा” does not clearly identify the unbroken line, as opposed to the dashed line. That distinction is needed to identify the two bitcoin measures.  
  Proposed fix: बिना टूट वाली नारंगी रेखा उन आउटपुट को गिनती है जिनकी राशि 10,000 sats (0.0001 BTC) का ठीक गुणज है। टूटी हुई नारंगी रेखा 1,000 sats के गुणजों को भी गिनती है।
- **F6** (critical, segment 25): “गोल होते हैं” makes the large-output finding sound like a general rule, while the chart describes what was observed. The first clause also leaves the comparison with dollars implicit in Hindi.  
  Proposed fix: बड़े आउटपुट डॉलर की तुलना में बिटकॉइन में ज़्यादा बार गोल मिले; छोटे आउटपुट में झुकाव डॉलर की ओर था
- **F7** (major, segment 26): Read on its own, “हर मुद्रा में” suggests that all currencies were measured, rather than the two currencies compared in the chart.  
  Proposed fix: सरल लेनदेनों में डॉलर में गोल आउटपुट का हिस्सा और बिटकॉइन में गोल आउटपुट का हिस्सा, 2025 में, दिन की समापन कीमत से तय राशि-वर्ग के अनुसार
- **F8** (major, segment 27): “नीला डॉलर में गोल है” makes the colour, rather than the output amounts, the subject of the measurement. “ठोस नारंगी” also does not clearly identify the darker bar in contrast with the lighter one.  
  Proposed fix: नीली पट्टी डॉलर में गोल राशियों का हिस्सा दिखाती है। गहरे नारंगी रंग की पट्टी 10,000 sats के ठीक गुणज वाली राशियों का हिस्सा दिखाती है, और हल्की नारंगी पट्टी 1,000 sats के गुणजों को भी गिनती है।
- **F9** (critical, segment 31): “बहुत कम मिलने लगीं” can say that round-bitcoin amounts became very uncommon in absolute terms. Here “faded” says that they became less common over time.  
  Proposed fix: दूसरी चौंकाने वाली बात: लंबे समय में डॉलर ने बढ़त मुख्यतः इसलिए ली कि बिटकॉइन में गोल राशियाँ कम आम हो गईं।
- **F10** (major, segment 35): “डॉलर की गोलाई” sounds like a property of the currency itself, and “यह साल-दर-साल बदलती है” can refer to rounding rather than to price volatility.  
  Proposed fix: इसलिए कीमत की अस्थिरता डॉलर में गोल राशियों की पहचान में बाधा डालती है, और यह अस्थिरता साल-दर-साल बदलती है।
- **F11** (major, segment 36): “बिटकॉइन परीक्षण 10,000 sats का एक तय क़दम है” identifies the test itself as a ‘step’, without clearly saying that 10,000 sats is the fixed increment the test uses.  
  Proposed fix: <b>sats का तय अंतराल।</b> बिटकॉइन परीक्षण में 10,000 sats का तय अंतराल इस्तेमाल होता है।
- **F12** (critical, segment 37): “अलग कर सकती हैं” weakens the conditional “would tell these apart” to a possibility. “डॉलर में गोल कम राशियाँ” can also be read as smaller dollar-round amounts, rather than fewer missed amounts.  
  Proposed fix: अगर दोनों जाँचें की जाएँ, तो इन वजहों को अलग किया जा सकेगा। डॉलर में गोल राशियों की पहचान की जाँच के लिए तुलना उन दिनों पर दोहराएँ जब कीमत में कम उतार-चढ़ाव होता है और डॉलर में गोल राशियाँ कम छूटती हैं (कुछ तब भी छूटती हैं)।
- **F13** (major, segment 39): In the standalone Hindi title, “शांत दिनों” does not identify what was calm, and “सबसे अधिक दिखती हैं” can be read as a claim about the total count rather than the share.  
  Proposed fix: बिटकॉइन की छोटी राशियों में डॉलर में गोल राशियों का हिस्सा उन दिनों सबसे अधिक था जब कीमत में सबसे कम उतार-चढ़ाव था
- **F14** (major, segment 40): “हर मुद्रा में गोल हिस्सा” can be read as the share round in all currencies, rather than a separate share for each of the two currencies tested.  
  Proposed fix: 2025 में सरल लेनदेनों के छोटे आउटपुट ($100 से कम) में डॉलर में गोल राशियों का हिस्सा और बिटकॉइन में गोल राशियों का हिस्सा, दिन की सबसे ऊँची और सबसे नीची कीमत के अंतर के अनुसार
- **F15** (major, segment 53): “नीला डॉलर में गोल है ... नारंगी ... ठीक गुणज है” attributes numerical properties to the colours themselves. “संयोग घटाकर” also leaves unclear what is subtracted in this standalone caption.  
  Proposed fix: नीली पट्टियाँ डॉलर में गोल राशियों का हिस्सा दिखाती हैं, उसमें से संयोग से गोल दिखने वाली राशियों का अपेक्षित हिस्सा घटाकर। नारंगी पट्टियाँ उन राशियों का हिस्सा दिखाती हैं जो 10,000 sats के ठीक गुणज हैं।
- **F16** (major, segment 64): “संयोग का सुधार” reads as a correction to chance itself, obscuring the stated uncertainty about whether the study's statistical adjustment offsets the overlap.  
  Proposed fix: हमारे पास यह बताने वाला कोई साक्ष्य नहीं है कि संयोग से गोल दिखने वाली राशियों के लिए किया गया समायोजन इस दोहरी गिनती के असर की भरपाई करता है या नहीं।
- **F17** (major, segment 67): “वह हिस्सा जो 10,000 sats के ठीक गुणज हैं” makes the share, rather than the output amounts, the multiple of 10,000 sats. The standalone chart text should also make the direction of subtraction explicit.  
  Proposed fix: 2018–2026 में सरल लेनदेनों के छोटे आउटपुट ($100 से कम): डॉलर में गोल राशियों के हिस्से में से (संयोग से अपेक्षित हिस्सा पहले घटाकर) 10,000 sats के ठीक गुणज वाली राशियों का हिस्सा घटाने पर मिला अंतर, प्रतिशत अंकों में
- **F18** (major, segment 70): “दूसरी पट्टी ... आउटपुट को गिनती है” can make the second bar sound like a count of outputs. It shows the same difference between shares as the first bar, restricted to calm days.  
  Proposed fix: हर वर्ष की दूसरी पट्टी में यही तुलना केवल शांत दिनों के आउटपुट के लिए की गई है।
- **F19** (critical, segment 76): “अध्ययन ने माना कि” can read as a conclusion or an endorsement. The English explicitly identifies dollar-denominated amount choice as an assumption of the prior study.  
  Proposed fix: और एड्रेस क्लस्टरिंग का 2024 का एक अध्ययन इस धारणा से शुरू हुआ कि लोग राशियाँ डॉलर में चुनते हैं।
- **F20** (major, segment 77): “शुद्ध गोल-डॉलर हिस्सा ... बिटकॉइन के मुख्य गोल हिस्से” obscures the distinction between an adjusted share of dollar-round outputs and a share based on the main bitcoin rounding measure.  
  Proposed fix: <b>अब:</b> हम कह सकते हैं कि छोटे ऑन-चेन आउटपुट में डॉलर में गोल राशियों का हिस्सा, संयोग से अपेक्षित हिस्सा घटाने के बाद, बिटकॉइन में गोलाई के मुख्य माप से मिले हिस्से से अधिक है।
- **F21** (critical, segment 81): “डॉलर में तय रहते हैं” can mean that the payments remain denominated or set in dollars. The question asks whether their amount stays unchanged when measured in dollars or in sats.  
  Proposed fix: क्या आवर्ती भुगतानों की राशि डॉलर में स्थिर रहती है या sats में?
- **F22** (major, segment 84): “नया धन उस इकाई में कैसे बदलता है” suggests a conversion of money into a unit. The question is how a new currency comes to be used as the unit for keeping account.  
  Proposed fix: यदि आप बिटकॉइन इस्तेमाल नहीं करते, तो व्यापक प्रश्न यह है कि कोई नई मुद्रा वह इकाई कैसे बन जाती है जिसमें लोग हिसाब रखते हैं।
- **F23** (major, segment 95): “किसी भी ओर कीमत तय करने” does not clearly communicate the limitation that this is not evidence of pricing in either currency.  
  Proposed fix: इसलिए हम इसे न डॉलर में और न बिटकॉइन में कीमतें तय होने का साक्ष्य मानते हैं।
- **F24** (critical, segment 113): “दैनिक समापन पर” gives a time but does not clearly say that the output is valued at the day's closing price. That price is part of the definition of the dollar measure.  
  Proposed fix: डॉलर में गोल होने का मतलब है कि दिन की समापन कीमत पर आउटपुट का डॉलर मूल्य 1, 2, 2.5 या 5 × 10ⁿ USD के ±1% के भीतर हो। बताए गए हिस्से से 3–5% दूर के बैंडों से निकाला गया संयोग का आधार-स्तर घटाया जाता है।
- **F25** (major, segment 124): “किसी निष्कर्ष को दोहराएँ, सीमित करें” can mean repeating a conclusion or narrowing it. The status rule refers to replicating a finding or qualifying it, which can include adding a condition or caveat.  
  Proposed fix: स्थिति तभी बदलती है जब बाद के साक्ष्य किसी निष्कर्ष की फिर पुष्टि करें, उस पर लागू कोई नई शर्त या सीमा स्पष्ट करें, या उसका खंडन करें; यह रिपोर्ट कभी दोबारा नहीं लिखी जाती।
- **F26** (critical, segment 132): “डॉलर में चुनी गई राशियों से मेल खाता है” suggests that the observed outputs match amounts known to have been chosen in dollars. The English says the observation is consistent with that possibility, not that amount choice was observed.  
  Proposed fix: छोटे ऑन-चेन आउटपुट बिटकॉइन की तुलना में डॉलर में अधिक बार गोल हैं। यह उस संभावना के अनुरूप है कि राशियाँ डॉलर में चुनी गई हों; यह डॉलर में कीमतें तय होने का साक्ष्य नहीं है।
- **F27** (critical, segment 153): “उपयोगकर्ताओं को चेन से हटा दिया” suggests that users were removed from the chain. The English proposes that they may have shifted their activity off-chain, not that they were excluded.  
  Proposed fix: शुल्क के दबाव और Lightning की वजह से हो सकता है कि sats में हिसाब रखने वाले उपयोगकर्ता चेन से बाहर लेनदेन करने लगे हों।
- **F28** (critical, segment 154): “0.03 प्रतिशत अंक तक सीमित” can be read as an upper bound. The English gives 0.03 percentage points as the adjusted lead, not as a bound.  
  Proposed fix: पर इससे 2026 में डॉलर पर 1,000-sat राशियों की बढ़त घटकर 0.03 प्रतिशत अंक रह जाती है।
- **F29** (major, segment 196): “छोटे सरल-आउटपुट” assigns ‘simple’ to the outputs. The structural class applies to the transactions that created them.  
  Proposed fix: तालिका केवल शांत दिनों के लिए सरल लेनदेनों के छोटे आउटपुट की तुलना दोहराती है
- **F30** (major, segment 258): “छोटे सरल आउटपुट” does not clearly identify the population to which the cap applies. ‘Simple’ describes the transactions, not the outputs.  
  Proposed fix: 2022–26 में सरल लेनदेनों के छोटे आउटपुट की गिनती 2022 के स्तर पर सीमित की गई है
- **F31** (critical, segment 268): “ऑन-चेन मात्रा” and “वास्तविक मात्रा” do not identify what the 90% and 75% refer to. These figures concern the value transferred, not the number of transactions or outputs.  
  Proposed fix: ने पाया कि चेन पर स्थानांतरित कुल राशि का लगभग 90% आर्थिक रूप से अर्थपूर्ण लेनदेनों से जुड़ा नहीं है, और आर्थिक रूप से अर्थपूर्ण लेनदेनों में स्थानांतरित राशि का लगभग 75% एक्सचेंजों या ऐसे ही मध्यस्थों से जुड़ा है।
- **F32** (major, segment 269): “कीमत के झूलों के विरुद्ध शांत-दिन जाँच” makes the check sound like a countermeasure against price swings. It is a check of whether price swings affected the comparison.  
  Proposed fix: और कीमत के उतार-चढ़ाव का असर जाँचने के लिए शांत दिनों पर की गई तुलना के साथ।
- **F33** (major, segment 284): “दोनों रन की अलग से दोबारा चलाई” is grammatically incomplete and makes it hard to tell what was rerun and by whom. The audit entry needs to distinguish a separate rerun from independent replication.  
  Proposed fix: हमारे अपने AI एजेंटों ने कोड और डेटा के तय संस्करणों से दोनों रन अलग से दोबारा चलाए (यह स्वतंत्र जाँच नहीं थी)

## Could not verify

- Actual chart rendering and the placement of standalone text outside the supplied segments were not available for review.
