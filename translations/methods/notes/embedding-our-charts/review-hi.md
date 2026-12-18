# Translation review: /hi/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `567981eb66f025820e9d1ad1be75d01a72fec5db1c0e7eb3b9b38968a3fd372c`; 8089 tokens in, 4819 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi narrows the disclaimer about empirical findings, leaves the main chart’s finding open to a misleading reading, and obscures some instructions for reusing the charts.

## Findings

- **F1** (critical, segment 7): “कोई प्रायोगिक निष्कर्ष नहीं” says this is not an experimental finding. The English rules out any empirical finding, including findings based on observation rather than experiments.  
  Proposed fix: <b>पद्धति नोट: हमारे शोध को दोबारा इस्तेमाल करने की मार्गदर्शिका, कोई अनुभवजन्य निष्कर्ष नहीं।</b>
- **F2** (major, segment 9): “बंद रखा गया नियंत्रण” sounds like a disabled or locked control. The English describes a control whose contents are hidden until it is opened.  
  Proposed fix: अध्ययन के पृष्ठ पर दोबारा इस्तेमाल किए जा सकने वाले हर चार्ट के नीचे <b>Embed this chart</b> नाम का एक विकल्प होता है। यह शुरू में बंद रहता है; इसे खोलने पर ये चीज़ें दिखती हैं:
- **F3** (major, segment 11): “उसी छवि को अपने पृष्ठ से लिंक करने” can be read as linking the image to the reader’s page. The English is about using a link from that page to the existing image.  
  Proposed fix: <b>Copy image URL</b> और <b>Copy HTML embed code</b>, उसी छवि का लिंक अपने पृष्ठ पर इस्तेमाल करने के लिए;
- **F4** (major, segment 16): In the sequence “कॉपी करने, किसी वेब पेज से काटने, दस्तावेज़ में चिपकाने,” “काटने” reads as a clipboard cut. The English refers to cropping the chart out of a web page.  
  Proposed fix: श्रेय छवि का ही हिस्सा है, बगल में लिखा कैप्शन नहीं, इसलिए छवि को कॉपी करने, वेब पेज से चार्ट वाला हिस्सा क्रॉप करके निकालने, दस्तावेज़ में चिपकाने या उसका स्क्रीनशॉट लेने पर भी श्रेय बना रहता है।
- **F5** (major, segment 19): “अध्ययन से जुड़ी छवि” can mean an image associated with the study. The English specifies that the image itself links to the study.  
  Proposed fix: HTML स्निपेट एक मानक <code>&lt;figure&gt;</code> है: इसमें एक छवि है जिस पर क्लिक करने से अध्ययन खुलता है, और एक कैप्शन है जिसमें निष्कर्ष, श्रेय और लाइसेंस दिए गए हैं।
- **F6** (major, segment 28): “उसकी चेतावनी” calls the caveat a warning. Here it is a qualification that says what the finding does not establish.  
  Proposed fix: अध्ययन के <a href="/research/does-anyone-price-in-bitcoin/press.md">पुनः उपयोग पैकेज</a> में कार्ड, मुख्य चार्ट, निष्कर्ष, उसकी सीमा बताने वाली पंक्ति, डेटा और श्रेय एक ही पृष्ठ पर हैं।
- **F7** (major, segment 31): “चेतावनी” mislabels the caveat as a warning rather than a limit on what readers should infer from the chart.  
  Proposed fix: निष्कर्ष की सीमा बताने वाली पंक्ति चार्ट के साथ रखें
- **F8** (critical, segment 32): “बिटकॉइन में गोल राशियाँ घट रही हैं” does not clearly identify amounts that are round numbers when expressed in bitcoin, and it can imply that the amounts themselves are getting smaller. The English does not specify the exact measure that fell in this sentence.  
  Proposed fix: अध्ययन का मुख्य चार्ट दिखाता है कि बिटकॉइन में राउंड संख्या वाली राशियों के लिए माप में गिरावट है, लेकिन "यहाँ का कोई भी परिणाम यह नहीं दिखाता कि वस्तुओं या सेवाओं की कीमत डॉलर में या बिटकॉइन में तय होती है।"
- **F9** (critical, segment 37): “कोई प्रायोगिक निष्कर्ष नहीं” narrows the publication label’s disclaimer from no empirical finding to no experimental finding.  
  Proposed fix: <span class="badge b-methods-note">पद्धति नोट</span> हमारे शोध को दोबारा इस्तेमाल करने की मार्गदर्शिका, कोई अनुभवजन्य निष्कर्ष नहीं

## Could not verify

- The chart is not included, so the supplied text does not establish whether the decline in segment 32 refers to a count, a share, or another measure.
- The credit-band text and the embed examples introduced in the prose were not supplied for comparison.
