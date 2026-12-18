# Translation review: /hi/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ead0fcc5723c4d1cf6c915c3270025a7ada426a24762f5aa3f6f3136241d124f`; 8159 tokens in, 3784 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between reproduction and independent replication, state the note’s non-empirical status accurately, and correct the wording and citation issues identified below.

## Findings

- **F1** (major, segment 2): “आँख मूँदकर भरोसा” suggests gullibility, whereas the English simply says readers need not accept the numbers on trust. “दोबारा बनाएँ और मिलान करें” also turns a description of what the note explains into a direct instruction.  
  Proposed fix: आपको हमारे आँकड़े सिर्फ़ हमारे कहने पर सही मानने की ज़रूरत नहीं है: इस नोट में बताया गया है कि Bitcoin पर किसी अध्ययन की हर तालिका और हर चार्ट उसके प्रकाशित डेटा और कोड से दोबारा कैसे बनाएँ और उनका मिलान कैसे करें।
- **F2** (major, segment 5): “आँख मूँदकर भरोसा” characterizes the trust as blind; the English simply says readers need not take the authors’ word for the numbers.  
  Proposed fix: आपको हमारे आँकड़े सिर्फ़ हमारे कहने पर सही मानने की ज़रूरत नहीं है।
- **F3** (critical, segment 7): “कोई प्रायोगिक निष्कर्ष नहीं” can mean “not an experimental finding,” a narrower disclaimer that leaves open whether the note reports an observational finding. The English excludes empirical findings altogether.  
  Proposed fix: <b>पद्धति नोट: हमारे शोध को दोबारा इस्तेमाल करने की मार्गदर्शिका, कोई अनुभवजन्य निष्कर्ष नहीं।</b>
- **F4** (major, segment 12): “प्रतिकृति” ordinarily denotes a copy, not the independent process of rebuilding the data and checking the result. “ऐसी जाँच कैसे भेजें” also leaves unclear that the page explains how to submit that replication.  
  Proposed fix: <b>स्वतंत्र पुनरावृत्ति (replication):</b> कोई दूसरा व्यक्ति अपने कोड का इस्तेमाल करके ब्लॉकचेन से डेटा नए सिरे से तैयार करता है और उसी नतीजे पर पहुँचता है। यह सबसे मज़बूत जाँच है, और इसे केवल कोई बाहरी शोधकर्ता ही कर सकता है। हमारा <a href="/challenge/">आपत्ति पेज</a> बताता है कि ऐसी स्वतंत्र पुनरावृत्ति के नतीजे हमें कैसे भेजें।
- **F5** (major, segment 17): “फ़ाइल कभी मेल के रूप में पास न हो सके” is an unclear calque. The safeguard is that a missing or unreachable file cannot be accepted as a match because the script stops at the first failed download.  
  Proposed fix: पहला डाउनलोड विफल होते ही स्क्रिप्ट रुक जाती है, इसलिए किसी गायब या पहुँच से बाहर फ़ाइल को कभी मेल खाता नहीं माना जा सकता:
- **F6** (major, segment 18): “प्रकाशित फ़ाइलों के विरुद्ध” sounds as though the script is run in opposition to the files, rather than using them as inputs.  
  Proposed fix: प्रकाशित फ़ाइलों का इस्तेमाल करके स्क्रिप्ट चलाने पर यह आउटपुट मिलता है:
- **F7** (major, segment 23): The link text “हम अपने परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं” replaces the English title of a cited project page instead of retaining it and adding the Hindi translation in brackets.  
  Proposed fix: (<a href="/methods/notes/why-we-timestamp-protocols/">why we timestamp our tests</a> [हम अपने परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं])
- **F8** (critical, segment 30): “इनके लिए प्रतिकृति और तर्क चाहिए” can be read as requiring a copy and an argument. That obscures the limitation: reproducing the published outputs is not enough; an independent replication and argument are needed.  
  Proposed fix: इनके लिए स्वतंत्र पुनरावृत्ति और तर्क चाहिए, और दोनों का स्वागत है।
- **F9** (critical, segment 33): “कोई प्रायोगिक निष्कर्ष नहीं” rules out an experimental finding, not every empirical finding as the English does.  
  Proposed fix: <span class="badge b-methods-note">पद्धति नोट</span> हमारे शोध को दोबारा इस्तेमाल करने की मार्गदर्शिका, कोई अनुभवजन्य निष्कर्ष नहीं
- **F10** (major, segment 42): “उद्धरण” labels the following text as a quotation rather than introducing the format readers should use to cite the note.  
  Proposed fix: इस तरह संदर्भ दें
- **F11** (major, segment 43): The citation omits the required bracketed Hindi translation of the project page’s English title and leaves the publication type “Methods note” in English instead of using the glossary term.  
  Proposed fix: The Economic Node (2026). Check our results yourself, on your own computer [हमारे नतीजे अपने कंप्यूटर पर खुद जाँचें]। पद्धति नोट। https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- The script introduced in segment 17 and the printed output introduced in segment 18 were not supplied, so their preservation in the Hindi page could not be checked.
