# Translation review: /pt/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `50afe4062abf1e6d9aa3d8b5741726f8f0dc9eb8b3a2564f436aa5001d202523`; 7857 tokens in, 3349 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish more clearly between a prediction that holds only in a narrower form, a prediction that fails, and a test result classified as null.

## Findings

- **F1** (major, segment 2): “Regras fixas” omits that these are decision rules. “Nulos” does not clearly identify null results, and “afirmações restritas” drops the comparison in “narrower claims.”  
  Proposed fix: Como nossos estudos sobre Bitcoin tratam previsões que falham ou só se sustentam de forma mais restrita: regras de decisão fixas, publicação de resultados nulos e de afirmações mais restritas, e por que isso importa.
- **F2** (major, segment 19): In “se sustentou, mas mais restrita,” the adjective reads as a description of the prediction itself rather than a qualification of the form in which it held.  
  Proposed fix: Uma previsão que se sustentou, mas apenas de forma mais restrita
- **F3** (major, segment 26): “Chamar um teste fraco de nulo” can be read as declaring the test invalid. The English is about classifying its result as null despite insufficient detection capability.  
  Proposed fix: <b>Classificar como nulo o resultado de um teste fraco.</b>
- **F4** (major, segment 28): “Resultados que falharam” can suggest defective results rather than predictions that did not hold. “As previsões que eles testaram” then makes the results, rather than the tests, sound like what tested the predictions.  
  Proposed fix: Publicar os resultados dos testes em que as previsões não se sustentaram e os resultados mais restritos, junto com as previsões testadas, permite que os leitores vejam o quão forte cada achado realmente é

## Could not verify

Nothing listed.
