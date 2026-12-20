# Translation review: /hi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `5e3f9207c23f54af0c668134b5386dff06c692cfa59713d9f0fed8b6acb87aaf`; 40518 tokens in, 9761 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi version needs to preserve the distinction between coin movement and ordinary spending, state the units clearly in reusable chart text, and make clear that December 8 is the cutoff for the 2026 data, not the date those data stopped being held out. The authors should also resolve the ambiguous review attribution in segment 241.

## Findings

- **F1** (major, segment 1): “ज़्यादा बार खर्च होते हैं” narrows “move faster” to spending. On its own, the headline can be read as a finding about purchases rather than on-chain movement.  
  Proposed fix: बड़े बिटकॉइन कॉइन की आवाजाही ज़्यादा बार हुई, लेकिन छोटे कॉइन से उनका अंतर घटा है
- **F2** (major, segment 2): “कॉइन” drops “bitcoin” from the standalone description, and “कितनी बार खर्च होगा” changes the question from how often a coin moves to how often it will be spent.  
  Proposed fix: क्या किसी बिटकॉइन कॉइन में रखी राशि से अंदाज़ा लगाया जा सकता है कि उसकी आवाजाही कितनी बार होगी? 2014–2025 में बड़े कॉइन की आवाजाही कहीं ज़्यादा बार हुई, लेकिन छोटे कॉइन के मुकाबले उनकी खर्च दर लगभग 54 गुना से घटकर 2023–25 में 6.5 गुना रह गई।
- **F3** (major, segment 4): “ज़्यादा बार खर्च होते हैं” changes the heading’s on-chain movement into ordinary spending.  
  Proposed fix: बड़े बिटकॉइन कॉइन की आवाजाही ज़्यादा बार हुई, लेकिन छोटे कॉइन से उनका अंतर घटा है
- **F4** (major, segment 5): “चेन पर” introduces an unexplained shorthand before the Hindi reader has been told that the observation comes from the blockchain.  
  Proposed fix: ब्लॉकचेन पर इसका उलटा दिखा है, और वह भी बड़े अंतर से।
- **F5** (major, segment 12): “एक ही रेखा फ़िट करने पर” replaces the English’s plain description of the comparison with an unexplained statistical loanword in a summary bullet.  
  Proposed fix: सभी आठ आकार-वर्गों के आँकड़ों के बीच से एक रेखा खींचकर तुलना करने पर
- **F6** (major, segment 14): “चेन से” leaves readers of the standalone bullet to guess which record cannot identify owners or explain the movement.  
  Proposed fix: ब्लॉकचेन से यह नहीं पता चलता कि ये कॉइन किसके पास हैं या उनकी आवाजाही क्यों होती है।
- **F7** (major, segment 17): “ज़्यादा बार खर्च होते हैं” changes “move more” into a claim about spending in the heading.  
  Proposed fix: पहली नज़र में दिखने वाला नियम: बड़े कॉइन की आवाजाही ज़्यादा बार होती है
- **F8** (major, segment 24): “साल में खर्च की दर” does not tell the standalone reader that the rate is in multiples of the amount held per year. It could be read as an annual percentage or an amount spent.  
  Proposed fix: 2014 से 2025 तक और 2026 में 8 दिसंबर तक: हर आकार-वर्ग से सालाना कितने गुना बिटकॉइन खर्च हुआ, उसमें रखे बिटकॉइन की तुलना में; गहरे खाने ऊँची दर दिखाते हैं।
- **F9** (major, segment 25): The standalone alt text gives “वार्षिकीकृत” without plainly stating that the partial 2026 figures have been converted to yearly rates.  
  Proposed fix: आठ आकार-वर्गों में रखी राशि की तुलना में सालाना खर्च की दर दिखाने वाला रंगीन खानों का चार्ट। इसमें 2014 से 2025 तक के आँकड़े और 2026 में 8 दिसंबर तक के आँकड़े हैं; 2026 की दर को सालाना दर में बदला गया है।
- **F10** (major, segment 36): “2026 में 8 दिसंबर तक, परीक्षण तक अलग रखा गया; वार्षिकीकृत” leaves the subject implicit and does not clearly distinguish the data cutoff, the holdout, and conversion to a yearly rate.  
  Proposed fix: *2026 के आँकड़े 8 दिसंबर तक के हैं। उन्हें परीक्षण तक अलग रखा गया था और दर को सालाना दर में बदला गया है।
- **F11** (major, segment 37): The standalone alt text gives “वार्षिकीकृत” without plainly stating that the partial 2026 figures have been converted to yearly rates.  
  Proposed fix: आठ आकार-वर्गों में रखी राशि की तुलना में सालाना खर्च की दर दिखाने वाला रंगीन खानों का चार्ट। इसमें 2014 से 2025 तक के आँकड़े और 2026 में 8 दिसंबर तक के आँकड़े हैं; 2026 की दर को सालाना दर में बदला गया है।
- **F12** (major, segment 48): “2026 में 8 दिसंबर तक, परीक्षण तक अलग रखा गया; वार्षिकीकृत” leaves the subject implicit and does not clearly distinguish the data cutoff, the holdout, and conversion to a yearly rate.  
  Proposed fix: *2026 के आँकड़े 8 दिसंबर तक के हैं। उन्हें परीक्षण तक अलग रखा गया था और दर को सालाना दर में बदला गया है।
- **F13** (major, segment 49): “हर खाना एक कॉइन आकार का एक साल है” does not clearly say that a cell represents one size band’s rate in one year. “पंक्ति … वार्षिकीकृत है” also obscures that the rates, not the row, were converted.  
  Proposed fix: हर खाना किसी एक साल में एक आकार-वर्ग की खर्च दर दिखाता है। […] 2026 की पंक्ति में 8 दिसंबर तक के आँकड़े हैं, जिनसे सालाना दर निकाली गई है।
- **F14** (major, segment 55): “साल में खर्च की दर” leaves out that the chart expresses annual spending as a multiple of the amount held.  
  Proposed fix: तीन अवधियों में, हर आकार-वर्ग से सालाना कितने गुना बिटकॉइन खर्च हुआ, उसमें रखे बिटकॉइन की तुलना में
- **F15** (major, segment 76): “सबसे छोटे कॉइन … लगभग दो बार हो गए” and “सबसे बड़े … 17 पर आ गए” make the coins, rather than their spending rates, the subject of the numerical changes.  
  Proposed fix: सबसे छोटे कॉइन (1,000 से 10,000 sats) की खर्च दर साल में एक बार से कम से बढ़कर लगभग दो बार हो गई। सबसे बड़े कॉइन (100 BTC या उससे अधिक) की खर्च दर, जो 2014–19 में साल में 44 बार और 2020–22 में 74 बार थी, घटकर साल में 17 बार रह गई।
- **F16** (major, segment 78): “कॉइन पर सरल औसत” does not clearly identify an average giving each spent coin equal weight. “आंतरिक अदला-बदली” can also suggest an exchange or swap rather than movement within an operator’s wallets.  
  Proposed fix: जो कॉइन खर्च हुए, वे औसतन 0.7 दिन पुराने थे। इस औसत में हर खर्च हुए कॉइन को बराबर वज़न दिया गया है, इसलिए इससे पता नहीं चलता कि कितने कॉइन एक दिन के भीतर खर्च हुए। बहुत बड़े कॉइन की यह तेज़ आवाजाही एक्सचेंजों और कस्टोडियनों के वॉलेटों में होने वाली उस आंतरिक आवाजाही जैसी हो सकती है जिसका वर्णन <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> और अन्य ने किया है।
- **F17** (major, segment 85): “कॉइन पर सरल औसत” does not clearly tell the reader what is averaged or that each coin counts equally.  
  Proposed fix: दूसरी पंक्ति: खर्च के समय उन कॉइन की औसत उम्र (हर कॉइन को बराबर वज़न देकर)।
- **F18** (major, segment 90): “कॉइन पर सरल औसत” does not clearly tell the reader what is averaged or that each coin counts equally.  
  Proposed fix: दूसरी पंक्ति: खर्च के समय उन कॉइन की औसत उम्र (हर कॉइन को बराबर वज़न देकर)।
- **F19** (major, segment 97): “साल में खर्च की दर” leaves out that the chart expresses annual spending as a multiple of the amount held.  
  Proposed fix: तीन अवधियों में, हर आकार-वर्ग से सालाना कितने गुना बिटकॉइन खर्च हुआ, उसमें रखे बिटकॉइन की तुलना में
- **F20** (major, segment 98): “तीन युगों,” “स्लोप चार्ट,” and “लॉग पैमाना” leave the standalone reader with unexplained labels. “युगों” also suggests epochs rather than the three periods being compared.  
  Proposed fix: बिटकॉइन कॉइन के आकार के अनुसार खर्च: रेखाएँ तीन अवधियों में हर आकार-वर्ग की खर्च दर की तुलना करती हैं, उसमें रखी राशि के अनुपात में। पैमाने पर बराबर दूरी दर में बराबर गुणक का बदलाव दिखाती है।
- **F21** (major, segment 108): “तीन युगों,” “स्लोप चार्ट,” and “लॉग पैमाना” leave the standalone reader with unexplained labels. “युगों” also suggests epochs rather than the three periods being compared.  
  Proposed fix: बिटकॉइन कॉइन के आकार के अनुसार खर्च: रेखाएँ तीन अवधियों में हर आकार-वर्ग की खर्च दर की तुलना करती हैं, उसमें रखी राशि के अनुपात में। पैमाने पर बराबर दूरी दर में बराबर गुणक का बदलाव दिखाती है।
- **F22** (major, segment 125): “लॉलीपॉप चार्ट” is an unexplained chart label in standalone alt text. It does not tell a Hindi reader how the chart displays the rates.  
  Proposed fix: बिटकॉइन कॉइन के आकार के अनुसार खर्च: इस चार्ट में हर रेखा के सिरे पर एक बिंदु है, जो 100 BTC या उससे बड़े कॉइन की सालाना खर्च दर दिखाता है, उनमें रखी राशि के अनुपात में:
- **F23** (major, segment 127): “वार्षिकीकृत; परीक्षण से पहले देखा नहीं गया था” leaves implicit what was converted to a yearly rate and what was not examined.  
  Proposed fix: 2026 के आँकड़े 8 दिसंबर तक के हैं और उनसे सालाना दर निकाली गई है। परीक्षण से पहले इन आँकड़ों को नहीं देखा गया था।
- **F24** (major, segment 128): “लॉलीपॉप चार्ट” is an unexplained chart label in standalone alt text. It does not tell a Hindi reader how the chart displays the rates.  
  Proposed fix: बिटकॉइन कॉइन के आकार के अनुसार खर्च: इस चार्ट में हर रेखा के सिरे पर एक बिंदु है, जो 100 BTC या उससे बड़े कॉइन की सालाना खर्च दर दिखाता है, उनमें रखी राशि के अनुपात में:
- **F25** (major, segment 130): “वार्षिकीकृत; परीक्षण से पहले देखा नहीं गया था” leaves implicit what was converted to a yearly rate and what was not examined.  
  Proposed fix: 2026 के आँकड़े 8 दिसंबर तक के हैं और उनसे सालाना दर निकाली गई है। परीक्षण से पहले इन आँकड़ों को नहीं देखा गया था।
- **F26** (major, segment 131): “खोखला बिंदु 2026 में 8 दिसंबर तक है, वार्षिकीकृत” does not clearly say that the dot represents a yearly rate calculated from partial-year data.  
  Proposed fix: बिना भरा बिंदु 2026 में 8 दिसंबर तक के आँकड़ों से निकाली गई सालाना दर दिखाता है। परीक्षण तय करते समय हमने ये आँकड़े नहीं देखे थे।
- **F27** (critical, segment 135): “यह कॉइन की गति है” says the measure is the speed of coins. The limitation is that it measures coin movement, not money changing hands between people.  
  Proposed fix: यह कॉइन की आवाजाही का माप है, अलग-अलग लोगों के बीच पैसे के हाथ बदलने का नहीं।
- **F28** (critical, segment 161): “10,000 BTC के कॉइन” reads as coins worth exactly 10,000 BTC. The question refers to the threshold group, which includes larger coins.  
  Proposed fix: तो क्या 10,000 BTC या उससे बड़े कॉइन महत्वहीन थे?
- **F29** (critical, segment 182): “2026 में 8 दिसंबर तक अलग रखा गया” can say the data were held out until December 8. In English, December 8 is the coverage cutoff of the data held out.  
  Proposed fix: P009c (अवधियाँ 2014–19, 2020–22, 2023–25; 8 दिसंबर तक के 2026 के आँकड़े परीक्षण के लिए अलग रखे गए थे)
- **F30** (critical, segment 185): “2026 में 8 दिसंबर तक अलग रखा गया” can make December 8 the end of the holdout instead of the cutoff of the held-out data.  
  Proposed fix: 1,000 sats या उससे अधिक के आकार-वर्गों पर 2014–2025 के लिए परीक्षण; 8 दिसंबर तक के 2026 के आँकड़े परीक्षण के लिए अलग रखे गए थे
- **F31** (major, segment 190): “प्रमाण किसी निष्कर्ष को दोहराएँ” can mean restating a conclusion, not replicating a finding. This obscures what later evidence can change its status.  
  Proposed fix: स्थिति तभी बदलती है जब बाद के साक्ष्य उसी निष्कर्ष की फिर से पुष्टि करें, उसकी लागू होने की शर्तें स्पष्ट करें या उसका खंडन करें; यह रिपोर्ट कभी दोबारा नहीं लिखी जाती।
- **F32** (major, segment 236): “अन्वेषण से बाहर” can sound as though H4 was outside the research. The qualifier is about the 2026 data not having been used in exploration.  
  Proposed fix: H4 2026 में 8 दिसंबर तक (वर्णनात्मक; ये आँकड़े अन्वेषण के दौरान नहीं देखे गए थे): b8 टर्नओवर ≤ उसके 2020–22 स्तर का आधा
- **F33** (major, segment 241): “बाहरी समीक्षा” selects the external-review reading of “outside review.” The English could instead mean the check was outside the scope of the review, which is a different disclosure.  
  Proposed fix: लेखकों से अर्थ की पुष्टि करें। यदि जाँच बाहरी समीक्षा में हुई थी, लिखें: <b>रन के बाद सीमाओं की जाँच (बाहरी समीक्षा में):</b> यदि जाँच समीक्षा के दायरे से बाहर थी, लिखें: <b>रन के बाद सीमाओं की जाँच (समीक्षा के दायरे से बाहर):</b>
- **F34** (major, segment 298): “समूह बनाकर पहचाने गए एजेंटों” can imply that the researchers identified real agents. The English describes agents inferred by clustering, not verified identities.  
  Proposed fix: <a href="https://arxiv.org/abs/2201.13416">Campajola, D'Errico और Tessone</a> ने चार अन्य ब्लॉकचेन पर पाया कि समूहीकरण से अनुमानित इकाइयों में अधिक संपन्न इकाइयों के कॉइन की आवाजाही की दर अधिक थी।

## Could not verify

- Segment 241: the supplied English does not resolve whether “outside review” means an external review or a check outside the scope of review.
