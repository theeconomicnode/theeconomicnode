# Translation review: /hi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `4c789d8e1a1933cd0fdc5b8b1732336ed218d6c7701c8ba788bb758b7071cf2c`; 40066 tokens in, 11634 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs corrections to the measured population, the wording of several findings and checks, and chart text that could be misread on its own.

## Findings

- **F1** (major, segment 2): “भविष्यवाणियों से परखा गया” makes the predictions sound like the tool used to test the blocks, rather than the claims tested against block data.  
  Proposed fix: क्या बिटकॉइन की छोटी राशियाँ अब डॉलर में गोल आँकड़े बनती हैं या बिटकॉइन में? 2010 से अब तक के हर ब्लॉक के डेटा पर वे भविष्यवाणियाँ परखी गईं जिन्हें डेटा खोलने से पहले फ़्रीज़ किया गया था।
- **F2** (major, segment 8): In the standalone finding, “बिटकॉइन की मुख्य गोल इकाइयों” sounds like a reference to units of currency rather than the main rule for counting amounts as round in bitcoin. It obscures which comparison supports the finding.  
  Proposed fix: <b>बिटकॉइन नेटवर्क पर दर्ज छोटी राशियाँ अब डॉलर में ज़्यादा बार गोल मिलती हैं, जब उनकी तुलना बिटकॉइन में गोल राशियों के मुख्य माप से की जाती है। इसकी मुख्य वजह यह है कि बिटकॉइन में गोल राशियाँ पहले की तुलना में कहीं कम मिलती हैं।</b>
- **F3** (critical, segment 11): “जो एक या दो राशियाँ भुगतान करते हैं” can make the sample sound like transactions with one or two payments. The English describes the number of amounts paid out, which can include change and other non-payment outputs.  
  Proposed fix: Replace “सरल लेनदेनों (जो एक या दो राशियाँ भुगतान करते हैं)” with “सरल लेनदेनों (जिनसे एक या दो राशियाँ निकलती हैं)”.
- **F4** (major, segment 19): “स्केल छोटी संख्याओं को खींचता है” makes it sound as if the values themselves are changed, rather than the spacing used to display them.  
  Proposed fix: स्केल पर छोटे मानों के बीच ज़्यादा जगह दी गई है, ताकि तीनों रेखाएँ दिखाई दें।
- **F5** (major, segment 25): In the standalone chart title, “छोटे डॉलर की ओर झुकते हैं” can be read as referring to small dollar amounts or denominations. The English clearly refers back to small outputs.  
  Proposed fix: बड़े आउटपुट बिटकॉइन में ज़्यादा बार गोल मिलते हैं; छोटे आउटपुट में पलड़ा डॉलर की ओर झुका है।
- **F6** (major, segment 31): “बिटकॉइन की गोल राशियाँ फीकी पड़ गईं” does not clearly say that round-bitcoin amounts became less frequent. That decline, not a change in the amounts themselves, explains most of the long-run shift.  
  Proposed fix: दूसरी चौंकाने वाली बात: लंबे समय में डॉलर मुख्यतः इसलिए आगे निकले कि बिटकॉइन में गोल राशियाँ बहुत कम मिलने लगीं।
- **F7** (major, segment 39): “डॉलर की गोलाई शांत दिनों में” reads as a property of the dollar itself. On its own, the title does not clearly say that the chart shows amounts that are round when expressed in dollars.  
  Proposed fix: कीमत में कम उतार-चढ़ाव वाले दिनों में डॉलर में गोल राशियों का हिस्सा सबसे अधिक था
- **F8** (major, segment 40): “दिन के उच्च और निम्न के बीच कीमत कितनी हिली” can be read as price movement over the course of the day. The grouping variable is specifically the difference between the day's highest and lowest prices.  
  Proposed fix: 2025 में सरल लेनदेनों के छोटे आउटपुट ($100 से कम) में हर मुद्रा में गोल आउटपुट का हिस्सा, दिन की सबसे ऊँची और सबसे नीची कीमत के अंतर के अनुसार
- **F9** (major, segment 77): “बिटकॉइन गोलाई के फीके पड़ने” does not clearly explain what declined: the share of amounts round in bitcoin.  
  Proposed fix: दस वर्षों में अंतर का अधिकांश बदलाव इसलिए आया कि बिटकॉइन में गोल राशियों का हिस्सा घट गया; 2024–25 का आख़िरी बदलाव दोनों ओर से आया।
- **F10** (critical, segment 84): “दुर्लभ हो गई हैं” says the amounts have become rare in absolute terms. “Have become rarer” says they are less frequent than before.  
  Proposed fix: इसके दोनों मापों के अनुसार, बिटकॉइन में गोल छोटी ऑन-चेन राशियाँ दस वर्षों में पहले से कम मिलने लगी हैं।
- **F11** (major, segment 87): “5.6% तक पहुँचती है, जो 2015–19 में लगभग 21% थी” leaves the direction of change implicit and uses wording that can sound like a rise. The English explicitly identifies a decline on the same measure.  
  Proposed fix: 1,000 sats के ठीक गुणजों को भी गिनने पर, बिटकॉइन में गोल आउटपुट का हिस्सा 2015–19 के लगभग 21% से घटकर 2025 में 5.6% रह गया।
- **F12** (major, segment 109): “ऊपर का लेख अपने आप में पूर्ण है” suggests the article is exhaustive. The English says it can be read and understood without the specialist section.  
  Proposed fix: विशेषज्ञों के लिए; ऊपर का लेख इस खंड को पढ़े बिना भी समझा जा सकता है।
- **F13** (critical, segment 113): “3–5% दूर के बैंड से” refers to one band. The chance baseline is taken from multiple bands 3–5% away.  
  Proposed fix: डॉलर में गोल का अर्थ है कि दिन की समापन कीमत पर आउटपुट का मूल्य 1, 2, 2.5 या 5 × 10ⁿ USD के ±1% के भीतर है। इस दायरे में आने वाले आउटपुट के हिस्से में से 3–5% दूर के बैंडों से निकाला गया संयोग का आधारभूत हिस्सा घटाया जाता है।
- **F14** (critical, segment 121): “बारीक बिटकॉइन परीक्षण नहीं [सही निकले]” can suggest the finer test was invalid. The narrower outcome reflects a prediction that did not hold at the finer level, not a defective test.  
  Proposed fix: प्रोटोकॉल की परिणाम तालिका यह वर्ग तब देती है जब मुख्य तुलना में डॉलर की बढ़त और गिरावट से जुड़ी भविष्यवाणियाँ सही निकलें, लेकिन बारीक बिटकॉइन परीक्षण में डॉलर की बढ़त की भविष्यवाणी सही न निकले।
- **F15** (critical, segment 144): “निकट-बैंड का हिस्सा घटा 3–5% दूर के बैंडों के हिस्से का आधा है” is unclear about what is subtracted from what. The reported share is the near-band share minus half the share in the farther bands.  
  Proposed fix: रिपोर्ट किया गया हिस्सा निकालने के लिए, निकट बैंड के हिस्से में से 3–5% दूर वाले बैंडों के हिस्से का आधा घटाया जाता है। दूर वाले बैंडों की कुल चौड़ाई निकट बैंड की चौड़ाई से लगभग दोगुनी है।
- **F16** (major, segment 153): “$X ख़रीदें” reads as an instruction to buy dollars. The example is a withdrawal associated with buying a dollar amount's worth of bitcoin, not buying dollars.  
  Proposed fix: जिन वॉलेटों में राशि फ़िएट मुद्रा में दर्ज की जाती है, उनसे और “$X के बिटकॉइन ख़रीदें” जैसी निकासियों से डॉलर में गोल आउटपुट बनते हैं, भले ही वे किसी कीमत को न दर्शाएँ।
- **F17** (major, segment 158): “शांत दिनों के अंतराल” can mean gaps between calm days. The English refers to statistical intervals for the calm-day comparison.  
  Proposed fix: शांत दिनों की तुलना के सांख्यिकीय अंतराल निकालने के लिए दिनों का पुनर्नमूनाकरण किया जाता है।
- **F18** (critical, segment 166): In “9 दिसंबर को हमारे निर्णय लॉग में और रन लॉग में दर्ज है,” the date can apply to both logs. The English dates the decision-log entry, not the run-log entry.  
  Proposed fix: T1 से पहले यह जाँचा गया कि कीमत की फ़ाइल पहले स्कैन की फ़ाइल से बाइट-दर-बाइट समान थी। दोनों स्कैन ने उसी फ़ाइल का इस्तेमाल किया, जिसका SHA-256 हैश <code>95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75</code> है। यह हैश हमारे निर्णय लॉग में 9 दिसंबर को दर्ज किया गया था और रन लॉग में भी दर्ज है।
- **F19** (major, segment 192): “क्रॉसओवर वर्ष शांत दिनों पर टिकता है” does not clearly say what stays the same: the crossover year when the comparison is restricted to calm days.  
  Proposed fix: केवल शांत दिनों को गिनने पर भी बढ़त बदलने का वर्ष वही रहता है (जब दिन की सबसे ऊँची और सबसे नीची कीमत का अंतर लगभग 3% के भीतर हो)।
- **F20** (major, segment 200): “10,000 sats पर गोल” can be read as rounding an amount to 10,000 sats. The column counts outputs whose unchanged amounts are exact multiples of 10,000 sats.  
  Proposed fix: 10,000 sats के ठीक गुणज
- **F21** (major, segment 244): “सभी दिनों पर बिटकॉइन है” drops the comparison in the second half of the sentence. The finding is that bitcoin was ahead in 2020 when all days were included.  
  Proposed fix: 2020 में केवल शांत दिनों को देखें तो डॉलर आगे थे, लेकिन सभी दिनों को मिलाकर देखें तो बिटकॉइन आगे था।
- **F22** (major, segment 247): “1,000 sats पर गोल” can suggest rounding the data to the nearest 1,000 sats. The comparison counts amounts already at exact multiples of 1,000 sats.  
  Proposed fix: हर पंक्ति में किसी शुरुआती अवधि में 1,000 sats के ठीक गुणज वाले छोटे आउटपुट के हिस्से की तुलना 2022–26 के उसी हिस्से से की गई है।
- **F23** (major, segment 260): “यदि ... सरल समूह खाली हो गया हो” can make the pooling sound conditional on the group having emptied. The English says the pooling was done to check against that possibility.  
  Proposed fix: समेकन को छोड़कर लेनदेन की सभी बनावटों को एक साथ लिया गया, ताकि इस संभावना को ध्यान में रखा जा सके कि एक्सचेंजों के बैच लेनदेन अपनाने से सरल लेनदेन वाला समूह खाली हो गया हो।
- **F24** (major, segment 266): “पूरे-बिटकॉइन राशियाँ” does not clearly identify amounts with no fractional bitcoin component. The statistic is the share of outputs whose amounts are whole numbers of BTC.  
  Proposed fix: और बिना किसी दशमलव अंश वाली BTC राशियों का हिस्सा 2012 में सभी आउटपुट के लगभग 10% से घटकर 2019 से लगभग 0.6% रह गया।
- **F25** (major, segment 269): “बिटकॉइन की गोल राशियों के फीके पड़ने” does not clearly convey the measured decline in the frequency of round-bitcoin amounts, which explains most of the long-run change.  
  Proposed fix: लंबे समय में अधिकांश बदलाव इसलिए आया कि बिटकॉइन में गोल राशियाँ कम मिलने लगीं। बिटकॉइन वाले माप में यह गिरावट <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> पहले ही देख चुका था।

## Could not verify

- Segment 130: “first lead in 2025” cannot mean the first lead of any kind if dollars were also ahead on calm days in 2020–22. The Hindi takes it to mean the first sustained lead, consistent with the rule stated in segments 65 and 244.
