# Translation review: /es/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `8e32966f13e165481280ea6dca7c147147c1e576fc68446b509ab27bd51dc6d6`; 7289 tokens in, 5664 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the instruction to keep answers faithful to the study, distinguish the context file from the prompt, and state the methodological limits without shifting their meaning.

## Findings

- **F1** (critical, segment 2): «Fiel al estudio» appears to describe «una IA». The English says to keep the answers faithful to the study; it does not say that the AI itself is faithful.  
  Proposed fix: Pida a una IA que le explique un estudio sobre Bitcoin de la forma que usted prefiera, hágale preguntas, explore con ella los datos del estudio y busque sus propios descubrimientos, cuidando que las respuestas se mantengan fieles a lo que dice el estudio.
- **F2** (major, segment 5): «Unas breves instrucciones» presents the briefing as a set of instructions. The briefing is the study's context file, which contains findings and limitations as well as rules for the assistant.  
  Proposed fix: Cada estudio incluye un breve archivo de contexto para su asistente, de modo que la conversación se mantenga fiel a lo que realmente encontramos.
- **F3** (major, segment 9): In «Pida que se lo expliquen a su manera», «a su manera» can refer to how the person or assistant doing the explaining prefers to explain it. The English gives that choice to the reader.  
  Proposed fix: <b>Pida una explicación adaptada a lo que usted prefiere.</b>
- **F4** (major, segment 14): «La instrucción remite a su asistente al estudio y a sus instrucciones breves» makes the prompt sound as though it points to another set of instructions. The English distinguishes the starting message from the study briefing it links to.  
  Proposed fix: El mensaje inicial remite al asistente al estudio y al archivo de contexto que lo acompaña, le pide un resumen breve en lenguaje sencillo y después le deja a usted dirigir la conversación.
- **F5** (major, segment 15): «Qué contienen las instrucciones breves, cómo usarlas» says the note explains how to use instructions. It explains how to use the study briefing, including with assistants that cannot open web links.  
  Proposed fix: El resto de esta nota explica qué contiene el archivo de contexto, cómo usarlo con asistentes que no pueden abrir enlaces web y cómo comprobar una respuesta.
- **F6** (major, segment 18): «Al citarlo» can be read as requiring the identifier only when the assistant quotes or cites a finding. The English requires it whenever the assistant states the finding, including in its own words.  
  Proposed fix: dar el identificador del hallazgo cada vez que se enuncie
- **F7** (major, segment 22): «Si la prueba se diseñó antes de examinar los datos pertinentes se indica por separado» can be read as saying that the timing is reported only if the test was designed beforehand. The English says that whether it was designed beforehand is reported separately.  
  Proposed fix: Se indica por separado si la prueba se diseñó antes de examinar los datos pertinentes.
- **F8** (critical, segment 24): «Y que no pueden navegar por la web» makes the inability to browse a condition that selects a subset of locally run models. The English states it as a limitation of the local setup just described.  
  Proposed fix: El método más fácil de usar con distintos asistentes funciona con todos, incluidos los modelos de pesos abiertos que se ejecutan localmente con herramientas gratuitas (en esa modalidad, los modelos no pueden navegar por la web):
- **F9** (critical, segment 36): «Resultado del redondeo» can mean the product of rounding the amounts, rather than a finding about amounts that are round in dollars. «No demuestra» can also be read as saying only that the finding falls short of proof; the English asks why the finding does not show that prices are set in dollars.  
  Proposed fix: "¿Por qué el resultado sobre los importes redondos en dólares no muestra que los precios se fijen en dólares?"

## Could not verify

- The Python script and the example answer referred to in segments 43–45 were not included, so those items could not be compared.
