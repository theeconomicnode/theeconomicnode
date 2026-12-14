# Translation review: /pt/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `fc8cdde046f1abc2007b592197fdb80ad6cce4b6194a267fcab5cfaa05e46b19`; 6441 tokens in, 4142 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between what the node cannot observe and what it merely does not observe, identify proxies as a distinct kind of evidence, and restore the original titles of cited pages.

## Findings

- **F1** (major, segment 1): “Os registros do Bitcoin” drops “own,” obscuring the title’s distinction between Bitcoin’s own records and evidence from outside sources.  
  Proposed fix: O que os próprios registros do Bitcoin podem e não podem nos dizer
- **F2** (critical, segment 2): “O que ele nunca observa” says what the node never observes, not what it can never observe. The English states a limit on what the node is capable of observing.  
  Proposed fix: o que ele nunca poderá observar
- **F3** (major, segment 2): “Cada caso” replaces “each kind of evidence,” making the sentence sound as though the studies label cases rather than types of evidence.  
  Proposed fix: e como nossos estudos rotulam cada tipo de evidência.
- **F4** (major, segment 14): The citation gives only “Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu.” The glossary requires the original English title followed by the translation in square brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu]</a>
- **F5** (major, segment 20): “Lotes” names batches but does not convey “batching,” the practice of grouping payments into a single transaction.  
  Proposed fix: Troco, agrupamento de pagamentos em uma única transação, consolidação e transferências entre as próprias carteiras criam saídas que não pagam ninguém
- **F6** (major, segment 20): The linked citation gives only “quando uma transação não é um pagamento,” omitting the original English title required by the glossary.  
  Proposed fix: <a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment [quando uma transação não é um pagamento]</a>
- **F7** (major, segment 23): “Aproximação” can mean a rough measurement. The label “proxy” instead identifies an indirect measure used to infer something different from what was observed, regardless of how precisely the measure itself was recorded.  
  Proposed fix: Quando um estudo usa uma medida desse tipo, ela é rotulada como <b>proxy</b>: uma medida indireta usada para inferir um comportamento econômico, mantida separada do que foi observado diretamente.
- **F8** (major, segment 25): The citation gives only “Alguém define preços em bitcoin?”, omitting the original English title required by the glossary.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [Alguém define preços em bitcoin?]</a>
- **F9** (major, segment 26): “Aproximação” suggests that this evidence category is defined by imprecision. “Proxy” identifies an indirect measure, and the label needs to match the definition in segment 23.  
  Proposed fix: Nossos estudos rotulam cada afirmação relevante pelo que a sustenta: <b>dados do nó</b>, uma <b>proxy</b> ou um <b>conjunto de dados externo</b> (<a href="/methods/">como funcionam nossos métodos</a>). O artigo nunca apresenta uma proxy ou um resultado externo como algo observado diretamente.

## Could not verify

- Segment 35: “the machine it runs on” could refer to the machine running the full node or the machine running the data extraction. “A máquina em que ela roda” selects the data extraction, but the English does not resolve the reference.
