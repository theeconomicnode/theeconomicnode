# Translation review: /hi/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bb0a35a871fed708d62e4eda15fc90796abb98ea72cbe0e963be5c4464cdc1d4`; 11980 tokens in, 5469 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish rates from counts, make the hypothetical result and the limits of the evidence clear, and restore the missing end of the description once the complete English is available.

## Findings

- **F1** (major, segment 1): “सिक्के मल्टीसिग अधिक इस्तेमाल करते हैं” makes the coins the users and leaves “मल्टीसिग” unexplained in a standalone title.  
  Proposed fix: क्या बड़े बिटकॉइन सिक्कों पर कई कुंजियों वाले लॉक (मल्टीसिग) ज़्यादा बार इस्तेमाल होते हैं?
- **F2** (critical, segment 2): “चार गुना से ज़्यादा आगे थे” gives a vague ranking rather than a ratio of rates. “छोटे सिक्कों” loses the distinction that the comparison is with tiny coins, and “कई कुंजियों से बंद” omits “at once.”  
  Proposed fix: 2017 से 2025 तक, एक साथ कई कुंजियाँ दर्ज करने वाले लॉक मिलने की दर मध्यम आकार के बिटकॉइन सिक्कों में बहुत छोटे सिक्कों के मुकाबले चार गुना से ज़्यादा थी।
- **F3** (major, segment 2): “नया प्रकार इसे छिपा सकता है” does not say what is newer or what can be hidden. A reader seeing the description on its own may take “इसे” to mean the fourfold difference rather than the presence of several keys in a lock.  
  Proposed fix: बिटकॉइन सिक्के के एक नए प्रकार में यह बात छिपी रह सकती है कि लॉक में कई कुंजियाँ हैं।
- **F4** (major, segment 2): The description omits “This counts,” where the supplied English appears to cut off. The missing text may specify what was counted.  
  Proposed fix: Obtain the complete English sentence and translate it in full. If it specifies what was counted, use “इसमें … की गिनती की गई है” with the object named in the complete source.
- **F5** (major, segment 5): “सिक्के मल्टीसिग का इस्तेमाल ज़्यादा बार करते हैं” makes the coins the users and leaves the technical term unexplained in the page heading.  
  Proposed fix: क्या बड़े बिटकॉइन सिक्कों पर कई कुंजियों वाले लॉक (मल्टीसिग) ज़्यादा बार इस्तेमाल होते हैं?
- **F6** (major, segment 6): “खर्च होने का इंतज़ार करता है” makes the coin sound as though it is waiting and omits the required first-use gloss. Readers can take “खर्च” to mean a purchase rather than movement on the blockchain.  
  Proposed fix: सिक्का बिटकॉइन का एक अलग टुकड़ा है, जिसका खर्च होना अभी बाकी है (यहाँ खर्च होने का मतलब है बिटकॉइन की चेन यानी ब्लॉकों की शृंखला पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो)।
- **F7** (critical, segment 8): “लॉक … चार गुना से ज़्यादा बार दिखा” can be read as a comparison of raw counts. The finding compares the rate at which coins in each size group showed a lock naming several keys.  
  Proposed fix: 2017 से 2025 तक, अकेले खर्च हुए सिक्कों में कई कुंजियाँ दर्ज करने वाले लॉक दिखने की दर 0.1 से 1 बिटकॉइन वाले सिक्कों में 0.01 बिटकॉइन से कम वाले सिक्कों के मुकाबले चार गुना से ज़्यादा थी।
- **F8** (critical, segment 8): “हर एक-कुंजी खर्च में एक को छिपा लेता” leaves “एक” without a clear referent. It can sound as if the hypothetical hides a key, when it actually assumes that a lock naming several keys was hidden in every spend of the newer type that appeared to show one key.  
  Proposed fix: अगर नए प्रकार के सिक्कों के हर ऐसे खर्च में, जिसमें एक ही कुंजी दिखी, कई कुंजियों वाला लॉक छिपा होता, तो 2023 से 2025 के अंतर का बिंदु अनुमान उलटी दिशा में होता।
- **F9** (critical, segment 10): “सिक्के का आकार किसी की संपत्ति नहीं है” can read as a statement about ownership. The limitation is that the amount in one coin does not represent anyone’s wealth. In “वह कितना सुरक्षित था,” it is also unclear whether “वह” means the lock or the coin.  
  Proposed fix: सिक्के में बिटकॉइन की मात्रा किसी की कुल संपत्ति नहीं बताती, और उसका लॉक इस बात का पैमाना नहीं है कि सिक्का कितना सुरक्षित था।
- **F10** (critical, segment 12): “एक तारीख़ वाली तस्वीर” suggests a picture bearing a date or a snapshot from one day, rather than an observation limited to the period studied. “बिटकॉइन आकार से” does not clearly say that one grouping uses the amount of bitcoin and the other uses the value in dollars.  
  Proposed fix: यह उस अवधि की तस्वीर है: इससे पता चलता है कि अलग-अलग आकार के सिक्कों पर खर्च किए जाने के समय किस तरह के लॉक लगे थे। पैटर्न इस पर निर्भर करता है कि सिक्कों को उनमें मौजूद बिटकॉइन की मात्रा के आधार पर समूहों में बाँटा जाए या डॉलर में उनके मूल्य के आधार पर।

## Could not verify

- What the final words “This counts” in segment 2 refer to, or whether the omitted continuation states a counting rule or limitation.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 10, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish locks that list several keys from locks that require several keys, and to state the hypothetical reversal clearly as a reversal in the point estimate.

- **F11** (major, segment 2): In the standalone description, “कई कुंजियों का नाम लेने वाला ताला” reads like a physical lock that calls out or mentions key names. It does not plainly convey that several keys are listed in the Bitcoin lock.  
  Proposed fix: 2017 से 2025 तक, जिन लॉक में कई कुंजियाँ दर्ज थीं, वे बहुत छोटे बिटकॉइन सिक्कों के मुकाबले मध्यम आकार के बिटकॉइन सिक्कों में चार गुना से ज़्यादा बार दिखे।
- **F12** (critical, segment 8): “कई कुंजियों वाला लॉक” changes the measured feature from a lock that lists several keys to a lock that has or may require several keys. The result is about how often the listed keys were seen.  
  Proposed fix: 2017 से 2025 तक, अलग से खर्च हुए सिक्कों (यानी जिन्हें चेन पर अलग से आगे भेजा गया, ज़रूरी नहीं कि भुगतान के लिए) में, जिन लॉक में कई कुंजियाँ दर्ज थीं, उनके दिखने की दर 0.1 से 1 बिटकॉइन वाले सिक्कों में 0.01 बिटकॉइन से कम वाले सिक्कों के मुकाबले चार गुना से ज़्यादा थी।
- **F13** (critical, segment 8): “नए प्रकार” drops the comparison in “newer,” and “सिक्का … छिपा लेता” makes the coin the active agent rather than describing a lock that would be hidden. “अंतर बिंदु अनुमान के रूप में उलट जाता” does not clearly limit the reversal to the direction of the point estimate.  
  Proposed fix: अगर किसी अपेक्षाकृत नए प्रकार के सिक्के के हर ऐसे खर्च में, जिसमें एक ही कुंजी दिखी, ऐसा एक लॉक छिपा होता जिसमें कई कुंजियाँ दर्ज थीं, तो 2023 से 2025 के अंतर का बिंदु अनुमान उलटी दिशा में होता।
- **F14** (major, segment 10): “एक लॉक कई कुंजियों का नाम ले सकता है” sounds as if the lock mentions the keys by name. The limitation hinges on the difference between the keys listed in the lock and the key needed to sign.  
  Proposed fix: किसी लॉक में कई कुंजियाँ दर्ज हो सकती हैं, फिर भी हस्ताक्षर के लिए उनमें से केवल एक की ज़रूरत हो सकती है।
- **F15** (major, segment 13): “डेटा को किसी और तरह बाँटकर” limits the offer to regrouping the data. “A different cut of the data” can also mean selecting a different subset.  
  Proposed fix: क्या आप चाहेंगे कि हम इसे किसी दूसरी अवधि के लिए, या डेटा को किसी और तरीके से चुनकर या समूहों में बाँटकर, परखें?
- **F16** (major, segment 14): “पद्धति पर एक छोटा नोट” describes a generic note about the method rather than using the fixed name for the deliverable, “पद्धति नोट.”  
  Proposed fix: और उसके साथ एक संक्षिप्त पद्धति नोट, डेटा और कोड दिया जाता है।
- **F17** (major, segment 15): “अंतिम दायरा और शुल्क लिखित में तय किए जाते हैं” says they are set in writing but does not say that the parties agree to them.  
  Proposed fix: काम के अंतिम दायरे और शुल्क पर लिखित सहमति होती है।
- **F18** (major, segment 15): “आकार” in the link reads as physical sizes rather than the available levels of commissioned work.  
  Proposed fix: <a href="/work-with-us/">काम के अलग-अलग स्तर और नमूना प्रश्न देखें</a>
