# Translation review: /hi/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cc379752d83dd222144c486a3e84caa1abed80f239a40c249391bad5731818d0`; 15881 tokens in, 4458 out; about $0.08.

## Verdict

Only after the fixes below. The Hindi blurs the distinction between setting a price and valuing something, weakens the exact-match criterion in the example, and changes the wording of an evidence claim and a limitation.

## Findings

- **F1** (major, segment 6): In the cited title, “bitcoin में आँका जाता है” can mean that a value is estimated or expressed in bitcoin. The English asks whether prices are set in bitcoin.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या हर चीज़ की कीमत डॉलर में तय होती है?]
- **F2** (critical, segment 6): “हमारी प्रतियों जैसी ही” can mean that the copies are alike. The script checks whether they are identical, not merely similar.  
  Proposed fix: फिर वह आपके कंप्यूटर पर बारहों को दोबारा बनाती है और बताती है कि आपकी प्रतियाँ हमारी प्रतियों से हूबहू मेल खाती हैं या नहीं।
- **F3** (major, segment 9): The cited title again uses “bitcoin में आँका जाता है,” which can suggest valuation or conversion rather than the currency in which a price is set.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या हर चीज़ की कीमत डॉलर में तय होती है?]
- **F4** (major, segment 15): “स्वतंत्र पुनरावृत्ति का विवरण” asks for a description of the replication. “Send us one” refers to submitting the replication itself.  
  Proposed fix: हमारा <a href="/challenge/">आपत्ति पेज</a> बताता है कि अपनी स्वतंत्र पुनरावृत्ति हमें कैसे भेजें।
- **F5** (critical, segment 26): “यह प्रमाण कि प्रोटोकॉल कब तय हुआ था” reads as proof of when the protocol was fixed. The English says the materials contain evidence of when it was fixed.  
  Proposed fix: Replace “और यह प्रमाण कि प्रोटोकॉल कब तय हुआ था” with “और प्रोटोकॉल कब तय किया गया था, इसके साक्ष्य”.
- **F6** (critical, segment 29): “पकड़ में आ जाएगा” puts detection in the future indicative. The English uses a hypothetical: a chart that stopped rebuilding “would be caught” within a week.  
  Proposed fix: इसलिए अगर किसी प्रकाशित चार्ट का दोबारा बनना बंद हो जाता, तो एक सप्ताह के भीतर इसका पता चल जाता।
- **F7** (critical, segment 33): “ब्लॉकचेन से डेटा निकालना सही था” can mean that extracting the data was the right thing to do. The limitation is that reproduction does not establish whether the extraction was performed correctly.  
  Proposed fix: इससे यह पता नहीं चलता कि ब्लॉकचेन से डेटा सही ढंग से निकाला गया था या अध्ययन की व्याख्या सही है।
- **F8** (major, segment 34): The cited title again uses “bitcoin में आँका जाता है,” which does not clearly convey that prices were set in bitcoin rather than merely expressed in it.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या हर चीज़ की कीमत डॉलर में तय होती है?]

## Could not verify

- The script and sample output introduced in segments 20–21 were not included, so their preservation could not be checked.
