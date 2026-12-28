# Translation review: /hi/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `346cddbf0948da48a58ea024753df50f5001af2024ea38d767c60217831e44de`; 11858 tokens in, 4116 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to distinguish how often bitcoin moved from how much moved, how fast it moved, and whether anyone made a payment. The complete English ending of the description is also needed before that segment can be approved.

## Findings

- **F1** (major, segment 1): “तेज़ चलते हैं” can make the standalone title sound like a question about transfer speed. The study compares how often the coins were moved.  
  Proposed fix: क्या बिटकॉइन के बड़े सिक्के छोटे सिक्कों की तुलना में ज़्यादा बार आगे भेजे जाते हैं?
- **F2** (critical, segment 2): “100 या ज़्यादा के सिक्कों” leaves the unit unclear: 100 is the amount of bitcoin in each large coin, not a count of coins. “लगभग 39 गुना ज़्यादा खर्च हुआ” makes the ratio sound like an amount spent rather than a frequency. Without a gloss, “खर्च हुआ” can also be read as a payment.  
  Proposed fix: बारह वर्षों में, 100 बिटकॉइन या उससे अधिक वाले सिक्कों में मौजूद बिटकॉइन सबसे छोटे सिक्कों में मौजूद बिटकॉइन की तुलना में लगभग 39 गुना अधिक बार खर्च हुआ (यानी आगे भेजा गया, ज़रूरी नहीं कि भुगतान के लिए)।
- **F3** (major, segment 2): “फिर भी बड़े सिक्के आगे” reads like a ranking or headline flourish and does not say in what sense big coins remained ahead. The supplied English cuts off at “Big coins still”.  
  Proposed fix: Keep “हाल में अंतर घटा।” Recover the complete English sentence before translating the ending. If it is “Big coins still moved faster,” as in segment 8, use “फिर भी बड़े सिक्के छोटे सिक्कों से ज़्यादा बार आगे भेजे गए।”
- **F4** (major, segment 5): “तेज़ चलते हैं” suggests speed of movement rather than how often coins were moved.  
  Proposed fix: क्या बिटकॉइन के बड़े सिक्के छोटे सिक्कों की तुलना में ज़्यादा बार आगे भेजे जाते हैं?
- **F5** (major, segment 6): “खर्च होने का इंतज़ार करता है” personifies the coin and omits the required first-use explanation that spending means moving it on the blockchain, not necessarily making a payment.  
  Proposed fix: सिक्का बिटकॉइन का एक अलग टुकड़ा है, जिसे अभी खर्च नहीं किया गया है। यहाँ खर्च होने का मतलब चेन (ब्लॉकचेन) पर आगे भेजा जाना है, ज़रूरी नहीं कि भुगतान के लिए।
- **F6** (critical, segment 8): “उतने ही बिटकॉइन के लिए” does not clearly say that the comparison uses equal amounts of bitcoin. “तेज़ चले” then makes the remaining gap sound like a difference in transfer speed rather than spending frequency.  
  Proposed fix: यहाँ सिक्का बिटकॉइन का एक अलग टुकड़ा है, जिसे अभी खर्च नहीं किया गया है। बारह वर्षों में, बिटकॉइन की समान मात्रा की तुलना करने पर, बड़े सिक्के (100 बिटकॉइन या उससे अधिक वाले) सबसे छोटे सिक्कों की तुलना में लगभग 39 गुना अधिक बार खर्च हुए। हाल में यह अंतर काफ़ी कम था। फिर भी बड़े सिक्के सबसे छोटे सिक्कों से ज़्यादा बार खर्च हुए।
- **F7** (major, segment 10): “वॉलेटों के बीच की हरकतें” does not clearly identify what is counted. The limitation is that bitcoin movements between wallets belonging to the same owner count too.  
  Proposed fix: एक ही मालिक के अपने वॉलेटों के बीच बिटकॉइन भेजे जाने को भी गिना जाता है
- **F8** (major, segment 12): “बड़े सिक्कों का चलना” obscures the distinction between recorded coin movements and spending by people who hold large amounts of bitcoin. “सही न निकले” also makes a pattern sound like a prediction that might turn out to be wrong, rather than an observed pattern that may not persist.  
  Proposed fix: बड़े सिक्कों का चेन पर आगे भेजा जाना और बड़ी मात्रा में बिटकॉइन रखने वाले धारकों का खर्च करना एक ही बात नहीं है। किसी एक अवधि में दिखा पैटर्न अगली अवधि में भी बना रहे, यह ज़रूरी नहीं है।
- **F9** (critical, segment 13): The bracketed translation “बड़े सिक्के ज़्यादा खर्च हुए, पर हाल में कम” omits the 2014–25 period and leaves out Bitcoin from the translated title. It also suggests that large coins were spent less in absolute terms lately, whereas the comparison with small coins narrowed.  
  Proposed fix: Leave the English link unchanged and replace the bracketed translation with “[2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन हाल में यह अंतर कम था]”.

## Could not verify

- The end of the English description in segment 2: the supplied text stops at “Big coins still”, so the exact final clause cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 10, 12, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description must make clear that the 39-fold comparison is between two amounts of bitcoin, and the Hindi study title must retain the period covered by the finding.

- **F10** (critical, segment 2): “सिक्कों का बिटकॉइन सबसे छोटे सिक्कों से” compares bitcoin in the larger coins with the smallest coins themselves. The 39-fold figure compares how often the bitcoin in each group was spent, not how many coins were spent.  
  Proposed fix: बारह वर्षों में, 100 बिटकॉइन या उससे ज़्यादा वाले सिक्कों में मौजूद बिटकॉइन के खर्च होने की दर सबसे छोटे सिक्कों में मौजूद बिटकॉइन के खर्च होने की दर के मुकाबले लगभग 39 गुनी थी।
- **F11** (major, segment 2): In the standalone description, “खर्च हुआ” can be read as spending on purchases. The required gloss is missing: the study counts bitcoin moved on the blockchain, whether or not the move was a payment.  
  Proposed fix: After the comparison, add: यहाँ ‘खर्च होने’ का मतलब है ब्लॉकचेन पर आगे भेजा जाना, ज़रूरी नहीं कि किसी को भुगतान किया गया हो।
- **F12** (major, segment 15): “आकार” reads as physical size and does not tell readers that the link shows the available scopes of commissioned work.  
  Proposed fix: <a href="/work-with-us/">काम के अलग-अलग दायरे और प्रश्नों के उदाहरण देखें</a>
- **F13** (critical, segment 16): The bracketed Hindi title omits “In 2014–25,” the period to which the finding applies. The date after the title is the publication date, not the study period.  
  Proposed fix: यह उत्तर <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बिटकॉइन के बड़े सिक्के ज़्यादा बार खर्च हुए, पर हाल में यह अंतर कम हुआ] (14 दिसंबर 2026) पर आधारित है।

## Minimal-diff review, 2026-12-28

Segments [2, 8, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description and body need to make clear that the study compares how often coins moved for equal quantities of bitcoin, not how quickly transfers completed. The offer needs to preserve the written agreement, and the Hindi study title needs to restore the period covered by the finding.

- **F14** (major, segment 2): In the standalone description, “बराबर मात्रा के लिए” leaves unclear what is being held equal. “सिक्के … खर्च हुए” also leaves readers to infer that the study counted pieces of bitcoin moved on-chain, not purchases or payments.  
  Proposed fix: बारह वर्षों में, बिटकॉइन की बराबर कुल मात्रा के हिसाब से, 100 बिटकॉइन या उससे ज़्यादा वाले सिक्कों के खर्च होने की दर जाँचे गए सबसे छोटे सिक्कों के मुकाबले लगभग 39 गुनी थी। यहाँ सिक्का बिटकॉइन का एक अलग टुकड़ा है और खर्च होने का मतलब है चेन पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो।
- **F15** (major, segment 8): “एक टुकड़ा … जो खर्च होने का इंतज़ार करता है” omits “अलग” from the page’s definition and makes the coin sound as if it is waiting to be used for payment. The definition describes a separate piece that has not yet moved.  
  Proposed fix: यहाँ सिक्का बिटकॉइन का एक अलग टुकड़ा है जो अभी खर्च नहीं हुआ है (खर्च होने का मतलब है चेन पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो)।
- **F16** (major, segment 8): “उतने ही बिटकॉइन के लिए” has no clear antecedent. The comparison is between spending rates for equal total quantities of bitcoin, not between coins of equal individual size.  
  Proposed fix: बारह वर्षों में, बिटकॉइन की बराबर कुल मात्रा के हिसाब से, बड़े सिक्कों (100 बिटकॉइन या उससे ज़्यादा) के खर्च होने की दर जाँचे गए सबसे छोटे सिक्कों के मुकाबले लगभग 39 गुनी थी।
- **F17** (major, segment 8): “फिर भी बड़े सिक्के तेज़ चले” can be read as saying that individual transfers took less time. The finding is that large coins still moved more often for the same amount of bitcoin.  
  Proposed fix: फिर भी बिटकॉइन की बराबर कुल मात्रा पर बड़े सिक्कों के खर्च होने की दर छोटे सिक्कों के मुकाबले ज़्यादा रही।
- **F18** (major, segment 15): “लिखित में तय किए जाते हैं” says that the final scope and fee are determined in writing but leaves out that the parties agree to them in writing.  
  Proposed fix: काम के अंतिम दायरे और शुल्क पर लिखित सहमति होती है।
- **F19** (critical, segment 16): The bracketed Hindi title omits “In 2014–25,” so it does not tell Hindi readers which period the finding covers. The publication date outside the title is not the study period.  
  Proposed fix: Keep the linked English title unchanged and replace the bracketed translation with “[2014–25 में बिटकॉइन के बड़े सिक्के ज़्यादा बार खर्च हुए, लेकिन हाल की अवधि में यह अंतर कम था]”.
