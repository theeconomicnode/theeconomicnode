# Translation review: /hi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2b7db8903dd30a5225352e9b494bfa3e1158a6e30007cb65fc375984d63d6b16`; 9346 tokens in, 7012 out; about $0.04.

## Verdict

Only after the fixes below. The Hindi needs to distinguish observed rounding from an act of rounding, preserve the limits on what findings support, and clarify what can change a finding’s status and what kind of review the studies receive.

## Findings

- **F1** (major, segment 5): “हमारे किसी अध्ययन पर आधारित है” narrows “draws on” to work based on a study. The English also addresses readers who use a study without making it the basis of their work.  
  Proposed fix: क्या आप किसी शोध-पत्र, लेख, पोस्ट या रिपोर्ट में हमारे किसी अध्ययन का उपयोग कर रहे हैं?
- **F2** (critical, segment 5): “वही शर्तें” suggests the same conditions or requirements. “The same qualifications” refers to the caveats and limits that accompany the claims.  
  Proposed fix: वही संस्करण, वही संख्याएँ और उनके साथ दिए गए वही स्पष्टीकरण और सीमाएँ।
- **F3** (major, segment 9): “तारीख़वार नोट” suggests a note organized chronologically, not a note bearing a date. The date is part of the record that accompanies the earlier versions.  
  Proposed fix: यदि कोई बाद का संस्करण किसी अध्ययन में सुधार करता है या उसका विस्तार करता है, तो उसे नया संस्करण क्रमांक मिलता है। पिछले संस्करण तारीख़ वाले एक नोट के साथ उपलब्ध रहते हैं, जिसमें बताया जाता है कि क्या बदला और क्यों (<a href="/methods/">हमारी पद्धतियाँ कैसे काम करती हैं</a>)।
- **F4** (major, segment 12): “सिमटे हुए अनुभाग” does not clearly tell readers that the section is closed initially and must be expanded to see the citation options.  
  Proposed fix: लेख के बाद <b>Cite this study</b> अनुभाग है, जो शुरू में बंद रहता है। उसमें तीन शैलियों (सादा रूप, APA और Chicago) में उद्धरण, उसे कॉपी करने का एक बटन और दो फ़ाइलें हैं:
- **F5** (major, segment 15): “अनुमानित पते” suggests estimated or approximate addresses. The English gives exact addresses that follow a predictable pattern.  
  Proposed fix: दोनों फ़ाइलें अध्ययन के साथ ऐसे वेब पतों पर उपलब्ध हैं जो एक तय ढाँचे का पालन करते हैं: <code>/research/&lt;study&gt;/cite.bib</code> और <code>/research/&lt;study&gt;/cite.ris</code>।
- **F6** (major, segment 20): “आप स्वयं संख्याओं के साथ काम करें” puts the emphasis on doing the work yourself. “The numbers themselves” distinguishes working directly with the data from citing the study’s account of it.  
  Proposed fix: इसका उपयोग तब करें जब आप सीधे आँकड़ों पर काम करें—जैसे नया चार्ट बनाएँ, रिग्रेशन करें या किसी अन्य स्रोत से तुलना करें।
- **F7** (critical, segment 20): “आपके पाठक इसी तरह … पा सकते हैं” identifies a way to find the exact table but does not state unambiguously that this is the only way, as the English does.  
  Proposed fix: फिर भी हम उद्धरण देने का अनुरोध करते हैं, क्योंकि आपके पाठक केवल इसी तरीके से ठीक वही तालिका ढूँढ़ सकते हैं जिसका आपने उपयोग किया।
- **F8** (major, segment 22): “बिटकॉइन गोलाई में गिरावट” is opaque in Hindi: it does not identify round amounts denominated in bitcoin as what is being observed.  
  Proposed fix: उस अध्ययन में बिटकॉइन में गोल राशियाँ मिलने में आई गिरावट निष्कर्ष F2 है, जो <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a> पर है।
- **F9** (major, segment 23): “भविष्यवाणी और निर्णय-नियमों के विरुद्ध” reads as testing in opposition to both the prediction and the rules. The prediction is what the finding is assessed against; the rules govern that assessment.  
  Proposed fix: किसी <b>पुष्टिकारक</b> निष्कर्ष को एक पूर्वानुमान के आधार पर, तय निर्णय-नियमों के अनुसार परखा गया था। पूर्वानुमान और निर्णय-नियम दोनों पुष्टि-परीक्षण चलाने से पहले तय किए गए थे।
- **F10** (critical, segment 24): “निष्कर्ष को दोहराता है” can mean that a later study merely restates it, rather than obtaining the same finding again. “उसमें शर्तें जोड़ता है” also makes adding conditions the only form of qualification, whereas the English includes clarifying the finding’s limits.  
  Proposed fix: स्थिति वर्तमान आकलन है। यदि किसी बाद के अध्ययन में वही निष्कर्ष फिर से मिलता है, उसकी लागू होने की सीमाएँ स्पष्ट होती हैं या उसका खंडन होता है, तो उसकी स्थिति बदल जाती है।
- **F11** (critical, segment 27): “उससे उतना अधिक न पढ़ ले जितना अध्ययन समर्थन करता है” misstates the comparison. The point is to prevent readers from drawing conclusions beyond what the study supports, not to keep them from reading as much as it supports.  
  Proposed fix: यदि आप कोई संख्या उद्धृत करते हैं, तो उसके साथ “does not show” पंक्ति भी उद्धृत करना यह सुनिश्चित करने का सबसे सरल तरीका है कि पाठक उस संख्या से ऐसा निष्कर्ष न निकालें जिसके लिए अध्ययन में पर्याप्त आधार नहीं है।
- **F12** (major, segment 32): “शर्त छोड़ देना” suggests dropping a requirement. The heading refers to leaving out a qualification that limits the scope of the finding.  
  Proposed fix: <b>निष्कर्ष की सीमा बताने वाला हिस्सा छोड़ देना।</b>
- **F13** (critical, segment 32): “अधिक बार गोल होते हैं” can imply that someone rounds the amounts more often. The study compares how often the observed output amounts are round in dollars with how often they are exact multiples of each stated increment.  
  Proposed fix: अध्ययन में पाया गया कि छोटे आउटपुट की राशि के डॉलर में गोल संख्या होने की आवृत्ति उसके 10,000 sats का गुणज होने की आवृत्ति से अधिक है, लेकिन उसके 1,000 sats का गुणज होने की आवृत्ति से अधिक नहीं है।
- **F14** (critical, segment 33): “प्रतिकूल समीक्षाओं” suggests that the reviews were unfavorable, rather than designed to challenge the work. “वे पत्रिका की peer review नहीं हैं” also leaves “वे” pointing back to the studies rather than clearly distinguishing the reviews from journal peer review.  
  Proposed fix: हमारे अध्ययनों को पहले से तय प्रोटोकॉल के अनुसार परखा जाता है, उनके डेटा और कोड के साथ प्रकाशित किया जाता है, और ऐसी समीक्षाओं में उनकी जाँच की जाती है जिनका उद्देश्य उनके दावों को चुनौती देना है। ये समीक्षाएँ किसी शोध-पत्रिका की सहकर्मी समीक्षा नहीं हैं, और उद्धरण से ऐसा आभास नहीं होना चाहिए।
- **F15** (major, segment 34): “बचा हुआ धन (change)” can mean an unspent balance. Here “change” specifically means value returned to the sender in a transaction output, which explains why not every output is a payment.  
  Proposed fix: हमारे माप लेनदेन के आउटपुट गिनते हैं, जिनमें भेजने वाले को लौटाई गई राशि (change) और बैच किए गए ट्रांसफ़र शामिल हैं।
- **F16** (major, segment 36): “सुधार … ठीक किए जाते हैं” makes the corrections themselves sound like what is fixed. The English says citation errors and omissions are handled like other corrections.  
  Proposed fix: हमें उद्धृत करने के तरीके से जुड़ी ग़लतियाँ या कमियाँ भी अन्य ग़लतियों या कमियों की तरह ठीक की जाती हैं।
- **F17** (major, segment 49): The self-citation retains the English title but omits the required Hindi title in square brackets. It also leaves the publication type as “Methods note” instead of the fixed term “पद्धति नोट”.  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [अपने शोध-पत्र या लेख में हमारे शोध का हवाला कैसे दें]. पद्धति नोट. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The example citation entries introduced in segments 15 and 19 and the Python snippet and sample output introduced in segments 25–26 were not provided, so their preservation could not be checked.
