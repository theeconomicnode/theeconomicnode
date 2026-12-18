# Translation review: /hi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5a896df21d02a6304524b2dceabe2132c5cceeb49dd0519550761293633893d4`; 39933 tokens in, 15968 out; about $0.12.

## Verdict

Only after the fixes below. The Hindi needs to distinguish transaction structure from monetary size, exact multiples from rounding thresholds, and results pooled across days from results for each day. Several statistical qualifiers and disclosures also need correction. Segment 128 has a separate ambiguity in the English that the authors should clarify before publication.

## Findings

- **F1** (critical, segment 5): “चुकाई गई हर राशि” suggests amounts paid in settlement, even though the record also includes change and transfers between a person's own wallets.  
  Proposed fix: बिटकॉइन के सार्वजनिक रिकॉर्ड में उसके लेनदेनों से निकली हर राशि दर्ज होती है, चाहे वह भुगतान हो, वापस बची राशि (चेंज) हो या किसी के अपने वॉलेटों के बीच भेजी गई राशि।
- **F2** (critical, segment 8): “बहुत दुर्लभ हो गई हैं” means “have become very rare.” The English makes a comparison with the past: “have become much rarer.”  
  Proposed fix: मुख्यतः इसलिए कि बिटकॉइन में गोल राशियाँ पहले से कहीं कम आम हो गई हैं।
- **F3** (major, segment 11): “1,000 sats पर गोल” does not clearly say that the amounts are exact multiples, and “डॉलर का हिस्सा” can read as the share of dollar-denominated amounts rather than the share that looks round in dollars.  
  Proposed fix: सरल लेनदेनों में दर्ज छोटी राशियों ($100 से कम) में, ठीक 1,000 sats के गुणज वाली राशियों का हिस्सा 2015–19 में औसतन 21.5% था और 2022–26 में 6.7% (एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है)। डॉलर में गोल राशियों का वार्षिक हिस्सा 1.7% और 5.1% के बीच रहा और औसतन 2015–19 की तुलना में थोड़ा अधिक था।
- **F4** (critical, segment 12): “1,000 sats तक गिनने पर” can mean counting amounts up to 1,000 sats. The 5.6% refers to the finer exact-multiple test, not an upper limit on the amounts counted.  
  Proposed fix: <b>छोटी राशियों की स्थिति, 2025:</b> 3.9% डॉलर में गोल थीं और 2.0% ठीक 10,000 sats के गुणज थीं। 1,000 sats के ठीक गुणजों को भी गिनने पर 5.6% बिटकॉइन में गोल थीं।
- **F5** (major, segment 18): “1,000 sats पर गोल राशियाँ … 37% से गिरकर” makes the amounts themselves the subject of the fall. The chart shows the share of outputs meeting each exact-multiple test.  
  Proposed fix: ठीक 1,000 sats के गुणज वाले आउटपुट का हिस्सा 2014 में 37% से घटकर 2026 में 2.5% रह जाता है। ठीक 10,000 sats के गुणज वाले आउटपुट का हिस्सा 31% से घटकर 0.9% रह जाता है। डॉलर में गोल आउटपुट का हिस्सा 1.7% और 5.1% के बीच रहता है, बिना किसी स्पष्ट रुझान के।
- **F6** (major, segment 19): “बिंदीदार” points to a dotted line rather than a dashed one.  
  Proposed fix: टूटी हुई नारंगी रेखा 1,000 sats के गुणजों को भी गिनती है।
- **F7** (major, segment 19): “छोटे सिक्के जो Bitcoin में लिखे जाते हैं” says the coins are written into Bitcoin. The English says that the data they carry is written into Bitcoin.  
  Proposed fix: 2023 में बिटकॉइन का हिस्सा <dfn>इंस्क्रिप्शन</dfn> आउटपुट की वजह से बढ़ा हुआ हो सकता है। ये छोटे सिक्के होते हैं जिनमें चित्रों जैसा डेटा होता है। यह डेटा Bitcoin में लिखा जाता है। ऐसे आउटपुट की आम डिफ़ॉल्ट राशि ठीक 10,000 sats होती है।
- **F8** (major, segment 24): “आकार” and “बैच-आकार” can be read as monetary size. Here the classification is by transaction structure, not by value, purpose, or sender.  
  Proposed fix: यह वर्गीकरण लेनदेन की बनावट पर आधारित है। इससे न यह तय होता है कि कोई लेनदेन भुगतान है, न यह कि उसे किसने भेजा। किसी सरल लेनदेन में भुगतान, निकासी या अपने ही खातों या वॉलेटों के बीच हस्तांतरण हो सकता है, आम तौर पर एक चेंज आउटपुट के साथ। बैच की बनावट वाले लेनदेनों (दस या अधिक आउटपुट) के आउटपुट “पद्धति और पूरे परिणाम” में अलग से बताए गए हैं।
- **F9** (major, segment 26): “दैनिक समापन पर आकार के अनुसार” does not make clear that the closing price determines the output's size class, rather than the time at which outputs were selected.  
  Proposed fix: 2025 में सरल लेनदेनों के आउटपुट में हर मुद्रा में गोल आउटपुट का हिस्सा, दिन की समापन कीमत से तय राशि-वर्ग के अनुसार
- **F10** (critical, segment 31): “13 अंक,” “1 से भी कम,” “2.3 अंक,” and “0.7 नीचे” do not identify the changes as percentage points.  
  Proposed fix: 2015–19 और 2022–26 के बीच 10,000-sat वाला हिस्सा लगभग 13 प्रतिशत अंक घटा, जबकि डॉलर वाला हिस्सा 1 प्रतिशत अंक से भी कम बढ़ा। 2024 से 2025 का आख़िरी बदलाव दोनों ओर से आया: डॉलर वाला हिस्सा 2.3 प्रतिशत अंक बढ़ा और बिटकॉइन वाला हिस्सा 0.7 प्रतिशत अंक घटा।
- **F11** (major, segment 33): “डॉलर में गोल राशियाँ … मुख्य गोल-माप से अधिक हैं” compares amounts with a measure and can be read as a comparison of monetary values. The finding is about which measure counts more outputs.  
  Proposed fix: साक्ष्य से संकेत मिलता है कि छोटे ऑन-चेन आउटपुट में बिटकॉइन में गोल राशियाँ दुर्लभ हो गई हैं, और अब डॉलर में गोल आउटपुट की संख्या बिटकॉइन में गोलाई के मुख्य माप के तहत गिने गए आउटपुट से अधिक है।
- **F12** (major, segment 35): “बिटकॉइन … उछलता है” describes an upward jump. The detection problem applies to intraday price swings in either direction.  
  Proposed fix: जब बिटकॉइन की कीमत दिन के भीतर ऊपर-नीचे होती है, तो ठीक $50 की राशि डालकर किया गया भुगतान हमारे ±1% बैंड से बाहर पड़ सकता है और गिनती में छूट सकता है।
- **F13** (critical, segment 63): “एक गोल $50 कोई … ख़रीद रहा हो सकता है, या डॉलर में राशि डालने वाला वॉलेट” equates an amount with a person or wallet. The limitation is that the output could reflect a bitcoin purchase or the use of a wallet that accepts dollar entry, rather than a price.  
  Proposed fix: $50 की गोल राशि किसी चीज़ की $50 कीमत के बजाय $50 मूल्य के बिटकॉइन की खरीद या ऐसे वॉलेट का इस्तेमाल दिखा सकती है जिसमें राशि डॉलर में दर्ज की जाती है।
- **F14** (critical, segment 65): “सभी दिनों में” can mean every individual day, not the annual comparison pooling all days. “फ़ैसला करना बहुत कठिन था” leaves open that a lead was identified, whereas “too close to call” says no lead could be assigned.  
  Proposed fix: सभी दिनों को मिलाकर देखें तो डॉलर 2025 से हर साल आगे हैं (2026 के आँकड़े आंशिक हैं), और 2021 तथा 2022 में भी आगे थे। केवल शांत दिनों को देखें तो डॉलर 2020–22 में भी आगे थे, लेकिन 2023–24 में अंतर इतना कम था कि यह तय नहीं किया जा सका कि कौन आगे था। इसलिए हमारे पहले से तय नियम के अनुसार लगातार बनी बढ़त की शुरुआत 2025 में हुई।
- **F15** (critical, segment 66): “सभी दिनों में और शांत दिनों में” can claim that dollars lead on each individual day. The chart compares annual results for two sets of days.  
  Proposed fix: 2025 से डॉलर सभी दिनों को मिलाकर भी आगे हैं और केवल शांत दिनों को लेकर भी
- **F16** (critical, segment 70): “फ़ैसला करना बहुत कठिन था” does not say that neither side could be called ahead in 2023–24. “स्थायी बढ़त” can also suggest a permanent lead rather than a lead sustained through the years covered.  
  Proposed fix: केवल शांत दिनों को देखें तो डॉलर पहले भी, 2020–22 में, आगे थे। लेकिन 2023–24 में अंतर इतना कम था कि यह तय नहीं किया जा सका कि कौन आगे था। इसलिए हमारे पहले से तय नियम के अनुसार लगातार बनी बढ़त की शुरुआत 2025 में हुई।
- **F17** (critical, segment 73): “2022 के स्तर से ऊपर का हर आउटपुट” can refer to outputs above an amount threshold. The assumption applies to the extra outputs above the 2022 count.  
  Proposed fix: यदि मान लें कि छोटे आउटपुट की 2022 की गिनती से ऊपर के सभी अतिरिक्त आउटपुट बिटकॉइन में गोल नहीं हैं, तब भी गिरावट बनी रहती है: 2015–19 में 21.5% बनाम 2022–26 में 8.7%।
- **F18** (major, segment 83): “किसी दुकान का शुल्क” narrows what a shop charges to a fee. The English says the study cannot show the prices shops charge.  
  Proposed fix: इससे यह पता नहीं चलता कि कोई दुकान क्या कीमत लेती है, और यह निवेश के रूप में बिटकॉइन के बारे में कुछ नहीं कहता।
- **F19** (major, segment 86): “छोटे सरल आउटपुट” assigns simplicity to outputs rather than to their transactions. “1,000-sat राशियाँ” can mean amounts equal to 1,000 sats rather than exact multiples.  
  Proposed fix: 2025 में सरल लेनदेनों के छोटे आउटपुट में से 2.0% ठीक 10,000 sats के गुणज थे, जबकि 3.9% डॉलर में गोल थे। 1,000 sats के ठीक गुणजों को भी गिनने पर बिटकॉइन में गोल आउटपुट का हिस्सा 5.6% है, जो 2015–19 के लगभग 21% से कम है।
- **F20** (critical, segment 88): “वह संयोग से अपेक्षित संख्या घटाने के बाद … गिना जाता है” attaches the subtraction to the classification of an individual output. The subtraction is from the aggregate count.  
  Proposed fix: उस दिन की समापन कीमत पर किसी गोल डॉलर राशि (1, 2, 2.5 या 5 × 10ⁿ डॉलर) के 1% के भीतर आने वाले आउटपुट गिने जाते हैं। डॉलर में गोल आउटपुट की शुद्ध गिनती के लिए इस कुल में से उतने आउटपुट घटाए जाते हैं जितने संयोग से उस दायरे में आने की उम्मीद है।
- **F21** (major, segment 94): “बड़े सरल आउटपुट” makes simplicity sound like a property of the outputs. It is a filter on the transactions that created them.  
  Proposed fix: सरल लेनदेनों के बड़े आउटपुट में से लगभग 11% ठीक 10,000 sats के गुणज हैं, जैसे 0.25 या 1.5 BTC, जबकि 0.4% डॉलर में गोल हैं।
- **F22** (critical, segment 111): “लेनदेन के आकार और डॉलर आकार” obscures the two distinct classifications: transaction structure and the output's value in dollars.  
  Proposed fix: हम आउटपुट को लेनदेन की बनावट और डॉलर में आउटपुट की राशि के अनुसार बाँटते हैं।
- **F23** (major, segment 111): “दूसरे स्कैन के आउटपुट खोलने” can be confused with opening transaction outputs. “अन्वेषणात्मक हर-संवेदनशीलता” also fails to say what was varied in the token check.  
  Proposed fix: दूसरे स्कैन से निकले परिणाम खोलने से पहले भविष्यवाणियाँ फ़्रीज़ की गईं और उन पर टाइमस्टैम्प लगाया गया। फिर उन्हें एक ही रन में परखा गया। […] यह गिरावट टोकन आउटपुट के लिए हर (denominator) बदलकर की गई अन्वेषणात्मक जाँच में भी बनी रहती है।
- **F24** (major, segment 113): “दूसरे स्कैन के आउटपुट खोलने” does not clearly distinguish the results produced by the scan from the transaction outputs it counted. The disclosure concerns when the scan results were opened.  
  Proposed fix: भविष्यवाणियाँ दूसरे स्कैन से निकले परिणाम खोलने से पहले तय की गईं और उन पर Bitcoin पर टाइमस्टैम्प लगाया गया।
- **F25** (major, segment 115): “दूसरे स्कैन के आउटपुट खोलने” again obscures what was opened after the predictions were written and timestamped.  
  Proposed fix: हमने अपनी भविष्यवाणियाँ लिखीं और दूसरे स्कैन से निकले परिणाम खोलने से पहले Bitcoin पर उन पर टाइमस्टैम्प लगाया। फिर हमने परीक्षण एक बार चलाए।
- **F26** (critical, segment 116): “सबसे छोटा महत्वपूर्ण प्रभाव” can be read as the smallest statistically significant effect. The English distinguishes the smallest effect that would matter from the smallest detectable effect.  
  Proposed fix: इसलिए यह न तो बताता है कि कितना छोटा प्रभाव भी मायने रखेगा, न यह कि परीक्षण कितने छोटे प्रभाव का पता लगा सकता था।
- **F27** (critical, segment 120): “2023–24 बराबर रहे” reads as equality of the shares. The calm-day result classifies those years as tied because neither lead could be established.  
  Proposed fix: केवल शांत दिनों को देखें तो सरल लेनदेनों में डॉलर 2020–22 में भी आगे थे, और 2023–24 में यह तय नहीं हुआ कि कौन आगे था।
- **F28** (major, segment 125): “1,000 sats पर गोल छोटे सरल आउटपुट का हिस्सा” blurs both the denominator and the exact-multiple test. The denominator is small outputs from simple transactions.  
  Proposed fix: सरल लेनदेनों के छोटे आउटपुट में से ठीक 1,000 sats के गुणज वाले आउटपुट का हिस्सा 2015–19 में औसतन 21.5% और 2022–26 में 6.7% था।
- **F29** (critical, segment 128): “सभी दिनों और शांत दिनों, दोनों में” can be read day by day, and “2023–24 बराबर रहे” implies equal shares. The English “first lead” also needs clarification because the same sentence mentions earlier calm-day leads.  
  Proposed fix: If “first lead” means the start of the sustained lead, use: “सभी दिनों को मिलाकर और केवल शांत दिनों को लेकर, दोनों ही तुलनाओं में डॉलर की लगातार बढ़त 2025 से शुरू होती है। केवल शांत दिनों को देखें तो डॉलर 2020–22 में भी आगे थे, और 2023–24 में यह तय नहीं हुआ कि कौन आगे था।”
- **F30** (critical, segment 146): “उसी आकार, साइज़ और वर्ष” treats shape and size as synonyms. Both are distinct filters on the denominator.  
  Proposed fix: गिनती को उसी लेनदेन-बनावट वाले वर्ग, उसी राशि-वर्ग और उसी वर्ष के सभी गिने गए आउटपुट की संख्या से भाग देने पर मिला हिस्सा।
- **F31** (critical, segment 149): “10,000-sat ग्रिड के लिए बहुत छोटे आउटपुट का हिस्सा” omits the denominator: the missing share is among outputs already in the small size class, not among all outputs.  
  Proposed fix: यह असर कितना है, डेटा नहीं बता सकता: छोटे आउटपुट में से कितने 10,000 sats से कम हैं, उनका हिस्सा फ़्रीज़ की गई तालिकाओं में नहीं दिया गया है।
- **F32** (major, segment 151): “sat-मूल्यांकित वॉलेट” suggests that the wallets are valued in sats. The point is that their amounts are denominated in sats.  
  Proposed fix: जिन वॉलेटों में राशियाँ sats में तय होती हैं, वे अक्सर 5,000 या 21,000 sats जैसी राशियाँ इस्तेमाल करते हैं, जो केवल 1,000-sat स्तर पर गिनी जाती हैं।
- **F33** (critical, segment 152): “0.03 अंक” leaves the unit of the lead unspecified. It is a difference in percentage points.  
  Proposed fix: लेकिन इससे 2026 में 1,000-sat वाली राशियों की डॉलर पर बढ़त घटकर 0.03 प्रतिशत अंक रह जाती है।
- **F34** (critical, segment 155): “साल में लाखों आउटपुट” can describe hundreds of thousands rather than millions, and “0.1 अंक” does not specify percentage points.  
  Proposed fix: Use “हर साल कई मिलियन आउटपुट होने से नमूनाकरण की त्रुटि नगण्य है।” and “सटीक अनुपात इस्तेमाल करने से हर वर्ष डॉलर में गोल आउटपुट का हिस्सा लगभग 0.1 प्रतिशत अंक घटता है (2025: 3.94% से 3.82%) और किसी परीक्षण का नतीजा या क्रम नहीं बदलता।”
- **F35** (critical, segment 156): “लाखों आउटपुट” can understate millions. “अंतराल दिनों का पुनर्नमूना लेते हैं” also reverses the procedure: resampling days produces the intervals.  
  Proposed fix: Use “कई मिलियन आउटपुट होने से गिनतियाँ सटीक हैं, लेकिन आउटपुट लोगों या भुगतानों के स्वतंत्र प्रेक्षण नहीं हैं।” and “शांत दिनों के अंतराल, दिनों के पुनर्नमूनाकरण से निकाले जाते हैं। इन अंतरालों में कीमत के स्रोत, उसके समय या माप के विनिर्देश से जुड़ी त्रुटियाँ शामिल नहीं हैं।”
- **F36** (critical, segment 163): “हमने देखने से पहले क्या परखा” implies that the tests were run before looking. In context, what happened before looking was the choice of tests; the section then reports what was run.  
  Proposed fix: नतीजे देखने से पहले हमने कौन-से परीक्षण तय किए
- **F37** (major, segment 164): “दूसरे स्कैन के आउटपुट खोलने” can make the timestamp disclosure sound like it refers to transaction outputs rather than the results generated by the scan.  
  Proposed fix: दूसरे स्कैन से निकले परिणाम खोलने से पहले, पुष्टि प्रोटोकॉल और उसके संशोधन पर Bitcoin के ब्लॉक 979,441 (9 दिसंबर 2026, 15:59 UTC) और 979,463 (19:38 UTC) में क्रमशः टाइमस्टैम्प लगाए गए।
- **F38** (major, segment 172): “छोटे सरल आउटपुट” assigns the simple classification to outputs. “10,000-sat बिटकॉइन” does not identify the rounding measure used for T2.  
  Proposed fix: सरल लेनदेनों के छोटे आउटपुट: 2025 और 2026 में डॉलर में गोल आउटपुट का हिस्सा ठीक 10,000 sats के गुणज वाले आउटपुट के हिस्से से अधिक
- **F39** (major, segment 178): “छोटे आउटपुट, बैच-आकार बनाम सरल” can be read as classifying outputs by size. T4 compares outputs from batch-shaped transactions with outputs from simple transactions.  
  Proposed fix: छोटे आउटपुट: बैच की बनावट वाले लेनदेन बनाम सरल लेनदेन (केवल परिणाम बताए गए हैं, पास/फ़ेल का फैसला नहीं)
- **F40** (major, segment 187): “बड़े सरल आउटपुट” makes “simple” sound like an output class rather than a transaction class.  
  Proposed fix: सरल लेनदेनों के बड़े आउटपुट: बिटकॉइन डॉलर से आगे
- **F41** (critical, segment 190): “दैनिक सीमा लगभग 3% के भीतर” does not identify the quantity subject to the cutoff. It is the difference between the day's high and low prices.  
  Proposed fix: शांत दिनों में भी बढ़त शुरू होने का वर्ष वही रहता है (दिन की सबसे ऊँची और सबसे नीची कीमत में लगभग 3% के भीतर का अंतर)
- **F42** (critical, segment 192): “10,000 sats या उससे ऊपर पर गिनी जाए” can mean that amounts at or above 10,000 sats are counted, regardless of whether they are multiples. The condition concerns the granularity of the bitcoin rounding measure.  
  Proposed fix: डॉलर की बढ़त तभी कायम रहती है जब बिटकॉइन में गोलाई के लिए 10,000 sats या उससे बड़े अंतराल के ठीक गुणज गिने जाएँ।
- **F43** (critical, segment 194): “28 अंक” omits percentage points. “बराबर” reads as literal equality before the definition corrects that reading, and “कुछ अधिक संकरे” does not clearly state that the intervals are narrower than they should be.  
  Proposed fix: Use “2014 में बिटकॉइन लगभग 28 प्रतिशत अंक आगे है”; define the label as “'बढ़त तय नहीं' का अर्थ है कि अंतर के 95% दिन-बूटस्ट्रैप अंतराल में शून्य शामिल है (10,000 ड्रॉ, तय सीड)। इसका मतलब यह नहीं है कि हिस्से समान हैं।”; and state “बूटस्ट्रैप अलग-अलग दिनों का पुनर्नमूनाकरण करता है। इसलिए यह पास-पास के दिनों के बीच के संबंधों को नज़रअंदाज़ करता है, और अंतराल जितने चौड़े होने चाहिए, उससे कुछ संकरे हैं।”
- **F44** (critical, segment 199): “डॉलर घटा बिटकॉइन (अंक)” does not identify the figures being subtracted as shares or the unit as percentage points.  
  Proposed fix: 95% अंतराल: डॉलर में गोल हिस्सा घटा बिटकॉइन में गोल हिस्सा (प्रतिशत अंक)
- **F45** (critical, segment 231): “बराबर” implies equal shares. This row's interval includes zero, so neither side is assigned the lead.  
  Proposed fix: बढ़त तय नहीं
- **F46** (critical, segment 234): “बराबर” implies equal shares. This row's interval includes zero, so neither side is assigned the lead.  
  Proposed fix: बढ़त तय नहीं
- **F47** (critical, segment 242): “दो बराबर वर्ष” implies equality rather than an unresolved lead. “सीमा 2% के भीतर” also leaves the very-calm-day cutoff without a clear price reference.  
  Proposed fix: Use “बहुत शांत दिनों (जब दिन की सबसे ऊँची और सबसे नीची कीमत में 2% के भीतर का अंतर हो) में भी यह वर्ष 2025 है” and “जिन दो वर्षों, 2023–24, में बढ़त तय नहीं हुई, उन्हीं के नतीजों पर हमें विकृति का संदेह है।”
- **F48** (critical, segment 243): “सभी आकारों” and “आकार-विभाजन” can mean amount classes rather than transaction structures. “दर्ज और लॉग” loses the distinction between committing the code choice and logging it. “हर बाद के वर्ष में पहली बार” misplaces “first,” and “शुरुआती दिन … विरल” can suggest missing days rather than thin trading.  
  Proposed fix: Use “संशोधन में शांत-दिन जाँच के लिए $100 से कम के आउटपुट का समूह तय है, जिसमें लेनदेन की सभी बनावटें एक साथ ली जाती हैं और बनावट के अनुसार अलग तुलना गौण है।” Then use “हमारे कोड ने सरल लेनदेनों को प्राथमिक समूह बनाया। यह चुनाव रन से पहले कोड में कमिट किया गया और लॉग में दर्ज किया गया, लेकिन फ़्रीज़ किए गए पाठ में नहीं है।” For the result use “समेकन को छोड़कर लेनदेन की सभी बनावटों को मिलाने पर, डॉलर की लगातार सालाना बढ़त 2025 से शुरू होती है—सभी दिनों को मिलाकर (3.66% बनाम 2.34%) और केवल शांत दिनों को लेकर भी (4.74% बनाम 2.30%)। कोई संरचना-ध्वज सक्रिय नहीं होता।” For the source use “<a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> के शुरुआती दिनों (अक्टूबर 2013) में बहुत कम ट्रेड हुए थे, और एक ही ट्रेड वाले दिन शांत गिने जाते हैं।”
- **F49** (critical, segment 256): “छोटे सरल आउटपुट” blurs the transaction filter, and “2026 के लिए 343 दिनों में आनुपातिक” does not say that the annual cap is prorated for the 343 covered days.  
  Proposed fix: 2022–26 में सरल लेनदेनों के छोटे आउटपुट की गिनती 2022 के स्तर पर सीमित की गई है (सालाना 60.0 मिलियन की सीमा, जिसे 2026 के 343 दिनों के लिए उसी अनुपात में घटाया गया है)। इस सीमा से ऊपर के हर अतिरिक्त आउटपुट को बिटकॉइन में गोल नहीं माना गया है।
- **F50** (major, segment 257): “सभी आकार” reads as all monetary size classes. This check pools different transaction structures.  
  Proposed fix: लेनदेन की सभी बनावटें (अन्वेषणात्मक)
- **F51** (major, segment 258): “समेकन को छोड़कर सभी आकार” sounds as though the check pools amount classes with one size class excluded. Consolidation is a transaction structure.  
  Proposed fix: समेकन को छोड़कर लेनदेन की सभी बनावटों को एक साथ लिया गया, ताकि यह भी जाँचा जा सके कि एक्सचेंजों के बैच लेनदेनों की ओर जाने से सरल लेनदेनों वाला समूह खाली हो गया हो तो क्या नतीजा मिलता है।
- **F52** (critical, segment 259): “सभी आकारों को मिलाने पर” changes which groups were pooled for the reported percentages: transaction structures, not monetary size classes.  
  Proposed fix: लेनदेन की सभी बनावटों को मिलाने पर, 10,000-sat वाले माप की तुलना में डॉलर 2025 (3.66% बनाम 2.34%) और 2026 (2.63% बनाम 1.65%) में भी आगे हैं।
- **F53** (major, segment 261): “बैच और अन्य आकारों” places CoinJoin outputs in size classes. The hypothesis concerns the structure of the transactions containing those outputs.  
  Proposed fix: निश्चित मूल्यवर्ग वाले CoinJoin आउटपुट संभवतः ज़्यादातर बैच या दूसरी बनावट वाले लेनदेनों में होते हैं, हालाँकि कुछ सरल लेनदेनों में भी हो सकते हैं।
- **F54** (critical, segment 264): “पूरे satoshi तक लिखे गए आउटपुट” can mean amounts expressed in whole sats, rather than amounts written to the finest satoshi-level decimal precision. That changes what the percentages count.  
  Proposed fix: जिन आउटपुट की राशि बिटकॉइन में satoshi वाले अंतिम दशमलव स्थान तक लिखी गई थी, उनका हिस्सा 2012 में लगभग 40% से बढ़कर हाल के वर्षों में 70% से अधिक हो गया (सभी वर्षों में 60.1%)।
- **F55** (major, segment 264): “still somewhat of a fantasy” is the cited authors' conclusion, not a title or other text the glossary requires to remain in English. Leaving it untranslated withholds both the conclusion and its qualifier from Hindi readers.  
  Proposed fix: और निष्कर्ष निकाला कि लेखा-इकाई का दर्जा “अब भी कुछ हद तक एक कल्पना” है।
- **F56** (major, segment 265): The quoted assumption “users frequently think in terms of dollars” is untranslated, and “लगभग $1 के अनुसार पैमाने वाली” does not clearly explain how the grid is scaled.  
  Proposed fix: वे इस धारणा से शुरू करते हैं कि “उपयोगकर्ता अक्सर डॉलर के हिसाब से सोचते हैं।” उनका एक नियम लेनदेन का भुगतान उस आउटपुट को मानता है जिसकी राशि ऐसी satoshi ग्रिड पर गोल हो जिसमें दो क्रमागत बिंदुओं का अंतर उस दिन की कीमत पर लगभग $1 के बराबर हो।
- **F57** (critical, segment 266): “लगभग 7% तक भिन्न” introduces an upper-limit reading. The English reports a difference of almost 7%, not a range of differences up to that value.  
  Proposed fix: कुछ मिनट के अंतर पर पाँच एक्सचेंजों के भावों में 7% से थोड़ा कम अंतर था
- **F58** (critical, segment 267): “लेनदेन के आकार और साइज़” fails to distinguish the two analysis dimensions. “सभी दिनों और शांत दिनों पर” can also turn the annual pooled comparisons into a claim about individual days.  
  Proposed fix: Use “लेनदेन की बनावट और आउटपुट की राशि के अनुसार बाँटकर” and “सरल लेनदेनों के छोटे आउटपुट में, 2025 और 2026 के अब तक के आँकड़ों में डॉलर में गोल आउटपुट का शुद्ध हिस्सा 10,000-sat वाले हिस्से से अधिक है, लेकिन 1,000-sat वाले हिस्से से अधिक नहीं है। यह बात सभी दिनों को मिलाकर और केवल शांत दिनों को लेकर, दोनों तुलनाओं में सही है।”
- **F59** (major, segment 297): “लेनदेन के आकार और साइज़” obscures the dimensions of the published table. One is transaction structure and the other is output size. “शांत-दिन जाँच का … आउटपुट” also leaves the result file easy to confuse with a transaction output.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/materials/#data">दैनिक समेकित तालिका</a> जिसे परीक्षण पढ़ते हैं (दिन, लेनदेन की बनावट और आउटपुट की राशि के अनुसार गिनतियाँ, 2010-08-16 से 2026-12-09), और शांत-दिन जाँच से निकले फ़्रीज़ किए गए परिणाम।
- **F60** (major, segment 331): “कोई … शर्त नहीं बदली” refers to conditions. Here “qualification” means the caveats or scope limits attached to a finding.  
  Proposed fix: नहीं। केवल शब्दावली बदली; कोई संख्या, निष्कर्ष या उससे जुड़ी सीमा नहीं बदली।
- **F61** (critical, segment 346): “जो शर्तें वह रखता था” suggests that the summary imposed conditions. The disclosure is that qualifications to the finding were moved or retained elsewhere, not dropped.  
  Proposed fix: उस वाक्य में निष्कर्ष के साथ बताई गई सीमाएँ “30 सेकंड में” और लेख में बनी हुई हैं।
- **F62** (major, segment 354): “लेनदेन के आकार” can be read as monetary sizes rather than structures. “पढ़े गए हर स्रोत में अब यह भी बताया गया है” wrongly places the comparison inside the cited works rather than in this study's notes on those sources.  
  Proposed fix: Replace “लेनदेन के आकार” with “लेनदेन की बनावटें”. Replace the source sentence with “अब यह अध्ययन पढ़े गए हर स्रोत के लिए यह भी बताता है कि उसका अपना नतीजा उस स्रोत से कैसे संबंधित है (रिलीज़ जाँच 29, शोध सूची पर दिखाई गई)।”

## Could not verify

- In segment 128, the English says “first lead in 2025” but also reports a calm-day lead in 2020–22. The surrounding text points to the start of a sustained lead, but the intended wording of this finding needs author confirmation.
- The supplied segments do not include the rendered charts, complete tables, linked pages, underlying files, or review records. Their contents and behavior could not be checked against the translated page.
