# Translation review: /es/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `584faae125f6b86863c6a5103fa5a2211412c4329ff8c485efc27a3e976527be`; 16690 tokens in, 4765 out; about $0.08.

## Verdict

Only after the fixes below. The description should make clear that the reader can use AI for all the listed activities and that keeping answers faithful is a goal, not a guarantee. The guide also needs to distinguish the assistant’s context file from a summary and clarify how readers can locate cited findings.

## Findings

- **F1** (major, segment 2): Read on its own, «Que una IA le explique …; pregunte, explore sus datos» explicitly connects the AI only to the explanation and leaves «sus datos» ambiguous. The English describes doing all these activities with an AI and exploring the study’s data. «Con respuestas fieles al estudio» presents fidelity as a feature of the answers rather than something to maintain.  
  Proposed fix: Pida a una IA que le explique un estudio sobre Bitcoin como usted prefiera. Úsela para hacer preguntas, explorar los datos del estudio y buscar sus propios descubrimientos, manteniendo las respuestas fieles al estudio.
- **F2** (major, segment 6): «Un resumen breve» implies that the assistant answers from a synopsis. The English refers to the briefing published for the assistant, which also contains rules, labelled findings and limitations.  
  Proposed fix: El asistente responde a partir de un breve archivo de contexto que publicamos con cada estudio, de modo que sus respuestas se mantienen cerca de lo que el estudio encontró.
- **F3** (major, segment 27): «Un enlace a él en la página» can be read as saying that the link is on the study page. The English says that the context file contains a link that leads to the finding on that page.  
  Proposed fix: y un enlace al lugar de la página del estudio donde aparece ese hallazgo.
- **F4** (major, segment 49): «Siga el número hasta la página» does not clearly tell the reader how to carry out the check. It can sound as though the number in the assistant’s answer is itself a link. The instruction is to use that number to locate the corresponding finding on the study page and compare the wording.  
  Proposed fix: <b>Compruebe que cada hallazgo se cite por su número.</b> Use ese número para localizar el hallazgo en la página del estudio (por ejemplo, el <a href="/research/does-anyone-price-in-bitcoin/#finding-F1">Hallazgo 1 del estudio sobre los importes redondos en Bitcoin</a>) y compare la redacción.

## Could not verify

- The actual labels displayed in the Spanish study interface for «Use this study», «Ask your AI» and «Copy prompt» are not supplied, so their match to the guide’s instructions could not be checked.
- In segment 31, the English «many of which» could refer to the locally run models or to the free tools. The Spanish attaches it to the models; the intended referent cannot be confirmed from the supplied text.
- The example answer introduced in segment 51 and discussed in segment 52 is not included, so it could not be reviewed.
