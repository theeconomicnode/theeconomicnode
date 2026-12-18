# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5a3c000c0c4f9a793fa72ee2e3682c7a56eecdf4fa6ece8a64141fb7ed7b1b5b`; 26556 tokens in, 8190 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to restore the scope of the summary and clarify what was measured, how block supply was calculated, and how the concentration scenarios assigned blocks.

## Findings

- **F1** (critical, segment 2): “Ocupação e concentração” omits what the two unresolved questions concern: block fullness and mining-pool concentration. The description also drops “Bitcoin,” and “mais na faixa barata” can suggest where the changes occurred rather than where they were largest.  
  Proposed fix: Entre 2016 e 2024, as taxas por byte do Bitcoin subiram quando os blocos chegaram mais devagar e caíram quando chegaram mais rápido, com as maiores variações na ponta barata do mercado. Ocupação dos blocos e concentração dos pools de mineração: em aberto.
- **F2** (major, segment 8): “As transações mais baratas foram as que mais variaram” leaves unclear what varied. The finding is about the fee rates of those transactions, not their number or size.  
  Proposed fix: <b>De 2016 a 2024, quando os blocos vieram 10% mais devagar, a taxa por byte típica ficou cerca de 36% mais alta, e as taxas por byte das transações mais baratas foram as que mais variaram.</b>
- **F3** (major, segment 96): “Separá-las” points back to “outras coisas” in the preceding segment, making it sound as though the evidence would distinguish only the alternative explanations from one another, rather than also distinguishing them from ordinary scarcity.  
  Proposed fix: Distinguir essas explicações exigiria dois tipos de evidência:
- **F4** (critical, segment 135): “Duração entre carimbos de tempo em dias” does not make clear that the denominator is the full difficulty period’s timestamp span, not the time between adjacent block timestamps.  
  Proposed fix: oferta = 2.015 intervalos ÷ tempo total decorrido no período, em dias, segundo os carimbos de tempo dos blocos (blocos por dia)
- **F5** (major, segment 173): “Ocupação com 3.990.000 WU” can be read as referring to blocks weighing exactly that amount. The number is the alternative threshold for classifying a block as full.  
  Proposed fix: <b>Ocupação com limiar de 3.990.000 WU para definir um bloco cheio:</b>
- **F6** (major, segment 182): “Cada bloco sem tag ou sem correspondência é um minerador separado” and “todos eles são um único minerador” state identities rather than describing how the blocks are assigned for the two concentration calculations.  
  Proposed fix: Limite inferior: cada bloco sem tag ou sem correspondência é atribuído a um minerador distinto; limite superior: todos esses blocos são atribuídos a um único minerador à parte.
- **F7** (major, segment 183): In “o peso de bloco usado por dia como medida de oferta,” “usado” can attach to “como medida de oferta.” That obscures which measure was excluded: the block weight actually used each day, rather than the weight available.  
  Proposed fix: <b>Excluído da interpretação:</b> o peso efetivamente ocupado nos blocos por dia como medida de oferta (por depender da demanda, não é informativo como medida de oferta), registrado na exploração.

## Could not verify

- The English in segment 87 does not explicitly give the units for the range “roughly −1 to +1.”
- The rendered charts and linked materials were not supplied, so only their supplied text and link markup could be checked.
