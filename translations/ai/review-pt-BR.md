# Translation review: /pt/ai/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `69ab611be7ee581fd3f45ba2bc2d4c2758a496dee82741e2983bd1002cf8379b`; 13031 tokens in, 3716 out; about $0.03.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. A descrição perde o foco econômico da pesquisa e uma das funções da conexão; o texto também precisa distinguir os testes dos achados e deixar claro que as garantias de privacidade se referem à conexão, não à ferramenta de IA.

## Findings

- **F1** (major, segment 2): “Pesquisa sobre o Bitcoin” omite o recorte econômico de “Bitcoin economics research” na descrição que circula fora da página.  
  Proposed fix: Substituir “à nossa pesquisa sobre o Bitcoin” por “à nossa pesquisa sobre a economia do Bitcoin”.
- **F2** (major, segment 2): “Citar achados com os seus limites” funde duas funções distintas do original: reproduzir os achados com suas limitações e fornecer a referência dos estudos.  
  Proposed fix: Substituir “para buscar estudos e citar achados com os seus limites” por “para buscar estudos, reproduzir os achados com suas limitações e citar os estudos como fonte”.
- **F3** (major, segment 5): Em “cole o que ele der”, o antecedente explícito mais próximo de “ele” é “estudo”. O original manda colar o conteúdo fornecido ao acionar o botão, não o conteúdo do estudo.  
  Proposed fix: Abra qualquer estudo, toque em "Ask your AI" [Pergunte à sua IA] e cole no assistente que você já usa o texto que o botão fornecer.
- **F4** (critical, segment 10): “Podem adicionar um conector personalizado” pode ser lido apenas como permissão para adicionar conectores desse tipo. O inglês explicita o limite de um por conta gratuita.  
  Proposed fix: Contas gratuitas podem adicionar um único conector personalizado.
- **F5** (major, segment 16): “O que o The Economic Node achou sobre as taxas” pode pedir uma opinião. “What has The Economic Node found” pede os achados da pesquisa.  
  Proposed fix: "Quais foram os achados do The Economic Node sobre as taxas do Bitcoin? Inclua o que cada estudo não mostra."
- **F6** (major, segment 18): “Moedas pequenas de bitcoin” não explica, na primeira ocorrência de “moeda”, que se trata de porções separadas de bitcoin e que “pequenas” se refere à quantidade de bitcoin em cada porção.  
  Proposed fix: "Mostre-me as linhas de 2025 dos dados que embasam o estudo sobre moedas de bitcoin de pequeno valor (porções separadas que contêm pouco bitcoin)."
- **F7** (major, segment 19): “Uma citação em BibTeX do estudo” pode ser entendida como um trecho textual do estudo. O pedido é por uma referência bibliográfica.  
  Proposed fix: Substituir “uma citação em BibTeX do estudo” por “uma referência bibliográfica em BibTeX para o estudo”.
- **F8** (major, segment 21): “O que ela dá ao seu assistente” pode fazer o leitor tomar “ela” pela IA mencionada acima, quando a seção descreve o que a conexão fornece ao assistente.  
  Proposed fix: O que a conexão fornece ao seu assistente
- **F9** (critical, segment 22): Em “cada achado individual com a forma como foi testado (definido de antemão ou exploratório)”, o masculino liga “definido” e “exploratório” a “achado”. O original distingue testes definidos de antemão de testes exploratórios; não diz que os achados foram definidos de antemão.  
  Proposed fix: Substituir “cada achado individual com a forma como foi testado (definido de antemão ou exploratório)” por “cada achado individual e como foi testado (em um teste definido de antemão ou em um teste exploratório)”.
- **F10** (critical, segment 22): “O que ele não mostra e os seus limites” pode atribuir as ressalvas ao último achado mencionado. O original inclui, para cada estudo, o que o próprio estudo não mostra e quais são suas limitações.  
  Proposed fix: Substituir “o que ele não mostra e os seus limites” por “o que o estudo não mostra e quais são suas limitações”.
- **F11** (major, segment 25): “Citações” pode designar trechos reproduzidos. Os formatos e o DOI dizem respeito a referências bibliográficas, não a trechos dos estudos.  
  Proposed fix: <b>Referências bibliográficas</b>: texto simples, BibTeX e RIS, com o DOI.
- **F12** (major, segment 27): “O que ela não pode fazer” não distingue a conexão da ferramenta de IA, embora a seção trate das limitações da conexão.  
  Proposed fix: O que a conexão não pode fazer
- **F13** (critical, segment 28): “Ela só mostra” e “Não guarda nada do que você envia” podem ser lidos como garantias sobre a própria ferramenta de IA. No original, é a conexão que não armazena o que recebe. Além disso, “a página do estudo a que ela leva” não explicita que a verificação deve ser feita na página para a qual a ferramenta fornece um link.  
  Proposed fix: A conexão só mostra o que já está publicado neste site e não altera nada. A conexão não armazena nada do que você envia a ela. Uma ferramenta de IA ainda pode interpretar mal ou exagerar um resultado. Por isso, confira qualquer afirmação importante na página do estudo para a qual a ferramenta fornece um link e cite o estudo, não o assistente.

## Could not verify

- O material não mostra o rótulo exibido no botão “Ask your AI” na interface em português nem os títulos oficiais das páginas internas vinculadas. A avaliação se baseou nos rótulos e nos textos de link fornecidos.

## Minimal-diff review, 2026-12-28

Segments [10] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below.

- **F14** (critical, segment 10): “Apenas um conector personalizado” makes the one-connector limit explicit. The English “can add one custom connector” may imply that limit, but does not explicitly say “only one.”  
  Proposed fix: Contas gratuitas podem adicionar um conector personalizado.
