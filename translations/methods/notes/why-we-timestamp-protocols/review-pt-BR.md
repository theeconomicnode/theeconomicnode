# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `fa5de56eb3f90da2510b0ba2a1eec77a761c711f65693a91f3b17b8fe45fdf07`; translation sha256 `9810940901dc9c080942b558b213f7dca3ab030fdf77c2ecd815da2f0ab8591e`; 4993 tokens in, 4418 out; about $0.05.

## Verdict

Somente após as correções abaixo. A formulação sobre a verificação do carimbo de tempo deve preservar o próprio bloco como limite da prova, sem introduzir um momento de registro distinto.

## Findings

- **F1** (minor, segment 2): “São escritos” pode se referir apenas à redação dos testes; “are written down” diz que eles ficam registrados por escrito.  
  Proposed fix: “são registrados por escrito e carimbados no Bitcoin”
- **F2** (minor, segment 7): “Não conta como estudo” pode ser lido como um juízo sobre o que constitui um estudo; “is not counted as a study” especifica como a nota é contabilizada.  
  Proposed fix: “e não é contabilizada como estudo.”
- **F3** (minor, segment 9): “Parecer o mais forte possível” sugere maximizar a força aparente do padrão em termos absolutos. “Look strongest” compara o efeito das escolhas de janela, limiar ou grupo.  
  Proposed fix: “escolher a janela, o limiar ou o grupo de comparação que, entre as opções consideradas, faz um padrão parecer mais forte.”
- **F4** (major, segment 10): “Regras de aprovação ou reprovação” pode sugerir a aprovação formal do estudo. “Pass/fail rules” são os critérios para determinar se o resultado passa ou não nos testes.  
  Proposed fix: “fixar as hipóteses, as definições, os testes e os critérios para determinar se o resultado passa ou não nos testes antes que os dados de confirmação sejam examinados.”
- **F5** (critical, segment 23): “Quando aquele bloco foi registrado” introduz um evento de registro como limite temporal. “No later than that block” usa o próprio bloco como limite, sem afirmar que se verifica o momento em que ele foi registrado.  
  Proposed fix: <b>Verificação.</b> Qualquer pessoa que tenha o protocolo e sua prova pode verificar, com base nos cabeçalhos de bloco do Bitcoin, que, no mais tardar na altura daquele bloco, o arquivo já existia. Não é preciso confiar em nós nem nos servidores de calendário.
- **F6** (minor, segment 27): “Alterações feitas sem aviso” pode significar alterações comunicadas depois, mas não anunciadas de antemão. “Silent changes” são alterações não comunicadas.  
  Proposed fix: “Também torna visíveis as alterações não comunicadas:”
- **F7** (minor, segment 31): “Mal planejado” pode remeter ao planejamento da aplicação do teste. “Badly designed” se refere à concepção do próprio teste.  
  Proposed fix: “Um teste mal elaborado, mesmo fixado com antecedência, continua mal elaborado.”
- **F8** (minor, segment 33): “Uma definição que não pode ser calculada como está escrita” soa como se a própria definição fosse o objeto do cálculo. O exemplo trata de uma definição cuja formulação não permite calcular o que ela define.  
  Proposed fix: “por exemplo, uma definição que, tal como está formulada, não permite calcular o que ela define.”

## Could not verify

- No segmento 9, não é possível determinar se “output size” significa o valor da saída ou seu tamanho em bytes. “Tamanho de saída” não resolve essa ambiguidade.
- Os dois comandos mencionados nos segmentos 24 e 25 não aparecem no material fornecido; não foi possível verificar se o código foi preservado.
