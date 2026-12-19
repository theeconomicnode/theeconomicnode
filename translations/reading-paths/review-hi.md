# Translation review: /hi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0984842fe455861981e0430188bd96ab9bc2fe2d1f4ed9995e24dd327fe081d1`; 10462 tokens in, 6808 out; about $0.04.

## Verdict

Only after the fixes below. The Hindi needs to preserve the distinction between bending and breaking rules, state the scope and limits of the findings clearly, and make clear that correction notices are not tied to weeks with a new publication.

## Findings

- **F1** (major, segment 2): “अध्ययनों ने क्या पाया और क्या नहीं दिखा सकते” drops “our” and uses the subject marked with “ने” for two verbs that require different constructions. This obscures the contrast between what the studies found and what they cannot show.  
  Proposed fix: Bitcoin के अर्थशास्त्र से अभी परिचित नहीं हैं? “क्या बिटकॉइन खर्च किया जाता है या बचाकर रखा जाता है?” जैसे सीधे सवाल से शुरू करें और देखें कि हमारे अध्ययनों में क्या पता चला और वे क्या नहीं दिखा सकते।
- **F2** (major, segment 5): “उन्हें तोड़ना” means breaking the rules outright. The English asks whether miners bend the rules for gain, which need not involve an outright violation.  
  Proposed fix: क्या माइनर तब भी नियमों का पालन करते हैं जब नियमों को अपने पक्ष में मोड़ना फ़ायदेमंद हो?
- **F3** (major, segment 19): “हर अध्ययन अपने आप में पूरा है” can imply that each study gives a complete answer. The English says that the studies stand independently, rather than forming a chain of proven steps.  
  Proposed fix: हर अध्ययन को बाकी अध्ययनों से अलग पढ़ा जा सकता है।
- **F4** (major, segment 22): “वे कितनी बार हिलते हैं और कितने बड़े हैं” sounds like physical motion and size. The observable quantities are how often coins are transferred and how much bitcoin they contain.  
  Proposed fix: हम लोगों को नहीं देख सकते, सिर्फ़ कॉइन को देख सकते हैं: वे कितनी बार स्थानांतरित होते हैं और हर कॉइन में कितनी राशि है।
- **F5** (critical, segment 38): “बिटकॉइन में गोल राशियाँ बहुत कम हो गई हैं” can mean that the amounts themselves have shrunk. The finding is that amounts that are round in bitcoin occur much less often than before.  
  Proposed fix: मुख्यतः इसलिए कि बिटकॉइन में गोल राशियाँ अब पहले की तुलना में बहुत कम देखने को मिलती हैं।
- **F6** (critical, segment 43): “शुल्क देना पड़ता है” turns the English description that every transaction pays a fee into an explicit requirement for block inclusion. The English does not state a protocol requirement.  
  Proposed fix: ब्लॉक में जगह पाने के लिए हर Bitcoin लेनदेन पर शुल्क दिया जाता है, और हर ब्लॉक में जगह सीमित है।
- **F7** (major, segment 47): In “कोई एक पूल ऐसा करे तो वह … दिखे,” “वह” can refer to the pool. The limitation is that a single pool's act of holding back space might not be detectable in the totals, not that the pool itself might not appear.  
  Proposed fix: और अगर कोई एक पूल ऐसा करे, तो ज़रूरी नहीं कि जगह रोकने का उसका काम इन कुल आँकड़ों में दिखे।
- **F8** (critical, segment 56): “2009 से अब तक के 235 दो-सप्ताह के दौरों में” can read as if 235 were the total number of two-week periods from 2009 to the present. The English gives the number of periods examined, without saying that they exhaust the interval.  
  Proposed fix: हमने 2009 से शुरू होने वाली अवधि के 235 दो-सप्ताह के दौरों की जाँच की। इनमें हमें इस बात का कोई संकेत नहीं मिला कि माइनरों ने मिलकर अगले दौर की माइनिंग को आसान बनाया: ब्लॉक आने की रफ़्तार में उल्लेखनीय कमी नहीं आई, और दर्ज किए गए समय में बस नाममात्र का खिसकाव दिखा।
- **F9** (major, segment 61): “ब्लॉक के समय” can mean a block's recorded timestamp, and “उपयोगकर्ता की तरफ़ से” can mean on the user's behalf. The English is about the time between block arrivals from the user's perspective.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह उपयोगकर्ता के नज़रिए से देखता है कि ब्लॉक कितने अंतराल पर आते हैं: जब ब्लॉक आने में ज़्यादा समय लगा, तब शुल्क दरें ज़्यादा थीं।
- **F10** (major, segment 62): In “कोई एक पूल ऐसा करे तो वह … दिखे,” “वह” can refer to the pool rather than its act of holding back space. The English says that the aggregate figures may not reveal the act.  
  Proposed fix: और अगर कोई एक पूल ऐसा करे, तो ज़रूरी नहीं कि जगह रोकने का उसका काम इन कुल आँकड़ों में दिखे।
- **F11** (critical, segment 71): “साथ में किसी भी सुधार की सूचना” can read as saying that correction notices accompany the weekly publication email and therefore go out only in publication weeks. The English promises notice of any correction in addition to those emails.  
  Proposed fix: जिन हफ़्तों में कोई नया प्रकाशन होता है, सिर्फ़ उन्हीं हफ़्तों में एक ईमेल भेजते हैं। किसी भी सुधार की सूचना भी भेजते हैं।

## Could not verify

Nothing listed.
