# Translation review: /hi/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f7bf0ce13700f6f0ca22be1c0477cac23bfb4868e2b01374d979bcb3db57e769`; 23714 tokens in, 8043 out; about $0.06.

## Verdict

Only after the fixes below. The Hindi needs corrections where it can change how readers understand a measure, its limitations, or the strength of a claim.

## Findings

- **F1** (critical, segment 50): “पिछले ब्लॉक से … पहले” compares a timestamp with the previous block, rather than explicitly with that block’s timestamp. The two-hour limit here is about timestamps being out of order, not about their difference from actual arrival times.  
  Proposed fix: टाइमस्टैम्प माइनर तय करते हैं। बाद के किसी ब्लॉक का टाइमस्टैम्प उससे पहले के ब्लॉक के टाइमस्टैम्प से लगभग दो घंटे तक पहले का हो सकता है। दो सप्ताह की तुलना में यह अंतर छोटा है। यह माप ब्लॉक आने की रफ़्तार बताता है, यह नहीं कि ब्लॉक कितने भरे थे।
- **F2** (critical, segment 65): “एक एक्सचेंज की कीमत सीमा” can mean a price limit imposed by the exchange. The limitation is that the measure uses the range of prices observed on just one exchange.  
  Proposed fix: यह माप सिर्फ़ एक एक्सचेंज पर दर्ज सबसे ऊँची और सबसे कम कीमत के बीच का दायरा इस्तेमाल करता है। किसी शांत दिन भी कहीं और कीमत में बड़ा बदलाव हो सकता है, जो इस माप में नहीं दिखेगा।
- **F3** (critical, segment 107): “तेज़ी से स्थानांतरित होते हैं” can imply that individual transfers complete sooner. The cited finding concerns a higher rate of spending, not shorter transfer times.  
  Proposed fix: [बड़े bitcoin कॉइन के खर्च होने की दर ज़्यादा है, लेकिन अंतर घटा है]
- **F4** (critical, segment 127): “इस तरह तय कर दिया जाता है कि उसमें बदलाव न हो सके” says changes are impossible. The English says the written test is locked before it is run.  
  Proposed fix: वह परीक्षण जिसे चलाने से पहले लिखकर फ़्रीज़ कर दिया जाता है।
- **F5** (critical, segment 146): “उलटे काम” can suggest improper conduct rather than actions in opposite directions. The limitation is that opposite effects can cancel out in a network-wide measure.  
  Proposed fix: यह माप पूरे नेटवर्क को एक साथ देखता है। अगर अलग-अलग माइनरों के कामों का असर विपरीत दिशाओं में हो, तो उनके असर एक-दूसरे को रद्द कर देंगे।
- **F6** (critical, segment 177): “तेज़ी से स्थानांतरित होते हैं” can be read as faster completion of individual transfers rather than a higher spending rate.  
  Proposed fix: [बड़े bitcoin कॉइन के खर्च होने की दर ज़्यादा है, लेकिन अंतर घटा है]
- **F7** (major, segment 218): “हमारे पहचाने गए कॉइन” can imply that the coins belong to the researchers; the English says the researchers identified them. “चेंज” also leaves it unclear that the included coins are outputs returning the leftover amount to the sender.  
  Proposed fix: यह संयोग से अपेक्षित हिस्सा घटाने के बाद का अनुमान है, उन कॉइन की गिनती नहीं जिन्हें हमने पहचाना है। कीमत में तेज़ उतार-चढ़ाव वाले दिनों में दैनिक कीमतों के इस्तेमाल से कुछ राउंड राशियाँ पकड़ में नहीं आतीं। इस माप में कॉइन गिने जाते हैं, भुगतान नहीं, इसलिए भेजने वाले को बची हुई राशि के रूप में लौटने वाले कॉइन भी शामिल हैं।
- **F8** (major, segment 227): “सौ-मिलियनवाँ हिस्सा” is a literal construction that makes the unit’s defining fraction hard to parse in Hindi.  
  Proposed fix: bitcoin की छोटी इकाई: एक sat, एक bitcoin के 100 मिलियन बराबर हिस्सों में से एक है।
- **F9** (major, segment 237): “गोल-राशि आँकड़े” introduces an unclear label for the same round-amount measures that this glossary calls “राउंड राशि.” It obscures which statistics use simple transactions.  
  Proposed fix: एक या दो आउटपुट वाला ऐसा लेनदेन जो समेकन नहीं है। राउंड राशियों के हमारे मुख्य आँकड़े इन्हीं लेनदेनों पर आधारित हैं।
- **F10** (critical, segment 255): “तेज़ी से स्थानांतरित होते हैं” can be read as faster completion of individual transfers rather than a higher spending rate.  
  Proposed fix: [बड़े bitcoin कॉइन के खर्च होने की दर ज़्यादा है, लेकिन अंतर घटा है]
- **F11** (major, segment 261): “जिसे हम परीक्षण से पहले तय करते हैं कि …” is hard to parse and can suggest that the researchers decide the size of the result itself. They decide how large a result would have to be to matter.  
  Proposed fix: परीक्षण से पहले तय की गई वह सीमा, जिस तक पहुँचने पर परिणाम इतना बड़ा होगा कि वह हमारे लिए मायने रखे।
- **F12** (critical, segment 263): In “पुष्टि वाले रन से पहले फ्रीज़ किए गए प्रोटोकॉल में लिखा जाता है,” the timing can attach only to the freezing of the protocol. The English explicitly says that the effect threshold is written down before the confirming run.  
  Proposed fix: इसे फ़्रीज़ किए गए प्रोटोकॉल में दर्ज किया जाता है, पुष्टि के लिए परीक्षण चलाने से पहले।
- **F13** (critical, segment 289): “उस गति से … खर्च होगा” can read as a forecast of actual spending. The English gives a conditional interpretation of an annualized rate.  
  Proposed fix: 0.4 का मतलब है कि अगर पूरे साल यही दर बनी रहे, तो उन कॉइन में मौजूद bitcoin का 40% खर्च होगा।
- **F14** (major, segment 320): “जगह के लिए दी गई दरें” does not clearly distinguish fee rates offered for block space from fees actually paid. That distinction is the point of the limitation.  
  Proposed fix: यह ब्लॉक में जगह के लिए पेश की गई शुल्क दरें दिखाता है, न कि किसी उपयोगकर्ता ने कुल कितना चुकाया।
- **F15** (critical, segment 331): “हर दिन रखे गए औसत sats” can mean a separate average for each day rather than one average of the daily holdings. The latter is the denominator used to calculate turnover.  
  Proposed fix: एक साल में उस वर्ग से खर्च हुए sats की कुल संख्या को उस वर्ग में रोज़ मौजूद sats की औसत संख्या से भाग देते हैं। 10 के टर्नओवर का मतलब है कि उस वर्ग में औसतन मौजूद sats की तुलना में दस गुना sats खर्च हुए। इसका मतलब यह नहीं कि हर कॉइन दस बार स्थानांतरित हुआ।
- **F16** (critical, segment 337): “तेज़ी से स्थानांतरित होते हैं” can be read as faster completion of individual transfers rather than a higher spending rate.  
  Proposed fix: [बड़े bitcoin कॉइन के खर्च होने की दर ज़्यादा है, लेकिन अंतर घटा है]

## Could not verify

- The contents of linked studies and registry entries, and the behavior of links and controls on the live page, cannot be verified from the supplied segments.
