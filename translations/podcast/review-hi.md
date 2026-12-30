# Translation review: /hi/podcast/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e13a91a2cc5c5a3fa411a3834da953185f44befe5f09891300d762788a49ba8b`; 16304 tokens in, 3558 out; about $0.03.

## Verdict

Only after the fixes below. The standalone Hindi description does not clearly say that the original study texts are read aloud or that the use of an AI-generated voice is disclosed. All nine episode links retain their English titles but omit the Hindi translations required by the glossary.

## Findings

- **F1** (major, segment 2): The dangling phrase “मूल पाठ से पढ़कर” can make it sound as if listeners are meant to read the text themselves. “बताई गई AI आवाज़” does not clearly say that the voice is AI-generated and that its use is disclosed.  
  Proposed fix: The Economic Node के प्रकाशित अध्ययनों का मूल पाठ सुनें। हर रिकॉर्डिंग के साथ ट्रांसक्रिप्ट है और साफ़ बताया गया है कि वाचन के लिए AI से बनी आवाज़ का इस्तेमाल हुआ है।
- **F2** (major, segment 12): “On Bitcoin, small coins carry far more fees than value” is left in English without the required Hindi title. At this first use, the Hindi title must also make clear that a coin is a separate piece of bitcoin, not a whole bitcoin.  
  Proposed fix: On Bitcoin, small coins carry far more fees than value [बिटकॉइन के छोटे सिक्कों (बिटकॉइन के अलग-अलग छोटे हिस्सों) की हिस्सेदारी कुल मूल्य की तुलना में कुल शुल्क में कहीं ज़्यादा है]
- **F3** (major, segment 13): “Do bigger Bitcoin coins have locks with more keys?” is left in English without the required Hindi title.  
  Proposed fix: Do bigger Bitcoin coins have locks with more keys? [क्या बिटकॉइन के बड़े सिक्कों पर ज़्यादा डिजिटल चाबियों वाले ताले होते हैं?]
- **F4** (major, segment 14): “After an hour, was bitcoin spent more often than usual?” is left in English without the required Hindi title. At this first use, the Hindi wording must clarify that “spent” means moved on the chain, not necessarily used for a payment.  
  Proposed fix: After an hour, was bitcoin spent more often than usual? [क्या एक घंटे बाद बिटकॉइन सामान्य से ज़्यादा बार खर्च हुआ (यानी चेन—लेनदेन के सार्वजनिक रिकॉर्ड—पर आगे भेजा गया, ज़रूरी नहीं कि भुगतान के लिए)?]
- **F5** (major, segment 15): “Do Bitcoin amounts match round dollar figures, like $50?” is left in English without the required Hindi title.  
  Proposed fix: Do Bitcoin amounts match round dollar figures, like $50? [क्या बिटकॉइन की राशियाँ डॉलर की गोल राशियों, जैसे $50, से मेल खाती हैं?]
- **F6** (major, segment 16): “Bitcoin’s miners could slow it down together. Did they?” is left in English without the required Hindi title.  
  Proposed fix: Bitcoin&#x27;s miners could slow it down together. Did they? [बिटकॉइन पर लेनदेन दर्ज करने वाले माइनर मिलकर नेटवर्क को धीमा कर सकते थे। क्या उन्होंने ऐसा किया?]
- **F7** (major, segment 17): “Bitcoin sometimes ran slow. Did its fees go up when it did?” is left in English without the required Hindi title.  
  Proposed fix: Bitcoin sometimes ran slow. Did its fees go up when it did? [बिटकॉइन नेटवर्क कभी-कभी धीमा चला। क्या ऐसे समय में उसके शुल्क बढ़े?]
- **F8** (major, segment 18): “In 2014–25, big coins were spent more, but less so lately” is left in English without the required Hindi title. The Hindi title must name bitcoin so that “सिक्के” cannot be mistaken for ordinary currency coins.  
  Proposed fix: In 2014–25, big coins were spent more, but less so lately [2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन हाल में यह अंतर कम रहा]
- **F9** (major, segment 19): “Is bitcoin spent more or less than it used to be?” is left in English without the required Hindi title.  
  Proposed fix: Is bitcoin spent more or less than it used to be? [क्या अब बिटकॉइन पहले से ज़्यादा खर्च होता है या कम?]
- **F10** (major, segment 20): “Is anything priced in bitcoin, or is it all dollars?” is left in English without the required Hindi title.  
  Proposed fix: Is anything priced in bitcoin, or is it all dollars? [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]

## Could not verify

- The linked study pages were not supplied, so I could not verify whether the English link labels match the exact destination-page titles or whether those pages already have approved Hindi titles.

## Minimal-diff review, 2026-12-28

Segments [12, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 12 turns a hypothetical cost comparison into a question about the future, and segment 16 leaves the episode title untranslated.

- **F11** (critical, segment 12): “महँगे पड़ेंगे” asks what will happen. “Would … cost more” asks about a hypothetical cost, not a future outcome.  
  Proposed fix: Replace “महँगे पड़ेंगे?” with “महँगे पड़ते?”
- **F12** (major, segment 12): “छोटे सिक्कों” can suggest physically small coins and does not convey the very low bitcoin value meant by “tiny coins.”  
  Proposed fix: Replace “छोटे सिक्कों” with “बहुत कम राशि वाले बिटकॉइन सिक्कों”. If this is the first use of “सिक्का” on the page, gloss it as “बिटकॉइन का एक अलग हिस्सा”.
- **F13** (major, segment 12): The link label “क्या नए Bitcoin हस्ताक्षर छोटे सिक्कों में मौजूद मूल्य से ज़्यादा महँगे पड़ेंगे?” omits the linked study’s English title. The glossary requires the exact English title followed by the Hindi title in square brackets.  
  Proposed fix: Use this link text, keeping the tag and URL unchanged: Would new Bitcoin signatures cost more than tiny coins hold? [क्या बिटकॉइन के नए हस्ताक्षरों की लागत बहुत कम राशि वाले बिटकॉइन सिक्कों में मौजूद मूल्य से ज़्यादा होती?]
- **F14** (major, segment 16): “Do Bitcoin amounts match round dollar figures, like $50?” appears only in English. Keep the English study title, but add the Hindi translation so the title stands on its own for Hindi readers.  
  Proposed fix: Use this link text, keeping the tag and URL unchanged: Do Bitcoin amounts match round dollar figures, like $50? [क्या डॉलर में देखने पर बिटकॉइन की राशियाँ $50 जैसी गोल रकमों से मेल खाती हैं?]

## Minimal-diff review, 2026-12-29

Segments [12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The Hindi episode title needs to be part of the link and make clear which two dollar values are being compared.

- **F15** (major, segment 12): The Hindi title, “[एक पते को दो बार बिटकॉइन मिलता है: क्या डॉलर मूल्य मेल खाते हैं?]”, appears after `</a>`, so the clickable title is English-only. The phrase “क्या डॉलर मूल्य मेल खाते हैं?” also leaves implicit that the comparison is between the value in dollars on each of the two occasions.  
  Proposed fix: <a class="pt" href="/research/repeated-bitcoin-amounts-keep-their-dollar-value-more-often/">An address gets bitcoin twice: do the dollar values match? [एक ही पते पर दो बार बिटकॉइन आता है: क्या दोनों बार डॉलर में उसका मूल्य बराबर होता है?]</a>
