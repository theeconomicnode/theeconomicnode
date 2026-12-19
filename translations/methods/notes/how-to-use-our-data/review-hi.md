# Translation review: /hi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `44d66579251d062a1dc94e249f91d2a9c7fa4e338de59271473df61df35bbbc8`; 9471 tokens in, 4975 out; about $0.03.

## Verdict

Only after the fixes below. The spreadsheet instructions need to make clear that each column is summed separately, and the wording of the study’s finding must distinguish amounts that are multiples of 10,000 sats from amounts that have been rounded.

## Findings

- **F1** (critical, segment 10): “का योग निकालें” can be read as asking for one combined total across all three columns. The next step requires a separate total for each column.  
  Proposed fix: कॉलम <code>n</code>, <code>usd_near</code> और <code>usd_bg</code> में से हर एक के मान अलग-अलग जोड़ें।
- **F2** (major, segment 11): “डॉलर में गोल आउटपुट” does not make clear that it is the dollar amount that is round, and “संयोग को घटाने” describes subtracting chance itself rather than adjusting the share for chance.  
  Proposed fix: <code>usd_near</code> में से <code>usd_bg</code> का आधा घटाएँ और उस अंतर को <code>n</code> से विभाजित करें। आपको 3.9% मिलना चाहिए: यह संयोग के लिए समायोजन के बाद डॉलर में गोल राशि वाले आउटपुट का हिस्सा है, और अध्ययन में भी यही आँकड़ा दिया गया है।
- **F3** (major, segment 23): “हर आउटपुट केवल एक बार गिना जाता है” can be read as saying that every output appears in these columns. The rule is about where an output is counted if it qualifies, not whether every output qualifies.  
  Proposed fix: <code>btc_round_*</code> कॉलम परस्पर अपवर्जी हैं: किसी आउटपुट को उसकी सबसे बड़ी गोल इकाई वाले कॉलम में ही गिना जाता है।
- **F4** (critical, segment 27): “2.0% 10,000 sats पर गोल थे” reads as if the amounts were rounded to 10,000 sats. The finding is that the observed amounts were multiples of 10,000 sats. The first percentage also needs to identify the dollar amount as round and keep the chance adjustment attached to that percentage alone.  
  Proposed fix: अध्ययन का पहला निष्कर्ष इस प्रकार है: "2025 में सरल लेनदेन के छोटे आउटपुट (100 डॉलर से कम) में से 3.9% की राशि डॉलर में गोल थी (संयोग के लिए समायोजन के बाद), और 2.0% की राशि 10,000 sats का गुणज थी।"
- **F5** (major, segment 41): “डॉलर में गोल आउटपुट की हिस्सेदारी” specifies the metric used in the protocol rule, whereas the English only says “dollars first lead.” The excerpt does not establish that more specific reading.  
  Proposed fix: अध्ययन के अपने निर्णय-नियम उसके प्रोटोकॉल में दिए गए हैं। इनमें यह तय करने का नियम भी है कि डॉलर पहली बार किस वर्ष आगे रहे।

## Could not verify

- The exact metric and comparator in the protocol rule described as “dollars first lead”; the protocol itself was not supplied.
