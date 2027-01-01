# Translation review: /hi/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `132115997eebb83debd036bde6940614162aa3b9b4c146746a30e97211656361`; 45254 tokens in, 18892 out; about $0.28.

## Verdict

Only after the fixes below. The Hindi sometimes turns a count above the expected baseline into a count of all matching amounts, excludes values at thresholds that the English includes, or changes the strength of a finding or limitation. Several standalone titles and chart texts also need to distinguish Bitcoin amounts from amounts recorded in dollars or other currencies.

## Findings

- **F1** (major, segment 1): “राउंड डॉलर आँकड़ों पर बैठती हैं” is an opaque calque: “आँकड़े” suggests data or statistics rather than round numbers in dollars.  
  Proposed fix: क्या बिटकॉइन की राशियाँ डॉलर में $50 जैसी गोल संख्याओं से मेल खाती हैं?
- **F2** (major, segment 2): “राउंड राशियाँ मुख्यतः अमेरिकी डॉलर की ओर इशारा करती हैं” leaves a reader of the search description to guess what “राउंड” means and in what sense the amounts point to a currency.  
  Proposed fix: 2020 से 2026 तक के लगभग एक बिलियन बिटकॉइन लेनदेनों में गोल संख्याओं पर आने वाली राशियों का पैटर्न मुख्यतः अमेरिकी डॉलर की ओर इशारा करता है। येन, पाउंड या युआन का कोई पैटर्न नहीं मिला।
- **F3** (major, segment 4): “राउंड डॉलर आँकड़ों पर बैठती हैं” obscures the question about matching round numbers in dollars.  
  Proposed fix: क्या बिटकॉइन की राशियाँ डॉलर में $50 जैसी गोल संख्याओं से मेल खाती हैं?
- **F4** (critical, segment 5): “राउंड केवल डॉलर वाली राशि होगी” uses the future for the result of a hypothetical example.  
  Proposed fix: ऐसे में सिर्फ़ डॉलर में बताई गई राशि ही गोल संख्या होती।
- **F5** (critical, segment 6): “हमने पाँच मुद्राओं के निशान ढूँढे” can be read as saying that the researchers found all five signatures. The English says they looked for them.  
  Proposed fix: हमने इन पाँच मुद्राओं के निशान खोजने की कोशिश की: डॉलर, यूरो, येन, पाउंड और युआन।
- **F6** (critical, segment 7): “हर 100 राशियों में से लगभग 2.7 राशियाँ ... उससे अधिक बार बैठीं” makes 2.7 sound like the total number of round-dollar matches, rather than the number above the estimate from nearby amounts. “तय की गई होंगी” also sounds more certain than “may have been set.”  
  Proposed fix: डॉलर का निशान साफ़ मिला: $10,000 से कम की राशियों में, पास की संख्याओं पर आने वाली राशियों की गिनती से जितनी उम्मीद थी, उससे हर 100 पर लगभग 2.7 अधिक राशियाँ डॉलर में गोल संख्याओं पर आईं। यह इस बात का संकेत है कि कुछ राशियाँ किस इकाई में तय की गई हो सकती हैं, न कि इस बात का कि बिटकॉइन का इस्तेमाल कौन करता है या वे लोग कहाँ रहते हैं।
- **F7** (major, segment 12): “अपने आसपास की राशियों की तुलना में राउंड डॉलर आँकड़ों पर अधिक बैठती हैं” does not clearly compare the frequency of matches at round dollar numbers with the frequency at nearby numbers in this standalone finding.  
  Proposed fix: <b>2020 से, $10,000 से कम की बिटकॉइन राशियाँ पास की दूसरी संख्याओं की तुलना में डॉलर में गोल संख्याओं पर ज़्यादा बार आई हैं। यूरो, येन, पाउंड और युआन में गोल संख्याओं पर वे कहीं कम बार आई हैं।</b>
- **F8** (major, segment 15): “राउंड डॉलर राशियों पर उभार ... उनके ठीक बगल की राशियों से अधिक” leaves this reusable bullet without a clear statement of what was more frequent.  
  Proposed fix: 2020 से बिटकॉइन की राशियाँ डॉलर में $50 जैसी गोल संख्याओं पर उनके ठीक पास की संख्याओं की तुलना में ज़्यादा बार आईं। इससे राशियों का पता चलता है, यह नहीं कि उन्हें किसने चुना।
- **F9** (critical, segment 19): “कोई पता लगाने योग्य पैटर्न नहीं छोड़ा” drops the explicit qualification that it was the study that could not detect a pattern.  
  Proposed fix: नीचे: हमारी जाँच में येन और पाउंड का कोई पैटर्न नहीं मिला, और डॉलर की बढ़त में लोगों के अलावा सॉफ़्टवेयर का भी कुछ असर हो सकता है।
- **F10** (major, segment 23): “डॉलर, यूरो, येन, पाउंड और युआन में से अधिकांश अतिरिक्त राउंड राशियाँ” grammatically makes the five currencies, rather than the extra round amounts counted across them, the set from which “most” is taken.  
  Proposed fix: यहाँ एक संकेत है: 2020 से नवंबर 2026 तक डॉलर, यूरो, येन, पाउंड और युआन की तुलना में, अपेक्षा से अधिक पाई गई गोल राशियों में से ज़्यादातर डॉलर में गोल थीं।
- **F11** (major, segment 25): “राउंड डॉलर राशियाँ राउंड यूरो राशियों से” reads like a comparison of separate amounts in two currencies, not of how often Bitcoin amounts match round figures when expressed in each currency.  
  Proposed fix: बिटकॉइन की राशियाँ यूरो की तुलना में डॉलर में कहीं ज़्यादा बार गोल संख्याओं पर आईं, जैसे $50 पर
- **F12** (major, segment 26): “संयोग से अधिक राउंड राशियाँ” does not clearly say that the count exceeds what chance would predict.  
  Proposed fix: बिटकॉइन की कितनी अधिक राशियाँ गोल संख्याओं पर आईं, संयोग के अनुमान की तुलना में और मुद्रा के अनुसार, 2023 से नवंबर 2026
- **F13** (critical, segment 27): “आसपास की राशियों से ऊपर, हर 100 में ... 2.57 रहीं” can be read as either a comparison of monetary sizes or a total match rate. The values are excess counts per 100 relative to nearby amounts.  
  Proposed fix: बार चार्ट, 2023 से नवंबर 2026। केवल $10,000 से कम की बिटकॉइन राशियाँ। पास की संख्याओं पर आई राशियों की गिनती से जितनी उम्मीद थी, उसकी तुलना में हर 100 पर गोल संख्याओं पर इतनी अधिक राशियाँ आईं: डॉलर 2.57, यूरो 0.19, युआन 0.15 (पक्के तौर पर कहने के लिए बहुत छोटा), येन −0.01 और पाउंड −0.09। येन और पाउंड में कोई अतिरिक्त राशि नहीं मिली।
- **F14** (critical, segment 33): “आसपास की राशियों से ऊपर, हर 100 में ... 2.57 रहीं” fails to identify the values as the excess per 100 relative to the count predicted by nearby amounts.  
  Proposed fix: बार चार्ट, 2023 से नवंबर 2026। केवल $10,000 से कम की बिटकॉइन राशियाँ। पास की संख्याओं पर आई राशियों की गिनती से जितनी उम्मीद थी, उसकी तुलना में हर 100 पर गोल संख्याओं पर इतनी अधिक राशियाँ आईं: डॉलर 2.57, यूरो 0.19, युआन 0.15 (पक्के तौर पर कहने के लिए बहुत छोटा), येन −0.01 और पाउंड −0.09। येन और पाउंड में कोई अतिरिक्त राशि नहीं मिली।
- **F15** (critical, segment 39): “उसकी 16 में से 3 दरों ने इतना ही दिया” implies exact equality. Three of the 16 invented rates yielded estimates at least as large as the yuan estimate.  
  Proposed fix: युआन का 0.15 अलग नहीं दिखता: उसकी 16 काल्पनिक विनिमय दरों में से 3 से इतना या इससे बड़ा आँकड़ा मिला।
- **F16** (critical, segment 46): “जो यूरो के लिए पढ़ा नहीं जा सकता” suggests that the data cannot be read or accessed, rather than that the euro results for those years cannot be interpreted.  
  Proposed fix: 0.22% (इसमें 2020–22 भी शामिल हैं, जिनके यूरो वाले नतीजों की व्याख्या नहीं की जा सकती)
- **F17** (critical, segment 53): “मेल खाता निशान नहीं छोड़ सका” says high trading rank was unable to leave a corresponding trace. The English reports only that the checks did not find such a trace.  
  Proposed fix: इससे सिर्फ़ इतना पता चलता है कि हमारी जाँचों में मुद्रा बाज़ारों के ऊँचे स्थान के अनुरूप बिटकॉइन राशियों में कोई निशान नहीं मिला।
- **F18** (major, segment 54): “राउंड डॉलर राशियाँ” in the standalone title makes the subject sound like amounts denominated in dollars rather than Bitcoin amounts that match round figures in dollars.  
  Proposed fix: डॉलर में $50 जैसी गोल संख्याओं पर आने वाली बिटकॉइन राशियाँ ज़्यादातर $3,000 से कम थीं
- **F19** (major, segment 55): “संयोग से अधिक राउंड डॉलर राशियाँ” does not clearly identify an excess in the number of Bitcoin amounts matching round dollar figures.  
  Proposed fix: बिटकॉइन की कितनी अधिक राशियाँ डॉलर में गोल संख्याओं पर आईं, संयोग के अनुमान की तुलना में और राशि के आकार के अनुसार, 2020 से नवंबर 2026
- **F20** (major, segment 56): “राउंड डॉलर बिटकॉइन राशियाँ” stacks two currency names and a qualifier without showing that the Bitcoin amounts are being checked for roundness in dollars.  
  Proposed fix: 2020 से नवंबर 2026 का बार चार्ट। बिटकॉइन राशियों के हर आकार-वर्ग में, हर 100 राशियों पर संयोग के अनुमान से इतनी अधिक राशियाँ डॉलर में गोल संख्याओं पर आईं: $3,000 से कम, 2.81; $3,000 से $10,000, 1.06; $10,000 से $30,000, 1.18; $30,000 या अधिक, 0.04।
- **F21** (major, segment 61): “राउंड डॉलर बिटकॉइन राशियाँ” does not clearly say that the chart counts Bitcoin amounts that are round when expressed in dollars.  
  Proposed fix: 2020 से नवंबर 2026 का बार चार्ट। बिटकॉइन राशियों के हर आकार-वर्ग में, हर 100 राशियों पर संयोग के अनुमान से इतनी अधिक राशियाँ डॉलर में गोल संख्याओं पर आईं: $3,000 से कम, 2.81; $3,000 से $10,000, 1.06; $10,000 से $30,000, 1.18; $30,000 या अधिक, 0.04।
- **F22** (critical, segment 66): Both instances of “$30,000 से ऊपर” exclude exactly $30,000; the English includes it.  
  Proposed fix: In both places, use “$30,000 या उससे अधिक”: “$30,000 या उससे अधिक की राशियों में शून्य के क़रीब है” and “$30,000 या उससे अधिक की राशियों के लिए 0.04 उस आकार-वर्ग की दर है।”
- **F23** (major, segment 79): “डॉलर की राउंडनेस को सीधे अपना न बना लें” obscures why the amounts were set aside: to avoid counting a borrowed dollar-round signal in another currency.  
  Proposed fix: यूरो, येन, पाउंड और युआन के लिए हमने पहले वे राशियाँ अलग रखीं जो डॉलर या बिटकॉइन में भी गोल थीं, ताकि डॉलर में गोल होने का पैटर्न अपने आप दूसरी मुद्राओं के नतीजों में न आ जाए।
- **F24** (critical, segment 83): “तय की गई होगी” makes the inferred unit sound more likely than “may have been set.” The sentence is an explicit limitation.  
  Proposed fix: डॉलर में गोल राशियाँ इस बात का संकेत हैं कि कोई राशि किस इकाई में तय की गई हो सकती है, इसका प्रमाण नहीं।
- **F25** (critical, segment 93): “तय की गई होगी” strengthens a possibility into a presumptive inference.  
  Proposed fix: डॉलर में किसी राशि का गोल होना सिर्फ़ इस बात का संकेत है कि वह किस इकाई में तय की गई हो सकती है।
- **F26** (major, segment 95): “एक सख़्त जाँच” drops the comparison with the preceding check, and “हमने पहले से तय किया और ... चुनीं” does not clearly attach advance specification to the choice of the four currencies.  
  Proposed fix: बाद की खोजबीन में एक अधिक सख़्त जाँच में यूरो का हाल का पैटर्न उस दायरे में आया जो संयोग से भी बन सकता था। मुख्य परीक्षण के लिए हमने पहले से ही डॉलर के बाद सबसे अधिक कारोबार वाली चार मुद्राएँ तय कर ली थीं, <a href="https://www.bis.org/statistics/rpfx25_fx.htm">Bank for International Settlements</a> की सूची के अनुसार।
- **F27** (critical, segment 99): “बदला हुआ निष्कर्ष एक नया संस्करण होता, यह संस्करण बना रहता” does not clearly state the conditional revision policy or that this version would be retained alongside a new one.  
  Proposed fix: 30 नवंबर 2026 तक का परीक्षण तय है। नए डेटा के साथ परीक्षण फिर चलाने पर उसकी जानकारी अलग से, तारीख़ वाले अपडेट में दी जाती है। अगर निर्णय बदलता, तो उसे नए संस्करण में दर्ज किया जाता और यह संस्करण भी रखा जाता।
- **F28** (major, segment 102): “मूल्यांकित” can mean appraised rather than priced. “डॉलर का स्तर उसी माप को ... दोहराता है” makes the level itself perform the check instead of saying how the researchers obtained it.  
  Proposed fix: Use “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सबकी कीमत डॉलर में तय होती है?]” after the unchanged link, and end with “संगति की जाँच के लिए डॉलर का स्तर निकालते समय पहले अध्ययन का माप एक परिष्कृत अनुमानक से फिर निकाला गया।”
- **F29** (major, segment 106): “जल्दी खर्च हुए” narrows a general untested question to the past. “शीर्षक में दिए वर्षों” withholds the actual period from the Hindi title gloss, and the first use of “चेन” is not glossed here.  
  Proposed fix: क्या डॉलर में गोल राशियों पर बने सिक्के (बिटकॉइन के अलग-अलग टुकड़े) गैर-गोल राशियों पर बने सिक्कों से जल्दी खर्च होते हैं (खर्च होना: चेन यानी ब्लॉकचेन पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान)? <span class="muted">साथ में देखें: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़ी राशि वाले सिक्के ज़्यादा खर्च हुए, लेकिन हाल के वर्षों में यह अंतर कम था]।</span>
- **F30** (critical, segment 120): “1,000-sat की निचली सीमा ... बाहर रखे जाते हैं” can suggest that outputs exactly at the cutoff are excluded, despite the stated inclusive cutoff. “H3 $3k से कम डॉलर घटा $30k+” can be read as subtracting a dollar threshold, not a second excess estimate. “16 मिलान-दर वाले शून्य” turns the comparison rates into zeros.  
  Proposed fix: Use “1,000 sats से नीचे के हिस्से और, डॉलर के अलावा अन्य मुद्राओं के लिए, डॉलर में गोल राशि के 5% के भीतर के क्षेत्र गणना से बाहर रखे जाते हैं”; “H3: $3k से कम की राशियों में डॉलर का अतिरिक्त अनुपात घटा $30k या उससे अधिक की राशियों में डॉलर का अतिरिक्त अनुपात”; and “समान चाल वाली 16 काल्पनिक विनिमय दरों से तुलना, जिसमें न्यूनतम मान 0.1 प्रतिशत अंक है।”
- **F31** (major, segment 121): “शोध निष्कर्ष” names an empirical finding rather than the protocol’s classified research outcome, which is what this heading introduces.  
  Proposed fix: शोध परिणाम का क्या अर्थ है
- **F32** (critical, segment 122): “शोध निष्कर्ष” conflates the outcome class with an empirical finding. “क्रमिक ढलान की नहीं” does not clearly convey the limitation that H3 does not test for steady change across size bins.  
  Proposed fix: Use “<span class="label">शोध परिणाम</span>” and end with “H3 सिर्फ़ सबसे छोटे और सबसे बड़े आकार-वर्गों की तुलना करता है; यह नहीं जाँचता कि राशि का आकार बदलने के साथ दर लगातार बदलती है या नहीं।”
- **F33** (major, segment 123): “निष्कर्ष-वर्ग” blurs the distinction between the protocol’s outcome classification and an empirical finding.  
  Proposed fix: “पुष्ट” शोध परिणाम का वह वर्ग है जिसे प्रोटोकॉल में परीक्षण चलाने से पहले तय किया गया था।
- **F34** (critical, segment 126): “उसी चेन ... में प्रकाशित माप” can suggest that the measure was published on the blockchain. “नया प्रमाण नहीं” can be read as merely denying new proof, whereas the source denies new evidence. “आकार का ढलान” obscures the size comparison.  
  Proposed fix: <b>पिछले अध्ययन से आंशिक समानता:</b> डॉलर का स्तर (H1) उसी ब्लॉकचेन पर <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सबकी कीमत डॉलर में तय होती है?] में प्रकाशित माप की पुनर्गणना है। इसमें परिष्कृत अनुमानक और सरल लेनदेनों के बजाय सभी आउटपुट इस्तेमाल हुए। इसलिए यह संगति की जाँच है, नया साक्ष्य नहीं। दोनों माप सख़्ती से तुलनीय नहीं हैं (यहाँ आधार-रेखा के लिए समायोजित पट्टी है, वहाँ सटीक राशियाँ हैं), और यह अध्ययन उस तुलना को दोबारा नहीं परखता। यहाँ नया है: मुद्राओं के बीच तुलना (H2), आकार के अनुसार दर का अंतर (H3) और डॉलर के अलावा अन्य मुद्राओं के सभी परिणाम।
- **F35** (critical, segment 127): “प्रोटोकॉल की चौथाई सीमा के भीतर” drops “well” and can be read as one quarter of a limit rather than a limit of one quarter.  
  Proposed fix: हर मान में उसके अपने मूल्य के 0.4% से कम का बदलाव आया, जो प्रोटोकॉल में तय एक-चौथाई की सीमा से काफ़ी कम है।
- **F36** (critical, segment 129): “बाद का प्रमाण” can imply that proof is needed for a status change; the English requires later evidence that replicates, qualifies or contradicts a finding.  
  Proposed fix: स्थिति तभी बदलती है जब बाद का साक्ष्य किसी निष्कर्ष को दोहराए, उसे अधिक सीमित करे या उसका खंडन करे; यह रिपोर्ट कभी दोबारा नहीं लिखी जाती।
- **F37** (critical, segment 130): “राउंड-डॉलर अतिरिक्त आउटपुट का 2.72 प्रतिशत अंक” makes it unclear whether 2.72 is a share of extra outputs or a difference measured against all eligible outputs.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">निष्कर्ष 1</a> · अवलोकन · <b>समर्थित</b></span><br>2020 से नवंबर 2026 तक $10,000 से कम वाले आउटपुट में, डॉलर में गोल राशियों का हिस्सा अपेक्षा से 2.72 प्रतिशत अंक अधिक था (95% अंतराल 2.57 से 2.88)।
- **F38** (critical, segment 132): “$30,000 से ऊपर” excludes exactly $30,000 from the size bin used for the 0.04% rate.  
  Proposed fix: “$30,000 या उससे अधिक की राशियों के लिए 0.04%”
- **F39** (major, segment 133): “डॉलर की निकटवर्ती-घटा-अपेक्षित गिनती” is an opaque formula calque; it can sound like a count of dollars instead of a difference between two counts of amounts.  
  Proposed fix: वर्णनात्मक: डॉलर में गोल संख्याओं के पास मिली राशियों की गिनती से अपेक्षित गिनती घटाने पर मिले कुल का 97% (57.1 मिलियन में से 55.4 मिलियन) $3,000 से कम वाले वर्ग में है; यह अनुमानित कुल अतिरिक्त गिनती का हिस्सा है, दर नहीं और पहचाने जा सकने वाले आउटपुट की गिनती भी नहीं।
- **F40** (major, segment 134): “शोध निष्कर्ष: पुष्ट” labels the protocol outcome as an empirical finding even though the item is explicitly a classification.  
  Proposed fix: शोध परिणाम: पुष्ट (H1, H2 और H3 पास, Holm 5%)।
- **F41** (major, segment 135): “$10,000 से कम यूरो 0.19 अंक था” does not clearly distinguish the dollar-denominated cutoff from the euro estimate measured within that size bin.  
  Proposed fix: वर्णनात्मक द्वितीयक परिणाम: 2023–26 में $10,000 से कम की राशियों के लिए यूरो का अतिरिक्त अनुपात 0.19 प्रतिशत अंक था (0.12 से 0.27)।
- **F42** (major, segment 136): “अनिर्णीत” is not the glossary label for the unresolved interpretation and risks blurring it with an inconclusive test result.  
  Proposed fix: Use “<b>तय नहीं</b>” for the status.
- **F43** (critical, segment 138): “तय की गई होगी” strengthens the possibility that an amount was set in a particular unit.  
  Proposed fix: डॉलर में गोल राशियाँ इस बात का संकेत हैं कि कोई राशि किस इकाई में तय की गई हो सकती है, इसका प्रमाण नहीं।
- **F44** (critical, segment 139): “समान रूप से फैली हैं” implies a uniform distribution. The method assumes smoothness at that scale, not equal density.  
  Proposed fix: इसमें माना जाता है कि उस पैमाने पर राशियों की संख्या पास-पास की संख्याओं के बीच अचानक नहीं बदलती। ऐसा न होता, तो गोल राशियों की हमारी अतिरिक्त गिनती ग़लत होती।
- **F45** (critical, segment 145): “हिस्टोग्राम चाहिए जो हमारी मशीन पर ही रहते हैं और चलाई नहीं गई” obscures what was not run. “राउंड राशि के ... आउटपुट घटा ... अपेक्षित संख्या” subtracts a number from outputs rather than from their count. “पट्टियाँ ... ढकी जाती हैं” and “मिलान-दर वाले शून्य” obscure the excluded portions of the bands and the comparison exchange rates.  
  Proposed fix: Use “अगर पट्टियाँ ठीक लिखे गए प्रतिशतों के अनुसार बनाई जातीं, तो उनके बाहरी किनारे R के चौथाई प्रतिशत से अधिक नहीं खिसकते। दोनों तरीक़ों से आमने-सामने गणना करने के लिए हर आउटपुट के हिस्टोग्राम चाहिए, जो सिर्फ़ हमारी मशीन पर हैं। ऐसी पुनर्गणना नहीं की गई।” Define excess as “राउंड राशि के 1% के भीतर के आउटपुट की गिनती में से 3–5% दूर की पट्टियों से निकली अपेक्षित गिनती घटाई जाती है। अपेक्षित गिनती को उपयोग योग्य चौड़ाइयों के अनुपात से समायोजित किया जाता है, और अंतर को सभी पात्र आउटपुट की संख्या से भाग दिया जाता है।” Use “पट्टियों के संबंधित हिस्से गणना से हटा दिए जाते हैं” and “<b>समान चाल वाली काल्पनिक विनिमय दरें:</b> हर मुद्रा की अपनी दैनिक दर को 16 अलग-अलग स्थिरांकों से गुणा किया जाता है।”
- **F46** (major, segment 154): “बिटकॉइन राशि वह होगी ... डॉलर वाली ओर राउंड होगी” turns the consequence of the hypothetical example into a future statement. “भेजने वाली की दर” also assigns a gender to the unspecified sender.  
  Proposed fix: तब बिटकॉइन की राशि उतनी होती जितनी उस दिन $100 में मिलती। sats में यह आम तौर पर कोई गैर-गोल संख्या होती, और सिर्फ़ डॉलर में बताई गई राशि गोल होती (अध्ययन का दिन का बंद भाव भेजने वाले की विनिमय दर से मेल खाए, यह ज़रूरी नहीं)।
- **F47** (major, segment 155): “कोई मुद्रा डॉलर की राउंडनेस उधार न ले सके” is an opaque literal rendering of why the amounts are filtered out.  
  Proposed fix: दूसरी मुद्राओं के लिए हमने पहले वे राशियाँ अलग रखीं जो डॉलर या बिटकॉइन में गोल थीं, ताकि डॉलर में गोल होने का पैटर्न अपने आप दूसरी मुद्राओं के नतीजों में न आ जाए।
- **F48** (major, segment 156): The cited title gloss uses “मूल्यांकित,” which can mean appraised, rather than asking whether prices are set in bitcoin.  
  Proposed fix: Keep the English title and link and use the gloss “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सबकी कीमत डॉलर में तय होती है?]”
- **F49** (critical, segment 158): “शून्य” misidentifies the predetermined comparison exchange rates. “पद्धति वहाँ 0.18 प्रतिशत अंक तक छोड़ती है” does not say that the number is an apparent excess produced by the estimator even without euro pricing.  
  Proposed fix: Use “काल्पनिक तुलना दरें” in the list and “2020–22 के यूरो वाले नतीजों को पहले से व्याख्या के लिए अनुपयुक्त माना गया था, क्योंकि यूरो में कोई कीमत तय न होने वाले कृत्रिम डेटा में भी यह पद्धति वहाँ 0.18 प्रतिशत अंक तक का अतिरिक्त अनुपात दिखाती है।”
- **F50** (major, segment 164): “तीनों परीक्षणों को ... सुधारा गया” reads as if the tests were repaired. Holm is an adjustment for multiple testing.  
  Proposed fix: एकाधिक परीक्षण: तीनों परीक्षणों के लिए 5% के स्तर पर Holm विधि से एक साथ समायोजन किया गया।
- **F51** (critical, segment 176): “$30,000 से ऊपर” excludes the lower endpoint of the comparison bin.  
  Proposed fix: H3: $3,000 से कम की राशियों में डॉलर का अतिरिक्त अनुपात घटा $30,000 या उससे अधिक की राशियों में डॉलर का अतिरिक्त अनुपात
- **F52** (critical, segment 186): “उतने बड़े प्लेसबो” suggests an exact match or the size of the comparison rates themselves. The column counts comparison estimates at least as large as the observed estimate.  
  Proposed fix: जिन प्लेसबो से वास्तविक अनुमान जितना या उससे बड़ा अनुमान मिला
- **F53** (critical, segment 193): “पढ़ा नहीं गया” suggests that the result or data were not read, rather than that the computed result was not interpreted because of a known estimator artefact.  
  Proposed fix: व्याख्या नहीं की गई (अनुमानक का ज्ञात कृत्रिम प्रभाव, जैसा प्रोटोकॉल में दर्ज है)
- **F54** (critical, segment 199): “पढ़ा नहीं गया” obscures the protocol’s restriction on interpreting the computed estimate.  
  Proposed fix: व्याख्या नहीं की गई (अनुमानक का ज्ञात कृत्रिम प्रभाव, जैसा प्रोटोकॉल में दर्ज है)
- **F55** (critical, segment 211): “ऊपरी सीमा निचली सीमा से ऊपर” sounds like a tautology about the bounds of the same interval. The comparison is with the rule’s fixed minimum.  
  Proposed fix: कोई पैटर्न नहीं मिला (अंतराल की ऊपरी सीमा नियम के तय न्यूनतम मान से ऊपर है)
- **F56** (critical, segment 229): “ऊपरी सीमा निचली सीमा से ऊपर” fails to distinguish the interval’s upper bound from the separate detection threshold.  
  Proposed fix: कोई पैटर्न नहीं मिला (अंतराल की ऊपरी सीमा नियम के तय न्यूनतम मान से ऊपर है)
- **F57** (critical, segment 265): “ऊपरी सीमा निचली सीमा से ऊपर” hides the fact that a pattern as large as the fixed threshold has not been ruled out.  
  Proposed fix: कोई पैटर्न नहीं मिला (अंतराल की ऊपरी सीमा नियम के तय न्यूनतम मान से ऊपर है)
- **F58** (critical, segment 297): “3 प्लेसबो उतने ही बड़े हैं” implies exact equality, and “ऊपरी सीमा निचली सीमा से ऊपर” confuses the decision threshold with the lower bound of the interval.  
  Proposed fix: Use “उसकी 16 काल्पनिक तुलना दरों में से 3 से 0.154 अंक के बराबर या उससे बड़ा अनुमान मिला” and end with “'अंतराल की ऊपरी सीमा तय न्यूनतम मान से ऊपर' उन खानों को चिह्नित करता है जहाँ नियम के न्यूनतम मान जितने बड़े पैटर्न की संभावना को नकारा नहीं जा सकता।”
- **F59** (major, segment 299): “सभी 16 शून्यों” misnames the comparison rates, and “एक सख़्त रूप” loses the distinction between the main measure and the more stringent version that was not rerun.  
  Proposed fix: Use “सभी 16 काल्पनिक तुलना दरों से मिले अनुमानों से ऊपर, और तय न्यूनतम मान के बराबर या उससे ऊपर” and “माप का एक अधिक सख़्त रूप”; refer back to it as “अधिक सख़्त रूप” in the final sentence.
- **F60** (critical, segment 300): “$10,000 से ऊपर” excludes the boundary. “सभी शून्यों से ऊपर” hides the comparison against all the invented-rate estimates.  
  Proposed fix: <b>2023–26 में $10,000 या उससे अधिक की राशियों के लिए यूरो:</b> 0.099 अंक, सभी काल्पनिक तुलना दरों से मिले अनुमानों से ऊपर, लेकिन 0.1 अंक के तय न्यूनतम मान से ज़रा नीचे। इसलिए इसे निशान नहीं माना गया।
- **F61** (critical, segment 301): “16 शून्यों में से तीन उतने ही बड़े” misidentifies the comparison rates as zeros and says three estimates were exactly equal rather than at least as large.  
  Proposed fix: <b>2023–26 में $10,000 से कम पर युआन:</b> 0.15 अंक। उसकी 16 काल्पनिक तुलना दरों में से तीन से इतना या इससे बड़ा अनुमान मिला, इसलिए युआन के आँकड़े को उन तुलना अनुमानों से अलग नहीं पहचाना जा सकता।
- **F62** (critical, segment 302): “$10,000 से ऊपर” excludes the boundary from the bin for 0.36% and 0.57%.  
  Proposed fix: “$10,000 या उससे अधिक की राशियों में, 0.36% और 0.57%।”
- **F63** (critical, segment 303): “$30,000 से ऊपर” excludes the boundary from the bin used for −0.07% and 0.04%. “राशियों से आता है” also presents the proposed explanation more directly than the exploratory result warrants.  
  Proposed fix: “$30,000 या उससे अधिक की राशियों में यह 0.04% के बजाय −0.07% (95% अंतराल −0.17 से 0.03) है। यह इस संभावना के अनुरूप है कि बड़ी राशियों में डॉलर का छोटा अतिरिक्त अनुपात उन राशियों से आता हो जो बिटकॉइन में गोल हैं।” Retain the following caveats about removing whole days and the unpublished histograms.
- **F64** (critical, segment 304): “सार्थकता का परीक्षण” does not identify statistical significance, and “$10,000 से ऊपर” excludes exactly $10,000 from the euro bin.  
  Proposed fix: Use “सांख्यिकीय सार्थकता का परीक्षण” and “उन्हीं वर्षों में $10,000 या उससे अधिक की राशियों के लिए यूरो का अनुमान।”
- **F65** (major, segment 307): “डॉलर की निकटवर्ती-घटा-अपेक्षित गिनती” is an opaque calque that does not name the two counts being subtracted.  
  Proposed fix: <b>आकार-वर्गों की गिनती:</b> डॉलर में गोल संख्याओं के पास मिली राशियों की गिनती से अपेक्षित गिनती घटाने पर सबसे छोटे वर्ग में 55.4 मिलियन का अंतर मिलता है, जबकि बाक़ी तीनों वर्गों में मिलाकर लगभग 1.7 मिलियन का। इसलिए उस कुल अंतर का लगभग 97% सबसे छोटे वर्ग में है; हर वर्ग के हर दैनिक समुच्चयों (n_all) में दिए गए हैं।
- **F66** (major, segment 311): “राउंड डॉलर आँकड़ों पर राशियाँ” does not tell a standalone reader what is counted or how to read the comparison with nearby amounts.  
  Proposed fix: पास की संख्याओं की तुलना में बिटकॉइन की राशियाँ डॉलर में गोल संख्याओं पर कितनी बार आईं, साल-दर-साल, 2020 से 2026
- **F67** (major, segment 312): “राउंड डॉलर रेखा” and “राउंड यूरो रेखा” do not identify what either line measures. The numbers can be mistaken for total match rates rather than excesses.  
  Proposed fix: 2020 से नवंबर 2026 तक $10,000 से कम की बिटकॉइन राशियों का साल-दर-साल चार्ट। डॉलर में गोल संख्याओं पर आने वाली राशियों का अतिरिक्त हिस्सा हर साल साफ़ तौर पर शून्य से ऊपर था: हर 100 राशियों पर 1.9 से 3.2 अतिरिक्त। यूरो में गोल संख्याओं के लिए यह आँकड़ा हर 100 पर 0.4 से कम रहा, और 2020 से 2022 के यूरो वाले बिंदु भरोसे लायक़ नहीं हैं।
- **F68** (major, segment 315): “राउंड डॉलर रेखा” and “राउंड यूरो रेखा” leave the subject of each line unexplained in the standalone alt text.  
  Proposed fix: 2020 से नवंबर 2026 तक $10,000 से कम की बिटकॉइन राशियों का साल-दर-साल चार्ट। डॉलर में गोल संख्याओं पर आने वाली राशियों का अतिरिक्त हिस्सा हर साल साफ़ तौर पर शून्य से ऊपर था: हर 100 राशियों पर 1.9 से 3.2 अतिरिक्त। यूरो में गोल संख्याओं के लिए यह आँकड़ा हर 100 पर 0.4 से कम रहा, और 2020 से 2022 के यूरो वाले बिंदु भरोसे लायक़ नहीं हैं।
- **F69** (critical, segment 318): “खोखले बिंदु पढ़े नहीं जा सकते” can sound like a problem reading the markers rather than a limitation on interpreting the estimates.  
  Proposed fix: 2020 से 2022 के यूरो वाले मानों की व्याख्या नहीं की जा सकती; उन्हें खाली बिंदुओं से दिखाया गया है (कारण ऊपर मुद्रा, अवधि और आकार वाली तालिका में है)। 2026 के आँकड़े 30 नवंबर तक के हैं।
- **F70** (major, segment 329): “दशमलव सटीकता” can mean accuracy rather than decimal precision, and “एक डॉलर टोकन” can be read as a token worth one dollar rather than a dollar-denominated token.  
  Proposed fix: Use “बिटकॉइन राशियों में दशमलव के बाद इस्तेमाल हुए अंकों की सटीकता केवल बिटकॉइन इकाइयों में मापी” with “दशमलव-सटीकता” expressed plainly as “दशमलव के बाद कितने अंकों तक राशियाँ लिखी गई थीं”; replace “एक डॉलर टोकन पर” with “डॉलर में मूल्य वाले एक टोकन में।”
- **F71** (major, segment 332): “बनावटी मुद्राएँ” can suggest counterfeit currencies. The comparison is with invented exchange rates, and the title should tell the reader the amounts are Bitcoin amounts.  
  Proposed fix: बिटकॉइन की राशियों ने यूरो में गोल संख्याओं पर, जाँची गई 16 काल्पनिक विनिमय दरों में से किसी की तुलना में भी, ज़्यादा स्पष्ट पैटर्न दिखाया
- **F72** (major, segment 333): “संयोग से अधिक राउंड राशियाँ” omits a clear comparison with the number expected by chance, and “काल्पनिक दरें” does not identify the rates as exchange rates for a standalone reader.  
  Proposed fix: बिटकॉइन की कितनी अधिक राशियाँ गोल संख्याओं पर आईं, संयोग के अनुमान की तुलना में; मुद्राओं के लिए बड़े बिंदु, काल्पनिक विनिमय दरों के लिए छोटे बिंदु; 2023 से नवंबर 2026
- **F73** (major, segment 334): “बनावटी मुद्राएँ” can suggest counterfeit currency rather than invented comparators; “हर 100 में” leaves the denominator unnamed in the alt text.  
  Proposed fix: सोलह काल्पनिक मुद्राएँ तुलना के लिए दिखाती हैं कि अकेले संयोग से कितनी अतिरिक्त गोल राशियाँ मिलतीं: हर 100 बिटकॉइन राशियों पर अधिकतम 0.06।
- **F74** (major, segment 339): “बनावटी मुद्राएँ” can suggest counterfeit currency, and “हर 100 में” leaves the denominator implicit.  
  Proposed fix: सोलह काल्पनिक मुद्राएँ तुलना के लिए दिखाती हैं कि अकेले संयोग से कितनी अतिरिक्त गोल राशियाँ मिलतीं: हर 100 बिटकॉइन राशियों पर अधिकतम 0.06।
- **F75** (critical, segment 344): “तीन उतनी ही बड़ी हैं” suggests three exchange rates were exactly equal in size. It is the estimates from those rates that were at least as large as the yuan estimate.  
  Proposed fix: युआन का 0.15% उसकी काल्पनिक विनिमय दरों से मिले अनुमानों के दायरे में है (तीन दरों से इतना या इससे बड़ा अनुमान मिला)।
- **F76** (critical, segment 349): “असली जितनी बड़ी काल्पनिक दरें” can be read as comparing exchange-rate levels and as requiring exact equality. The column counts estimates at least as large as the estimate from the real rate.  
  Proposed fix: जिन काल्पनिक दरों से वास्तविक दर के अनुमान जितना या उससे बड़ा अनुमान मिला
- **F77** (critical, segment 364): “हर 100 में से लगभग 2.6 ... उससे अधिक बार” makes 2.6 sound like the total count of matches. “3 ने इतना ही दिया” also implies exact equality for the yuan comparisons.  
  Proposed fix: “2.57% का अर्थ है कि $10,000 से कम की राशियों में, हर 100 पर संयोग के अनुमान से लगभग 2.6 अधिक राशियाँ डॉलर में गोल संख्याओं पर आईं।” For the yuan parenthesis, use “(उसकी 16 काल्पनिक विनिमय दरों में से 3 से इतना या इससे बड़ा अनुमान मिला)।”
- **F78** (critical, segment 365): The second “$30,000 से ऊपर,” attached to 0.04, excludes the endpoint that “from $30,000 up” includes. The first occurrence corresponds to the English “above” and need not change.  
  Proposed fix: $30,000 या उससे अधिक की राशियों के लिए 0.04 उस आकार-वर्ग के भीतर की दर है, बड़ी गोल राशियों की गिनती नहीं।
- **F79** (critical, segment 366): “जो संयोग से अधिक राउंड था” can mean that amounts were rounder in degree, rather than more numerous than expected. “पढ़े नहीं जा सकते” makes the euro limitation sound like a display problem.  
  Proposed fix: “हर बिंदु एक साल का है और दिखाता है कि संयोग के अनुमान से अधिक मिली गोल राशियाँ उस साल की गिनी गई राशियों का कितना हिस्सा थीं।” Later use “2020 से 2022 के मान खाली बिंदुओं से दिखाए गए हैं। उनकी व्याख्या नहीं की जा सकती, क्योंकि हमारी पद्धति उन सालों में यूरो के लिए एक ज्ञात कृत्रिम प्रभाव पैदा करती है। 2026 के आँकड़े 30 नवंबर तक के हैं।”
- **F80** (critical, segment 369): “डॉलर माप पर इससे मेल खाता है” can imply that the earlier study agrees with the present one. The English discloses overlap on the measure, not independent agreement.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">हमारे पिछले अध्ययन</a> में डॉलर का जो माप इस्तेमाल हुआ था, वही इस अध्ययन में भी शामिल है।
- **F81** (critical, segment 371): “तुलना करनी होगी ... अलग होंगे” turns a hypothetical comparison and its confounding differences into future statements.  
  Proposed fix: इन दोनों वजहों में फ़र्क़ करने के लिए अलग-अलग डिफ़ॉल्ट मुद्राओं वाले वॉलेटों से आई राशियों की तुलना करनी पड़ती। तब भी फ़र्क़ सिर्फ़ डिफ़ॉल्ट मुद्राओं का न होता; उनके उपयोगकर्ता और सेवाएँ भी अलग होते।
- **F82** (major, segment 373): “पद्धति की एक सनक” suggests a whim rather than a methodological artefact. “एक सख़्त रूप” drops the comparison, and “हाल के यूरो” no longer clearly names the recent pattern being tested.  
  Proposed fix: उस शुरुआती संकेत का बड़ा हिस्सा हमारी पद्धति से पैदा हुआ था, जिसे हमने सुधारा। फिर माप के एक अधिक सख़्त रूप में यूरो का हाल का पैटर्न उस दायरे में आया जो संयोग से भी बन सकता था। In the last sentence use “माप का अधिक सख़्त रूप वहाँ दोबारा नहीं चलाया गया।”
- **F83** (major, segment 392): “राउंड राशियों पर निकटवर्ती और अपेक्षित गिनतियाँ” does not explain what the two published counts count in this standalone dataset description.  
  Proposed fix: हर दिन, मुद्रा या काल्पनिक दर और आकार-वर्ग के लिए, गोल संख्याओं के पास मिली राशियों की गिनती, वहाँ अपेक्षित राशियों की गिनती और पात्र आउटपुट की संख्या। इनमें अलग-अलग लेनदेनों, राशियों या पतों का विवरण नहीं है।
- **F84** (critical, segment 395): “कोई भी शोध निष्कर्ष नहीं बदल सकती” extends the limitation to any empirical finding. The English says the checks cannot change the classified research outcome.  
  Proposed fix: “इनमें से कोई भी जाँच प्रोटोकॉल के तहत तय शोध परिणाम को नहीं बदल सकती।”
- **F85** (major, segment 399): “कृत्रिम परीक्षणों” can sound as if the tests themselves were artificial or fabricated. Here the tests were run on synthetic data.  
  Proposed fix: 100 में से 1 के नमूने पर खोजबीन, बाहरी AI समीक्षा के दो दौर और कृत्रिम डेटा पर परीक्षण
- **F86** (major, segment 414): “हर निष्कर्ष का उत्तर दिया गया” conflates findings raised by reviewers with the study’s own findings.  
  Proposed fix: पूरा (11 दिसंबर 2026): पद्धति और संपादकीय समीक्षा का पहला दौर; समीक्षा में उठाए गए हर बिंदु का उत्तर दिया गया।
- **F87** (major, segment 420): “मास्क-सजग” is a literal calque that does not tell the reader that the measure accounts for the excluded parts.  
  Proposed fix: <a href="/methods/measures/#round-currency-net-masked">किसी मुद्रा में गोल राशियाँ: संयोग का अनुमान घटाकर और गणना से हटाए गए हिस्सों को ध्यान में रखकर</a> <span class="muted">(संस्करण 1)</span>

## Could not verify

- In segments 334 and 339, the English alt text does not explicitly say that the 0.06 maximum refers to the euro’s comparison rates. Segment 344 and the table suggest that reading, but the Hindi should not silently resolve the scope without confirmation.
- In segment 127, the English shorthand “the protocol's quarter” does not explicitly identify the reference quantity for the one-quarter threshold. The protocol itself was not supplied.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 7, 8, 12, 15, 16, 24, 25, 27, 33, 39, 53, 66, 114, 310, 311, 312, 315, 334, 339, 368] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The revised segments do not always distinguish the measured excess from the total count, preserve the limits of the evidence, or make the chart comparisons clear on their own.

- **F88** (major, segment 2): “यूरो, येन, पाउंड या युआन की तुलना में” compares round dollar figures with currencies, without saying that the comparison is with round figures in those currencies. The description needs to make both sides of the comparison clear on its own.  
  Proposed fix: 2020 से नवंबर 2026 तक, $10,000 से कम की बिटकॉइन राशियों का जमाव डॉलर की राउंड संख्याओं पर यूरो, येन, पाउंड या युआन की राउंड संख्याओं के मुक़ाबले कहीं ज़्यादा था। ये राशियाँ किसने तय कीं, यह मालूम नहीं।
- **F89** (major, segment 6): “सब जोड़ने पर” can suggest adding the monetary amounts together, and “इन ढेरों को गिन सकता है” suggests counting clusters rather than counting the observations that make up those clusters.  
  Proposed fix: अब कल्पना कीजिए कि ऐसे मामले कई मिलियन हों। इन मामलों को एक साथ देखने पर किसी मुद्रा में $50 या €100 जैसी राउंड संख्याओं पर राशियों का जमाव दिख सकता है। किसी एक राशि से हम यह नहीं बता सकते कि वह किस मुद्रा में तय की गई थी। लेकिन रिकॉर्ड सार्वजनिक है, इसलिए कोई भी गिन सकता है कि ऐसी संख्याओं पर कितनी राशियाँ दर्ज हुईं। हमने यही गिना। हमने पाँच मुद्राओं के लिए गिना: डॉलर, यूरो, येन, पाउंड और युआन।
- **F90** (critical, segment 7): “लगभग 2.7 राशियाँ … बैठी थीं, उससे ज़्यादा” makes 2.7 read as the total number per 100 on round dollar figures. It is the excess over the count expected from figures just above and below.  
  Proposed fix: डॉलर का संकेत साफ़ दिखा: $10,000 से कम की हर 100 राशियों में, $50 जैसी राउंड डॉलर संख्याओं पर उनके ठीक ऊपर और नीचे की राशियों के आधार पर जितनी उम्मीद थी, उससे लगभग 2.7 अधिक राशियाँ दर्ज हुईं।
- **F91** (major, segment 8): “एक छोटा ढेर” suggests one discrete pile. The finding is a small excess at round euro figures, not one isolated cluster.  
  Proposed fix: 2023 से नवंबर 2026 तक, यूरो की राउंड संख्याओं पर अपेक्षा से थोड़ी अधिक राशियाँ दर्ज हुईं।
- **F92** (major, segment 12): “अपने आसपास की राशियों” makes the neighboring values sound like neighbors of the Bitcoin amounts in general. The comparison is between round dollar figures and the values beside those figures.  
  Proposed fix: <b>2020 से नवंबर 2026 तक, $10,000 से कम की बिटकॉइन राशियाँ डॉलर की राउंड संख्याओं पर उनके ठीक आसपास की संख्याओं की तुलना में ज़्यादा बार दर्ज हुईं; यूरो, येन, पाउंड और युआन की राउंड संख्याओं पर ऐसी अतिरिक्त राशियाँ कहीं कम थीं।</b>
- **F93** (major, segment 15): “राशियाँ … ढेर बनाती रहीं” makes the amounts sound as though they kept building up a pile over time, rather than describing where the recorded values clustered.  
  Proposed fix: यह राशियों से दिखा, लोगों से नहीं: 2020 से बिटकॉइन राशियों का जमाव डॉलर में $50 जैसी राउंड संख्याओं पर दिखा।
- **F94** (critical, segment 16): “अतिरिक्त राशियाँ … लगभग 13 गुना थीं” can be read as a ratio of monetary sizes or raw counts. The comparison is between the measured excess shares.  
  Proposed fix: 2023 से नवंबर 2026 तक $10,000 से कम की बिटकॉइन राशियों में, डॉलर की राउंड संख्याओं पर अपेक्षा से अधिक दर्ज हुई राशियों का हिस्सा यूरो की राउंड संख्याओं पर मिले ऐसे हिस्से का लगभग 13 गुना था।
- **F95** (major, segment 25): “राउंड डॉलर आँकड़े … उभरकर दिखे” sounds like a comparison of rounded currency statistics. On its own, the chart title does not clearly say that Bitcoin amounts clustered more at round dollar values than at round euro values.  
  Proposed fix: बिटकॉइन राशियों का जमाव यूरो की राउंड संख्याओं के मुक़ाबले डॉलर की राउंड संख्याओं पर कहीं ज़्यादा साफ़ दिखा
- **F96** (critical, segment 27): “हर 100 में … 2.57 रहीं” makes 2.57 and the other values read like total counts, not differences from the nearby-value comparison. “इतना या इससे ज़्यादा” adds an explicit ‘or more’ to ‘gave as much,’ and “मनगढ़ंत” suggests fabrication rather than exchange rates constructed for a check.  
  Proposed fix: बार चार्ट, 2023 से नवंबर 2026 तक, केवल $10,000 से कम की बिटकॉइन राशियाँ। डॉलर की राउंड संख्याओं पर, उनके आसपास की संख्याओं के आधार पर जितनी अपेक्षा थी, उससे हर 100 राशियों में 2.57 अधिक राशियाँ दर्ज हुईं। इसी तरह मापा गया अंतर यूरो में 0.19, युआन में 0.15 (इसे पैटर्न नहीं माना गया: युआन की 16 काल्पनिक विनिमय दरों में से 3 पर भी इतना अंतर मिला), येन में −0.01 और पाउंड में −0.09 था। यानी येन और पाउंड में राउंड संख्याओं पर अपेक्षा से अधिक राशियाँ नहीं मिलीं।
- **F97** (critical, segment 33): “हर 100 में … 2.57 रहीं” makes 2.57 and the other values read like total counts, not differences from the nearby-value comparison. “इतना या इससे ज़्यादा” adds an explicit ‘or more’ to ‘gave as much,’ and “मनगढ़ंत” suggests fabrication rather than exchange rates constructed for a check.  
  Proposed fix: बार चार्ट, 2023 से नवंबर 2026 तक, केवल $10,000 से कम की बिटकॉइन राशियाँ। डॉलर की राउंड संख्याओं पर, उनके आसपास की संख्याओं के आधार पर जितनी अपेक्षा थी, उससे हर 100 राशियों में 2.57 अधिक राशियाँ दर्ज हुईं। इसी तरह मापा गया अंतर यूरो में 0.19, युआन में 0.15 (इसे पैटर्न नहीं माना गया: युआन की 16 काल्पनिक विनिमय दरों में से 3 पर भी इतना अंतर मिला), येन में −0.01 और पाउंड में −0.09 था। यानी येन और पाउंड में राउंड संख्याओं पर अपेक्षा से अधिक राशियाँ नहीं मिलीं।
- **F98** (critical, segment 66): Both instances of “$30,000 से ऊपर” exclude exactly $30,000. ‘From $30,000 up’ includes it.  
  Proposed fix: दोनों जगह “$30,000 से ऊपर” की जगह “$30,000 या उससे अधिक” लिखें।
- **F99** (major, segment 310): “राउंड डॉलर राशियाँ Bitcoin में … दिखीं” can suggest that dollar-denominated amounts appear in Bitcoin. The chart title should say that the Bitcoin amounts matched round dollar values.  
  Proposed fix: $50 जैसी राउंड डॉलर राशियों से बिटकॉइन राशियों का मेल हर साल उम्मीद से ज़्यादा बार दिखा
- **F100** (major, segment 311): “आसपास की राशियों की तुलना में राउंड डॉलर आँकड़ों पर राशियाँ” does not clearly distinguish the Bitcoin amounts being counted from the round and nearby dollar values used to group them.  
  Proposed fix: डॉलर की राउंड संख्याओं और उनके आसपास की संख्याओं पर दर्ज बिटकॉइन राशियों की गिनती की तुलना, साल-दर-साल, 2020 से नवंबर 2026
- **F101** (major, segment 312): “राउंड डॉलर रेखा” and “राउंड यूरो रेखा” do not identify what the lines measure, so “हर 100 में 1.9 से 3.2” can be read as the total rather than the excess. “बिंदु पढ़े नहीं जा सकते” can also suggest a legibility problem rather than a methodological limit.  
  Proposed fix: 2020 से नवंबर 2026 तक $10,000 से कम की बिटकॉइन राशियों का साल-दर-साल चार्ट। डॉलर की राउंड संख्याओं पर अपेक्षा से अधिक दर्ज राशियों की रेखा हर साल शून्य से साफ़ ऊपर है: हर 100 राशियों में 1.9 से 3.2 अतिरिक्त। यूरो की राउंड संख्याओं पर अतिरिक्त राशियों की रेखा 0.4 से नीचे है। 2020 से 2022 के यूरो वाले बिंदुओं की व्याख्या नहीं की जा सकती, क्योंकि इस तरीके से उन सालों के यूरो के नतीजे विकृत हो जाते हैं।
- **F102** (major, segment 315): “राउंड डॉलर रेखा” and “राउंड यूरो रेखा” do not identify what the lines measure, so “हर 100 में 1.9 से 3.2” can be read as the total rather than the excess. “बिंदु पढ़े नहीं जा सकते” can also suggest a legibility problem rather than a methodological limit.  
  Proposed fix: 2020 से नवंबर 2026 तक $10,000 से कम की बिटकॉइन राशियों का साल-दर-साल चार्ट। डॉलर की राउंड संख्याओं पर अपेक्षा से अधिक दर्ज राशियों की रेखा हर साल शून्य से साफ़ ऊपर है: हर 100 राशियों में 1.9 से 3.2 अतिरिक्त। यूरो की राउंड संख्याओं पर अतिरिक्त राशियों की रेखा 0.4 से नीचे है। 2020 से 2022 के यूरो वाले बिंदुओं की व्याख्या नहीं की जा सकती, क्योंकि इस तरीके से उन सालों के यूरो के नतीजे विकृत हो जाते हैं।
- **F103** (critical, segment 334): “युआन और येन अपनी मनगढ़ंत दरों से ऊपर नहीं रहे” can mean that neither beat any of its comparison results; the finding is that neither beat all of them. The alt text also compares the measured excess with exchange rates themselves, rather than with the results obtained using those rates, and “मनगढ़ंत” suggests fabrication.  
  Proposed fix: $10,000 से कम की बिटकॉइन राशियों का बिंदु चार्ट, 2023 से नवंबर 2026। जाँच के लिए हर मुद्रा का हिसाब 16 काल्पनिक विनिमय दरों पर दोबारा लगाया गया। यूरो के लिए हर 100 राशियों में 0.19 अतिरिक्त राउंड राशियाँ मिलीं। यह नतीजा यूरो की सभी 16 काल्पनिक दरों से मिले नतीजों से अधिक था। युआन और येन में ऐसा नहीं हुआ। पाउंड का नतीजा उसकी अपनी काल्पनिक दरों से मिले नतीजों से नीचे रहा।
- **F104** (critical, segment 339): “युआन और येन अपनी मनगढ़ंत दरों से ऊपर नहीं रहे” can mean that neither beat any of its comparison results; the finding is that neither beat all of them. The alt text also compares the measured excess with exchange rates themselves, rather than with the results obtained using those rates, and “मनगढ़ंत” suggests fabrication.  
  Proposed fix: $10,000 से कम की बिटकॉइन राशियों का बिंदु चार्ट, 2023 से नवंबर 2026। जाँच के लिए हर मुद्रा का हिसाब 16 काल्पनिक विनिमय दरों पर दोबारा लगाया गया। यूरो के लिए हर 100 राशियों में 0.19 अतिरिक्त राउंड राशियाँ मिलीं। यह नतीजा यूरो की सभी 16 काल्पनिक दरों से मिले नतीजों से अधिक था। युआन और येन में ऐसा नहीं हुआ। पाउंड का नतीजा उसकी अपनी काल्पनिक दरों से मिले नतीजों से नीचे रहा।
- **F105** (critical, segment 368): “इसके अनुरूप है कि कुछ राशियाँ डॉलर में तय हुईं” can read as treating dollar-setting as a fact. The English says the observed pattern fits that possibility; it does not establish how the amounts were set.  
  Proposed fix: यह पैटर्न इस संभावना के अनुरूप है कि कुछ राशियाँ डॉलर में तय की गई हों, चाहे भेजने वाले ने तय की हों या सॉफ़्टवेयर ने। रिकॉर्ड से यह नहीं पता चलता कि इन दोनों में से किसने तय किया।

## Minimal-diff review, 2026-12-29

Segments [103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The link label should make clear that the current study provides context for the linked study.

- **F106** (major, segment 103): “इसे संदर्भ देता है” can read as a reference to the linked study rather than a statement that the current study provides background for understanding it.  
  Proposed fix: <b>जिस अध्ययन को समझने के लिए यह पृष्ठभूमि देता है:</b>

## Minimal-diff review, 2027-01-01

Segments [107, 380, 381] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 107 changes the scope of the question and drops the study period from the Hindi rendering of the linked title.

- **F107** (major, segment 107): “जल्दी खर्च हुए” turns the open question “Are … spent sooner?” into a question about what happened in the past.  
  Proposed fix: Replace “जल्दी खर्च हुए” with “जल्दी खर्च होते हैं”.
- **F108** (major, segment 107): “बेतरतीब राशियों” can suggest random or haphazard amounts. “Ragged amounts” means dollar amounts that are not round.  
  Proposed fix: Replace “बेतरतीब राशियों वाले सिक्कों से” with “गैर-राउंड डॉलर राशियों पर बने सिक्कों से”.
- **F109** (critical, segment 107): The Hindi title “[बड़े बिटकॉइन सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, पर हाल में यह अंतर घटा है]” omits the 2014–25 study period and explicitly names smaller coins as the comparison group, which the English title does not do.  
  Proposed fix: <span class="muted">साथ में देखें: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़े बिटकॉइन सिक्के ज़्यादा खर्च हुए, लेकिन हाल में यह अंतर कम रहा]।</span>
