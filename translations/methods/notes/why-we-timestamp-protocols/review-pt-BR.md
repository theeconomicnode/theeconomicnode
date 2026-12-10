# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `fa5de56eb3f90da2510b0ba2a1eec77a761c711f65693a91f3b17b8fe45fdf07`; translation sha256 `5c85c8cfcf1375de7fbef059cf10f41c6fcf3b3c5ac5b0b557d2129ccb1068f8`; 5004 tokens in, 4104 out; about $0.05.

## Verdict

Sim, mas somente após as correções abaixo. Os ajustes preservam a distinção entre o registro prévio dos testes e as regras de decisão, além de precisar o limite temporal da prova.

## Findings

- **F1** (minor, segment 2): “São escritos” indica que os testes são redigidos, mas não explicita que ficam registrados por escrito, como em “are written down”.  
  Proposed fix: são registrados por escrito e carimbados no Bitcoin
- **F2** (major, segment 10): “Os critérios para determinar se o resultado passa ou não nos testes” restringe as “pass/fail rules” ao desempenho de um resultado nos testes. O inglês não especifica a que se aplicam as regras de decisão.  
  Proposed fix: fixar as hipóteses, as definições, os testes e as regras de aprovação ou reprovação antes que os dados de confirmação sejam examinados
- **F3** (minor, segment 15): “A correção por realizar vários testes ao mesmo tempo” soa como uma correção do ato de realizar os testes. O inglês se refere ao ajuste estatístico pela multiplicidade de testes.  
  Proposed fix: os testes, os limiares e a correção para testes múltiplos;
- **F4** (minor, segment 17): “Tudo o que se vê nela” remete à exploração inicial, enquanto “anything seen there” remete aos dados separados usados nessa exploração.  
  Proposed fix: A exploração inicial é feita com dados separados, e tudo o que se observa nesses dados é tratado como observação candidata, não como achado.
- **F5** (major, segment 23): “No mais tardar na altura daquele bloco” pode ser lido como referência à altura de bloco, isto é, à posição na cadeia. O inglês usa o bloco específico como limite temporal para a existência do arquivo.  
  Proposed fix: Qualquer pessoa que tenha o protocolo e sua prova pode verificar, com base nos cabeçalhos de bloco do Bitcoin, que o arquivo já existia quando aquele bloco foi adicionado à blockchain.
- **F6** (minor, segment 43): “Responsável pela publicação” pode designar quem cuidou da edição ou da postagem, enquanto “Publisher” identifica quem publica a nota.  
  Proposed fix: Publicado por

## Could not verify

- Os dois comandos do OpenTimestamps mencionados nos segmentos 24 e 25 não foram fornecidos; não foi possível conferir se o código foi mantido nem se a descrição corresponde à ordem dos comandos.
- No segmento 9, o contexto não permite determinar se “output size” se refere ao valor da saída ou ao seu tamanho em bytes. “Tamanho de saída” não resolve essa ambiguidade.
