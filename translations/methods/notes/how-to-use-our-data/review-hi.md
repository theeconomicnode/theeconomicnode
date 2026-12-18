# Translation review: /hi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `fda9cc991a21acc8d117671d93991620fdbef3bd4aad183f0629169f4913cd0d`; 8554 tokens in, 4745 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to state how the output counts are grouped, distinguish exact multiples from rounding, and make clear what the chance correction applies to. The instructions for exploratory analysis and the citations to the project's own pages also need correction.

## Findings

- **F1** (major, segment 5): The citation gives only “Does anyone price in bitcoin?” and omits the bracketed Hindi title required for citations to the project's own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई बिटकॉइन में कीमतें तय करता है?]
- **F2** (major, segment 9): The citation gives only “Does anyone price in bitcoin?” and omits the bracketed Hindi title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई बिटकॉइन में कीमतें तय करता है?] के लिए उस फ़ोल्डर में ये हैं:
- **F3** (critical, segment 17): “प्रति UTC दिन … साथ में लेनदेन का स्वरूप … और डॉलर आकार वर्ग … भी” makes shape and size sound like additional information rather than dimensions used to group the output counts. “ट्रांज़ैक्शन” also departs from the fixed term “लेनदेन.”  
  Proposed fix: तालिका में UTC दिन, लेनदेन के स्वरूप (<code>simple</code>, <code>batch</code>, <code>consolidation</code>, <code>other</code>) और डॉलर में राशि के वर्ग (<code>small</code>: $100 से कम, <code>mid</code>, <code>large</code>: $10,000 से अधिक) के हर संयोजन के लिए लेनदेन के आउटपुट की गिनती दी गई है।
- **F4** (major, segment 18): “अपनी सबसे बड़ी गोल इकाई पर” does not clearly identify the column an output is counted in. It can sound as if the amount is rounded rather than classified by the largest unit that divides it exactly.  
  Proposed fix: <code>btc_round_*</code> कॉलम परस्पर अपवर्जी हैं: हर आउटपुट केवल एक बार गिना जाता है, उस सबसे बड़ी राउंड इकाई वाले कॉलम में जिससे उसकी राशि बिना शेष के विभाजित होती है।
- **F5** (major, segment 19): “डॉलर की गोलाई संयोग के लिए सुधारी जाती है” makes it sound as if the rounding itself is adjusted. The correction applies to the measured share, to account for amounts that fall near a round figure by chance.  
  Proposed fix: डॉलर में राउंड राशि वाले आउटपुट की हिस्सेदारी निकालते समय संयोग का असर घटाया जाता है: शुद्ध हिस्सेदारी <code>(usd_near − usd_bg / 2) / n</code> है, क्योंकि कुछ राशियाँ केवल संयोग से डॉलर में किसी राउंड संख्या के करीब होती हैं।
- **F6** (critical, segment 22): “2.0% 10,000 sats पर गोल थे” can be read as saying that amounts were rounded to 10,000 sats, rather than that they were exact multiples of 10,000 sats. “संयोग घटाकर” should identify the adjustment to the 3.9% share, and “ट्रांज़ैक्शन” should be “लेनदेन.”  
  Proposed fix: अध्ययन का निष्कर्ष F1 कहता है: "2025 में सरल लेनदेन के छोटे आउटपुट (100 डॉलर से कम) में से, डॉलर में राउंड राशि वाले आउटपुट की हिस्सेदारी संयोग का असर घटाने पर 3.9% थी और 2.0% आउटपुट की राशियाँ 10,000 sats के गुणज थीं।"
- **F7** (major, segment 34): “बैच ट्रांज़ैक्शन” departs from the fixed term “लेनदेन,” and the linked note's title has been replaced by Hindi instead of retaining the English title and adding the Hindi title in brackets.  
  Proposed fix: बैच किए गए लेनदेन कैसे अलग हैं, यह देखने के लिए <code>shape</code> को <code>batch</code> करें (यह क्यों मायने रखता है, इसे <a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [जब कोई लेनदेन भुगतान नहीं होता] में समझाया गया है)।
- **F8** (major, segment 36): “नया कट” is an opaque calque. The caution is that analyzing a new grouping or subset of the data is exploratory.  
  Proposed fix: <b>डेटा को नए तरीके से बाँटकर किया गया विश्लेषण अन्वेषण का हिस्सा है।</b>
- **F9** (major, segment 36): “उस वर्ष का नियम जिसमें डॉलर पहली बार आगे निकलता है” sounds like a rule for that particular year, rather than a decision rule for identifying the first year in which dollars lead.  
  Proposed fix: अध्ययन के अपने निर्णय-नियम उसके प्रोटोकॉल में हैं। इनमें उस पहले वर्ष की पहचान करने का नियम भी है जिसमें डॉलर आगे रहता है।
- **F10** (major, segment 37): “चेंज सहित” can be read as including changes to the data. The limitation is that the counts include change outputs, not just outputs that might represent payments.  
  Proposed fix: तालिका में आउटपुट गिने जाते हैं, जिनमें भेजने वाले को बाकी राशि लौटाने वाले आउटपुट भी शामिल हैं। तालिका आउटपुट का मूल्य दैनिक समापन मूल्य पर आँकती है और उसमें Lightning या कस्टोडियल भुगतान नहीं देखे जा सकते।
- **F11** (major, segment 52): The suggested citation omits the bracketed Hindi title after “Explore our data yourself, with free tools” and leaves the separate publication-type label “Methods note” in English instead of using “पद्धति नोट.”  
  Proposed fix: The Economic Node (2026). Explore our data yourself, with free tools [हमारे डेटा को मुफ़्त टूल से खुद खंगालें]. पद्धति नोट. https://theeconomicnode.com/methods/notes/how-to-use-our-data/

## Could not verify

- The Python, DuckDB SQL, and R example code blocks are not in the supplied segments, so their preservation in the Hindi page could not be checked.
