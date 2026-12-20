# Translation review: /hi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `a8b7af9f534b94cfe4f0a178384a5d764790527fc48baedcb49cd6bed9c2f3eb`; 14228 tokens in, 6324 out; about $0.05.

## Verdict

Only after the fixes below. The Hindi obscures the main numerical finding about round dollar amounts, changes the strength of the fee statement, and makes several questions and limitations harder to understand.

## Findings

- **F1** (major, segment 2): “जमा रहता है” can mean that bitcoin stays deposited, rather than that it is saved. “क्या नहीं दिखा सकते” leaves it unclear that the studies are what cannot show certain things.  
  Proposed fix: नए हैं? पैसे के बारे में किसी सीधे सवाल से शुरू करें—जैसे, क्या बिटकॉइन खर्च किया जाता है या बचाकर रखा जाता है? फिर देखें कि हमारे अध्ययनों में क्या पता चला और वे क्या नहीं दिखा सकते।
- **F2** (major, segment 5): “नियमों को तोड़ना” means breaking the rules outright. The English asks about bending them.  
  Proposed fix: क्या माइनर तब भी नियमों का पालन करते हैं, जब उनसे थोड़ा हटना फ़ायदेमंद हो?
- **F3** (major, segment 8): “चेन क्या दिखाती है” leaves general readers guessing what “चेन” refers to in a topic label.  
  Proposed fix: Replace only the visible label “चेन क्या दिखाती है” with “बिटकॉइन का सार्वजनिक रिकॉर्ड क्या दिखाता है”.
- **F4** (major, segment 11): “नियम टिके रहते हैं” can ask whether the rules stay in force. The question is whether they are followed when breaking them pays.  
  Proposed fix: जब नियम तोड़ना फ़ायदेमंद हो, तब भी क्या उनका पालन होता है?
- **F5** (major, segment 20): “वे कितनी बार हिलते हैं और कितने बड़े हैं” reads as physical motion and size. The study observes transfers and the amount of bitcoin in each coin.  
  Proposed fix: हम लोगों को नहीं देख सकते, सिर्फ़ कॉइन को: उनका स्थानांतरण कितनी बार होता है और हर कॉइन में कितनी बिटकॉइन राशि है।
- **F6** (critical, segment 39): “लगभग 2.7 संयोग से आगे बढ़कर अमेरिकी डॉलर में गोल हैं” does not convey what 2.7 measures: the number of additional round US-dollar amounts per 100, above what chance alone would predict.  
  Proposed fix: $10,000 से कम की हर 100 बिटकॉइन राशियों में, संयोग के आधार पर अपेक्षित संख्या से लगभग 2.7 ज़्यादा राशियाँ अमेरिकी डॉलर में गोल हैं। यह अतिरिक्त हिस्सा ज़्यादातर $3,000 से कम की राशियों में दिखता है; यूरो, युआन, येन और पाउंड में ऐसा संकेत बहुत कम या बिल्कुल नहीं दिखता।
- **F7** (critical, segment 44): “शुल्क देना पड़ता है” says that payment is mandatory for inclusion in a block. The English says that each transaction pays a fee to get in, without stating a separate requirement.  
  Proposed fix: हर बिटकॉइन लेनदेन पर ब्लॉक में शामिल होने के लिए शुल्क चुकाया जाता है, और हर ब्लॉक में जगह सीमित है।
- **F8** (major, segment 52): “नियम टिके रहते हैं” suggests that the rules remain in force, rather than asking whether they are followed.  
  Proposed fix: जब नियम तोड़ना फ़ायदेमंद हो, तब भी क्या उनका पालन होता है?
- **F9** (major, segment 54): “ठीक ढंग से काम करें” can mean doing competent work rather than following the rules. “इनाम मिलता हो” can suggest a separate prize instead of a benefit created by the rules themselves.  
  Proposed fix: बिटकॉइन के नियम गुमनाम और एक-दूसरे से होड़ करने वाले माइनरों से अपेक्षा करते हैं कि वे नियमों का पालन करें। जब नियमों की बनावट ऐसी हो कि उनसे थोड़ा हटने पर फ़ायदा हो, तो क्या माइनर ऐसा करते हैं?
- **F10** (major, segment 55): “माइनिंग रीसेट” can sound like mining itself restarts. The standalone title needs to make clear that what gets reset is mining difficulty.  
  Proposed fix: Replace only the bracketed translation with “[बिटकॉइन माइनिंग की कठिनाई नए सिरे से तय होने पर माइनरों को फ़ायदा उठाने का मौका मिलता है। माइनर ऐसा करते हों, इसका कोई संकेत नहीं]”.
- **F11** (critical, segment 56): “2009 से अब तक के 235” can make 235 sound like the total count of two-week periods through the present, rather than the number studied. “उल्लेखनीय कमी” can also be read as a claim about detectability or statistical significance; the English says the slowdown was not large enough to matter.  
  Proposed fix: 2009 से आगे के आँकड़ों में दो-दो हफ़्तों की 235 अवधियों का अध्ययन करने पर हमें कोई संकेत नहीं मिला कि माइनरों ने मिलकर अगले दौर की माइनिंग आसान बनाई: ब्लॉक आने की रफ़्तार में मायने रखने लायक कमी नहीं आई, और दर्ज समय में बस नाममात्र का खिसकाव दिखा।

## Could not verify

- Whether the Hindi attributes in segments 9–11 replace the English tooltip text shown in segment 8 on the rendered page.
