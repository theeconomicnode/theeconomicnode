# Translation review: /pt/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `611a82444cfea76230e13617f070bbbca30cdf832fdd2eeea088d4ad95d512e1`; 6282 tokens in, 2745 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to clarify how rounding is counted, what the 2.0% figure measures, and how readers can reuse the data.

## Findings

- **F1** (major, segment 18): “Na sua maior unidade redonda” does not clearly identify which column gets the count: the one for the largest unit of which the output amount is a multiple.  
  Proposed fix: As colunas <code>btc_round_*</code> são mutuamente exclusivas: cada saída é contada uma única vez, na coluna da maior unidade de arredondamento da qual seu valor é múltiplo.
- **F2** (critical, segment 19): “É corrigido pelo acaso” makes chance sound like the agent of the correction. The calculation removes the contribution expected by chance.  
  Proposed fix: No arredondamento em dólares, desconta-se o efeito do acaso: a proporção líquida é <code>(usd_near − usd_bg / 2) / n</code>, porque alguns valores ficam perto de um valor redondo em dólares por acaso.
- **F3** (critical, segment 22): “2,0% eram redondas em 10.000 sats” can be read as referring to outputs worth exactly 10.000 sats or to amounts that were rounded. As segment 18 defines it, the figure counts amounts that are multiples of 10.000 sats.  
  Proposed fix: e 2,0% tinham valores múltiplos de 10.000 sats.
- **F4** (major, segment 29): “Se você prefere um caderno” reads as a reference to a paper notebook rather than to an interactive computing notebook.  
  Proposed fix: Se você prefere trabalhar em um notebook interativo, a reprodução completa do estudo também está publicada como notebook <a href="https://jupyter.org/">Jupyter</a>, com link no README do conjunto de dados.
- **F5** (major, segment 29): “Importações de uma linha para planilhas” can suggest that only one row of data is imported. The English says the import itself can be expressed in one line.  
  Proposed fix: O README também traz comandos de uma linha para importar os dados em planilhas.
- **F6** (major, segment 33): “A regra para o ano em que” reads as a rule that applies in that year, rather than as a decision rule for identifying the first year in which dollars lead.  
  Proposed fix: As regras de decisão do próprio estudo, como a regra para identificar o primeiro ano em que os dólares passam à frente, estão no protocolo do estudo.
- **F7** (critical, segment 34): “A partir dele” points back to “estudo” in Portuguese. The limitation applies to anything built from the data, even if the reader is not reproducing the study.  
  Proposed fix: Cada limitação da seção "O que não mostra" do estudo se aplica a tudo o que você construir a partir desses dados.

## Could not verify

- Whether “O que não mostra” matches the heading used in the Portuguese version of the linked study; that version was not provided.
