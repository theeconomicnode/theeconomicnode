# Translation review: /pt/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5f2f20d54102109aaa202474b0e6c5b363674d96afc4f29d73d8a608a90ea666`; 14034 tokens in, 7001 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to clarify several measured comparisons, distinguish movements on the blockchain from payments, and make several questions understandable on their own.

## Findings

- **F1** (major, segment 2): “Respondida só com os nossos testes” obscures that the published tests are the sole basis for the answers, and “o que o estudo achou” can read as the study's opinion rather than its findings.  
  Proposed fix: Perguntas simples sobre o Bitcoin como dinheiro. Cada resposta se baseia apenas em nossos testes publicados e explica o que o estudo encontrou e o que não estabelece.
- **F2** (major, segment 5): “Respondemos só com os nossos próprios testes publicados da blockchain” makes the basis of the answers unclear. “O que o estudo achou” can be read as an opinion rather than a finding.  
  Proposed fix: Respondemos com base apenas em nossos próprios testes publicados, feitos com dados da blockchain do Bitcoin. Cada resposta explica o que o estudo encontrou, o que não estabelece e como interpretá-lo.
- **F3** (critical, segment 9): “Grandes passos de bitcoin” and “passos pequenos” obscure the rounding increments being compared. The bare “$100” also leaves the dollar denomination implicit for Brazilian readers.  
  Proposed fix: A blockchain não permite saber em que moeda os preços são definidos. Há apenas um indício fraco: em 2025, entre os valores em bitcoin equivalentes a menos de US$ 100, valores redondos em dólares foram mais comuns do que múltiplos de incrementos grandes de bitcoin, mas não mais comuns do que múltiplos de incrementos pequenos.
- **F4** (major, segment 12): At the first use of “gasto,” the required gloss is missing. A reader may take it to mean paid out rather than moved on the blockchain.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">O bitcoin é menos gasto (isto é, movimentado na blockchain, não necessariamente em um pagamento) do que antes?</a>
- **F5** (critical, segment 13): “Um pouco mais vezes” can mean a larger count rather than a slightly higher frequency. At first use, the bare “moedas pequenas” also fails to identify the units as separate pieces of bitcoin.  
  Proposed fix: Mais recentemente, as moedas de bitcoin de pequeno valor (cada moeda é uma porção separada de bitcoin) foram gastas com frequência um pouco maior do que as de mesma idade no período de 2013 a 2016. Mas a parcela de todo o bitcoin existente gasta a cada ano foi menor do que no período de 2016 a 2017.
- **F6** (critical, segment 17): “Moedas de 100 ou mais” leaves the unit of the threshold unstated, and “cerca de 39 vezes mais vezes” does not clearly express a frequency ratio of about 39 to 1.  
  Proposed fix: Ao longo de doze anos, o bitcoin contido em moedas de 100 bitcoin ou mais foi gasto com uma frequência cerca de 39 vezes a observada para o bitcoin contido nas menores moedas. A diferença diminuiu nos últimos tempos. As moedas grandes ainda se moveram mais rápido.
- **F7** (major, segment 20): “Quando os blocos estão lentos” can suggest that blocks are slow to process, rather than that more time passes between blocks.  
  Proposed fix: <a href="/questions/slow-blocks-fees/">As taxas do Bitcoin sobem quando os intervalos entre os blocos são maiores?</a>
- **F8** (critical, segment 29): “Depois de chegarem do que logo antes ou logo depois” can make arrival, rather than the one-hour mark, sound like the point of comparison. “Isso na maior parte desapareceu” does not clearly identify the excess as what faded.  
  Proposed fix: A blockchain não consegue mostrar se alguém esperou. De 2015 a 2018, foram gastas mais moedas de bitcoin cerca de uma hora (seis a sete blocos) depois de chegarem do que pouco antes ou pouco depois dessa marca, e grande parte desse excesso desapareceu. A contagem é de moedas, não de pessoas.
- **F9** (critical, segment 33): “Cerca de 2,7 a mais em cada 100 eram valores redondos em dólares do que os valores próximos dariam” obscures that 2.7 is the excess per 100 amounts relative to the expectation based on nearby amounts, not the total count of round amounts per 100. “$10.000” leaves the threshold currency implicit.  
  Proposed fix: De 2020 a novembro de 2026, entre os valores em bitcoin equivalentes a menos de US$ 10.000, houve cerca de 2,7 valores redondos em dólares a mais a cada 100 valores analisados do que seria esperado com base em valores próximos. Esse excesso foi bem menor para o euro, o iene, a libra ou o yuan. Isso não é uma classificação das moedas por frequência de uso.
- **F10** (major, segment 36): “Usam multisig” leaves the technical term unexplained in a standalone question and does not tell a general reader what property of the coins is being compared.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">É mais comum que moedas de bitcoin de maior valor exijam várias chaves para serem gastas?</a>
- **F11** (critical, segment 37): “Bloqueadas a várias chaves” obscures that spending requires several keys at once. “Mais de quatro vezes mais” does not clearly state that the measured frequency was more than four times the comparison frequency.  
  Proposed fix: De 2017 a 2025, a frequência com que as moedas de bitcoin de valor intermediário exigiam várias chaves ao mesmo tempo para serem gastas foi mais de quatro vezes a observada nas moedas de valor muito baixo. Um tipo mais recente de moeda de bitcoin pode ocultar essa exigência. A contagem é de moedas, não de pessoas. Isso não permite avaliar a segurança.
- **F12** (major, segment 40): In the standalone question, “do Bitcoin” qualifies only the fees; “das menores moedas” does not clearly identify the coins as separate pieces of bitcoin or say that the comparison is by value.  
  Proposed fix: <a href="/questions/small-coins-fees/">Que parcela das taxas do Bitcoin vem das moedas de bitcoin de menor valor?</a>
- **F13** (major, segment 45): “Qual é a hora mais barata” suggests a particular hour of the day, whereas the English does not specify that the answer is an hour of the day.  
  Proposed fix: <span>Quando é mais barato enviar bitcoin?</span><span class="qst qst-in-progress">Teste em andamento</span>
- **F14** (major, segment 46): “Pagam taxas do Bitcoin a mais” can mean paying additional fees rather than paying more than necessary in fees.  
  Proposed fix: <span>Por que as pessoas pagam mais do que o necessário em taxas do Bitcoin?</span><span class="qst qst-in-progress">Teste em andamento</span>
- **F15** (major, segment 47): “Uma carteira antiga de Bitcoin se move” reads as movement of the wallet itself rather than movement of bitcoin from the wallet.  
  Proposed fix: <span>Quando há movimentação de bitcoin de uma carteira antiga, isso significa que alguém está vendendo?</span><span class="qst qst-in-progress">Teste em andamento</span>
- **F16** (major, segment 48): “Depois do halving” leaves a general Brazilian reader unable to identify the event in a standalone question unless they already know the protocol term.  
  Proposed fix: <span>As taxas podem pagar pela segurança do Bitcoin depois que a recompensa em novos bitcoins por bloco for reduzida à metade?</span><span class="qst qst-planned">Planejada</span>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The frequency comparisons, the safety limitation, and the fee-model wording need to be unambiguous before publication.

- **F17** (critical, segment 17): “Cerca de 39 vezes mais vezes do que” garbles the comparison. The English gives a ratio of spending frequencies: about 39 times as often.  
  Proposed fix: Ao longo de doze anos, o bitcoin em moedas de 100 bitcoin ou mais foi gasto com cerca de 39 vezes a frequência com que foi gasto o bitcoin nas menores moedas.
- **F18** (critical, segment 37): “Mais de quatro vezes mais do que” makes the frequency ratio ambiguous. “Moedas de tamanho médio” and “moedas minúsculas” also invite a physical-size reading, although the groups are defined by the value of the coins.  
  Proposed fix: De 2017 a 2025, a frequência com que as moedas de bitcoin de valor intermediário exibiam uma trava que listava várias chaves foi mais de quatro vezes a observada nas moedas de valor muito baixo.
- **F19** (critical, segment 37): “Não mostra segurança” can read as a negative result about safety. The English says the count does not tell us how safe anything is.  
  Proposed fix: Essa contagem não indica o grau de segurança.
- **F20** (major, segment 44): In a standalone question, “atualização quântica” can sound like an upgrade that uses quantum technology, rather than one meant to protect against quantum computers. “Moedas ... caras demais” also leaves room to read this as the price of the coins rather than the cost of spending them.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">Uma atualização para resistir a ataques com computadores quânticos tornaria caro demais gastar moedas de bitcoin de baixo valor?</a>
- **F21** (critical, segment 45): “Um preço fixo de taxa” can be read as a fixed total fee. The model fixes the price per unit of block space, not what it costs to spend each coin.  
  Proposed fix: Em um modelo com preço fixo por unidade de espaço de bloco,
- **F22** (major, segment 45): “Todas minúsculas” can attach to “moedas do Bitcoin” as a whole. It describes only the nearly half of coins for which the fee exceeds the value of the individual coin.  
  Proposed fix: para quase metade das moedas de bitcoin, a assinatura que ocupa menos espaço faz com que a taxa para gastar cada moeda supere o valor que ela contém. Todas as moedas nessa situação são de valor muito baixo.
- **F23** (major, segment 56): “Uma meta de preço” does not make clear that the question is about a price target already set, rather than any price target.  
  Proposed fix: <span>O bitcoin vai atingir uma meta de preço já definida este ano?</span><span class="qst qst-out-of-scope">Não estudamos isso</span>
