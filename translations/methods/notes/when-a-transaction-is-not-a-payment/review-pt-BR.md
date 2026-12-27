# Translation review: /pt/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `df2afb08883bef370505166f0017bcec167b2d09a1e7834102376dd0e6d1c3e4`; 15588 tokens in, 5660 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to restore the public nature of Bitcoin’s record, make the first uses of key terms understandable, and preserve the distinction between what the record shows and what the authors infer.

## Findings

- **F1** (major, segment 2): “Registro do Bitcoin” omits “public.” In this standalone description, “moedas próprias” can also read as currencies the sender owns rather than separate pieces of bitcoin.  
  Proposed fix: Por que os valores no registro público do Bitcoin não são pagamentos: uma transação pode pagar muitas pessoas, devolver dinheiro a quem o enviou ou apenas mover suas próprias moedas de bitcoin (porções separadas de bitcoin).
- **F2** (major, segment 6): “Em uma única peça” sounds like a physical object. The example is about one separate portion of bitcoin worth US$ 100, not a physical coin.  
  Proposed fix: <b>Por exemplo:</b> você tem uma única porção de bitcoin no valor de US$ 100 e paga US$ 30 a uma loja. O registro mostra duas quantias novas: US$ 30 para a loja e cerca de US$ 70 de volta para você. Nada no registro diz qual das duas foi o pagamento.
- **F3** (major, segment 10): “A cadeia” is introduced without a gloss connecting it to the Bitcoin record discussed in the preceding text.  
  Proposed fix: O que a cadeia (o registro público do Bitcoin) realmente registra
- **F4** (major, segment 11): “Gasta” is not glossed on first use, so a reader can mistake moving bitcoin for making a payment—the distinction the note is explaining.  
  Proposed fix: Uma transação de Bitcoin gasta saídas anteriores (suas entradas) e cria novas. Aqui, gastar significa mover bitcoin, não necessariamente fazer um pagamento.
- **F5** (major, segment 13): “Uma saída não gasta” replaces the defined term “coin” with a technical expression. “Sats” also appears for the first time without explaining the unit.  
  Proposed fix: Para pagar 30.000 sats (cada sat equivale a um cem milionésimo de um bitcoin) a partir de uma moeda de 100.000 sats, uma carteira cria duas saídas: 30.000 para o destinatário e o restante, menos a taxa, de volta para si mesma.
- **F6** (major, segment 15): “Muitas saídas não gastas de baixo valor” again replaces “coins” with a technical expression, obscuring the connection to the separate pieces of bitcoin already introduced.  
  Proposed fix: Uma carteira com muitas moedas de bitcoin de baixo valor pode juntá-las em uma única saída de valor maior, normalmente quando as taxas estão baixas.
- **F7** (critical, segment 16): “Aparece na cadeia exatamente como” adds an intensifier to a claim about appearances. The English says that a self-transfer looks like a payment on the record, not that the records are exactly identical.  
  Proposed fix: <b>Autotransferências.</b> Na cadeia, mover moedas entre as próprias carteiras, para armazenamento a frio ou entre contas de um serviço tem a mesma aparência que pagar a um desconhecido.
- **F8** (major, segment 17): “Pela Lightning” leaves the name unexplained on first use, so a newcomer cannot tell what kind of payment the example describes.  
  Proposed fix: E alguns pagamentos nem estão na cadeia: pagamentos pela Lightning (uma rede de pagamentos fora da cadeia do Bitcoin) ou dentro de contas custodiais só são visíveis pelas transações que os financiam ou liquidam.
- **F9** (major, segment 19): “Transação coinbase” is not glossed. Readers may mistake it for a transaction involving the Coinbase exchange and misunderstand which outputs the study excludes.  
  Proposed fix: 1.000 sats ou mais, que não seja uma saída destinada a registrar dados nem esteja em uma transação coinbase (a transação que atribui a recompensa pela mineração do bloco)
- **F10** (critical, segment 26): “Pode significar que mais pessoas estão escolhendo” weakens the hypothetical framing of “could mean” and makes the first explanation sound like behavior occurring now. The English offers two possible explanations without establishing either.  
  Proposed fix: Um aumento nas "saídas com valor redondo em dólares" poderia significar que mais pessoas escolheram valores em dólares ou simplesmente que houve mais saques em lote de valores em dólares.
- **F11** (major, segment 28): “O formato restringe a variedade de operações em cada grupo” can imply that a transaction’s structure limits which operations can occur. The English describes what grouping by structure does to the mix, not a rule that bars certain operations.  
  Proposed fix: Agrupar as transações por formato reduz a mistura de operações diferentes, mas não identifica a finalidade de cada transação.

## Could not verify

- Whether “O que não mostra” in segment 36 exactly matches the heading used in the Portuguese studies.
- The numerical table rows and the script referred to in segments 39–40 were not included.
