# Translation review: /hi/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ad574631692abb8ebe9f9462e6d8b7749a41529393b5deeb8db28fd28592bcad`; 12723 tokens in, 3376 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to identify whose public key to use and distinguish the files, checks, and expected results more clearly.

## Findings

- **F1** (major, segment 2): “सार्वजनिक हस्ताक्षर कुंजी से” omits “our.” The standalone description no longer specifies that the check uses The Economic Node’s public signing key.  
  Proposed fix: हमारी सार्वजनिक हस्ताक्षर कुंजी से यह जाँचने का तरीका कि किसी अध्ययन की कोई फ़ाइल—डेटा, कोड या प्रोटोकॉल की—सचमुच The Economic Node से आई है और उसमें कोई बदलाव नहीं किया गया है।
- **F2** (major, segment 7): “जो हर फ़ाइल की SHA-256 फ़िंगरप्रिंट के साथ सूची है” does not clearly say that the list pairs each file with its own fingerprint. “जो सत्यापित होती है” also leaves unclear what must verify before the list can be trusted.  
  Proposed fix: हर अध्ययन की शोध सामग्री में <code>SHA256SUMS</code> शामिल है, जिसमें हर फ़ाइल का नाम और उसका SHA-256 फ़िंगरप्रिंट दर्ज है, और <code>SHA256SUMS.sig</code>, जिसमें उस सूची पर हमारा हस्ताक्षर है। अगर सूची के हस्ताक्षर की जाँच सफल हो और किसी फ़ाइल का फ़िंगरप्रिंट उस सूची में दर्ज हो, तो वह फ़ाइल हमसे आई है और उसमें कोई बदलाव नहीं हुआ है। हस्ताक्षर फ़ाइलों पर लागू होता है, उस वेब पन्ने पर नहीं जिस पर वे दी गई हैं।
- **F3** (major, segment 9): “सीधी कुंजी” reads as “direct key.” It does not explain that the second download contains just the public key, without the format used by the check.  
  Proposed fix: <a href="/allowed_signers" download>allowed_signers</a> (कुंजी उस प्रारूप में जिसे नीचे दी गई जाँच पढ़ती है) या सिर्फ़ सार्वजनिक कुंजी वाली फ़ाइल <a href="/signing-key.pub" download>signing-key.pub</a> डाउनलोड करें। इस कुंजी का फ़िंगरप्रिंट है:
- **F4** (critical, segment 12): “पिछली कुंजी से जाँची जाती है” says only that an older copy is checked with the previous key. The English says that its signature verifies with that key.  
  Proposed fix: उस तारीख़ से पहले हस्ताक्षरित किसी प्रति का हस्ताक्षर पिछली कुंजी से सत्यापित होता है, जैसे Zenodo पर संग्रहीत ऐसी किसी प्रति का हस्ताक्षर।
- **F5** (major, segment 15): “इसे … कहना चाहिए” can read as an instruction to call something by that name, rather than as the output to expect from the command.  
  Proposed fix: कमांड चलाने पर <code>Good "file" signature for theeconomicnode.com</code> दिखना चाहिए। फिर हर फ़ाइल को सूची से मिलाएँ:

## Could not verify

- The command introduced by “then run:” in segment 14 was not supplied, so its preservation in the Hindi version could not be checked.

## Minimal-diff review, 2026-12-28

Segments [2] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Yes. The Hindi description in segment 2 is faithful enough to publish as a labelled translation.

None.
