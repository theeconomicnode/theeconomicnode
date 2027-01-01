# Translation review: /hi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3ac37520e3b629b0840d7fb6be144213a558567ba7e98ba7da0a1e2895b61221`; 42502 tokens in, 14402 out; about $0.23.

## Verdict

Only after the fixes below. The Hindi description omits the finding for faster blocks, several passages blur the difference between an unresolved result and a negative one, and some chart and methods text misidentifies what was measured or compared.

## Findings

- **F1** (critical, segment 2): “ब्लॉक धीमे आने पर” gives only half the finding: it omits that fees fell when blocks came faster. It also drops the standalone explanation that blocks are batches of transactions.  
  Proposed fix: 2016–2024 में, जब Bitcoin के लेनदेन के समूह (ब्लॉक) धीमी दर से आए, तो जगह की हर इकाई का शुल्क बढ़ा, और जब वे तेज़ दर से आए, तो शुल्क घटा। सबसे बड़ा बदलाव सबसे सस्ती जगह के शुल्क में था। यह तय नहीं हुआ कि पूरे भरे ब्लॉकों या बड़े माइनरों का कोई असर था या नहीं।
- **F2** (major, segment 7): “अंदर जगह पाने की चालू दर” does not clearly identify the going fee for getting a transaction into a block; it can sound like an admission rate.  
  Proposed fix: इसलिए हमने एक सीधा सवाल पूछा। जब ब्लॉक धीमी दर से आए, तो उनमें लेनदेन के लिए जगह पाने की प्रचलित शुल्क दर का क्या हुआ?
- **F3** (critical, segment 14): “ब्लॉक की सबसे सस्ती दसवें हिस्से की जगह” obscures the denominator: the 79% figure is for the cheapest tenth of a block’s space. The 16% figure is for the corresponding dearest tenth.  
  Proposed fix: <b>सबसे कम शुल्क सबसे ज़्यादा बढ़े:</b> ब्लॉक की जगह के सबसे सस्ते दसवें हिस्से के लिए लगभग 79% ज़्यादा और सबसे महँगे दसवें हिस्से के लिए 16% ज़्यादा। हर <a href="#evidence">दायरे</a> का निचला सिरा भी शून्य से ऊपर है।
- **F4** (critical, segment 16): “जगह रोक सकते थे” expresses what miners were able to do, not the hypothesis that they might actually have withheld space.  
  Proposed fix: हो सकता है कि Bitcoin के लेनदेन के ब्लॉक जोड़ने वाले माइनरों ने शुल्क बढ़ाने के लिए जगह रोकी हो। यह अध्ययन नहीं बता सकता कि किसी ने ऐसा किया या नहीं।
- **F5** (major, segment 17): “सस्ता सिरा सबसे ज़्यादा क्यों हिला” is a literal rendering that leaves readers guessing what changed.  
  Proposed fix: आगे: सबसे कम शुल्क दरों में सबसे बड़ा बदलाव क्यों आया हो सकता है, और डेटा क्या नहीं बता सकता।
- **F6** (major, segment 21): “सस्ता सिरा सबसे ज़्यादा हिला” does not clearly say that the fee rates at the low end changed the most.  
  Proposed fix: और सबसे कम शुल्क दरों में सबसे बड़ा बदलाव आया।
- **F7** (major, segment 25): In the standalone alt text, “हर एक” has no clear referent, and “सस्ता सिरा” and “महँगा सिरा” leave the reader to guess that these are levels of the fee market.  
  Proposed fix: बार चार्ट: 2016 से 2024 की जिन दो-सप्ताह की अवधियों में Bitcoin ने रोज़ 10% कम ब्लॉक बनाए, उनमें ब्लॉक की जगह की शुल्क दर कितनी ज़्यादा थी। कम शुल्क वाले हिस्से में +79% (46% से 104%), बीच में यानी सामान्य शुल्क दर पर +36% (21% से 46%), और ऊँचे शुल्क वाले हिस्से में +16% (8% से 24%)। कोष्ठक में हर अनुमान का 95% अंतराल है।
- **F8** (major, segment 29): “दायरा जो डेटा खुला छोड़ता है” is a literal rendering that can sound like a range the data omit rather than the uncertainty shown by the lines.  
  Proposed fix: बार शून्य से शुरू होते हैं। पतली रेखाएँ: आँकड़ों के आधार पर अनुमान की अनिश्चितता का दायरा (95%)।
- **F9** (major, segment 30): In this repeated alt text, “हर एक” has no clear referent, and “सस्ता सिरा” and “महँगा सिरा” do not clearly identify levels of the fee market.  
  Proposed fix: बार चार्ट: 2016 से 2024 की जिन दो-सप्ताह की अवधियों में Bitcoin ने रोज़ 10% कम ब्लॉक बनाए, उनमें ब्लॉक की जगह की शुल्क दर कितनी ज़्यादा थी। कम शुल्क वाले हिस्से में +79% (46% से 104%), बीच में यानी सामान्य शुल्क दर पर +36% (21% से 46%), और ऊँचे शुल्क वाले हिस्से में +16% (8% से 24%)। कोष्ठक में हर अनुमान का 95% अंतराल है।
- **F10** (major, segment 34): “खुला छूटा दायरा” sounds like a range that was left out, not the uncertainty range plotted by the thin lines.  
  Proposed fix: पतली रेखाएँ: अनुमान की अनिश्चितता का दायरा (95%)।
- **F11** (critical, segment 48): “थोड़ा देते हैं; कुछ बहुत” turns offers into amounts actually paid. “सबसे सस्ती दसवें हिस्से की जगह” also obscures that the statistic is the cutoff for the cheapest tenth of the block’s space, not an average within it.  
  Proposed fix: शुल्क बाज़ार में एक ही दर नहीं होती। कुछ लेनदेन जगह की हर इकाई के लिए कम शुल्क की पेशकश करते हैं, तो कुछ ज़्यादा। कम शुल्क वाले हिस्से की दर में कहीं बड़ा बदलाव आया: ब्लॉक 10% धीमी दर से आने पर यह लगभग 79% ज़्यादा थी, जबकि ऊँचे शुल्क वाले हिस्से में दर लगभग 16% ज़्यादा थी। कम शुल्क वाले हिस्से की दर से हमारा मतलब उस शुल्क दर से है जो किसी ब्लॉक की जगह के सबसे सस्ते दसवें हिस्से की सीमा तय करती है। यह सीमा है, औसत नहीं। हम इस दर का सभी ब्लॉकों में सामान्य मान लेते हैं।
- **F12** (critical, segment 51): “जब Bitcoin धीमा चला, तो 124 में से 78” leaves it unclear whether all 124 periods were slower or whether 124 is the total number of periods studied.  
  Proposed fix: Bitcoin की रफ़्तार जिन 124 दो-सप्ताह की अवधियों में धीमी रही, उनमें से 78 में उसका सामान्य शुल्क बढ़ा।
- **F13** (major, segment 53): “उतनी धीमी अवधि” makes the period itself sound slower, obscuring what the horizontal position measures.  
  Proposed fix: बिंदु जितना दाईं ओर है, उस अवधि में रोज़ बनने वाले ब्लॉकों की दर पिछली अवधि के मुक़ाबले उतनी ही कम थी।
- **F14** (major, segment 68): “उतनी धीमी अवधि” does not identify what was slower in this standalone alt text.  
  Proposed fix: बिंदु जितना दाईं ओर है, उस अवधि में रोज़ बनने वाले ब्लॉकों की दर पिछली अवधि के मुक़ाबले उतनी ही कम थी।
- **F15** (critical, segment 88): “अध्ययन किए गए सालों के बीच के मुक़ाबले” reads as a comparison with the chronological midpoint, not with the median share of full blocks in the study window. “पूरे भरे ब्लॉकों का बड़ा हिस्सा” also obscures that the denominator is all blocks in a period.  
  Proposed fix: क्या असर तब ज़्यादा था जब पूरी तरह भरे ब्लॉकों का अनुपात अध्ययन के सालों की माध्यिका से ज़्यादा था? क्या असर तब ज़्यादा था जब कुछ बड़े माइनिंग पूलों ने ज़्यादातर ब्लॉक खोजे? डेटा से दोनों में से किसी भी सवाल का जवाब तय नहीं हुआ।
- **F16** (major, segment 91): In “कीमत में हुए बदलाव को ध्यान में रखा, जो … असर डालती है”, the singular feminine verb points to the price itself rather than to price movements as the influence on both mining and demand.  
  Proposed fix: हमने bitcoin की कीमत में हुए बदलावों को ध्यान में रखा, क्योंकि ये माइनिंग और लेनदेन की माँग दोनों पर असर डालते हैं।
- **F17** (major, segment 95): The citation “लेनदेन भुगतान क्यों नहीं होता” drops the English wording for a linked TEN note and can be read as saying that a transaction is never a payment, rather than distinguishing the two concepts.  
  Proposed fix: <a href="/methods/notes/when-a-transaction-is-not-a-payment/">why a transaction is not a payment [लेनदेन और भुगतान एक ही चीज़ क्यों नहीं हैं]</a>
- **F18** (critical, segment 97): In “2027 पर एक नियोजित जाँच, जिसे किसी ने नहीं देखा है”, the relative clause attaches to the check. The disclosure is that nobody has seen the 2027 data.  
  Proposed fix: 2027 के डेटा पर एक जाँच की योजना है। यह डेटा किसी ने नहीं देखा है और जाँच अभी नहीं हुई है। डेटा देखने से पहले जाँच के नियम तय किए जाएँगे।
- **F19** (major, segment 102): “उसके ऊपर के लेनदेन” does not clearly identify transactions offering a rate above the floor; “क्या पेशकश करते हैं” leaves what they offer unclear.  
  Proposed fix: जब शुल्क सबसे निचले स्तर (देखी गई सबसे कम दर) पर टिके हों, तब ब्लॉक की कितनी जगह खाली रहती है, और उस स्तर से ऊपर वाले लेनदेन किस दर पर शुल्क देने की पेशकश करते हैं?
- **F20** (critical, segment 110): “हमारा परीक्षण … तय नहीं हो सका” suggests the test itself could not be settled or specified. It was run; its outcome was unresolved.  
  Proposed fix: हमने यह पूर्वानुमान परखा कि माइनिंग ज़्यादा केंद्रित होने पर जगह रोकने से शुल्क ज़्यादा संवेदनशील हो जाते। इस परीक्षण का नतीजा तय नहीं हुआ, और यहाँ किसी के इरादे को नहीं मापा गया है।
- **F21** (critical, segment 112): “गुंजाइश कम रही होगी” makes the limited room to respond sound probable rather than possible. “प्रमाण के रूप में नहीं गिनते” can mean only that the years are not counted as proof, while the English excludes them as evidence on either side.  
  Proposed fix: बाज़ार के मध्य की शुल्क दर ज़्यादातर सबसे निचले स्तर (डेटा में देखी गई सबसे कम दर) पर थी। हो सकता है कि इस स्तर पर आपूर्ति में बदलाव के साथ उस दर के बदलने की गुंजाइश कम रही हो। हम उन सालों को अलग से दिखाते हैं और उन्हें किसी भी पक्ष के साक्ष्य में शामिल नहीं करते।
- **F22** (critical, segment 130): “बार की ऊपरी सीमा &lt; −0.5” makes the upper bound a property of the threshold. The 95% interval’s upper bound is what is compared with the threshold of −0.5.  
  Proposed fix: H1 माध्यिका शुल्क दर की ढलान -2.89 (95% अंतराल -3.62 से -1.82; नियम: अंतराल की ऊपरी सीमा &lt; −0.5): <b>समर्थित</b>।
- **F23** (major, segment 132): “H2 और H1b उसे सीमित करते हैं” and “नतीजे … से सीमित” present both results as restrictions on scope. H1b adds a supported qualification about where the response was stronger. “पहले से तय … नतीजे” can also imply that the result, rather than the check, was picked in advance.  
  Proposed fix: पहले से तय व्याख्या-नियम के तहत (H3 तय नहीं: संबंध और भराव तक सीमित रहें और H2 व H1b के नतीजों को ध्यान में रखें), भराव वाला कथन हटा दिया जाता है क्योंकि H2 को समर्थन नहीं मिला। निष्कर्ष में संबंध बताया जाता है, साथ ही कम शुल्क वाले हिस्से के लिए पूर्व-निर्धारित जाँच का समर्थित नतीजा (H1b) भी दिया जाता है। भराव को निष्कर्ष के रूप में नहीं बताया गया है।
- **F24** (critical, segment 140): “भरे होने पर” makes H2 sound like a rule for full blocks rather than a comparison with periods in which blocks were less full.  
  Proposed fix: H2 का नियम एकतरफ़ा है (ब्लॉक ज़्यादा भरे होने पर प्रतिक्रिया तय सीमा तक मज़बूत होनी चाहिए)।
- **F25** (major, segment 141): “पुनर्मूल्यांकन” can mean reevaluation without changing the rate; repricing means changing it. “पुष्ट शुल्क दरों” suggests the rates were independently verified, rather than that they are rates for transactions included in blocks.  
  Proposed fix: वॉलेट की पहले से तय शुल्क दरें और उनमें बदलाव, एक्सचेंज के एक साथ किए गए भुगतान और सेवाओं की माँग, शुल्क बढ़ाना और पैकेज का चयन, तथा SegWit जैसे प्रोटोकॉल बदलाव ब्लॉकों में शामिल लेनदेन की शुल्क दरों के मिश्रण को या किसी ब्लॉक में समा सकने वाली मात्रा को बदल सकते हैं। इनमें से कुछ का असर मुख्यतः कम शुल्क वाले हिस्से पर पड़ सकता है।
- **F26** (critical, segment 141): “दूसरी अवधि की bitcoin कीमत वापसी” suggests that a price returned to an earlier level. The model uses the second period’s price return, a relative change in price.  
  Proposed fix: दूसरी अवधि में bitcoin की कीमत में हुए सापेक्ष बदलाव को ध्यान में रखने से लेनदेन की माँग, अस्थिरता या बाज़ार की परिस्थितियों में बदलाव, माँग पर पड़ने वाले साझा झटकों या अलग-अलग दौरों के अंतर का नियंत्रण नहीं होता।
- **F27** (critical, segment 143): “भरे हुए … ढीले” loses the comparative group labels on the point estimates and could be read as comparing full blocks with loose blocks rather than periods with relatively more or fewer full blocks.  
  Proposed fix: बिंदु अनुमान (ज़्यादा भरे ब्लॉकों वाली अवधियाँ: -3.39; कम भरे ब्लॉकों वाली अवधियाँ: -1.98)
- **F28** (critical, segment 146): “कीमत वापसी” misidentifies the price-return control. “प्रति-दिन-ब्लॉक के हर लघुगणक बिंदु पर” also makes it hard to tell that the denominator is a change in the log of blocks per day.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">निष्कर्ष 1</a> · अवलोकन · <b>समर्थित</b></span><br>2016–2024 में, लगातार कठिनाई अवधियों की तुलना में, bitcoin की कीमत में सापेक्ष बदलाव को ध्यान में रखने पर, रोज़ बनने वाले ब्लॉकों की संख्या में प्रति लघुगणकीय बिंदु बदलाव के साथ माध्यिका शुल्क दर में -2.89 लघुगणकीय बिंदु का बदलाव था (-3.62 से -1.82)।
- **F29** (critical, segment 148): “ज़्यादा भरी माइनस ढीली अवधियों का ढलान” does not clearly subtract one group’s slope from the other group’s slope, and “ढीली अवधियाँ” fails to identify the comparison group.  
  Proposed fix: ज़्यादा भरे ब्लॉकों वाली अवधियों की ढलान में से कम भरे ब्लॉकों वाली अवधियों की ढलान घटाने पर मिला अंतर, माध्यिका शुल्क दर की ढलान के अनुपात में: -49% (-144% से +14%)।
- **F30** (major, segment 151): “लेनदेन भुगतान क्यों नहीं होता” drops the English wording of the cited TEN note and can be mistaken for a claim that transactions are never payments.  
  Proposed fix: <a href="/methods/notes/when-a-transaction-is-not-a-payment/">why a transaction is not a payment [लेनदेन और भुगतान एक ही चीज़ क्यों नहीं हैं]</a>
- **F31** (critical, segment 154): “एक नियोजित जाँच, जिसे किसी ने नहीं देखा है” attaches the unseen-data disclosure to the planned check rather than to the 2027 data.  
  Proposed fix: 2027 के डेटा पर एक जाँच की योजना है। यह डेटा किसी ने नहीं देखा है और जाँच अभी नहीं हुई है। डेटा देखने से पहले जाँच के नियम तय किए जाएँगे।
- **F32** (critical, segment 156): “लगभग दो घंटे तक आगे-पीछे” can be read as clock accuracy relative to actual time. The English says the timestamps can be out of sequence by up to about two hours.  
  Proposed fix: ब्लॉकों के टाइमस्टैम्प माइनर तय करते हैं। ब्लॉक क्रम में बाद में आने वाले किसी ब्लॉक का टाइमस्टैम्प पहले वाले से लगभग दो घंटे तक पीछे हो सकता है। दो सप्ताह की अवधि के मुक़ाबले यह छोटा अंतर है।
- **F33** (critical, segment 158): “कीमत वापसी” misnames the variable used for exclusions and controls. “ठीक माध्यिका पूर्ण-ब्लॉक हिस्से पर … ढीले समूह” also fails to identify clearly which group receives ties.  
  Proposed fix: जिन जोड़ों में कीमत में सापेक्ष बदलाव का मान उपलब्ध नहीं है या शुल्क पर्सेंटाइल शून्य है, उन्हें हटा दिया जाता है। कीमत में सापेक्ष बदलाव और सह-चर दूसरी अवधि के हैं। पूरे भरे ब्लॉकों का अनुपात ठीक माध्यिका के बराबर होने पर अवधि को कम भरे ब्लॉकों वाले समूह में रखा जाता है।
- **F34** (critical, segment 159): “भरे/ढीले का विभाजन विंडो माध्यिका … पर” can be read as a division of individual blocks. The split is between periods, using the median proportion of full blocks across the analysis window.  
  Proposed fix: <b>पूरे भरे ब्लॉकों का अनुपात:</b> किसी अवधि में उन ब्लॉकों का अनुपात जिनका वेट ≥ 3,998,000 WU है। अधिक और कम भराव वाली अवधियों को बाँटने की सीमा पूरी विश्लेषण अवधि में इस अनुपात की माध्यिका (0.095) है।
- **F35** (major, segment 164): “sats प्रति वर्चुअल बाइट” is the first displayed use of sats, but the required gloss is deferred until segment 217.  
  Proposed fix: प्रति वर्चुअल बाइट sats में; एक sat एक bitcoin का सौ मिलियनवाँ हिस्सा है
- **F36** (critical, segment 165): “कीमत वापसी अनुपलब्ध” misidentifies the required data field and therefore the reason a pair is excluded.  
  Proposed fix: वे जोड़े जिनके लिए कीमत में सापेक्ष बदलाव का मान उपलब्ध नहीं है या जिनका शुल्क पर्सेंटाइल शून्य है।
- **F37** (critical, segment 166): “कीमत-वापसी नियंत्रण” does not identify the control as the relative change in price calculated from the closing-price series.  
  Proposed fix: <b>कीमत:</b> रोज़ की BTC/USD बंद भाव की दर, जिसका इस्तेमाल सिर्फ़ कीमत में सापेक्ष बदलाव को नियंत्रण चर के रूप में शामिल करने के लिए किया गया है। फ़ाइल का नाम study.json (स्रोत-विवरण) में है।
- **F38** (major, segment 167): “ऊपर की छूटों के बाद” describes exemptions or concessions rather than the removal of observations under the stated exclusion rules.  
  Proposed fix: 462 पंक्तियाँ, ऊपर बताई गई प्रविष्टियाँ हटाने के बाद
- **F39** (critical, segment 183): “विंडो माध्यिका पूर्ण-ब्लॉक हिस्से (≥ 3,998,000 WU)” makes the WU threshold look like an attribute of a share. It defines which individual blocks count as full; the periods are divided at the median share.  
  Proposed fix: H2: slope(fuller) − slope(slacker), |माध्यिका शुल्क दर की ढलान| के अनुपात में। समूह अध्ययन की विश्लेषण अवधि में पूरे भरे ब्लॉकों के अनुपात की माध्यिका पर बाँटे गए हैं; पूरे भरे ब्लॉक का वेट ≥ 3,998,000 WU है। समर्थित यदि ऊपरी सीमा ≤ −25%; बाकी वर्ग प्रोटोकॉल में हैं।
- **F40** (critical, segment 186): “पाँच परस्पर अलग वर्ग” says the classes differ, not that they are mutually exclusive. “दोनों महत्वपूर्ण रोक की दिशा में” attaches materiality to the restriction, rather than requiring both estimated interactions to be large enough and in the predicted direction.  
  Proposed fix: हर सीमा के लिए पाँच ऐसे वर्ग हैं जिनमें से किसी नतीजे पर केवल एक लागू हो सकता है। समग्र नतीजा रोक के पूर्वानुमान के ‘अनुरूप’ तभी है जब दोनों मापों में असर तय सीमा तक बड़ा हो और उसी दिशा में हो। वह ‘समर्थित नहीं’ तभी है जब दोनों माप विपरीत दिशा में हों या मायने रखने वाली कोई अंतःक्रिया न हो। बाकी मामलों में नतीजा तय नहीं है।
- **F41** (critical, segment 191): “HC1 सामान्य अंतराल” can be read as ordinary intervals rather than intervals based on the normal distribution. “निरपेक्ष” can be read as absolute value, although the signed fullness difference is being reported in slope units rather than as a share.  
  Proposed fix: <b>सामान्य वितरण पर आधारित HC1 अंतराल:</b> माध्यिका शुल्क दर की ढलान -3.56 से -2.22; भराव के अनुसार ढलान का अंतर -2.82 से 0.01 (ढलान की मूल इकाइयों में, अनुपात के रूप में नहीं);
- **F42** (major, segment 197): “दो प्रसंगों को नहीं” suggests the two 2017 episodes are excluded from this study, rather than that the study is not limited to two episodes. “छोटे उतार-चढ़ाव” also makes short-term swings sound small in magnitude.  
  Proposed fix: हमारा अध्ययन दो छोटी अवधियों तक सीमित नहीं है। इसमें नौ सालों में पात्र अवधियों के जोड़े शामिल हैं, और कम व ऊँची शुल्क दरों वाले हिस्सों को अलग-अलग मापा गया है। […] यह क्षमता में दीर्घकालिक बदलाव है, न कि ब्लॉक आने की रफ़्तार में वे अल्पकालिक उतार-चढ़ाव जिनका हम इस्तेमाल करते हैं।
- **F43** (critical, segment 197): “वह परीक्षण तय नहीं हुआ” can mean that the test was not decided on, rather than that a test was conducted and its result remained unresolved.  
  Proposed fix: हमने उनके तंत्र का एक पूर्वानुमान परखा: संकेंद्रण बढ़ने पर आपूर्ति में बदलाव के प्रति शुल्क की प्रतिक्रिया मज़बूत होती है। परीक्षण से यह बात तय नहीं हुई।
- **F44** (critical, segment 198): “इस सवाल को यह तय नहीं छोड़ गया” has a misplaced negation and can be read as saying the question was not left unresolved.  
  Proposed fix: दोनों आवंटन परिदृश्यों में यह पूर्वानुमान परखा गया, लेकिन सवाल का जवाब तय नहीं हुआ।
- **F45** (critical, segment 215): “कीमत वापसी का गुणांक” refers to the wrong quantity; the coefficient is on the price-return control.  
  Proposed fix: कीमत में सापेक्ष बदलाव का गुणांक और हर रिग्रेशन का फ़िट फ़्रीज़ किए गए आउटपुट का हिस्सा नहीं हैं; प्रकाशित अवधि तालिका और स्क्रिप्ट उन्हें दोबारा निकाल सकती हैं।
- **F46** (critical, segment 217): “इस्तेमाल की गई जगह के लिए सबसे ऊँचा शुल्क” can mean the highest total fee, which is not the same as the highest fee per unit of space. “कितने लोग अगले ब्लॉकों में आना चाहते हैं” also makes people, rather than their transactions, the things that enter blocks.  
  Proposed fix: हर ब्लॉक में सीमित जगह है। माइनर आम तौर पर उन लेनदेन को शामिल करते हैं जो इस्तेमाल की गई जगह की हर इकाई पर सबसे ऊँचा शुल्क देते हैं। इसी को <b>शुल्क दर</b> कहते हैं (इसे ब्लॉक की जगह की हर इकाई के लिए sats में मापा जाता है; एक sat एक bitcoin का सौ मिलियनवाँ हिस्सा है)। इसलिए शुल्क दर एक कीमत है: यह इस पर निर्भर करती है कि कितने लोग अपने लेनदेन अगले ब्लॉकों में शामिल कराना चाहते हैं और उन ब्लॉकों में कितनी जगह उपलब्ध है।
- **F47** (major, segment 219): “रोज़ के ब्लॉक … बढ़े और घटे” can sound as though blocks themselves grew or shrank. The chart title is about their number per day.  
  Proposed fix: दो-सप्ताह की अवधियों के बीच Bitcoin में रोज़ बनने वाले ब्लॉकों की संख्या बढ़ी और घटी।
- **F48** (major, segment 221): “असली दो-सप्ताह की अवधियाँ … ऊपर और … नीचे चलीं” makes the periods, rather than the observed block rate, the quantity above or below the target.  
  Proposed fix: Bitcoin के नियमों का लक्ष्य रोज़ 144 ब्लॉक (लेनदेन के समूह) की स्थिर दर है। रेखा दिखाती है कि दो-सप्ताह की अवधियों में रोज़ बनने वाले ब्लॉकों की वास्तविक संख्या इस लक्ष्य से काफ़ी ऊपर भी रही और काफ़ी नीचे भी।
- **F49** (major, segment 223): “असली दो-सप्ताह की अवधियाँ … ऊपर और … नीचे चलीं” does not tell a standalone reader what went above and below the target.  
  Proposed fix: Bitcoin के नियमों का लक्ष्य रोज़ 144 ब्लॉक (लेनदेन के समूह) की स्थिर दर है। रेखा दिखाती है कि दो-सप्ताह की अवधियों में रोज़ बनने वाले ब्लॉकों की वास्तविक संख्या इस लक्ष्य से काफ़ी ऊपर भी रही और काफ़ी नीचे भी।
- **F50** (major, segment 229): The singular feminine verb in “जो … असर डालती है” attributes the effects on mining and demand to the price, not its movements.  
  Proposed fix: हमने bitcoin की कीमत में हुए बदलावों को ध्यान में रखा, क्योंकि ये माइनिंग और लेनदेन की माँग दोनों पर असर डालते हैं।
- **F51** (major, segment 232): “सबसे सस्ते लेनदेन सबसे ज़्यादा हिले” sounds as though transactions themselves moved. The heading is about the largest change being at the low end of the fee market.  
  Proposed fix: सबसे कम शुल्क वाले हिस्से की दर सबसे ज़्यादा बदली
- **F52** (major, segment 233): “कुछ लेनदेन … थोड़ा देते हैं; कुछ बहुत” substitutes actual payment for an offer. That distinction matters because the subsequent paragraph treats bidding and selection as separate possible explanations.  
  Proposed fix: कुछ लेनदेन जगह की हर इकाई के लिए कम शुल्क की पेशकश करते हैं, तो कुछ ज़्यादा।
- **F53** (critical, segment 237): “इसलिए वह निर्णायक न हो” can read as a purpose or wish rather than a limitation on what the planned check may establish.  
  Proposed fix: वह जाँच अभी नहीं हुई है। एक साल से दो-सप्ताह की अवधियों के केवल लगभग 26 जोड़े मिलते हैं, इसलिए हो सकता है कि उससे कोई निर्णायक नतीजा न निकले।
- **F54** (critical, segment 239): “प्रतिक्रिया, अगर कुछ था तो, कमज़ोर थी” makes the qualification sound as if it concerns whether any reaction existed. It concerns the direction of a possible difference in response.  
  Proposed fix: दोनों मापों के अनुमान जगह रोकने वाले पूर्वानुमान की विपरीत दिशा में थे: अगर प्रतिक्रिया में कोई फ़र्क़ था, तो माइनिंग ज़्यादा केंद्रित होने पर वह कमज़ोर होने की ओर था।
- **F55** (critical, segment 240): “शुल्क साफ़ तौर पर ज़्यादा नहीं बढ़ाए” can mean that the data clearly showed no larger increase. The headline says a larger increase was not clearly established.  
  Proposed fix: यह स्पष्ट नहीं हुआ कि Bitcoin के ज़्यादा भरे ब्लॉकों ने शुल्क में ज़्यादा बढ़ोतरी की
- **F56** (critical, segment 241): “मतलब साफ़ तौर पर ऊँचे शुल्क नहीं था” puts the clarity on the negative result, rather than saying that a link to higher fees was unclear.  
  Proposed fix: ब्लॉक Bitcoin के लेनदेन के समूह हैं। यह स्पष्ट नहीं हुआ कि ज़्यादा भरे ब्लॉकों के साथ शुल्क ऊँचे थे।
- **F57** (critical, segment 242): “शुल्क साफ़ तौर पर ज़्यादा नहीं बढ़े” can say that fees clearly did not rise more. “95% निश्चित दायरों” also attaches certainty to the ranges themselves in this standalone alt text.  
  Proposed fix: 2016–2024 के अनुमान बिंदुओं से दिखाए गए हैं, साथ में उनके 95% वाले दायरे हैं। यह स्पष्ट नहीं हुआ कि शुल्क तब ज़्यादा बढ़े जब ब्लॉक (लेनदेन के समूह) ज़्यादा भरे थे या कुछ बड़े माइनरों ने ज़्यादातर ब्लॉक बनाए। किसी भी दायरे से इन सवालों का जवाब तय नहीं हुआ।
- **F58** (critical, segment 247): “मज़बूत शुल्क प्रतिक्रिया … कमज़ोर” omits the comparison. The signs indicate a response stronger or weaker than the usual response, not an absolutely strong or weak response.  
  Proposed fix: शून्य के बाईं ओर: सामान्य से ज़्यादा मज़बूत शुल्क प्रतिक्रिया। दाईं ओर: सामान्य से कम मज़बूत प्रतिक्रिया।
- **F59** (critical, segment 248): The repeated alt text again turns “did not clearly rise more” into a possible claim that fees clearly did not rise more, and “95% निश्चित दायरों” gives an unclear account of the ranges.  
  Proposed fix: 2016–2024 के अनुमान बिंदुओं से दिखाए गए हैं, साथ में उनके 95% वाले दायरे हैं। यह स्पष्ट नहीं हुआ कि शुल्क तब ज़्यादा बढ़े जब ब्लॉक (लेनदेन के समूह) ज़्यादा भरे थे या कुछ बड़े माइनरों ने ज़्यादातर ब्लॉक बनाए। किसी भी दायरे से इन सवालों का जवाब तय नहीं हुआ।
- **F60** (critical, segment 253): “मज़बूत … कमज़ोर” again drops the comparison with the usual fee response, which is what the direction from zero represents.  
  Proposed fix: शून्य के बाईं ओर: सामान्य से ज़्यादा मज़बूत शुल्क प्रतिक्रिया। दाईं ओर: सामान्य से कम मज़बूत प्रतिक्रिया।
- **F61** (critical, segment 254): “ऊँचा माप पूरी तरह … निचला माप शून्य को पार करता है” can refer to the point estimates or their numerical ranking. It is the uncertainty ranges for the upper- and lower-bound concentration scenarios that lie to the right of or cross zero. “मज़बूत … कमज़ोर” also drops the comparison with the usual response.  
  Proposed fix: शून्य के बाईं ओर सामान्य से ज़्यादा मज़बूत प्रतिक्रिया है, और दाईं ओर सामान्य से कम मज़बूत प्रतिक्रिया। […] संकेंद्रण के लिए हमारे नियम में ज़रूरी था कि दोनों माप एक ही दिशा दिखाएँ और असर पर्याप्त बड़ा हो तथा पूर्वानुमान की दिशा में हो। ऊपरी सीमा वाले माप का पूरा दायरा शून्य के दाईं ओर है (सामान्य से कम मज़बूत प्रतिक्रिया, जगह रोकने के पूर्वानुमान के उलट)। निचली सीमा वाले माप का दायरा शून्य को पार करता है, इसलिए यह सवाल भी तय नहीं हुआ।
- **F62** (critical, segment 265): “मज़बूत शुल्क प्रतिक्रिया … कमज़ोर” labels the response in absolute terms. What matters is whether it strengthened or weakened relative to the usual response.  
  Proposed fix: शून्य से नीचे: सामान्य से ज़्यादा मज़बूत शुल्क प्रतिक्रिया। शून्य से ऊपर: सामान्य से कम मज़बूत प्रतिक्रिया।
- **F63** (critical, segment 269): “शुल्कों में … प्रतिक्रिया दिखी” generalizes the near-zero estimate to fees overall, although it is specifically about the typical fee. “प्रमाण के रूप में नहीं गिनते” can be read as excluding these years only as proof, not excluding them from the evidence on either side.  
  Proposed fix: जब शुल्क उस निचले स्तर के क़रीब थे, तब ब्लॉकों की रफ़्तार में बदलाव के साथ सामान्य शुल्क दर में लगभग शून्य और अनिश्चित प्रतिक्रिया दिखी (अवधियों के 26 जोड़े; 1% बदलाव पर लगभग 0%, मोटे तौर पर −1 से +1)। इन 26 में से 24 जोड़े 2025 के हैं। […] हम इन सालों का अलग से वर्णन करते हैं और उन्हें किसी भी पक्ष के साक्ष्य में शामिल नहीं करते।
- **F64** (critical, segment 271): “बाएँ से दाएँ, ब्लॉक पिछली अवधि से धीमे आए” can be read as saying that blocks slowed in every plotted pair. Moving right on the chart indicates a progressively slower pace relative to the preceding period.  
  Proposed fix: बिंदु जितना दाईं ओर है, उतनी ही धीमी दर से ब्लॉक आए, यानी पिछली अवधि के मुक़ाबले रोज़ उतने ही कम ब्लॉक बने। बिंदु जितना ऊपर है, माध्यिका शुल्क दर उतनी ही ज़्यादा बढ़ी।
- **F65** (critical, segment 276): “संकेंद्रण का हमारा परीक्षण तय नहीं हुआ” can mean the test was not set. “रोक के उलटी दिशा में” obscures that the extra check pointed opposite to the prediction of space restriction, not opposite to the act itself.  
  Proposed fix: संकेंद्रण पर हमारे परीक्षण का नतीजा तय नहीं हुआ। आपूर्ति और वर्ष की अंतःक्रिया जोड़ने वाली एक अतिरिक्त जाँच ने जगह रोकने के पूर्वानुमान की उलटी दिशा का संकेत दिया। यह जाँच समय के प्रभावों को नहीं हटाती।
- **F66** (major, segment 288): “ब्लॉकचेन से डेटा पढ़ा गया” reads as a status statement. It drops the cue that the value beside the label is the date of extraction.  
  Proposed fix: ब्लॉकचेन से डेटा पढ़ने की तारीख़
- **F67** (critical, segment 299): “कीमत वापसी” mislabels the table’s price-return field. It records a relative change in price, not a return to an earlier price.  
  Proposed fix: कीमत में सापेक्ष बदलाव
- **F68** (major, segment 307): “पूर्व शोध जाँचें: खोलते समय चरण A” can sound like checks that were done earlier, and it does not say what was opened. The English describes checks of earlier research, with stage A at the start of the study.  
  Proposed fix: पहले के शोध की जाँच: अध्ययन की शुरुआत में चरण A, और प्रोटोकॉल फ़्रीज़ करने से पहले क्षमता सीमित करने पर चरण B

## Could not verify

- The linked TEN pages were not supplied, so I could not verify their canonical titles or the exact wording of headings on other pages. The proposed citation fixes in segments 95 and 151 retain the English link wording supplied here.
- The English H3 rule in segment 186 does not unambiguously specify how to classify a mixed case where one bound is in the opposite direction and the other shows no material interaction. The full P020 decision rules were not supplied.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The revised Hindi can be published as a labelled translation once it preserves the uncertainty of the findings, restores the correct measurement and exclusion terms, and makes the chart text clear when read on its own.

- **F69** (major, segment 2): “बड़े समूहों” drops “mining,” leaving standalone readers unable to tell which groups the study examined. “असर तय नहीं हुआ” also leaves it unclear whether the study could determine if either factor mattered at all.  
  Proposed fix: यह तय नहीं है कि पूरी तरह भरे ब्लॉकों या माइनरों के बड़े समूहों का कोई असर था या नहीं।
- **F70** (critical, segment 13): “हर दिन पिछली अवधि से कम” can be read as requiring fewer blocks on every individual day. The finding compares the number of blocks per day across two-week periods.  
  Proposed fix: 2016 से 2024 तक, जिन दो-हफ़्ते की अवधियों में पिछली अवधि के मुकाबले प्रति दिन कम ब्लॉक (लेनदेन के समूह) आए, उनमें Bitcoin के शुल्क ज़्यादा रहने का रुझान था।
- **F71** (major, segment 14): “रोज़ के ब्लॉक दसवाँ हिस्सा कम” does not clearly attach the one-tenth reduction to the daily block count, and “सस्ते सिरे” and “महँगे सिरे” do not clearly identify the two ends of the fee range.  
  Proposed fix: <b>प्रतिशत के हिसाब से कम शुल्क सबसे ज़्यादा बढ़े।</b> जब रोज़ आने वाले ब्लॉकों की संख्या दसवें हिस्से से कम हुई, तो शुल्क के निचले छोर पर दर लगभग 79% ज़्यादा थी और ऊपरी छोर पर 16% ज़्यादा थी।
- **F72** (major, segment 17): “सस्ता सिरा सबसे ज़्यादा क्यों हिला हो सकता है” is a literal calque that obscures both what changed and the tentative explanation promised below.  
  Proposed fix: आगे: प्रतिशत के हिसाब से सबसे बड़ा बदलाव कम शुल्क दरों में क्यों रहा होगा, और डेटा से क्या पता नहीं चल सकता।
- **F73** (major, segment 21): “प्रतिशत में सस्ता सिरा सबसे ज़्यादा हिला” does not clearly say that it was the lower fee rates that changed most in percentage terms.  
  Proposed fix: और प्रतिशत के हिसाब से सबसे बड़ा बदलाव कम शुल्क दरों में था।
- **F74** (major, segment 23): “10% कम लेनदेन जत्थे” is not clear on its own: the 10% can be read as applying to the transactions rather than the number of batches.  
  Proposed fix: जब Bitcoin में रोज़ लेनदेन के समूहों की संख्या 10% कम थी, तब बीच के स्तर का शुल्क लगभग 36% ज़्यादा था
- **F75** (major, segment 26): “सस्ता सिरा (10% का निशान)” does not identify a fee-rate cutoff and can be read as marking a 10% fee.  
  Proposed fix: कम शुल्क की सीमा (ब्लॉक की जगह के 10% बिंदु पर)
- **F76** (major, segment 28): “महँगा सिरा (90% का निशान)” does not identify a fee-rate cutoff and can be read as marking a 90% fee.  
  Proposed fix: ऊँचे शुल्क की सीमा (ब्लॉक की जगह के 90% बिंदु पर)
- **F77** (major, segment 31): “सस्ता सिरा (10% का निशान)” does not identify a fee-rate cutoff and can be read as marking a 10% fee.  
  Proposed fix: कम शुल्क की सीमा (ब्लॉक की जगह के 10% बिंदु पर)
- **F78** (major, segment 33): “महँगा सिरा (90% का निशान)” does not identify a fee-rate cutoff and can be read as marking a 90% fee.  
  Proposed fix: ऊँचे शुल्क की सीमा (ब्लॉक की जगह के 90% बिंदु पर)
- **F79** (major, segment 35): “फ़िट किए गए अनुमान” and “दायरा ... जिसे डेटा खुला छोड़ता है” are literal renderings that obscure two things a reader needs to interpret the chart: the figures come from a model that accounts for price changes, and the thin lines show uncertainty.  
  Proposed fix: ये अनुमान सांख्यिकीय मॉडल से निकाले गए हैं, जिसमें कीमत में हुए बदलावों को ध्यान में रखा गया है। पतली रेखाएँ डेटा के मुताबिक संभावित मानों का दायरा दिखाती हैं (95%)।
- **F80** (major, segment 40): “सस्ता सिरा (10% का निशान)” does not identify a fee-rate cutoff and can be read as marking a 10% fee.  
  Proposed fix: कम शुल्क की सीमा (ब्लॉक की जगह के 10% बिंदु पर)
- **F81** (major, segment 44): “महँगा सिरा (90% का निशान)” does not identify a fee-rate cutoff and can be read as marking a 90% fee.  
  Proposed fix: ऊँचे शुल्क की सीमा (ब्लॉक की जगह के 90% बिंदु पर)
- **F82** (major, segment 48): “कुछ लेनदेन जगह की प्रति इकाई थोड़ा देते हैं” turns a fee offered per unit of space into a fee given or paid. “पैसे के रूप में सस्ता सिरा” obscures the distinction between a percentage rise and a rise in the fee amount.  
  Proposed fix: शुल्क के बाज़ार में कोई एक कीमत नहीं होती। कुछ लेनदेन में जगह की प्रति इकाई कम शुल्क की पेशकश होती है, तो कुछ में ज़्यादा शुल्क की। प्रतिशत के हिसाब से कम शुल्क दरों में कहीं ज़्यादा बढ़ोतरी हुई: रोज़ 10% कम ब्लॉक आने पर निचले छोर पर दर लगभग 79% ज़्यादा थी, जबकि ऊपरी छोर पर लगभग 16% ज़्यादा थी। कम शुल्क का बड़ा प्रतिशत भी छोटी राशि हो सकता है, इसलिए इससे यह नहीं पता चलता कि शुल्क की राशि में सबसे बड़ी बढ़ोतरी निचले छोर पर हुई। निचले छोर से हमारा मतलब उस शुल्क दर से है जो ब्लॉक की जगह के सबसे सस्ते दसवें हिस्से की सीमा तय करती है। यह सीमा है, औसत नहीं। इसके लिए सभी ब्लॉकों में उस सीमा का सामान्य मान लिया गया है।
- **F83** (critical, segment 53): “124 ... अवधियों में से, जब ... रोज़ कम ब्लॉक ... बनाए” can make the fewer-block periods sound like a subset of the 124, rather than the entire denominator. “ज़्यादा धीमी अवधियाँ” also fails to identify what was slower.  
  Proposed fix: 2016 से 2024 के बीच दो हफ़्ते की ऐसी 124 अवधियाँ थीं जिनमें Bitcoin ने रोज़ कम ब्लॉक (लेनदेन के समूह) बनाए। इनमें से 78 में ब्लॉक की जगह की प्रति इकाई सामान्य शुल्क बढ़ा। बिंदु जितना दाईं ओर है, उस अवधि में ब्लॉक उतनी ही धीमी रफ़्तार से बने थे।
- **F84** (critical, segment 68): “124 ... अवधियों में से, जब ... रोज़ कम ब्लॉक ... बनाए” can make the fewer-block periods sound like a subset of the 124, rather than the entire denominator. “ज़्यादा धीमी अवधियाँ” also fails to identify what was slower.  
  Proposed fix: 2016 से 2024 के बीच दो हफ़्ते की ऐसी 124 अवधियाँ थीं जिनमें Bitcoin ने रोज़ कम ब्लॉक (लेनदेन के समूह) बनाए। इनमें से 78 में ब्लॉक की जगह की प्रति इकाई सामान्य शुल्क बढ़ा। बिंदु जितना दाईं ओर है, उस अवधि में ब्लॉक उतनी ही धीमी रफ़्तार से बने थे।
- **F85** (critical, segment 87): “जगह रोकने वाले माइनर या पूल भी शुल्क बढ़ा सकते थे” reads as a claim about miners or pools who withheld space and their ability to raise fees. The English presents withholding itself as a hypothetical mechanism, not an observed action.  
  Proposed fix: अगर माइनर या माइनिंग पूल ब्लॉक में कुछ जगह रोककर रखें, तो इससे भी शुल्क बढ़ सकते हैं और सबसे पहले सबसे कम शुल्क वाले लेनदेन पर असर पड़ सकता है।
- **F86** (major, segment 120): The citation replaces the required English title with Hindi only. “अपने मूल्य से कहीं ज़्यादा शुल्क उठाते हैं” can also imply that the fee amount exceeds the coins’ value, rather than comparing their share of fees with their share of value.  
  Proposed fix: <b>यह अध्ययन इस शोध को संदर्भ देता है:</b> <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [बिटकॉइन में छोटे सिक्कों पर पड़ने वाले शुल्क का हिस्सा उनके मूल्य के हिस्से से कहीं बड़ा है]।
- **F87** (major, segment 124): “सबसे छोटे सिक्के ... अधिक बार चले” can mean that a currency circulated or was used more. The question is whether individual pieces of bitcoin moved more often.  
  Proposed fix: 2023-25 में, जब शुल्क दरें अपने सबसे निचले स्तर के करीब थीं, क्या बिटकॉइन के सबसे छोटे सिक्के उस समय की तुलना में अधिक बार आगे भेजे गए जब शुल्क ज़्यादा थे?
- **F88** (critical, segment 124): The bracketed Hindi title drops the study period “In 2014–25,” even though it remains in the English link. “ज़्यादा खर्च हुए” can also refer to a larger amount spent rather than more frequent movement.  
  Proposed fix: [2014–25 में बिटकॉइन के बड़े सिक्के ज़्यादा बार खर्च हुए, लेकिन हाल में यह अंतर कम हुआ]
- **F89** (critical, segment 125): “0.01 BTC से छोटे सिक्के” replaces transaction outputs with coins. The threshold and the age adjustment both apply to outputs.  
  Proposed fix: आउटपुट की उम्र को ध्यान में रखने पर, क्या 0.01 BTC से कम राशि वाले आउटपुट उन दो-हफ़्ते की अवधियों में अधिक बार खर्च हुए जब शुल्क दरें सबसे कम थीं?
- **F90** (critical, segment 174): “कीमत वापसी” can mean a refund or a price reversal, not a price return. “भरे-ब्लॉक के हिस्से” can mean a portion of a full block, not the share of all blocks that were full. These phrases change the stated exclusion rule and the measures for which excluded blocks still count.  
  Proposed fix: <b>क्या छोड़ा गया:</b> दो से कम लेनदेन वाले ब्लॉक, केवल शुल्क दर की माध्यिकाओं से (वे प्रति दिन ब्लॉकों की संख्या, पूरी तरह भरे ब्लॉकों के अनुपात और संकेंद्रण की गणना में अब भी शामिल हैं); वे अवधियाँ जिनका समय-अंतराल धनात्मक नहीं है या जिनमें विश्लेषण के लिए इस्तेमाल किए जा सकने वाले ब्लॉक 100 से कम हैं; वे जोड़े जिनमें कीमत के प्रतिशत बदलाव का आँकड़ा उपलब्ध नहीं है या किसी शुल्क पर्सेंटाइल का मान शून्य है।
- **F91** (major, segment 214): “10% कम ब्लॉक पर शुल्क दर” can be read as the fee rate measured on a smaller set of blocks, rather than the fee rate when fewer blocks arrived per day.  
  Proposed fix: रोज़ 10% कम ब्लॉक आने पर शुल्क दर
- **F92** (major, segment 230): “दो-हफ़्ते की अवधियाँ उससे काफ़ी ऊपर और काफ़ी नीचे चलीं” makes the periods themselves sound as though they were above or below the target. The line shows the daily block count in each period relative to the target of 144.  
  Proposed fix: Bitcoin के नियमों का लक्ष्य है कि रोज़ 144 ब्लॉक (लेनदेन के समूह) बनें। रेखा दिखाती है कि 2016 से 2024 तक की असल दो-हफ़्ते की अवधियों में रोज़ बनने वाले ब्लॉकों की संख्या कभी इस लक्ष्य से काफ़ी ज़्यादा थी, तो कभी काफ़ी कम।
- **F93** (major, segment 232): “दो-हफ़्ते की अवधियाँ उससे काफ़ी ऊपर और काफ़ी नीचे चलीं” makes the periods themselves sound as though they were above or below the target. The line shows the daily block count in each period relative to the target of 144.  
  Proposed fix: Bitcoin के नियमों का लक्ष्य है कि रोज़ 144 ब्लॉक (लेनदेन के समूह) बनें। रेखा दिखाती है कि 2016 से 2024 तक की असल दो-हफ़्ते की अवधियों में रोज़ बनने वाले ब्लॉकों की संख्या कभी इस लक्ष्य से काफ़ी ज़्यादा थी, तो कभी काफ़ी कम।
- **F94** (major, segment 241): “सस्ता सिरा सबसे ज़्यादा हिला” is an opaque calque in a heading: it does not tell a Hindi reader that the lower fee rates changed most.  
  Proposed fix: प्रतिशत के हिसाब से सबसे बड़ा बदलाव कम शुल्क दरों में था
- **F95** (major, segment 243): “सस्ता सिरा कहीं ज़्यादा हिला” leaves the main comparison unclear: the percentage change was much larger at the lower end of the fee range.  
  Proposed fix: प्रतिशत के हिसाब से कम शुल्क दरों में कहीं ज़्यादा बदलाव आया।
- **F96** (critical, segment 249): “साफ़ तौर पर ज़्यादा नहीं बढ़े” can mean the study clearly found no greater rise. The English says it was not clear whether fees rose more.  
  Proposed fix: यह स्पष्ट नहीं था कि ज़्यादा भरे ब्लॉकों या बड़े माइनिंग समूहों के साथ Bitcoin के शुल्क ज़्यादा बढ़े थे या नहीं
- **F97** (major, segment 250): “धीमी अवधियों” does not tell a standalone Hindi reader what was slow. The comparison is about fees during periods when Bitcoin blocks arrived more slowly.  
  Proposed fix: जब Bitcoin के ब्लॉक धीमे आए, तब शुल्क की बढ़त सामान्य बढ़त से कैसे अलग थी, प्रतिशत में, 2016–2024
- **F98** (critical, segment 251): “शुल्क साफ़ तौर पर ज़्यादा नहीं बढ़े” can be read as a clear negative result rather than an uncertain comparison. “डेटा द्वारा खुले छोड़े गए दायरों” also obscures the meaning of the ranges shown with the dots.  
  Proposed fix: बिंदु और उनके साथ डेटा के मुताबिक संभावित मानों के दायरे, 2016 से 2024: जब Bitcoin के ब्लॉक धीमे आए, तब यह स्पष्ट नहीं था कि ब्लॉक (लेनदेन के समूह) ज़्यादा भरे होने पर या कुछ बड़े माइनिंग समूहों के ज़्यादा ब्लॉक बनाने पर शुल्क ज़्यादा बढ़े थे या नहीं।
- **F99** (critical, segment 257): “शुल्क साफ़ तौर पर ज़्यादा नहीं बढ़े” can be read as a clear negative result rather than an uncertain comparison. “डेटा द्वारा खुले छोड़े गए दायरों” also obscures the meaning of the ranges shown with the dots.  
  Proposed fix: बिंदु और उनके साथ डेटा के मुताबिक संभावित मानों के दायरे, 2016 से 2024: जब Bitcoin के ब्लॉक धीमे आए, तब यह स्पष्ट नहीं था कि ब्लॉक (लेनदेन के समूह) ज़्यादा भरे होने पर या कुछ बड़े माइनिंग समूहों के ज़्यादा ब्लॉक बनाने पर शुल्क ज़्यादा बढ़े थे या नहीं।
- **F100** (critical, segment 278): “कोई निचला स्तर बाध्यकारी था” does not distinguish the observed low fee rate from a minimum that actually prevented fees from falling further. “किसी भी तरफ़ के प्रमाण” also risks narrowing the exclusion from evidence to proof; the authors do not count these years as evidence either way.  
  Proposed fix: इनमें से किसी भी गिनती से यह नहीं पता चलता कि कोई न्यूनतम सीमा वास्तव में शुल्क दर को उससे नीचे जाने से रोक रही थी। इन आँकड़ों से न तो यह पता चलता है कि ब्लॉकों की रफ़्तार बदलने पर शुल्क बदल नहीं सकते थे, न यह कि न्यूनतम सीमा की वजह से शुल्कों में लगभग कोई बदलाव नहीं आया। हम इन सालों के आँकड़े अलग से, सिर्फ़ वर्णन के लिए देते हैं और इस सवाल के किसी भी जवाब के पक्ष में इन्हें साक्ष्य नहीं मानते।
- **F101** (critical, segment 284): “जगह रोकने वाले माइनर या पूल भी शुल्क बढ़ा सकते थे” reads as a claim about miners or pools who withheld space and their ability to raise fees. The English presents withholding itself as a hypothetical mechanism, not an observed action.  
  Proposed fix: अगर माइनर या माइनिंग पूल ब्लॉक में कुछ जगह रोककर रखें, तो इससे भी शुल्क बढ़ सकते हैं और सबसे पहले सबसे कम शुल्क वाले लेनदेन पर असर पड़ सकता है।

## Minimal-diff review, 2027-01-01

Segments [16, 121, 125, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to make clear who might have withheld block space, distinguish coin movement from spending in the research question, and restore the date range in the translated study title.

- **F102** (major, segment 16): In “माइनर, जो Bitcoin के लेनदेन-ब्लॉक जोड़ते हैं, शुल्क बढ़ाने के लिए जगह रोक रखी हो सकती है,” the miners are not grammatically linked to the act of withholding space. The English identifies them as the possible actors, without claiming that anyone did it.  
  Proposed fix: माइनर Bitcoin में लेनदेन के ब्लॉक जोड़ते हैं। हो सकता है कि उन्होंने शुल्क बढ़ाने के लिए ब्लॉक में जगह रोक रखी हो।
- **F103** (major, segment 121): “इस शोध को संदर्भ देता है” can be read as saying that this study cites the linked research. “Gives context to” means that this study provides background for understanding it.  
  Proposed fix: <b>यह अध्ययन इस शोध को समझने के लिए पृष्ठभूमि देता है:</b>
- **F104** (major, segment 125): “सबसे छोटे सिक्के अधिक बार खर्च होते हैं” can be read as asking whether the coins are used for purchases more often. The English asks whether they move more often, regardless of whether there is a payment.  
  Proposed fix: क्या कम शुल्क दर वाली अवधियों में बिटकॉइन के सबसे छोटे सिक्के चेन पर अधिक बार आगे भेजे जाते हैं?
- **F105** (critical, segment 125): The Hindi title “बड़े बिटकॉइन सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, पर हाल में यह अंतर घटा है” leaves out 2014–25, so Hindi readers must rely on the English title for the period. It also adds “छोटे सिक्कों से,” a comparison the English title does not explicitly name.  
  Proposed fix: [2014–25 में बिटकॉइन के बड़े सिक्के ज़्यादा बार खर्च हुए, लेकिन हाल में यह अंतर कम रहा]
