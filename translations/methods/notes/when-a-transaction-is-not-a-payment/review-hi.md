# Translation review: /hi/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `88152e3424a599336829a5672bf7b010297cd3a360e8ffa045954af059dbb96b`; 8803 tokens in, 6792 out; about $0.04.

## Verdict

Only after the fixes below. The Hindi needs to distinguish transaction structure from transaction size, make clear which outputs the reported percentages refer to, and preserve the note’s limits on what can be inferred from on-chain data.

## Findings

- **F1** (major, segment 2): “हम इन्हें कैसे संभालते हैं” drops the specific reference to how the project's studies handle these patterns.  
  Proposed fix: “और हमारे अध्ययन इन पैटर्न को कैसे ध्यान में रखते हैं।”
- **F2** (major, segment 5): The link text “क्या कोई बिटकॉइन में कीमत तय करता है?” replaces the study’s English title. The glossary requires the English title followed by its translation in square brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [क्या कोई बिटकॉइन में कीमत तय करता है?]</a>
- **F3** (major, segment 9): “खर्च की शर्त से बंद होती है, आमतौर पर एक कुंजी से” does not clearly convey that the amount can be spent only when the condition is met.  
  Proposed fix: हर आउटपुट बिटकॉइन की एक राशि है, जिसे एक शर्त पूरी होने पर ही खर्च किया जा सकता है; आम तौर पर यह शर्त किसी कुंजी से जुड़ी होती है।
- **F4** (major, segment 9): “कोई वस्तु अथवा सेवा हाथ बदली” is a literal rendering of “changed hands” that obscures what the chain does not record: whether any goods or services were actually provided.  
  Proposed fix: वह यह दर्ज नहीं करती कि लेनदेन किसने भेजा, हर आउटपुट किसे मिला, लेनदेन क्यों भेजा गया, या किसी को कोई वस्तु या सेवा दी गई या नहीं।
- **F5** (major, segment 17): “उसके लेनदेन के आकार के अनुसार” can be read as classification by transaction size. The categories are structural classes based on the arrangement of inputs and outputs.  
  Proposed fix: “उसके लेनदेन की संरचना के आधार पर वर्गीकृत करती है”
- **F6** (critical, segment 24): “बैच-आकार वाले लेनदेन में आउटपुट का हिस्सा” can read as a share calculated within batch transactions. The denominator is all outputs; the numerator is outputs in transactions classified as batches.  
  Proposed fix: सभी आउटपुट में से बैच श्रेणी के लेनदेन में आने वाले आउटपुट का हिस्सा 2013 में 16% था, बढ़कर 2021 में 42% हो गया और फिर 2025 में घटकर 30% रह गया।
- **F7** (critical, segment 25): “सभी डॉलर आकारों को मिलाकर” obscures that the comparison pools all dollar-value categories. “आउटपुट … गुणज थे” also leaves implicit that the amounts, not the output counts, are multiples of 10,000 sats.  
  Proposed fix: 2025 की उसी तालिका में, डॉलर में मूल्य की सभी श्रेणियों को मिलाकर देखें तो सरल लेनदेन के 4.5% आउटपुट की राशि 10,000 sats का ठीक-ठीक गुणज थी। बैच श्रेणी के आउटपुट में यह हिस्सा 3.8% था और समेकन श्रेणी के आउटपुट में 2.7%।
- **F8** (major, segment 25): “बैच तथा अन्य आकारों” suggests that results are broken out by transaction size rather than by structural class.  
  Proposed fix: इसीलिए अध्ययन अपने मुख्य आँकड़े केवल सरल लेनदेन के लिए देता है और बैच तथा बाकी संरचनात्मक वर्गों के आँकड़े अलग से देता है।
- **F9** (critical, segment 26): “एक सरल लेनदेन भुगतान, निकासी या स्व-हस्तांतरण हो सकता है” equates the transaction with the activity it can carry. Together with “आकार,” this blurs the distinction between a structural classification and a label for what took place.  
  Proposed fix: लेनदेन की संरचना उसका वर्ग बताती है, यह नहीं कि उस लेनदेन के ज़रिए वास्तव में क्या किया गया। एक सरल लेनदेन के ज़रिए भुगतान, निकासी या स्व-हस्तांतरण किया जा सकता है। एक बैच किसी भी एक्सचेंज, भुगतान प्रोसेसर या कस्टोडियल सेवा से आ सकता है। संरचना के आधार पर वर्गीकरण करने से मिश्रण का दायरा सीमित होता है, लेकिन इससे उद्देश्य का पता नहीं चलता।
- **F10** (major, segment 28): “अनुमानित नियमों” suggests that the rules themselves are estimates. The English says that practical rules are used to make a guess about which output is change.  
  Proposed fix: चेन के विश्लेषण में लंबे समय से ऐसे व्यावहारिक नियम इस्तेमाल किए जाते रहे हैं जिनसे अंदाज़ा लगाया जाता है कि कौन-सा आउटपुट चेंज है।
- **F11** (critical, segment 28): “बेतरतीब राशि” means a random or irregular amount. The rule contrasts a round amount with a non-round amount; it does not assume the latter was chosen randomly.  
  Proposed fix: एक और नियम, जिसका वर्णन कई जगह मिलता है, मानता है कि राउंड राशि भुगतान है और जो राशि राउंड नहीं है, वह चेंज है (<a href="https://en.bitcoin.it/wiki/Privacy">Bitcoin Wiki, Privacy</a>)।
- **F12** (major, segment 29): “आधुनिक वॉलेट इन्हें विफल करने के लिए बने हैं” presents defeating the heuristics as a purpose for which modern wallets are built. The English says that modern wallets take steps to defeat them.  
  Proposed fix: “आधुनिक वॉलेट इन अनुमानों को नाकाम करने के उपाय करते हैं”
- **F13** (critical, segment 29): “डॉलर हिस्से को भी और बिटकॉइन हिस्से को भी” presents both shares together as what change can shift. The English says change can shift either share.  
  Proposed fix: इसलिए अध्ययन चेंज समेत हर आउटपुट गिनता है और साफ़ कहता है कि चेंज डॉलर में राउंड राशि वाले आउटपुट का हिस्सा या बिटकॉइन में राउंड राशि वाले आउटपुट का हिस्सा बदल सकता है, और डेटा से चेंज को अलग नहीं किया जा सकता।
- **F14** (critical, segment 30): “माप 2013 और 2025 में एक जैसा रहता है” can be read as saying the measured share stayed unchanged. The point is that the measure is defined the same way in the two years.  
  Proposed fix: इसके बदले, 2013 और 2025 दोनों के लिए माप की परिभाषा एक ही है, और उसमें किसी की धारणाएँ छिपी नहीं हैं।
- **F15** (major, segment 33): “अपनी जनसंख्या का नाम बताती हैं” suggests a population of people. Here “population” is the set of observations covered by a headline figure.  
  Proposed fix: मुख्य आँकड़ों के साथ बताया जाता है कि वे किस समूह पर आधारित हैं, जैसे “सरल लेनदेन में 100 डॉलर से कम मूल्य के आउटपुट”।
- **F16** (major, segment 37): “लेनदेन के आकार और डॉलर आकार वर्ग” obscures two distinct grouping variables: transaction structure and the output’s dollar-value category.  
  Proposed fix: ऊपर की तालिका अध्ययन की प्रकाशित डेटा फ़ाइल <a href="/data/does-anyone-price-in-bitcoin/v1/econ_shape.csv">econ_shape.csv</a> (CC0) से ली गई है। यह फ़ाइल हर UTC दिन के लिए, लेनदेन की संरचना और डॉलर में मूल्य की श्रेणी के अनुसार, आउटपुट की गिनती देती है।
- **F17** (critical, segment 37): “हर आकार का आउटपुट में हिस्सा” and “हर आकार के उन आउटपुट का हिस्सा” do not clearly distinguish the two denominators: all outputs for the first share, and only the outputs in the given structural class for the second.  
  Proposed fix: यह स्क्रिप्ट केवल Python की मानक लाइब्रेरी का उपयोग करती है और हर संरचनात्मक वर्ग के लिए दो हिस्से प्रिंट करती है: सभी आउटपुट में उस वर्ग के आउटपुट का हिस्सा, और उस वर्ग के आउटपुट में उन आउटपुट का हिस्सा जिनकी राशि 10,000 sats का ठीक-ठीक गुणज है:
- **F18** (major, segment 40): “ऊपर के हिस्से … तालिका के समुच्चय हैं” reads as though the shares are sets or parts of the table. The shares were calculated by aggregating the figures in the published table.  
  Proposed fix: ऊपर दिए गए अनुपात अध्ययन की प्रकाशित तालिका के आँकड़ों को जोड़कर निकाले गए हैं। वे केवल बात समझाने के लिए दिए गए हैं, नए निष्कर्ष के रूप में नहीं।

## Could not verify

- The annual table’s data rows and the Python script body were not included in the supplied segments.
