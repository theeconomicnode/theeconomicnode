# Translation review: /tr/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3aaa6dfa37670e6590d13ca3ffb4a06b64c8f535f0f08705f39ce1c7f4ac38d0`; 9969 tokens in, 3319 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear that readers can make their own discoveries, that the examples concern everyday illustrations and output amounts, and that the assistant should flag questions the study does not answer.

## Findings

- **F1** (major, segment 2): “keşif arayın” drops “your own” and can read as an instruction to look up existing discoveries rather than make discoveries through your own exploration.  
  Proposed fix: Replace “keşif arayın” with “kendi keşiflerinizi yapmaya çalışın”.
- **F2** (major, segment 11): “Bulgudan gündelik bir örnek ver” asks for an example drawn from the finding rather than an example from everyday life that illustrates it.  
  Proposed fix: "Bulguyu gündelik hayattan bir örnekle açıkla."
- **F3** (major, segment 17): “çıktı (output) boyutu” can be read as the output’s data size. In this economic context, “output size” refers to the amount of bitcoin in the output.  
  Proposed fix: Replace “başka bir çıktı (output) boyutu” with “farklı bir çıktı tutarı”.
- **F4** (major, segment 32): “çalışmanın neyi söylemediğini bana söyle” asks broadly what the study does not say. “Tell me when the study doesn't say” asks the assistant to flag that the study does not answer the question at hand.  
  Proposed fix: Replace “çalışmanın neyi söylemediğini bana söyle” with “çalışma soruma yanıt vermiyorsa bunu söyle”.
- **F5** (major, segment 55): “çalışma sayfasındaki ifade geçerlidir” implies there is a statement on the study page to resolve the discrepancy. The English says to defer to the study even when the assistant attributes something to it that it never states.  
  Proposed fix: Bir asistan çalışmanın söylemediği bir şeyi bize atfederse çalışmayı esas alın.

## Could not verify

- The starter prompt introduced in segment 35 and the Python script and sample answer referred to in segments 48–50 were not included in the supplied segments.
