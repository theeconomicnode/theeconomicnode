# Translation review: /hi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `825b1dc95bff3ca4ac6b9c03970c87ba9c82046d722dda86fac7d347a21801fd`; 13368 tokens in, 3177 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to preserve what the AI guide teaches, distinguish reading a file over the web from running a query on the web, and make clear that the exploratory caution also applies when readers select a different subset without regrouping the data.

## Findings

- **F1** (major, segment 12): “किसी अध्ययन का डेटा बातचीत में कैसे समझाया जाए” reads as instructions for explaining the data. The English says the guide shows readers how to get an AI assistant to explain the data to them.  
  Proposed fix: <a href="/methods/notes/asking-an-ai-about-a-study/">AI मार्गदर्शिका</a> बताती है कि बातचीत में किसी AI सहायक से अध्ययन का डेटा समझाने के लिए कैसे कहें।
- **F2** (major, segment 31): “वेब पर ही क्वेरी कर सकता है” makes the web sound like where the query runs. The English says that DuckDB runs on the laptop and can query a file hosted on the web without first downloading it.  
  Proposed fix: यह वेब पर उपलब्ध Parquet फ़ाइल को पहले डाउनलोड किए बिना उस पर क्वेरी चला सकता है:
- **F3** (major, segment 41): “डेटा को नए तरीके से बाँटकर” limits the heading to regrouping the data. “A new cut” also covers selecting a different subset within the existing groups, such as switching from small to large outputs.  
  Proposed fix: <b>डेटा को नए आधार पर चुनकर या समूहों में बाँटकर किया गया विश्लेषण अन्वेषणात्मक है।</b>

## Could not verify

- Whether the reference to “What it doesn't show” in segment 42 matches the corresponding heading in the Hindi version of the linked study.
