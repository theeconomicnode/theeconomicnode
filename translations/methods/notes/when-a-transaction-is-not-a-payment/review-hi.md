# Translation review: /hi/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `716df6e1d7339a1e719c824a9c3028524686ce1ead4dec210c3c7142015a6df5`; 16269 tokens in, 6473 out; about $0.10.

## Verdict

Only after the fixes below. The Hindi description drops the fact that the record is public, and the body makes several key distinctions unclear: spending versus paying, what can be inferred about change, and why using change-detection rules could introduce a trend.

## Findings

- **F1** (major, segment 2): “Bitcoin के रिकॉर्ड” omits “public.” In this standalone description, “सिक्के हिला सकता है” suggests physically moving coins and does not explain that each coin is a separate piece of bitcoin. “भेजने वाले को ही लौटा सकता है” also leaves out what is returned.  
  Proposed fix: बिटकॉइन के सार्वजनिक रिकॉर्ड में दर्ज राशियाँ भुगतान क्यों नहीं हैं: एक लेनदेन कई लोगों को भुगतान कर सकता है, भेजने वाले को ही रकम लौटा सकता है, या बस आपके अपने सिक्के (बिटकॉइन के अलग-अलग हिस्से) एक जगह से दूसरी जगह भेज सकता है।
- **F2** (major, segment 5): At first use, “भुगतान और चेंज” leaves “चेंज” open to the everyday Hindi readings of loose change or a modification. Here it means an amount returned to the sender.  
  Proposed fix: भुगतान से अक्सर दो राशियाँ बनती हैं: भुगतान की राशि और चेंज (भेजने वाले को लौटने वाली बाकी राशि)।
- **F3** (major, segment 9): “हर माप यह अंतर साथ लेकर चलता है” does not clearly convey that every measure built from the record has the same limitation: it cannot tell which recorded amounts are payments.  
  Proposed fix: इस रिकॉर्ड पर आधारित हर माप की भी यही सीमा है
- **F4** (major, segment 9): In the bracketed study title, “bitcoin में आँका जाता है” suggests valuation or estimation rather than the currency in which a price is set.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?]
- **F5** (major, segment 10): “चेन” first appears without the required gloss, so a reader unfamiliar with Bitcoin may not know that the heading refers to Bitcoin’s public record.  
  Proposed fix: बिटकॉइन की चेन (सार्वजनिक रिकॉर्ड) असल में क्या दर्ज करती है
- **F6** (major, segment 11): “आउटपुट खर्च करता है” lacks the first-use gloss for “spent.” In ordinary Hindi, “खर्च” suggests paying for something, which is precisely what the note says cannot be inferred.  
  Proposed fix: एक बिटकॉइन लेनदेन में पहले के आउटपुट खर्च होते हैं (यानी उनकी राशि चेन पर आगे भेजी जाती है, ज़रूरी नहीं कि किसी को भुगतान किया जाए)। ये आउटपुट उस लेनदेन के इनपुट होते हैं, और लेनदेन नए आउटपुट बनाता है।
- **F7** (major, segment 13): “sats” is used for the first time without defining the unit, leaving readers unfamiliar with Bitcoin unable to place the amounts in the example.  
  Proposed fix: “100,000 sats के एक सिक्के से” की जगह “100,000 sats (एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है) के एक सिक्के से” लिखें।
- **F8** (critical, segment 13): “कौन सा, यदि कोई है” can be read as questioning whether either of the two recorded outputs exists. “If either” qualifies whether either output represents a payment, not whether the outputs exist.  
  Proposed fix: हो सकता है एक ही भुगतान का इरादा हो, लेकिन चेन दो आउटपुट दर्ज करती है। वह यह नहीं बता सकती कि उनमें से कोई आउटपुट भुगतान दर्शाता भी है या नहीं, और अगर हाँ, तो कौन-सा।
- **F9** (major, segment 16): “अपने ही वॉलेट के बीच” reads as singular and obscures that this example is a transfer between two or more wallets belonging to the same person.  
  Proposed fix: अपने ही वॉलेटों के बीच
- **F10** (major, segment 17): “Lightning” is not glossed at first use, and “कस्टोडियल खातों” leaves it unclear that these are accounts managed by a service. These terms identify the two kinds of payments that do not appear directly on the chain.  
  Proposed fix: और कुछ भुगतान चेन पर दर्ज ही नहीं होते: Lightning (चेन के बाहर बिटकॉइन भुगतान का एक नेटवर्क) पर या किसी सेवा की देखरेख वाले खातों के भीतर किए गए भुगतान केवल उन लेनदेन के ज़रिए दिखते हैं जो उनके लिए रकम उपलब्ध कराते हैं या उनका निपटान करते हैं।
- **F11** (major, segment 19): “गोल राशियों” suggests a physical shape rather than amounts that are round numbers. It also breaks the connection to “राउंड फ़िगर” later in the note.  
  Proposed fix: राउंड फ़िगर वाली राशियों पर किए गए अध्ययन की दैनिक तालिका
- **F12** (critical, segment 31): “एक रुझान जोड़ देगा” turns the conditional “would introduce a trend of its own” into a future claim. The trend is a consequence that would arise if the researchers used these guesses.  
  Proposed fix: पहला, ये अनुमान ही हैं: आधुनिक वॉलेट इन्हें नाकाम करने के उपाय करते हैं, और वॉलेट सॉफ़्टवेयर बदलने के साथ इनकी त्रुटि दरें भी समय के साथ बदलती हैं। अगर हम इन अनुमानों का इस्तेमाल करते, तो त्रुटि दरों में बदलाव से हमारे माप में एक अलग रुझान आ जाता।
- **F13** (major, segment 32): “इस चुनाव की कीमत सटीकता है” does not clearly say what is lost. The English explicitly says that the choice makes the measure less precise.  
  Proposed fix: इस चुनाव से माप की सटीकता घटती है।
- **F14** (critical, segment 34): “प्रमाण” can be read as proof, raising the threshold above the English “evidence” for when the authors use “payments” or “people.”  
  Proposed fix: हम <b>आउटपुट</b> और <b>लेनदेन</b> लिखते हैं, “भुगतान” या “लोग” नहीं, जब तक कि साक्ष्य चेन पर दर्ज जानकारी से ज़्यादा न बताते हों।
- **F15** (major, segment 43): The bracketed title repeats “bitcoin में आँका जाता है,” which suggests valuation or estimation rather than the currency in which a price is set.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?]

## Could not verify

- Whether the bracketed Hindi title in segments 9 and 43 matches the title on the linked Hindi study page.
- Whether “यह क्या नहीं दिखाता” in segment 36 exactly matches the heading used on the Hindi study pages.

## Minimal-diff review, 2026-12-28

Segments [13, 31, 32, 34] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation should make clear where the change goes and that the reported shares are proportions of recorded outputs, not of amounts people intended to pay.

- **F16** (major, segment 13): “शेष राशि, शुल्क घटाकर, वापस खुद के लिए” says the remainder is for the wallet itself, but does not clearly say that the second output sends it back to that same wallet.  
  Proposed fix: वॉलेट दो आउटपुट बनाता है: एक में पाने वाले को 30,000 sats भेजे जाते हैं, और दूसरे में शुल्क घटाने के बाद बची राशि उसी वॉलेट में वापस भेजी जाती है।
- **F17** (major, segment 31): “डॉलर में राउंड फ़िगर वाली राशि के आउटपुट के हिस्से” and the parallel bitcoin phrase can be read as referring to a portion of the outputs themselves. The shares are proportions of counted outputs whose amounts are round in each currency.  
  Proposed fix: इसलिए अध्ययन चेंज समेत हर आउटपुट गिनता है और साफ़ कहता है कि चेंज से कुल आउटपुट में उन आउटपुट का अनुपात बदल सकता है जिनकी राशि डॉलर में राउंड फ़िगर है, या उन आउटपुट का अनुपात जिनकी राशि बिटकॉइन में राउंड फ़िगर है। डेटा से चेंज को अलग नहीं किया जा सकता।
- **F18** (major, segment 32): “एक मापा गया हिस्सा आउटपुट का वर्णन करता है” reads as though a measured portion describes the outputs. The English distinguishes a proportion calculated from recorded outputs from a proportion based on the amounts people intended to pay.  
  Proposed fix: मापा गया अनुपात आउटपुट का है, जिनमें भुगतान, चेंज और हस्तांतरण शामिल हैं। यह उन राशियों का अनुपात नहीं है जिनका भुगतान करने का लोगों का इरादा था।
