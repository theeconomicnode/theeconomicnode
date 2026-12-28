# Translation review: /pt/work-with-us/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-27; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d9ae26252be5838783f7af5ba6fe78bda98941ecc6738a9d091429a9e3d2d6a3`; 17622 tokens in, 7200 out; about $0.05.

## Verdict

Publicar como tradução somente após as correções abaixo. A versão atual pode ser confundida com uma página de vagas, altera os dias incluídos em uma comparação e não preserva com precisão algumas distinções sobre o que foi medido, o que é entregue e o que permanece confidencial.

## Findings

- **F1** (major, segment 1): Como título isolado, “Trabalhe conosco” é lido no Brasil como um convite para se candidatar a uma vaga. A página convida o leitor a contratar serviços.  
  Proposed fix: Contrate nossos serviços
- **F2** (major, segment 3): O cabeçalho “Trabalhe conosco” sinaliza recrutamento, não a contratação dos serviços apresentados na página.  
  Proposed fix: Contrate nossos serviços
- **F3** (major, segment 5): Na primeira ocorrência, “na cadeia (on-chain)” acrescenta o jargão em inglês sem explicar que “cadeia” é a blockchain pública do Bitcoin.  
  Proposed fix: Nós a investigamos com evidências registradas na cadeia (a blockchain pública do Bitcoin) e, quando o uso for adequado e acordado no escopo, com os seus próprios dados confidenciais.
- **F4** (major, segment 12): “Gastos” sugere despesas ou compras. Aqui, “spending” se refere à movimentação de bitcoin na cadeia, que não implica necessariamente um pagamento.  
  Proposed fix: Um estudo original sobre uma pergunta a respeito da economia do Bitcoin, como taxas, movimentação de bitcoin na cadeia, oferta ou estrutura de mercado.
- **F5** (critical, segment 26): “Dias úteis” pode excluir feriados que caem de segunda a sexta-feira. “Weekdays” inclui esses dias na comparação com os fins de semana.  
  Proposed fix: <span class="who">Empresa</span>“As taxas do Bitcoin foram mais altas de segunda a sexta-feira do que nos fins de semana nos últimos dois anos?”
- **F6** (major, segment 33): “Moedas maiores” não explicita que o tamanho é monetário, e “usar bloqueios” faz parecer que as moedas escolhem o mecanismo. A pergunta compara a frequência com que moedas de diferentes valores apresentam esse tipo de bloqueio.  
  Proposed fix: <span class="who">Empresa</span>“É mais comum que moedas de bitcoin (peças separadas de bitcoin) de maior valor tenham bloqueios com várias chaves? Como essa relação mudou?”
- **F7** (major, segment 45): “Pergunta de pesquisa encomendada” pode ser lido como se a pergunta fosse o que se encomendou. O serviço contratado é a pesquisa que responde à pergunta.  
  Proposed fix: Relatório de exemplo · um exemplo de pergunta para uma pesquisa encomendada
- **F8** (major, segment 46): “Moedas maiores de bitcoin [...] usar arranjos de chaves” não deixa claro que se comparam moedas de maior valor pela configuração de chaves que apresentam, não por alguma ação das moedas.  
  Proposed fix: <strong>“É mais provável que as moedas de bitcoin de maior valor tenham configurações de chaves mais complexas? Como essa relação vem mudando ao longo do tempo?”</strong>
- **F9** (critical, segment 47): “Posses totais” pode abranger todo o patrimônio. A limitação é mais específica: o estudo examina moedas separadamente quando são movidas, não quem as possui nem o total de bitcoin de cada proprietário.  
  Proposed fix: O estudo examina moedas individuais quando são gastas (isto é, movidas na cadeia, não necessariamente em um pagamento), não seus proprietários nem o total de bitcoin que cada um possui.
- **F10** (critical, segment 49): “Os bloqueios de várias chaves aumentaram até cerca de 1 bitcoin” pode indicar um aumento no número de bloqueios. O que aumentou foi a proporção de moedas com esse bloqueio, e cerca de 1 bitcoin é o tamanho da moeda em que essa proporção se estabilizou.  
  Proposed fix: A proporção de moedas com bloqueios de várias chaves aumentou com a quantidade de bitcoin por moeda até cerca de 1 bitcoin por moeda e depois se estabilizou.
- **F11** (critical, segment 60): “O relatório nunca cita você” pode prometer que o cliente nem sequer será mencionado. O inglês promete especificamente que o relatório não revelará seu nome.  
  Proposed fix: Ele não é publicado, seu nome nunca aparece no relatório e ninguém, inclusive você, pode mudar o que concluímos.
- **F12** (critical, segment 63): Em “se você disser publicamente que encomendou o trabalho ou o citar”, “publicamente” pode ser lido como aplicável apenas à declaração de que o trabalho foi encomendado. Isso estenderia a ressalva de confidencialidade até a uma citação privada.  
  Proposed fix: Não podemos manter sua participação em sigilo se você declarar publicamente que encomendou o trabalho ou se citar o trabalho em público.
- **F13** (major, segment 67): “Desenvolvimentos de mercado” pode sugerir iniciativas para desenvolver mercados. “Market developments” são os acontecimentos e mudanças nos mercados que a assessoria ajuda a interpretar.  
  Proposed fix: Para organizações que buscam uma interpretação independente da estrutura econômica do Bitcoin, da evolução dos mercados e dos riscos emergentes.
- **F14** (major, segment 83): “Arquivo de código e resultados” sugere um único arquivo que contém tanto o código quanto os resultados. A leitura mais natural, no contexto das entregas, é código mais um arquivo de resultados.  
  Proposed fix: Código e arquivo de resultados
- **F15** (critical, segment 104): “Estabelecer atividade fora da cadeia” pode significar criar ou organizar essa atividade. A limitação é sobre o que se pode determinar a partir das evidências, não sobre realizar a atividade.  
  Proposed fix: Não assinamos um parecer para servir de base a decisões de terceiros nem afirmamos determinar a ocorrência de atividades fora da cadeia que a blockchain não mostra.

## Could not verify

- No segmento 6, o inglês não explicita se “it” em “rebuild it, replicate it” retoma os dados, o método ou a análise.
- No segmento 83, a formulação inglesa admite, embora menos naturalmente, a leitura de que o código e os resultados vêm em um arquivo único. O material não confirma o formato da entrega.
