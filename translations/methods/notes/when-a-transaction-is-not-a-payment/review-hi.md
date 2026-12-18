# Translation review: /hi/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1bc9ddccc63484f83d4bc83bf0fdf0315088d7eab3ea13b5f89c4643de644182`; 8982 tokens in, 4389 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to distinguish the mix of transaction classes from the structure of an individual transaction and make clear that roundness is a property of a numerical amount.

## Findings

- **F1** (major, segment 16): “संरचना औसत को बदल देती है” can be read as saying that an individual transaction’s structure changes the averages. “Composition” here means the mix of transaction classes in the data.  
  Proposed fix: यह क्यों मायने रखता है: अलग-अलग वर्गों की हिस्सेदारी बदलने से औसत बदलते हैं
- **F2** (major, segment 17): The added parenthetical “इनपुट और आउटपुट की बनावट” suggests that classification depends on the internal form of individual inputs and outputs. The English refers to the structure of the transaction as a whole, as defined by the criteria that follow.  
  Proposed fix: Replace “उसके लेनदेन की संरचना (इनपुट और आउटपुट की बनावट) के आधार पर” with “उसके लेनदेन की संरचना के आधार पर”.
- **F3** (major, segment 24): “गोल डॉलर राशि” does not clearly convey a numerically round amount in dollars. “बैच निकासी अधिक हुई” also leaves unclear whether there were more withdrawals processed in batches or more withdrawal batches.  
  Proposed fix: “डॉलर में राउंड फ़िगर वाली राशि के आउटपुट” में वृद्धि का मतलब यह हो सकता है कि ज़्यादा लोग डॉलर में राशियाँ चुन रहे हैं, या बस यह कि डॉलर राशियों वाली ज़्यादा निकासियाँ बैच में की गईं।
- **F4** (major, segment 28): “गोल राशि” and “जो राशि गोल नहीं है” are literal renderings that obscure the heuristic’s distinction between round and non-round numerical amounts.  
  Proposed fix: एक और व्यापक रूप से वर्णित नियम राउंड फ़िगर वाली राशि को भुगतान और राउंड फ़िगर में न होने वाली राशि को चेंज मानता है (<a href="https://en.bitcoin.it/wiki/Privacy">Bitcoin Wiki, Privacy</a>)।
- **F5** (major, segment 29): “राशियाँ ... गोल हैं,” “भुगतान को उसकी गोलाई से चुनता हो,” and “गोल राशि वाले आउटपुट” obscure the methodological point: identifying a payment by whether its amount is a round figure would pre-decide the result.  
  Proposed fix: जो अध्ययन यह पूछता है कि राशियाँ बिटकॉइन में राउंड फ़िगर में हैं या डॉलर में, वह ऐसा नियम नहीं अपना सकता जो भुगतान की पहचान इस आधार पर करे कि राशि राउंड फ़िगर में है या नहीं; ऐसा नियम ही नतीजा तय कर देगा। इसलिए अध्ययन चेंज समेत हर आउटपुट गिनता है और साफ़ कहता है कि चेंज डॉलर में राउंड फ़िगर वाली राशि के आउटपुट की हिस्सेदारी या बिटकॉइन में राउंड फ़िगर वाली राशि के आउटपुट की हिस्सेदारी बदल सकता है, और डेटा से चेंज को अलग नहीं किया जा सकता।

## Could not verify

- The annual table’s data rows and the Python script body were not included in the supplied segments.
