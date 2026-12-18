# Translation review: /hi/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e41287cf2d5c1059063f31a7b9da40e3bbad2f88ec3902c4ba412288fcec4d94`; 9636 tokens in, 4207 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to make the evidence categories, the rounding result, the limits of the number check, and the attribution disclaimer clear before publication as a labelled translation.

## Findings

- **F1** (major, segment 22): “उस पूर्व पुष्टि-डिज़ाइन के बिना” can read as referring to an earlier confirmation. The distinction is whether there was a plan for confirmation specified in advance.  
  Proposed fix: <b>अन्वेषणात्मक</b> का अर्थ है कि पुष्टि की ऐसी पहले से तय योजना के बिना किसी बात पर ध्यान गया या उसकी पड़ताल की गई।
- **F2** (major, segment 36): “गोल अंकों वाली राशियों” makes rounding sound like a property of individual digits. The English refers to amounts that are round when expressed in dollars.  
  Proposed fix: "डॉलर में राउंड फ़िगर वाली राशियों से जुड़ा परिणाम यह क्यों नहीं दिखाता कि कीमतें डॉलर में तय होती हैं?"
- **F3** (major, segment 38): “अध्ययन क्या खुला छोड़ता है” does not clearly convey which questions the study leaves unanswered, and “उसका” has no clear referent.  
  Proposed fix: "अध्ययन किन सवालों के जवाब नहीं देता, और किस डेटा से उन सवालों के जवाब मिलेंगे?"
- **F4** (major, segment 46): “जान-बूझकर मोटी जाँच” is not an idiomatic way to say that the check was deliberately designed to be rudimentary.  
  Proposed fix: यह जाँच जान-बूझकर बहुत बुनियादी रखी गई है।
- **F5** (major, segment 48): “अध्ययनों के आर-पार सवालों” is a literal rendering that obscures the reference to questions spanning more than one study.  
  Proposed fix: ये फ़ाइलें एक से अधिक अध्ययनों से जुड़े सवालों के लिए शुरुआती आधार देती हैं;
- **F6** (major, segment 50): “हमारे नाम पर ऐसा कुछ कहता है” can mean that the assistant is speaking on the authors’ behalf. The disclaimer applies whenever the assistant attributes a statement to the authors that the study does not make.  
  Proposed fix: अगर कोई असिस्टेंट किसी बात को हमारा कथन बताता है, लेकिन अध्ययन में वह बात नहीं कही गई है, तो अध्ययन में लिखी बात ही मान्य है।

## Could not verify

- The example answer referred to in segments 44–45 is not included, so its English and Hindi text could not be compared.
