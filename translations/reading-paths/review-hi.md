# Translation review: /hi/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6ee6ba5369fed5cc4b6a8d4bde211ca3c75da4913a360a743c4a91c824d3b728`; 9425 tokens in, 6008 out; about $0.04.

## Verdict

Only after the fixes below. The translation shifts the start of the mining study’s observation period, obscures a finding about how often round amounts occur, and changes the scope or meaning of several other passages.

## Findings

- **F1** (major, segment 2): “हर रास्ते में हमारे अध्ययनों की सूची है” omits both that the list is short and that it is limited to studies relevant to the starting question.  
  Proposed fix: पढ़ने के हर रास्ते में उस सवाल से जुड़े हमारे अध्ययनों की एक छोटी सूची है। साथ में बताया गया है कि हर अध्ययन में क्या पाया गया और वह क्या नहीं दिखाता।
- **F2** (major, segment 6): “हर अध्ययन को अलग से पढ़ा जा सकता है” says each study can be read separately. The English says each study stands on its own, not just that readers can skip ahead.  
  Proposed fix: हर अध्ययन अपने आप में स्वतंत्र है, और कोई भी अध्ययन किसी दूसरे पर निर्भर नहीं है।
- **F3** (major, segment 21): “ज़्यादा बार स्थानांतरित होते हैं” can be read as a claim about the number of transfers. The headline describes a higher movement rate, which the next segment relates to the amount held.  
  Proposed fix: [बड़े बिटकॉइन कॉइन के स्थानांतरण की दर ज़्यादा है, लेकिन अंतर कम हुआ है]
- **F4** (critical, segment 26): “बिटकॉइन में गोल राशियाँ पहले से बहुत कम हो गई हैं” can mean the amounts became smaller or their absolute count fell. The finding is that such amounts occur much less often.  
  Proposed fix: मुख्यतः इसलिए कि बिटकॉइन में गोल राशियाँ अब पहले की तुलना में बहुत कम देखने को मिलती हैं।
- **F5** (critical, segment 32): “बिटकॉइन में गोल राशियाँ पहले से बहुत कम हो गई हैं” can mean the amounts became smaller or their absolute count fell. The finding is that such amounts occur much less often.  
  Proposed fix: मुख्यतः इसलिए कि बिटकॉइन में गोल राशियाँ अब पहले की तुलना में बहुत कम देखने को मिलती हैं।
- **F6** (major, segment 39): “सबसे कम शुल्क वाले लेनदेन” can be read as ranking transactions by total fee paid. “The cheapest transactions” does not specify that ranking basis.  
  Proposed fix: और सबसे सस्ते लेनदेन की शुल्क दरों में सबसे ज़्यादा बदलाव हुआ।
- **F7** (major, segment 48): “नियमों का चालाकी से फ़ायदा उठाने” covers taking advantage of the rules as written. The question here is specifically whether miners bend the rules when doing so pays.  
  Proposed fix: जब नियमों को अपने हिसाब से मोड़ने से फ़ायदा मिलता हो, तो क्या माइनर ऐसा करते हैं?
- **F8** (major, segment 49): “इस प्रलोभन का फ़ायदा उठाते हों” makes the temptation itself what miners exploit. The English says there is no sign that they act on the temptation.  
  Proposed fix: [Bitcoin का माइनिंग रीसेट माइनरों को लुभाता है। माइनर इस मौके का फ़ायदा उठाते हों, इसका कोई संकेत नहीं है।]
- **F9** (critical, segment 50): “2009 के बाद के” means after 2009 and excludes that year. “Since 2009” gives 2009 as the starting point for the 235 periods.  
  Proposed fix: 2009 से लेकर अब तक के 235 दो-सप्ताह के दौरों में
- **F10** (major, segment 54): “सबसे कम शुल्क वाले लेनदेन” can be read as ranking transactions by total fee paid. “The cheapest transactions” does not specify that ranking basis.  
  Proposed fix: और सबसे सस्ते लेनदेन की शुल्क दरों में सबसे ज़्यादा बदलाव हुआ।
- **F11** (major, segment 55): “ब्लॉक की गति” can mean the speed at which a block travels through the network. “Block pace” means how quickly blocks arrive.  
  Proposed fix: यह देखता है कि ब्लॉक आने की रफ़्तार का शुल्क से क्या संबंध है।

## Could not verify

- Segments 39 and 54 do not establish whether “the cheapest transactions” are grouped by total fee or by fee rate.
