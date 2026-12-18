# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b9a0f2eca360cffc8bfa9bc12cec9f37036b848b9bc26df5e45ac06b0c78ce4b`; 37163 tokens in, 7330 out; about $0.07.

## Verdict

Publicar como tradução identificada somente após as correções abaixo e a confirmação do sentido da mudança metodológica no segmento 193.

## Findings

- **F1** (major, segment 1): O título omite «de bitcoin» em «Moedas pequenas», de modo que a primeira afirmação, lida isoladamente, não identifica quais moedas foram estudadas.  
  Proposed fix: Moedas pequenas de bitcoin se movem mais; o bitcoin como um todo, menos
- **F2** (critical, segment 2): «São gastas mais» não distingue maior frequência de maior volume gasto. «Quanto é só idade» também não deixa claro que a questão em aberto é a parcela da desaceleração atribuível a moedas mais velhas.  
  Proposed fix: Moedas pequenas de bitcoin (abaixo de 0,01 BTC) são gastas com mais frequência do que eram gastas as moedas da mesma idade em 2013–16. O bitcoin como um todo é gasto menos; ainda não se sabe quanto dessa redução se deve apenas ao envelhecimento das moedas.
- **F3** (critical, segment 193): «Passar de datar as saídas pelo início [...] para contar exatamente» faz a correção exata produzir a mudança de 0,74 para 0,54. A construção inglesa «Dating outputs at the start [...] instead of exactly [...] moved» atribui essa mudança ao uso da aproximação. A tradução segue a sequência descrita em outros segmentos, mas inverte a relação expressa neste. A correção abaixo segue o inglês local; é preciso confirmar a direção antes de publicar.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">I1</a> · Interpretação · <b>Sustentado</b></span><br>Datar as saídas pelo início de sua faixa de 1.000 blocos, em vez de identificar com exatidão quais existiam no início de cada trimestre, alterou a parcela da queda atribuível ao envelhecimento de 0,74 (sustentada) para 0,54 (em aberto): a leitura econômica do resultado em valor depende dessa escolha de medição.
- **F4** (major, segment 246): «Varredura exata dos inícios de trimestre» dá a entender que a varredura examinou os limites dos trimestres, em vez de refazer a varredura com as faixas divididas nesses limites.  
  Proposed fix: Nova varredura com cortes exatos no início de cada trimestre; o mesmo código congelado executado novamente sobre os dados corrigidos (uma correção dos dados de entrada, não uma mudança no protocolo, nas hipóteses, nos limiares ou nos períodos de teste)
- **F5** (major, segment 254): «Da varredura exata dos inícios de trimestre» identifica os inícios dos trimestres como objeto da varredura, em vez de dizer que ela usou esses limites como pontos de corte.  
  Proposed fix: da varredura com cortes exatos no início de cada trimestre
- **F6** (major, segment 255): «O script do teste congelado» atribui o congelamento ao teste, deixando de informar que o próprio script foi congelado.  
  Proposed fix: o script congelado do teste
- **F7** (major, segment 305): «Cada fonte lida agora também diz» pode levar o leitor a atribuir a comparação aos autores das fontes citadas. O registro descreve uma mudança na apresentação dessas fontes no próprio estudo.  
  Proposed fix: O texto sobre cada fonte lida agora também explica como o resultado deste estudo se relaciona com ela (verificação de publicação 29, mostrada no índice de pesquisa).

## Could not verify

- Nos segmentos 38, 178 e 189, a tradução explicita que a referência é o maior resíduo das duas outras classes, conforme a regra do segmento 204. O inglês abreviado, sobretudo «the larger of the two other size classes» no 189, também permite ler a referência como a classe de moedas de maior valor.
- No segmento 100, «more than all the bitcoin ever created» não explicita a data de referência da comparação. A tradução adota «até então»; os segmentos 178 e 228 esclarecem que o excedente se refere aos totais publicados.
- No segmento 139, «do fee conditions change when they move?» pode perguntar se as condições de taxas alteram o momento da movimentação ou se mudam quando as moedas se movem. A tradução adota a segunda leitura.
- O original identifica a página como versão 2.2 no segmento 3 e como versão 2.3 no 225. Também associa o bloco 979.718 a 9 de dezembro no segmento 181 e a 11 de dezembro no 215. A tradução reproduz essas divergências; o material não permite confirmar quais valores devem prevalecer.
