# Translation review: /pt/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `1c86983c4a3700e3437df4e33316ad96fe12abab6e92a74624794086e96cf4b0`; 6216 tokens in, 4619 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to restore the decision-rule and result terminology, clarify what the tests found and how they were classified, and retain the English titles of the cited studies.

## Findings

- **F1** (major, segment 2): “Regras fixas” omits that these are rules for deciding outcomes, and “nulos publicados” leaves it unclear that null results are published.  
  Proposed fix: Como nossos estudos sobre o Bitcoin lidam com previsões que falham ou só se sustentam de forma mais restrita: regras de decisão fixas, publicação de resultados nulos e de afirmações mais restritas, e por que isso importa.
- **F2** (major, segment 14): “Cujo teste principal saiu mais restrito” can be read as saying the test itself was more restricted, rather than that it yielded a narrower result.  
  Proposed fix: Um estudo cujo teste principal produziu um resultado mais restrito diz isso nas primeiras linhas.
- **F3** (major, segment 16): The cited study title appears only as “Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu”. The glossary requires the English title followed by the translation in square brackets.  
  Proposed fix: O estudo #9, <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Moedas de maior valor em BTC circulam mais rápido, mas a diferença diminuiu],
- **F4** (major, segment 16): “Notas pequenas” followed by “moedas de tamanhos menores” invites a reading about physical size. The analogy concerns banknote denominations and coin amounts in BTC.  
  Proposed fix: Partiu de uma ideia conhecida sobre dinheiro em espécie: notas de menor valor trocam de mãos com frequência, enquanto as de maior valor ficam na gaveta. Seu primeiro teste congelado previa o mesmo para o bitcoin: moedas com valores menores em BTC seriam gastas com mais frequência do que as de valores maiores.
- **F5** (critical, segment 17): “Relatadas como não sustentadas, na direção oposta” does not clearly distinguish the classification of the two hypotheses from the observed direction of the results. It can be read as saying the hypotheses lacked support in the opposite direction.  
  Proposed fix: As duas hipóteses foram relatadas como não sustentadas: os resultados foram na direção oposta à prevista.
- **F6** (major, segment 18): After “a mistura de tipos de transação”, the pronoun in “e ela mudou ao longo do tempo” can refer to that mix. The follow-up finding is that the gap by coin size narrowed, not that the transaction mix changed.  
  Proposed fix: A diferença entre as faixas de valor em BTC persiste quando se mantém constante a composição por tipo de transação (sim, embora diminua) e essa diferença mudou ao longo do tempo (diminuiu acentuadamente desde 2023)?
- **F7** (major, segment 20): The cited study title appears only as “Alguém define preços em bitcoin?”. The glossary requires the English title followed by the translation in square brackets.  
  Proposed fix: O estudo #1, <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Alguém define preços em bitcoin?],
- **F8** (critical, segment 20): “Contra múltiplos exatos de 10.000 sats” and “Contra múltiplos de 1.000 sats” obscure that the two thresholds define what counts as round in bitcoin. “O arredondamento em dólares fica à frente” can also sound like a claim about the act of rounding rather than the observed frequency of round amounts.  
  Proposed fix: Quando o critério para um valor redondo em bitcoin é ser um múltiplo exato de 10.000 sats, os valores redondos em dólares são mais frequentes entre as saídas pequenas em 2025. Com múltiplos de 1.000 sats, uma medida de granularidade mais fina para o bitcoin, os valores redondos em bitcoin ainda são mais frequentes.
- **F9** (major, segment 25): “Até que um passe” leaves it unclear what passes, and “congelado antes de rodar” leaves it unclear what is run. The rule concerns finding a subset on which the test passes and freezing the new protocol before running the new test.  
  Proposed fix: Depois que um teste falha, não se vasculham outros anos, tamanhos ou subconjuntos até encontrar um recorte em que o teste passe. Cada nova pergunta recebe seu próprio protocolo, que é congelado antes da execução do teste e declara o que já foi observado na exploração. O novo teste é relatado como teste de acompanhamento, não como o teste original.
- **F10** (major, segment 26): “Se o teste não conseguiria detectar” is malformed in Brazilian Portuguese and makes the key condition hard to parse: the test lacked the ability to detect an effect large enough to matter.  
  Proposed fix: Se o teste não tinha capacidade de detectar um efeito grande o bastante para ser relevante, o resultado é "não foi possível determinar", e não "sem efeito"

## Could not verify

Nothing listed.
