# Translation review: /pt/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f492124a3516c7d051e5b9f8723eac7b8aa17233dc59600e17ba885c9f326ba7`; 8829 tokens in, 6764 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish fee rates from fees, make the study comparisons and limitations explicit, and clarify that the mining question is about exploiting the rules rather than breaking them.

## Findings

- **F1** (major, segment 2): “Cada roteiro lista estudos nossos sobre ela” omits that each path is a short list and makes the selection sound narrower in subject: studies can bear on the question without being directly about it.  
  Proposed fix: Cada roteiro traz uma lista breve de estudos nossos pertinentes à pergunta, com o que cada um encontrou e o que não mostra.
- **F2** (major, segment 8): In the standalone filter label “O que a cadeia mostra”, “cadeia” does not clearly identify the blockchain and is inconsistent with “blockchain” in segment 46.  
  Proposed fix: O que a blockchain mostra
- **F3** (major, segment 10): “Usuários pequenos” can be read as referring to the users' physical size or age rather than the scale of their activity.  
  Proposed fix: <a href="#fees">As taxas são justas para os usuários de pequeno porte?</a>
- **F4** (major, segment 12): “Burlar as regras” suggests evading or breaking the rules. “Game” asks whether miners can turn the rules to their advantage, including without violating them.  
  Proposed fix: <a href="#miners">Os mineradores podem se aproveitar das regras do Bitcoin?</a>
- **F5** (major, segment 13): “Contam em bitcoin ou em dólares” reads like literal counting rather than using one currency or the other to reckon amounts.  
  Proposed fix: <a href="#dollars">As pessoas fazem as contas em bitcoin ou em dólares?</a>
- **F6** (critical, segment 16): “Não vemos pessoas” says people are not observed, but does not explicitly preserve the limitation in “We can't see people”: people cannot be observed in these data.  
  Proposed fix: Só podemos observar as moedas, não as pessoas.
- **F7** (critical, segment 18): “Do que moedas da mesma idade eram antes” leaves the historical side of the comparison incomplete. The comparison is with how often same-age coins were spent in the past.  
  Proposed fix: A frequência com que se gastam moedas pequenas de bitcoin é maior do que a frequência com que se gastavam antes moedas da mesma idade
- **F8** (critical, segment 22): “Para o valor mantido” does not clearly say that spending frequency is compared relative to the amount of bitcoin held in each group. Without that reference, the result can read as a comparison of raw spending frequencies.  
  Proposed fix: Em relação à quantia de bitcoin mantida em cada grupo, o bitcoin em moedas grandes é gasto com muito mais frequência do que o bitcoin em moedas pequenas, mas a diferença diminuiu acentuadamente desde o período de 2014–19.
- **F9** (major, segment 26): “Nas principais unidades redondas do bitcoin” makes the units themselves sound round. The comparison is between amounts that are round in dollars and amounts that count as round under the main bitcoin units used for that comparison.  
  Proposed fix: Entre os valores pequenos registrados na rede do Bitcoin, hoje é mais comum encontrar valores redondos em dólares do que em bitcoin, considerando as principais unidades de referência para valores redondos em bitcoin. Isso ocorre principalmente porque os valores redondos em bitcoin se tornaram muito mais raros.
- **F10** (major, segment 29): “Contam em bitcoin ou em dólares” reads like literal counting rather than using one currency or the other to reckon amounts.  
  Proposed fix: As pessoas fazem as contas em bitcoin ou em dólares?
- **F11** (major, segment 30): “A cadeia” does not clearly name the blockchain as the source of the observations, and differs from the glossary term used in segment 46.  
  Proposed fix: Mesmo quem paga em bitcoin pode pensar em dólares. A blockchain mostra como os valores são arredondados.
- **F12** (major, segment 32): “Nas principais unidades redondas do bitcoin” makes the units themselves sound round. The comparison is between amounts that are round in dollars and amounts that count as round under the main bitcoin units used for that comparison.  
  Proposed fix: Entre os valores pequenos registrados na rede do Bitcoin, hoje é mais comum encontrar valores redondos em dólares do que em bitcoin, considerando as principais unidades de referência para valores redondos em bitcoin. Isso ocorre principalmente porque os valores redondos em bitcoin se tornaram muito mais raros.
- **F13** (major, segment 36): “Usuários pequenos” can be read as referring to the users' physical size or age rather than the scale of their activity.  
  Proposed fix: As taxas são justas para os usuários de pequeno porte?
- **F14** (major, segment 37): “Remetentes pequenos” does not clearly convey senders operating on a small scale; it sounds like a description of the senders themselves.  
  Proposed fix: Esse lance custa mais do que deveria a quem envia bitcoin em pequena escala?
- **F15** (critical, segment 39): “A taxa típica” can mean the typical total fee, but 36% refers to the fee rate. “As transações mais baratas foram as que mais se mexeram” suggests movement of the transactions rather than the largest increase in their fee rates, as clarified in segment 40.  
  Proposed fix: De 2016 a 2024, quando os blocos chegavam 10% mais devagar, a taxa típica por unidade de tamanho da transação foi cerca de 36% maior, e o maior aumento ocorreu nas transações mais baratas.
- **F16** (critical, segment 40): “As taxas subiram” does not distinguish fee rates from total fees, and “principalmente nas transações mais baratas” does not explicitly preserve the comparison that the increase was greatest for those transactions.  
  Proposed fix: <b>Por que está neste roteiro:</b> Mostra que as taxas por unidade de tamanho da transação subiram quando os blocos chegavam mais devagar do que de costume, e que o maior aumento ocorreu nas transações mais baratas.
- **F17** (critical, segment 41): “Seguram espaço” does not clearly convey deliberately leaving block space unused. “Um único pool que o fizesse não apareceria” suggests the pool itself might not appear in the totals; the limitation is that its conduct might not be detectable there.  
  Proposed fix: <b>O que não mostra:</b> O estudo não permite afirmar que os pools nunca deixam deliberadamente espaço sem uso nos blocos. Se um único pool fizesse isso, a prática não apareceria necessariamente nesses totais.
- **F18** (critical, segment 43): “Do que moedas da mesma idade eram antes” leaves the historical side of the comparison incomplete. The comparison is with how often same-age coins were spent in the past.  
  Proposed fix: A frequência com que se gastam moedas pequenas de bitcoin é maior do que a frequência com que se gastavam antes moedas da mesma idade
- **F19** (major, segment 47): “Burlar as regras” suggests evading or breaking the rules rather than exploiting how the rules work.  
  Proposed fix: Os mineradores podem se aproveitar das regras do Bitcoin?
- **F20** (major, segment 48): “Quem as contorna” suggests bypassing the rules. The question is whether miners manipulate how the rules operate when the rules themselves reward that behavior.  
  Proposed fix: Quando as próprias regras recompensam quem as manipula a seu favor, os mineradores fazem isso?
- **F21** (major, segment 49): “Reajuste da mineração” does not clearly identify the difficulty adjustment, and “ajam nisso” does not convey acting on the temptation.  
  Proposed fix: [O reajuste da dificuldade de mineração do Bitcoin é uma tentação para os mineradores. Não há sinal de que cedam a ela]
- **F22** (major, segment 50): “Os blocos não ficaram mais lentos” can be read as a claim about the blocks themselves rather than the pace at which they arrived. “Os horários registrados mal foram deslocados” is unclear about the small size of the displacement.  
  Proposed fix: Em 235 períodos de duas semanas desde 2009, não encontramos sinal de que os mineradores tenham feito isso em conjunto: o ritmo de chegada dos blocos não diminuiu de forma relevante antes dos reajustes, e houve pouquíssimo deslocamento nos horários registrados.
- **F23** (critical, segment 51): “Reajuste de dificuldade de duas semanas” can mean that the adjustment lasts two weeks rather than that it recurs every two weeks. “Contornar o reajuste” suggests avoiding it rather than manipulating it.  
  Proposed fix: <b>Por que está neste roteiro:</b> Testa se os mineradores agiram em conjunto para manipular o reajuste da dificuldade que ocorre a cada duas semanas.
- **F24** (critical, segment 54): “A taxa típica” can mean the typical total fee, but 36% refers to the fee rate. “As transações mais baratas foram as que mais se mexeram” suggests movement of the transactions rather than the largest increase in their fee rates, as clarified in segment 40.  
  Proposed fix: De 2016 a 2024, quando os blocos chegavam 10% mais devagar, a taxa típica por unidade de tamanho da transação foi cerca de 36% maior, e o maior aumento ocorreu nas transações mais baratas.
- **F25** (critical, segment 56): “Seguram espaço” does not clearly convey deliberately leaving block space unused. “Um único pool que o fizesse não apareceria” suggests the pool itself might not appear in the totals; the limitation is that its conduct might not be detectable there.  
  Proposed fix: <b>O que não mostra:</b> O estudo não permite afirmar que os pools nunca deixam deliberadamente espaço sem uso nos blocos. Se um único pool fizesse isso, a prática não apareceria necessariamente nesses totais.

## Could not verify

- The excerpts do not specify which bitcoin units qualify as the “main round units” or what criterion defines a “small user” or “small sender.”
