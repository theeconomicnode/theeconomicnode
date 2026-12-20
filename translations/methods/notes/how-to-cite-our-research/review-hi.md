# Translation review: /hi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `905304d8834d20e67149f8dd53f550ccbbf7fa496b8fb61d8ca01c2d91f4be50`; 13571 tokens in, 4351 out; about $0.04.

## Verdict

Only after the fixes below. The Hindi version needs to distinguish a finding tested for confirmation from a finding that confirms a prediction, preserve the disclosure about journal peer review, and make the comparison between dollar rounding and sat multiples unambiguous.

## Findings

- **F1** (major, segment 2): In the standalone description, “निष्कर्ष लिंक” is an opaque label. It does not plainly tell readers that the links take them directly to individual findings.  
  Proposed fix: बिटकॉइन पर किसी अध्ययन के बारे में लिख रहे हैं? उस अध्ययन, उसके डेटा या उसके किसी एक क्रमांकित निष्कर्ष का हवाला देने के लिए यहाँ तैयार उद्धरण, BibTeX और RIS फ़ाइलें, और सीधे निष्कर्षों तक ले जाने वाले लिंक हैं।
- **F2** (major, segment 8): “शिक्षाविद” can mean an education specialist. The English tells readers that they do not need to be part of academia at all.  
  Proposed fix: <b>इसके लिए आपका अकादमिक जगत से होना ज़रूरी नहीं है।</b>
- **F3** (major, segment 11): “उपनाम” can mean a nickname or alias. BibTeX would try to split the organization’s name into a first name and a family name.  
  Proposed fix: BibTeX में <code>{{The Economic Node}}</code> के दोहरे ब्रेस नाम को पहले नाम और पारिवारिक नाम में बाँटने से रोकते हैं।
- **F4** (critical, segment 24): “पुष्टिकारक” describes a finding that corroborates something. The English label says how the finding was tested, not whether it supported the prediction.  
  Proposed fix: जिस निष्कर्ष को <b>पुष्टि के लिए जाँचा गया</b> है, उसकी जाँच एक पूर्वानुमान और निर्णय-नियमों के आधार पर की गई थी। पूर्वानुमान और निर्णय-नियम, दोनों पुष्टि-परीक्षण चलाने से पहले तय किए गए थे।
- **F5** (major, segment 31): “उसका डेटा डाउनलोड” can read as the act of downloading, rather than the downloadable data that the Internet Archive preserves.  
  Proposed fix: DOI से अलग, हर प्रकाशित अध्ययन का पृष्ठ, उसकी शोध सामग्री का पृष्ठ, डाउनलोड के लिए उपलब्ध उसका डेटा और उसकी कोड फ़ाइलें प्रकाशन के बाद <a href="https://web.archive.org/">Internet Archive</a> में सहेजी जाती हैं, और सार्वजनिक रिपॉज़िटरी <a href="https://www.softwareheritage.org/">Software Heritage</a> को भेजी जाती है।
- **F6** (major, segment 33): “10,000 sat के गुणजों की तुलना में डॉलर में अधिक बार गोल होती हैं” compares dollar roundness with multiples themselves. The English compares how often the same group of small outputs meets each criterion.  
  Proposed fix: अध्ययन में पाया गया कि छोटे आउटपुट की राशियों में डॉलर में गोल राशियाँ 10,000 sat के गुणज वाली राशियों से अधिक बार मिलीं, लेकिन 1,000 sat के गुणज वाली राशियों से अधिक बार नहीं मिलीं।
- **F7** (critical, segment 34): “ये समीक्षाएँ पत्रिका की peer review नहीं हैं” distinguishes the review processes, but “उद्धरण से ऐसा आभास नहीं मिलना चाहिए” then refers only to that distinction. The warning is that the citation must not suggest that the studies underwent journal peer review.  
  Proposed fix: ये समीक्षाएँ किसी शोध पत्रिका की सहकर्मी समीक्षा नहीं हैं, और उद्धरण से यह आभास नहीं होना चाहिए कि अध्ययनों की ऐसी समीक्षा हुई है।

## Could not verify

- The BibTeX and dataset entries introduced in segments 16 and 20, and the Python example and output introduced in segments 26–27, were not supplied.
- The live Hindi interface was not supplied, so I could not verify whether the “Cite this study” label in segments 8 and 13 matches the label readers see.
