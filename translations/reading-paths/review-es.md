# Translation review: /es/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `29c4020cd0901b148290d83e51a465608907e702a91d0bdcdf7962a4ad87a9f1`; 16100 tokens in, 4953 out; about $0.04.

## Verdict

Only after the fixes below. The Spanish description loses a limit on what the studies can show, and one study title can be read as confirming the behavior the researchers only checked for.

## Findings

- **F1** (critical, segment 2): «Qué no muestran» says what the studies do not show, not what they cannot show. The standalone description also uses «se gasta» without explaining that it need not mean a payment.  
  Proposed fix: ¿Primera vez? Empiece por una pregunta sencilla sobre dinero, como «¿El bitcoin se gasta (se mueve en la red, no necesariamente como pago) o se ahorra?», y vea qué hallaron nuestros estudios y qué no pueden mostrar.
- **F2** (major, segment 8): At the first visible use of «se gasta», a reader can take it to mean a payment. The explanation that it means movement appears only later, in segment 25.  
  Proposed fix: <a href="#spent">¿Se gasta o se ahorra el bitcoin?</a> («Gastar» significa mover bitcoin en la red, no necesariamente hacer un pago.)
- **F3** (major, segment 24): «En Bitcoin, las monedas grandes» names the network but does not identify the coins as separate pieces of bitcoin. Read on its own, the title could refer to other currencies.  
  Proposed fix: [Las monedas de bitcoin de mayor importe se mueven más rápido, pero la brecha se ha reducido]
- **F4** (major, segment 45): «El extremo barato del mercado de comisiones fue el que más subió» does not make clear what rose most. The comparison is between fee rates, not between segments of the market.  
  Proposed fix: De 2016 a 2024, las tasas de comisión fueron más altas en los períodos en que Bitcoin produjo menos bloques al día, y las tasas más bajas fueron las que más subieron.
- **F5** (major, segment 47): «Retengan espacio» can suggest that miners reserve space for their own use. The limitation concerns miners deliberately leaving block space unused.  
  Proposed fix: <b>Lo que no muestra:</b> No puede mostrar que los grupos de mineros nunca dejen deliberadamente sin usar parte del espacio de los bloques; si un grupo lo hiciera, podría no reflejarse en estos totales.
- **F6** (major, segment 53): «Premian torcerlas, ¿las tuercen los mineros?» is a literal calque that can sound as though miners rewrite the rules rather than bend them to their advantage.  
  Proposed fix: Cuando las propias reglas premian a quien las manipula, ¿las manipulan los mineros?
- **F7** (critical, segment 54): After «¿Alguien hace trampa…?», «Lo comprobamos» can imply that the study verified that someone cheated. «We checked» says only that the researchers investigated.  
  Proposed fix: [¿Alguien hace trampa con las reglas de Bitcoin para ganar más? Lo investigamos]
- **F8** (critical, segment 55): «Los mineros, en conjunto» can refer to miners as an aggregate rather than to miners acting together. The finding concerns joint action.  
  Proposed fix: En 235 períodos de dos semanas desde 2009, no encontramos señales de que una acción conjunta de los mineros facilitara la minería del período siguiente: los bloques no llegaron a un ritmo apreciablemente más lento y los tiempos registrados apenas se alteraron.

## Could not verify

- Whether the translated study titles and the repeated heading «Lo que no muestra» match the text on the linked Spanish study pages.
- Whether the localized tooltip text in segments 13–15 replaces the English title attributes shown in segment 12 on the rendered page.
