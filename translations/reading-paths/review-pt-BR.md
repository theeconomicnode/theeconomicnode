# Translation review: /pt/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d3bbd7adcf1a5e49bd29c8f91ff82651d8b8dd20e267476d78ab7b27d3bc58ca`; 8877 tokens in, 4239 out; about $0.03.

## Verdict

Only after the fixes below. The translation drops part of the comparison used in the rounding finding, gives a direction where two summaries report only the size of a change, and makes several limitations and scope distinctions less clear.

## Findings

- **F1** (major, segment 2): “O que cada um achou e seus limites” replaces the explicit distinction between what each study found and what it does not show with a generic reference to its limitations. “Achou” can also be read as an opinion.  
  Proposed fix: Cada roteiro traz uma lista breve de estudos nossos pertinentes à pergunta, com o que cada estudo constatou e o que ele não mostra.
- **F2** (major, segment 10): “Usuários de pequeno porte” suggests small businesses or organizations rather than users whose Bitcoin activity is on a small scale.  
  Proposed fix: <a href="#fees">As taxas são justas para quem usa bitcoin em pequena escala?</a>
- **F3** (critical, segment 26): “Nas principais unidades do bitcoin” drops “round” as a qualifier of the units themselves. The English comparison is with bitcoin’s main round units, not its main units generally.  
  Proposed fix: Os valores pequenos registrados na rede do Bitcoin agora são mais frequentemente redondos em dólares do que nas principais unidades redondas do bitcoin, principalmente porque os valores redondos em bitcoin se tornaram muito mais raros.
- **F4** (critical, segment 32): “Nas principais unidades do bitcoin” again omits “round” from the units used in the comparison.  
  Proposed fix: Os valores pequenos registrados na rede do Bitcoin agora são mais frequentemente redondos em dólares do que nas principais unidades redondas do bitcoin, principalmente porque os valores redondos em bitcoin se tornaram muito mais raros.
- **F5** (major, segment 36): “Usuários de pequeno porte” again suggests the size of a business or organization rather than the scale of Bitcoin use.  
  Proposed fix: As taxas são justas para quem usa bitcoin em pequena escala?
- **F6** (major, segment 37): “Remetentes de pequeno porte” suggests the size of the sender as an organization, rather than the scale at which they send bitcoin.  
  Proposed fix: Esse lance custa mais do que deveria a quem envia bitcoin em pequena escala?
- **F7** (critical, segment 39): “O maior aumento ocorreu” adds a direction to “moved most.” The English gives a direction for the typical fee rate but describes the cheapest transactions here by the magnitude of the change.  
  Proposed fix: De 2016 a 2024, quando os blocos chegavam 10% mais devagar, a taxa típica por unidade de tamanho foi cerca de 36% maior, e as taxas por unidade de tamanho das transações mais baratas foram as que mais variaram.
- **F8** (major, segment 41): “Retêm espaço nos blocos” can be read as reserving space for later use. The limitation concerns pools deliberately leaving block space unused.  
  Proposed fix: <b>O que não mostra:</b> Não pode mostrar que os pools nunca deixam deliberadamente parte do espaço dos blocos sem uso e, se um único pool o fizesse, isso não apareceria necessariamente nesses totais.
- **F9** (major, segment 48): “Quem as força ao limite” describes pushing rules to their limit, which can mean using them as written. “Bending them” asks whether miners bend or circumvent the rules when rewarded for doing so.  
  Proposed fix: Quando as regras recompensam quem as contorna, os mineradores fazem isso?
- **F10** (major, segment 49): In “cedam a ele,” “ele” refers to the difficulty reset. “Act on it” refers to acting on the temptation, not giving in to the reset itself.  
  Proposed fix: [O reajuste de dificuldade do Bitcoin é uma tentação para os mineradores. Nenhum sinal de que cedam à tentação]
- **F11** (critical, segment 51): “Que ocorre a cada duas semanas” can be read as a fixed calendar schedule. The English describes the reset by its two-week cycle without asserting that it occurs on an exact two-week schedule.  
  Proposed fix: <b>Por que está neste roteiro:</b> Testa se os mineradores agiram em conjunto para manipular o reajuste de dificuldade do ciclo de duas semanas.
- **F12** (critical, segment 54): “O maior aumento ocorreu” again turns “moved most” into a directional claim about the cheapest transactions.  
  Proposed fix: De 2016 a 2024, quando os blocos chegavam 10% mais devagar, a taxa típica por unidade de tamanho foi cerca de 36% maior, e as taxas por unidade de tamanho das transações mais baratas foram as que mais variaram.
- **F13** (major, segment 56): “Retêm espaço nos blocos” again risks confusing deliberately unused space with space reserved for later use.  
  Proposed fix: <b>O que não mostra:</b> Não pode mostrar que os pools nunca deixam deliberadamente parte do espaço dos blocos sem uso e, se um único pool o fizesse, isso não apareceria necessariamente nesses totais.

## Could not verify

- The English does not define whether “small users” and “small senders” are classified by individual transfer amounts or by overall activity. The suggested wording leaves that distinction open.
