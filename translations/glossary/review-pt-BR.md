# Translation review: /pt/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `fa1504103cf76749b4ac5f440939bddcb0330a97d3d893615dedcdb7f2b7c8a4`; 22691 tokens in, 5191 out; about $0.05.

## Verdict

Only after the fixes below. Restore the three inline formulas verbatim and clarify the disclosure about older protocols and the choice of percentile in the fee-rate definition.

## Findings

- **F1** (major, segment 89): The translation changes «100,000,000» and «10,000» inside inline code. The formula must be kept verbatim, even though the surrounding prose uses Brazilian number formatting.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F2** (major, segment 188): The translation changes the modulus from «1,000 sats» to «1.000 sats» inside inline code, where the original notation must be preserved.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F3** (major, segment 202): The translation changes the modulus from «10,000 sats» to «10.000 sats» inside inline code, where the original notation must be preserved.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F4** (major, segment 265): «Os declaram o limite depois do fato, e dizem isso» obscures the disclosure: some older protocols state the threshold after the test and explicitly say that they did so.  
  Proposed fix: Alguns protocolos mais antigos declaram esse limite depois do teste e deixam isso explícito.
- **F5** (major, segment 314): «E as da décima parte mais cara» changes the English «or» to «and», making the three groups sound like a joint input rather than alternatives for the selected percentile.  
  Proposed fix: Quanto as transações da décima parte mais barata, as do meio da distribuição ou as da décima parte mais cara pagaram por espaço em um bloco, em um período de duas semanas.

## Could not verify

- Whether the separately supplied Portuguese accessibility labels are applied in the rendered page.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.09.

Only after the fixes below. The supplied segments include a definition that misstates which amounts count and five translated titles that omit the study period and obscure what narrowed.

- **F6** (major, segment 28): “O gasto” can be read as money spent on purchases, and “mais moedas antigas não pareçam menos gasto” obscures the distinction between having more old coins and coins being spent less often.  
  Proposed fix: Uma forma justa de comparar, de um ano para outro, com que frequência as moedas de bitcoin foram gastas (movimentadas, não necessariamente em pagamentos). Mantém constantes as proporções de moedas mais antigas e mais novas, para que um número maior de moedas antigas não dê a impressão de que as moedas foram gastas com menos frequência.
- **F7** (critical, segment 90): “Ao longo desses anos” omits the explicit 2014–25 period and depends on surrounding text. “Moedas grandes” does not identify bitcoin, and “mas menos recentemente” can mean the coins were spent less recently rather than that the gap narrowed.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
- **F8** (major, segment 96): “Uma quantidade única” can imply that the numerical amount is unique. The English defines one separately recorded amount, not an amount that cannot occur in another output.  
  Proposed fix: Uma quantia de bitcoin que uma transação cria como unidade separada.
- **F9** (critical, segment 130): “Ao longo desses anos” omits the explicit 2014–25 period and depends on surrounding text. “Moedas grandes” does not identify bitcoin, and “mas menos recentemente” can mean the coins were spent less recently rather than that the gap narrowed.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
- **F10** (major, segment 189): “O horário do último bloco” can be read as the actual time the block was added. The English specifies the time recorded on the block.  
  Proposed fix: Quanto tempo depois do esperado ficou o horário registrado no último bloco de um período de duas semanas.
- **F11** (critical, segment 212): “Ao longo desses anos” omits the explicit 2014–25 period and depends on surrounding text. “Moedas grandes” does not identify bitcoin, and “mas menos recentemente” can mean the coins were spent less recently rather than that the gap narrowed.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
- **F12** (critical, segment 245): “Com valor redondo de 10.000 sats” describes an amount of 10.000 sats, not any exact multiple of 10.000 sats, and therefore conflicts with the examples.  
  Proposed fix: A proporção de moedas cujo valor é um múltiplo exato de 10.000 sats, como 50.000 ou 120.000 sats. Um sat é um cem milionésimo de bitcoin.
- **F13** (critical, segment 302): “Ao longo desses anos” omits the explicit 2014–25 period and depends on surrounding text. “Moedas grandes” does not identify bitcoin, and “mas menos recentemente” can mean the coins were spent less recently rather than that the gap narrowed.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
- **F14** (major, segment 334): “Moedas grandes pesam mais” can be read as physical size and weight. The point is that coins containing more bitcoin count for more in this calculation.  
  Proposed fix: Moedas com valores maiores em bitcoin têm mais peso no cálculo do que as de valores menores.
- **F15** (major, segment 376): “Gastou dez vezes o que contém” makes the size group sound like an agent that spent bitcoin. The example compares the amount spent from that group during the year with the amount of bitcoin in the group.  
  Proposed fix: A quantidade de bitcoin gasta em um ano a partir das moedas de uma faixa de tamanho, dividida pela quantidade de bitcoin contida nessa faixa. Um resultado de 10 significa que a quantidade gasta foi dez vezes a quantidade contida na faixa.
- **F16** (critical, segment 384): “Ao longo desses anos” omits the explicit 2014–25 period and depends on surrounding text. “Moedas grandes” does not identify bitcoin, and “mas menos recentemente” can mean the coins were spent less recently rather than that the gap narrowed.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
