# Translation review: /hi/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4bf735cd3e9c32c5f39d71f383ba1b72540d41717964532ce5864b4d450fd9ad`; 8008 tokens in, 6645 out; about $0.04.

## Verdict

Only after the fixes below. The Hindi needs to distinguish aggregate data from complete data, state the accountability and disclosure commitments accurately, and clarify several methodological and publication labels.

## Findings

- **F1** (major, segment 4): “अनुभवजन्य Bitcoin अर्थशास्त्र करता है” reads like a literal calque, and “समझना” changes the definition from studying Bitcoin through observable evidence to understanding it.  
  Proposed fix: The Economic Node अनुभवजन्य Bitcoin अर्थशास्त्र पर काम करता है: यानी Bitcoin के अवलोकन योग्य इतिहास, संरचना और व्यवहार के आधार पर उसका एक मौद्रिक और आर्थिक व्यवस्था के रूप में अध्ययन करता है।
- **F2** (critical, segment 6): “समग्र रूप में” and “समग्र डेटा” can mean comprehensively and complete data. The English limits both the reporting and the disclosed data to the aggregate level.  
  Proposed fix: एक स्वतंत्र शोध परियोजना। हम सार्वजनिक Bitcoin बहीखाते को अपने ही फुल नोड से पढ़ते हैं और पैसे, व्यवहार और आर्थिक व्यवस्थाओं के बारे में उससे जो पता चलता है, उसे समेकित स्तर पर प्रकाशित करते हैं। साथ में हर परिणाम की दोबारा गणना के लिए ज़रूरी समेकित डेटा और विश्लेषण कोड भी प्रकाशित करते हैं।
- **F3** (major, segment 9): “बिना किसी के नियंत्रण के पैसे का तालमेल करने दिया है” makes money itself the object of an unclear coordination process and can imply an absence of all control. The English describes people coordinating with one another without anyone running the system.  
  Proposed fix: 2009 से Bitcoin ने दुनिया भर के लोगों के लिए किसी केंद्रीय संचालक के बिना पैसे से जुड़े कामों में आपसी तालमेल बिठाना संभव बनाया है
- **F4** (major, segment 10): “लोगों के बताए के बजाय देखे गए रूप में” does not clearly convey the distinction between observing behavior and relying on people’s reports of their own behavior.  
  Proposed fix: नमूने के बजाय पूरे रिकॉर्ड के आधार पर, और लोगों से उनके अपने व्यवहार का ब्यौरा लेने के बजाय उस व्यवहार के अवलोकन के आधार पर
- **F5** (major, segment 12): “एक फुल Bitcoin नोड” breaks up the fixed Hindi term “फुल नोड,” and “समझने के लिए” replaces the explicit research activity “to study” with a broader aim.  
  Proposed fix: The Economic Node एक आर्थिक व्यवस्था के रूप में Bitcoin का अध्ययन करने के लिए तीन चीज़ों का साथ में उपयोग करता है: Bitcoin का एक फुल नोड, AI की मदद से की जाने वाली जाँच और पहले से तय अनुभवजन्य तरीके।
- **F6** (major, segment 16): “खुले परिणाम” narrows “Open outputs” to results and misses the publication of the study and its supporting materials. “समग्र डेटा” can also be read as the complete dataset rather than aggregate data.  
  Proposed fix: <b>अध्ययन और उनकी सामग्री सार्वजनिक</b><span>हर अध्ययन उसके विश्लेषण कोड, समेकित डेटा, समीक्षाओं और हमारे उत्तरों के साथ जारी किया जाता है।</span>
- **F7** (major, segment 17): “समग्र डेटा” can imply that the complete dataset is documented. The English specifies aggregate data.  
  Proposed fix: समेकित डेटा
- **F8** (critical, segment 17): “बहुत छोटे पैमाने पर” is an absolute claim about a very small scale. “At a much smaller scale” is a comparison, not a claim that the scale is small in absolute terms.  
  Proposed fix: हमारा मानना है कि AI महत्वाकांक्षी अनुभवजन्य शोध को कहीं छोटे पैमाने पर संभव बना सकता है
- **F9** (critical, segment 24): “हमारे संस्थापक और शोध निदेशक … चुनते हैं” can describe two people, and “उनके सामने” does not resolve who makes the design decisions. The English assigns all of these responsibilities to one person who holds both roles.  
  Proposed fix: Replace the first sentence with “हमारे संस्थापक, जो हमारे शोध निदेशक भी हैं, शोध के सवाल चुनते हैं, हर प्रकाशन को जारी होने से पहले स्वीकृति देते हैं और हमारी प्रकाशित सामग्री के लिए जवाबदेह हैं।” Replace the design sentence with “डिज़ाइन से जुड़े जिन मामलों को फ़ैसले के लिए उनके सामने रखा जाता है, उनका फ़ैसला भी वही करते हैं।”
- **F10** (major, segment 24): “जो उसे वास्तव में मिलीं” makes it sound as if a study received checks as items. The disclosure concerns which checks were actually performed on the study.  
  Proposed fix: हर अध्ययन में उन जाँचों की सूची दी जाती है जो उस पर वास्तव में की गईं।
- **F11** (major, segment 27): “परीक्षण रन से पहले तय” can be parsed as something being fixed before a test run, rather than the tests themselves being fixed before the run.  
  Proposed fix: <b>रन शुरू होने से पहले परीक्षण तय किए जाते हैं।</b>
- **F12** (major, segment 27): “जहाँ उस पर Bitcoin पर टाइमस्टैम्प … वहाँ प्रमाण बताता है कि कब” obscures both the condition and what the proof dates. The proof gives the time of timestamping only for protocols also timestamped on Bitcoin.  
  Proposed fix: अगर प्रोटोकॉल पर Bitcoin के ज़रिए टाइमस्टैम्प भी लगाया गया है, तो प्रमाण दिखाता है कि टाइमस्टैम्प कब लगाया गया था;
- **F13** (critical, segment 29): “शून्य परिणाम” and “शून्य” omit the glossary’s “(null)” and can be read as results with a numerical value of zero rather than the designated null result type.  
  Proposed fix: <b>शून्य परिणाम (null) भी प्रकाशित किए जाते हैं।</b> <a href="/research/">शोध रजिस्टर</a> में हर परिणाम दर्ज है, जिनमें शून्य परिणाम (null), अधिक सीमित परिणाम और अनिर्णायक परिणाम भी शामिल हैं।
- **F14** (major, segment 31): “अध्ययन का DOI जमा होने के बाद” reads as if the DOI is deposited. In context, the study is deposited and its DOI then appears on its page.  
  Proposed fix: अध्ययन जमा किए जाने के बाद उसका DOI उसके पृष्ठ पर दिखाई देता है।
- **F15** (major, segment 33): “इसके संस्थापक और शोध निदेशक करते हैं, जिन्हें” can imply that two people lead the project and share the listed credentials. The English attributes the leadership and credentials to one person.  
  Proposed fix: इसका नेतृत्व इसके संस्थापक करते हैं, जो इसके शोध निदेशक भी हैं। उन्हें दस साल से अधिक का ऑन-चेन शोध अनुभव है, बड़ी वित्तीय संस्थाओं में बिक्री, संचालन और क्रेडिट अंडरराइटिंग की पृष्ठभूमि है, और Bitcoin व टेक्नोलॉजी कंपनियों में शुरुआती चरण के निवेशक के रूप में अनुभव है।
- **F16** (critical, segment 34): “किसी काम को स्वीकार करने से पहले” makes acceptance of an assignment the specific disclosure deadline. The English says disclosure is made before an engagement, without specifying acceptance as the trigger.  
  Proposed fix: किसी अध्ययन से संबंधित हित की जानकारी उस अध्ययन के पृष्ठ पर पाठकों को दी जाती है, और ग्राहकों को उनके साथ पेशेवर काम शुरू होने से पहले दी जाती है।
- **F17** (major, segment 35): “बिना शर्त सहयोग” suggests unconditional collaboration. In this funding context, “unrestricted support” means support without restrictions on its use.  
  Proposed fix: परियोजना ऐसी सहायता का स्वागत करती है जिसके इस्तेमाल पर कोई पाबंदी न हो, और शोध अनुदानों तथा संस्थागत वित्तपोषण का भी स्वागत करती है।
- **F18** (critical, segment 35): In “उस अध्ययन के साथ बताए जाते हैं जिन्हें वे प्रभावित कर सकते हैं,” the plural “जिन्हें” does not clearly refer back to the singular “उस अध्ययन.” The disclosure must accompany the study that the conflict could affect.  
  Proposed fix: हितों का कोई महत्वपूर्ण टकराव हो, तो उसकी जानकारी उस अध्ययन के साथ दी जाती है जिस पर उसका असर पड़ सकता है।
- **F19** (major, segment 36): “कमीशन किया गया शोध” can suggest commission-based work rather than research that an outside party has commissioned.  
  Proposed fix: किसी बाहरी पक्ष के अनुरोध पर किया गया शोध
- **F20** (major, segment 36): “कस्टम डेटा कट … अपने मापों का एकबारगी एक्सट्रैक्ट” obscures the service and leaves “अपने” open to being read as the client organization’s measurements. Both formats use The Economic Node’s measures.  
  Proposed fix: The Economic Node अपने मापों से किसी संगठन की ज़रूरत के मुताबिक, उसी के उपयोग के लिए डेटा भी तैयार कर सकता है: या तो एक बार निकाला गया डेटा, या ऐसी डेटा फ़ीड जिसका रखरखाव किया जाता है और जिसके बारे में दस्तावेज़ उपलब्ध कराए जाते हैं।

## Could not verify

- Segment 27: The supplied English does not unambiguously identify what “one” refers to in “verify one”: a timestamp, its proof, or a protocol.
- Segment 33: “Bitcoin and technology companies” can mean Bitcoin companies and technology companies, or Bitcoin itself and technology companies. The supplied text does not settle the intended scope.
