# Translation review: /hi/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `94c9b2c0df4ba173128fc50ff17ef02e121cc0b37f5d19f47ad76ca27262e4e0`; 8118 tokens in, 2504 out; about $0.02.

## Verdict

Only after the fixes below. The Hindi can make the chart’s finding sound like a decline in the amounts themselves, and two passages can mislead readers about how the image is embedded and how the note is listed.

## Findings

- **F1** (major, segment 11): “उसी छवि का लिंक अपने पृष्ठ पर इस्तेमाल करने के लिए” can mean placing a clickable link on the reader’s page rather than displaying the same image on that page by linking to its URL.  
  Proposed fix: <b>Copy image URL</b> और <b>Copy HTML embed code</b>, अपने पृष्ठ पर उसी छवि को उसके URL से दिखाने के लिए;
- **F2** (critical, segment 32): “बिटकॉइन में गोल राशियाँ घट रही हैं” reads as a decline in the amounts themselves. The finding concerns a measure of outputs whose amounts are round in bitcoin. The English does not specify here whether that measure is a count, a share or something else.  
  Proposed fix: उस अध्ययन का मुख्य चार्ट उन आउटपुट के माप में गिरावट दिखाता है जिनकी राशि बिटकॉइन में राउंड फ़िगर है
- **F3** (major, segment 45): “हर प्रकाशन के साथ” can be read as ‘each time something is published.’ The note is listed alongside all the other publications, not listed anew on each publication occasion.  
  Proposed fix: अन्य सभी प्रकाशनों के साथ <a href="/research/#methods-notes">शोध रजिस्टर</a> में सूचीबद्ध

## Could not verify

- The referenced credit-band text, HTML example, Python script, Markdown example and conversion command were not included in the supplied segments.
