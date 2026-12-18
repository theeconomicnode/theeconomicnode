# Translation review: /hi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7e5a0f1913b29555a5ddc9af63cfeb3ec3fa61c9cd1a82265d38afe6ca882717`; 39750 tokens in, 14149 out; about $0.11.

## Verdict

Only after the fixes below. The Hindi changes or obscures several publication-critical details: whether spending is measured by coin count or bitcoin value, which comparison determines H3, how much uncertainty remains, and what the validation and corrections established.

## Findings

- **F1** (critical, segment 2): “ज़्यादा खर्च होते हैं” does not say that small coins are spent more often, and “पुराने सिक्कों का हिस्सा” can mean the share of the stock held in older coins rather than the share of the slowdown attributable to them.  
  Proposed fix: छोटे बिटकॉइन सिक्के (0.01 BTC से कम) अब 2013-16 में उतनी ही उम्र के सिक्कों की तुलना में ज़्यादा बार खर्च होते हैं। कुल मिलाकर बिटकॉइन कम खर्च होता है; इस गिरावट का कितना हिस्सा सिर्फ़ सिक्कों के पुराने होने से आता है, यह तय नहीं है।
- **F2** (critical, segment 13): “समझा देंगे” presents the aging-only estimate as a definite future explanation rather than a counterfactual estimate.  
  Proposed fix: <b>आंशिक रूप से इसलिए कि सिक्के पुराने हो गए, पर कितना, यह हम नहीं बता सकते:</b> अगर सिर्फ़ सिक्कों की उम्र बदली होती, तो उससे इस गिरावट का लगभग आधा हिस्सा समझाया जा सकता था, लेकिन अनुमान की सीमा 39% से 96% तक है।
- **F3** (critical, segment 19): “नए सिक्के जल्दी खर्च होते हैं” drops the qualifier “tend to” and reads as a general rule.  
  Proposed fix: नए सिक्के आम तौर पर जल्दी खर्च होते हैं; पुराने सिक्के कम ही चलते हैं।
- **F4** (critical, segment 20): “उन सिक्कों के दसवें हिस्से के मूल्य” can mean the value of one tenth of the coins by count. The example takes one tenth of the total bitcoin value.  
  Proposed fix: उदाहरण के लिए, यदि तिमाही के दौरान उन सिक्कों में रखे कुल बिटकॉइन का दसवाँ हिस्सा खर्च होता है, तो सालाना दर 0.4 है।
- **F5** (major, segment 26): “गणना-अवशेष” means a calculation residual and does not identify the plotted measure as based on counting coins rather than weighting them by value.  
  Proposed fix: सिक्कों को एक-एक करके गिनने पर मिली खर्च-दर के अवशेष का रेखा चार्ट, सिक्के के आकार के अनुसार, 2014 से 2026: 0.01 BTC से कम के सिक्कों की रेखा 2018 से शून्य से ऊपर है और 2023–25 में लगभग +0.18 पर है; बड़े सिक्कों की रेखाएँ शून्य के पास या उससे नीचे हैं।
- **F6** (major, segment 31): “गणना-अवशेष” does not distinguish the coin-count residual from a value-based residual.  
  Proposed fix: सिक्कों को एक-एक करके गिनने पर मिली खर्च-दर के अवशेष का रेखा चार्ट, सिक्के के आकार के अनुसार, 2014 से 2026: 0.01 BTC से कम के सिक्कों की रेखा 2018 से शून्य से ऊपर है और 2023–25 में लगभग +0.18 पर है; बड़े सिक्कों की रेखाएँ शून्य के पास या उससे नीचे हैं।
- **F7** (critical, segment 38): “बाकी दो में से बड़े वाले” makes +0.22 a comparison with the physically larger coin class. H3 uses the larger residual of the two other classes, as specified in segment 204.  
  Proposed fix: (छोटे सिक्कों की सालाना खर्च-दर का अवशेष बाकी दो आकार-वर्गों के अवशेषों में से अधिक वाले से +0.22 ऊपर था, सीमा +0.14 से +0.33)
- **F8** (major, segment 38): “अक्सर” says wallets might consolidate small coins often, not that they might do so more often than before.  
  Proposed fix: हो सकता है कि वॉलेट छोटे सिक्कों को पहले से ज़्यादा बार एक साथ जमा कर रहे हों।
- **F9** (critical, segment 40): “सिक्कों के पास मौजूद सिक्कों के बिटकॉइन” obscures what the percentages are shares of. The denominator is the total bitcoin held in existing coins.  
  Proposed fix: इन्हीं वर्षों में सिक्के पुराने हो गए: मौजूदा सिक्कों में रखे कुल बिटकॉइन का लगभग 21% हिस्सा 2016 में चार या उससे ज़्यादा साल पुराने सिक्कों में था; 2025 में यह हिस्सा 39% था।
- **F10** (critical, segment 63): “उन सिक्कों के हिस्से के रूप में” leaves the denominator unclear and can be read as a fraction of the number of coins. The chart uses the bitcoin value held in those coins.  
  Proposed fix: मौजूदा सिक्कों में रखे कुल बिटकॉइन का हर साल खर्च होने वाला हिस्सा, 2012 से 2026
- **F11** (critical, segment 82): “उन सिक्कों के हिस्से के रूप में” does not identify the denominator as bitcoin value. “पहले तीन महीने” and “पहले छह महीने” also leave it unclear that the rows use coin-age bands, not calendar periods.  
  Proposed fix: डॉट चार्ट: 2016–17 से 2023–25 तक की गिरावट का वह हिस्सा जो सिर्फ़ सिक्कों के पुराने होने से समझाया जाता है, परीक्षण चलाने के 27 तरीकों में। गिरावट उस सालाना हिस्से में है जो मौजूदा सिक्कों में रखे कुल बिटकॉइन में से खर्च हुआ। उम्र के समूहन के अनुसार तीन पंक्तियाँ: तीन महीने से कम उम्र के सिक्कों को अलग समूह में रखने पर 53–60%, छह महीने से कम उम्र के सिक्कों को अलग समूह में रखने पर 47–51%, और एक साल से कम उम्र के सभी सिक्कों को एक साथ रखने पर 37–43%। आधे की सीमा डैश वाली रेखा से दिखाई गई है।
- **F12** (critical, segment 88): “उन सिक्कों के हिस्से के रूप में” obscures the value denominator, and the first three or six months are not explicitly identified as the ages of the coins being grouped.  
  Proposed fix: डॉट चार्ट: 2016–17 से 2023–25 तक की गिरावट का वह हिस्सा जो सिर्फ़ सिक्कों के पुराने होने से समझाया जाता है, परीक्षण चलाने के 27 तरीकों में। गिरावट उस सालाना हिस्से में है जो मौजूदा सिक्कों में रखे कुल बिटकॉइन में से खर्च हुआ। उम्र के समूहन के अनुसार तीन पंक्तियाँ: तीन महीने से कम उम्र के सिक्कों को अलग समूह में रखने पर 53–60%, छह महीने से कम उम्र के सिक्कों को अलग समूह में रखने पर 47–51%, और एक साल से कम उम्र के सभी सिक्कों को एक साथ रखने पर 37–43%। आधे की सीमा डैश वाली रेखा से दिखाई गई है।
- **F13** (major, segment 94): “तीन न्यूनतम सिक्का-आकार, जो मुश्किल से अलग होते हैं” says the minimum sizes themselves barely differ. The estimates barely differ when that threshold is changed, as segment 185 explains.  
  Proposed fix: हर बिंदु एक रन दिखाता है (तीन अलग शुरुआती अवधियाँ और तीन न्यूनतम सिक्का-आकार; न्यूनतम आकार बदलने से नतीजे में बहुत कम फ़र्क़ पड़ता है)।
- **F14** (critical, segment 104): “हर साल खर्च हुए बिटकॉइन का हिस्सा” reads as a breakdown of all spent bitcoin by age. The chart shows what fraction of the bitcoin held in each age group is spent per year.  
  Proposed fix: सिक्कों की उम्र के अनुसार उनमें रखे बिटकॉइन का हर साल खर्च होने वाला हिस्सा, तीन अवधियों में (हर ग्रिडलाइन का मान उसके ठीक नीचे वाली ग्रिडलाइन के मान का दस गुना है)
- **F15** (critical, segment 124): “बताता है” makes the cited research say that most movement is of this kind; the English says it “suggests” this.  
  Proposed fix: सिक्कों की आवाजाही का एक्सचेंजों तक पता लगाने वाले शोध से संकेत मिलता है कि ब्लॉकचेन पर ज़्यादातर आवाजाही इसी तरह की है:
- **F16** (major, segment 124): “बचा हुआ बदला हुआ पैसा” does not identify transaction change and can be read as exchanged money or ordinary cash change.  
  Proposed fix: सिक्के भेजने का मतलब किसी को भुगतान करना नहीं है: एक ही मालिक के अपने वॉलेटों के बीच सिक्के भेजना, लेनदेन में भेजने वाले को वापस मिला बिटकॉइन (चेंज), और सिक्कों को एक साथ जमा करना, सब गिने जाते हैं।
- **F17** (critical, segment 125): “किसी ने उसे कितने समय तक रखा” refers to holding that individual coin. The limitation is that the blockchain does not show how long anyone held bitcoin, even if it shows the age of a particular coin.  
  Proposed fix: एक ही मालिक के अपने वॉलेटों के बीच भेजे जाने पर सिक्के की उम्र फिर से शून्य हो जाती है, और ब्लॉकचेन यह नहीं दिखाती कि किसी ने कितने समय तक बिटकॉइन रखा।
- **F18** (critical, segment 136): “अनसुलझे आधे पर आ गई” makes it sound as though half the slowdown is itself unresolved. The estimated share attributable to aging fell to about half, and whether it accounted for at least half became unresolved.  
  Proposed fix: पहले रन में लगा कि गिरावट का ज़्यादातर हिस्सा सिक्कों के पुराने होने से आया। हर अवधि की शुरुआत में कौन-से सिक्के मौजूद थे, इसकी सटीक गिनती करने पर यह अनुमान घटकर लगभग आधा रह गया, और यह तय नहीं हो सका कि हिस्सा कम से कम आधा था या नहीं।
- **F19** (major, segment 136): “धारक अपने सिक्कों पर बैठे हैं” translates the idiom “sitting on their coins” literally instead of conveying that holders keep their coins rather than moving or spending them.  
  Proposed fix: हमने इस सवाल से शुरुआत की कि क्या बिटकॉइन की कम आवाजाही यह दिखाती है कि धारक अपने सिक्के खर्च करने के बजाय अपने पास रख रहे हैं।
- **F20** (major, segment 139): “पहले से ज़्यादा खर्च” can refer to a greater amount, and “बदलती हैं कि वे कब चलते हैं” does not express a coherent relationship between fee conditions and timing. The English permits two readings of the fee question.  
  Proposed fix: किस तरह के लेनदेन में छोटे सिक्के पहले से ज़्यादा बार खर्च होते हैं, और जब उनकी आवाजाही होती है, तो क्या शुल्क की स्थितियाँ बदलती हैं? If the authors mean that fees affect timing, use “और क्या शुल्क की स्थितियाँ इस बात पर असर डालती हैं कि छोटे सिक्के कब खर्च होते हैं?” for the second clause instead.
- **F21** (critical, segment 143): “पहले से कम” weakens “less than ever” from an all-time comparison to an unspecified comparison with the past.  
  Proposed fix: जब आप पढ़ें कि बिटकॉइन की आवाजाही अब तक के सबसे निचले स्तर पर है, तो पूछिए कि क्या सिक्के बस पुराने हो गए हैं।
- **F22** (major, segment 146): “unspent transaction output” leaves the technical definition in English instead of using the fixed Hindi terms for transaction and output. The same term is translated in segment 19.  
  Proposed fix: (तकनीकी रूप से, ऐसा लेनदेन आउटपुट जो अभी खर्च नहीं हुआ है)
- **F23** (major, segment 159): The cited study title is left in English without the required Hindi title in square brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [बड़े बिटकॉइन सिक्कों की आवाजाही तेज़ है, लेकिन अंतर घटा है]
- **F24** (major, segment 163): The cited study title is again missing its required Hindi translation in square brackets.  
  Proposed fix: <span class="muted"><a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [बड़े बिटकॉइन सिक्कों की आवाजाही तेज़ है, लेकिन अंतर घटा है] के साथ।</span>
- **F25** (major, segment 167): “हमारे काम के तरीके से नए हैं?” is a literal rendering of “new to” and does not naturally ask whether the reader is unfamiliar with the research process.  
  Proposed fix: <b>क्या हमारे काम करने का तरीका आपके लिए नया है?</b>
- **F26** (critical, segment 178): In the formula, “÷ वह मूल्य” can refer to the immediately preceding value spent. The denominator is the total value of the outputs that existed at the start of the quarter.  
  Proposed fix: मौजूदा स्टॉक का तिमाही खर्च-वेग आयु-वर्ग के अनुसार निकाला जाता है: 4 × (तिमाही की शुरुआत में मौजूद आउटपुट से उस तिमाही में खर्च हुआ मूल्य) ÷ (तिमाही की शुरुआत में मौजूद उन आउटपुट का कुल मूल्य)।
- **F27** (critical, segment 178): “352,633 BTC शामिल है जो पहले ही खर्च हो चुका है और जो निर्धारित जारी-करण से ज़्यादा है” assigns both properties to 352,633 BTC. This sentence says the published stock total exceeds scheduled issuance.  
  Proposed fix: संस्करण 2.1: फ़्रीज़ किए गए लोडर ने 2009 में हुए खर्च कभी नहीं घटाए, इसलिए 2010 से हर प्रकाशित स्टॉक में पहले ही खर्च हो चुके 352,633 BTC शामिल हैं, और स्टॉक का कुल योग निर्धारित निर्गम से ज़्यादा है।
- **F28** (critical, segment 178): “पैमाने की निचली सीमा ≥ 0.5” attaches the lower bound to the threshold itself. H1's rule compares the lower bound of the estimated interval with the 0.5 threshold.  
  Proposed fix: H1 हिस्सा 0.54 (95% तिमाही-ब्लॉक बूटस्ट्रैप अंतराल 0.39–0.96; समर्थन की शर्त: अंतराल की निचली सीमा ≥ 0.5), अनसुलझा
- **F29** (critical, segment 178): “F देर ÷ शुरुआत” does not identify the numerator and denominator as F in the late and early comparison windows.  
  Proposed fix: H2: बाद की अवधि का F ÷ शुरुआती अवधि का F = 0.82 (0.68–0.99; निर्णय-सीमा 0.75), अनसुलझा (v1 0.85, समर्थित); 2020–22 के मुकाबले 0.97।
- **F30** (critical, segment 178): “गणना-अवशेष” does not identify the measure as count-based, and “बाकी आकारों में बड़े वाले से अंतर” makes the +0.22 gap a comparison with the larger size class rather than the larger residual.  
  Proposed fix: H3: आउटपुट को एक-एक करके गिनने पर मिली खर्च-दर का अवशेष, 2023–25: +0.13 (+0.05 से +0.21); 0.01 BTC से कम के आउटपुट का अवशेष +0.18, और बाकी आकार-वर्गों के अवशेषों में से अधिक वाले से अंतर +0.22 (+0.14 से +0.33), समर्थित (दोनों शर्तें पास), मामूली अंतर से:
- **F31** (major, segment 180): “गणना वाला नतीजा” says the calculated result, not the result based on counting outputs rather than weighting by value.  
  Proposed fix: पूर्व-निर्धारित नियम के तहत आउटपुट को एक-एक करके गिनने पर मिला नतीजा मामूली अंतर से समर्थित है
- **F32** (critical, segment 180): “0.5, 0.75 और +0.05 के पैमानों के विरुद्ध” does not clearly identify those three numbers as the decision thresholds chosen after the exploratory estimates were seen.  
  Proposed fix: प्रोटोकॉल में बताया गया है कि लगभग 0.7, 0.85 और +0.18 के अन्वेषणात्मक अनुमान देखने के बाद निर्णय की सीमाएँ 0.5, 0.75 और +0.05 तय की गईं।
- **F33** (critical, segment 182): “अवधि ... खींचता है” and “अवधियाँ खींचने” can mean stretching the windows, not drawing bootstrap samples from them.  
  Proposed fix: मुख्य कोड उसी रैंडम सीड वाले लूप में 2020–22 की अवधि से भी बूटस्ट्रैप नमूने लेता है (बाहरी समीक्षा-बिंदु 3); केवल तीन निर्दिष्ट अवधियों से नमूने लेने वाली जाँच में v1 के अंतराल 0.01 से कम बदले।
- **F34** (major, segment 183): “ऊँचाई के क्रम” does not name block height. This validation limit concerns the fact that block-header times are not always ordered by block height.  
  Proposed fix: तिमाही की सीमाएँ ब्लॉक हेडर में दर्ज समय से तय की गईं; ये समय हमेशा ब्लॉक ऊँचाई के क्रम में नहीं होते।
- **F35** (critical, segment 185): “असल में नौ हैं” says there are really only nine specifications. The English says the 27 specifications are effectively equivalent to nine because the minimum-size choice barely affects the estimates.  
  Proposed fix: <b>ग्रिड:</b> न्यूनतम आकार बदलने से नतीजों पर बहुत कम असर पड़ता है, इसलिए 27 विनिर्देश व्यावहारिक रूप से नौ के बराबर हैं; इनसे बिंदु अनुमान मिलते हैं, ये न तो अंतराल पर आधारित परीक्षण हैं, न स्वतंत्र दोहराव।
- **F36** (critical, segment 189): “जैसे वे 2013–16 में थे” can imply that the same outputs are tracked across both periods. “बड़े वाले से अंतर” also makes +0.22 a comparison with the larger size class rather than the larger of the two other residuals.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">F1</a> · अवलोकन · <b>समर्थित</b></span><br>2023–25 में 0.01 BTC से कम के आउटपुट, 2013–16 में उतनी ही उम्र के आउटपुट की तुलना में, साल में +0.18 बार ज़्यादा खर्च हुए (+0.10 से +0.28); बाकी दो आकार-वर्गों के अवशेषों में से अधिक वाले के मुकाबले अंतर +0.22 था (+0.14 से +0.33)।
- **F37** (critical, segment 191): “गिरावट के 0.54 (0.39–0.96) का अनुमान” can make these figures read as the size of the velocity decline, not the share of that decline predicted by aging alone.  
  Proposed fix: सिर्फ़ सिक्कों की उम्र बढ़ने के आधार पर अनुमान है कि मूल्य-वेग में 2016–17 से 2023–25 तक हुई गिरावट का 0.54 (0.39–0.96) हिस्सा इससे समझाया जा सकता है।
- **F38** (critical, segment 192): “ठोस गिरावट” can mean a clearly established decline. The two labels concern the magnitude of the decline; whether either label is established is a separate question.  
  Proposed fix: न &quot;कोई बड़ी गिरावट नहीं&quot; (कम से कम 0.75) और न &quot;बड़ी गिरावट&quot; स्थापित हुई है।
- **F39** (critical, segment 198): “निचली 95% सीमा” does not clearly identify the lower endpoint of the 95% interval, and “बिंदु ≥ 0.5” does not identify the robustness criterion as applying to the point estimate.  
  Proposed fix: समर्थित यदि 95% अंतराल की निचली सीमा ≥ 0.5; समर्थित नहीं यदि अंतराल की ऊपरी सीमा &lt; 0.5; अन्यथा अनसुलझा। मज़बूत यदि 27 में से कम से कम 18 विनिर्देशों में बिंदु अनुमान ≥ 0.5 हो।
- **F40** (critical, segment 201): “ठोस गिरावट” can convey certainty rather than size. H2's 0.75 rule classifies the magnitude of a decline using the interval bounds.  
  Proposed fix: "कोई बड़ी गिरावट नहीं" यदि निचली सीमा ≥ 0.75; "बड़ी गिरावट" यदि ऊपरी सीमा &lt; 0.75; अन्यथा अनसुलझा
- **F41** (major, segment 202): “केवल बिंदु” does not convey that 27/27 refers only to point estimates, not to tests using the intervals.  
  Proposed fix: 0.82 (0.68–0.99); 27/27 (केवल बिंदु अनुमानों के आधार पर); <b>अनसुलझा</b>
- **F42** (critical, segment 204): “गणना-अवशेष” does not specify that condition (a) uses a residual based on counting outputs, not on bitcoin value.  
  Proposed fix: H3: (a) 2023–25 में आउटपुट को एक-एक करके गिनने पर मिली खर्च-दर का अवशेष ≥ 0.05;
- **F43** (major, segment 207): “खिड़की” is a literal translation of “window” that does not identify the time periods indexing the table.  
  Proposed fix: अवधि के अनुसार मूल्य-वेग (तिमाही की शुरुआत के सटीक डेटा पर आधारित)
- **F44** (major, segment 215): “वही अवधियाँ 1.85 और 1.06 पढ़ती हैं” does not clearly say that those numbers are rates for the same periods. “तेज़ी से घूमने वाले आउटपुट” also obscures why those outputs inflated the rate: they were spent soon after creation.  
  Proposed fix: पहले रन के प्रॉक्सी से उन्हीं अवधियों की दरें 1.85 और 1.06 थीं: हर तिमाही की शुरुआत के ठीक बाद बने और जल्दी खर्च हो गए आउटपुट को गिनने से प्रॉक्सी ने दरों को लगभग दोगुना कर दिया।
- **F45** (critical, segment 221): “अगले ज़्यादा युवा वर्ग का हैज़र्ड उधार लेता है (प्राथमिक आधार में 8+ साल)” can make 8+ years sound like the next younger band. It is the band below 0.5% in the primary base, so it takes the next younger band's hazard.  
  Proposed fix: आधार स्टॉक के 0.5% से कम हिस्से वाले आयु-वर्ग के लिए उससे ठीक छोटे आयु-वर्ग का हैज़र्ड इस्तेमाल होता है। प्राथमिक आधार अवधि में यह नियम 8+ साल वाले वर्ग पर लागू होता है।
- **F46** (major, segment 227): “तिमाही-शुरुआत की सदस्यता” does not explain what was checked. “सीमा पर पड़ने वाला बिन” also does not say that the bin spanned both sides of the quarter boundary.  
  Proposed fix: 13 दिसंबर 2026: बाहरी समीक्षा study-16-v1-r1 (17 समीक्षा-बिंदु; बिंदु 11: तिमाही की शुरुआत में कौन-से आउटपुट मौजूद थे)। तिमाही की सीमा के दोनों ओर फैले बिन को हटाकर की गई शुरुआती जाँच में H1 का मान 0.52 हो गया।
- **F47** (critical, segment 228): “जो पहले ही खर्च हो चुके हैं और जो निर्धारित जारी-करण से ज़्यादा है” incorrectly attaches the issuance comparison to the spent bitcoin or outputs. The subject of “exceeds” is each published stock total.  
  Proposed fix: इसलिए 2010 से हर प्रकाशित स्टॉक में पहले ही खर्च हो चुके 352,633 BTC (2,887 आउटपुट) शामिल हैं, और स्टॉक का कुल योग निर्धारित निर्गम से ज़्यादा है।
- **F48** (critical, segment 228): “तिमाही-सदस्यता स्थापित नहीं करती” does not tell the reader what the snapshot check cannot establish.  
  Proposed fix: स्नैपशॉट से की गई जाँच यह साबित नहीं करती कि हर आउटपुट को सही तिमाही में रखा गया था
- **F49** (major, segment 230): “अलग से गणना-नतीजा” does not convey that the study adds a separate result based on counting outputs, distinct from the value-based result.  
  Proposed fix: यह अध्ययन उस पद्धति का यह नया उपयोग, आयु-समूहन और तारीख़-निर्धारण के प्रति उसकी संवेदनशीलता, और आउटपुट को एक-एक करके गिनने पर मिला अलग नतीजा पेश करता है।
- **F50** (major, segment 238): “गणना बनाम मूल्य” obscures what was contrasted in the exploration sessions: counting outputs versus measuring by bitcoin value.  
  Proposed fix: संस्थापक के साथ अन्वेषण सत्र (1% नमूना, फिर पूरी ब्लॉकचेन; आउटपुट की गिनती बनाम उनका मूल्य; रिटेंशन)
- **F51** (critical, segment 245): “केवल सीमित रूप में” drops the comparative in the review verdict: the acceptable form had to be narrower than the one reviewed, not merely limited.  
  Proposed fix: पूरा (13 दिसंबर 2026): "केवल अधिक सीमित रूप में", 17 समीक्षा-बिंदु; जवाब प्रकाशित
- **F52** (major, segment 262): “गणना खर्च-वेग” does not name the basis of this registered measure: counting outputs, in contrast to the value-weighted measure in segment 261.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">मौजूदा स्टॉक का आउटपुट की गिनती पर आधारित खर्च-वेग</a> <span class="muted">(संस्करण 1)</span>
- **F53** (major, segment 286): “निष्कर्ष या निष्कर्ष” collapses the revision log's distinction between individual research findings and the study's conclusion.  
  Proposed fix: नहीं। सिर्फ़ शब्दांकन बदला; न कोई संख्या बदली, न कोई विशिष्ट शोध निष्कर्ष, न समग्र निष्कर्ष।
- **F54** (critical, segment 289): “352,633 BTC शामिल था ... जो निर्धारित जारी-करण से ज़्यादा था” attaches the issuance comparison to the spent amount. The English says each published stock total exceeded scheduled issuance.  
  Proposed fix: इसलिए 2010 से हर प्रकाशित स्टॉक में पहले ही खर्च हो चुके 352,633 BTC शामिल थे, और स्टॉक का कुल योग निर्धारित निर्गम से ज़्यादा था।
- **F55** (critical, segment 289): “सटीक तिमाही-शुरुआत सदस्यता के दावे” obscures the claim withdrawn by this correction: that the scan had determined exactly which outputs existed at each quarter start.  
  Proposed fix: पृष्ठ अब इस दावे की जगह सत्यापन की सीमाएँ बताता है कि हर तिमाही की शुरुआत में मौजूद आउटपुट की पहचान सटीक थी
- **F56** (major, segment 301): Both historical headlines are quoted only in English, so a Hindi-only reader cannot tell how the headline changed. The English strings should remain as the historical record, with Hindi translations alongside them.  
  Proposed fix: शीर्षक को &quot;Small bitcoin coins are spent more often, while spending from existing bitcoin has slowed&quot; [छोटे बिटकॉइन सिक्के ज़्यादा बार खर्च होते हैं, जबकि मौजूदा बिटकॉइन कम खर्च हो रहा है] से छोटा करके &quot;Small coins move more, while bitcoin as a whole moves less&quot; [छोटे सिक्कों की आवाजाही बढ़ी, जबकि कुल मिलाकर बिटकॉइन की आवाजाही घटी] किया गया
- **F57** (major, segment 305): “पढ़े गए हर स्रोत में अब यह भी बताया गया है” says the cited publications themselves now explain their relationship to this study. The revision adds that comparison to this page's discussion of each source.  
  Proposed fix: इस पृष्ठ पर अब पढ़े गए हर स्रोत के बारे में यह भी बताया गया है कि इस अध्ययन का नतीजा उससे कैसे जुड़ता है (रिलीज़ जाँच 29, शोध सूची में दिखाई गई)।

## Could not verify

- Segment 139: the English fee question can ask whether fee conditions change when small coins move or whether fee conditions affect when those coins move. The authors need to confirm the intended reading.
- Segment 193: read literally, the English assigns the move from 0.74 to 0.54 to using bin-start dating instead of exact quarter starts. The correction history in segments 99, 152 and 274 gives the opposite direction. The Hindi follows segment 193's wording; the intended wording needs source confirmation.
- The English header in segment 3 says version 2.2, while segments 225 and 305 identify version 2.3. Segment 181 gives December 9 for block 979,718, while segments 215 and 289 identify December 11 as the corrected end date. The Hindi preserves the respective source labels; no authoritative replacement can be chosen from these segments alone.
- The rendered charts, the referenced “What survives the alternatives” table, and the contents of linked pages, files and archives were not supplied. Only the text, attributes and links provided could be reviewed.
