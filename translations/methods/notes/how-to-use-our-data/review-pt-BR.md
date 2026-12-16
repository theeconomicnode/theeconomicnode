# Translation review: /pt/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9ca70256c5c3779fd3c0a89bb7e19f856fb72df07de38f614961bbc12f35862a`; 6538 tokens in, 2275 out; about $0.02.

## Verdict

Publicar como tradução identificada somente após as correções abaixo. Nos segmentos 2 e 5, a tradução sugere que o leitor deve testar as próprias perguntas, em vez de investigá-las com os dados. O segmento 5 também não deixa explícito que o uso dos dados é gratuito.

## Findings

- **F1** (major, segment 2): “Teste suas próprias perguntas” sugere avaliar as perguntas em si. O inglês convida o leitor a usar os dados para investigar questões que ele próprio formular.  
  Proposed fix: e use os dados para investigar questões que você mesmo formular.
- **F2** (major, segment 5): “Testar uma pergunta sua” sugere testar a pergunta em si, em vez de investigá-la com os dados.  
  Proposed fix: Quer ver você mesmo os números por trás de um estudo ou usar os dados para investigar uma questão que você mesmo formulou?
- **F3** (major, segment 5): “Livres para qualquer finalidade” transmite a permissão de uso, mas não explicita que os dados podem ser usados sem pagar, como indica “free to use for any purpose”.  
  Proposed fix: Todo estudo que publicamos vem acompanhado dos dados em que se baseia, que podem ser usados gratuitamente para qualquer finalidade.

## Could not verify

- Os exemplos de código não foram fornecidos. Sem eles, não foi possível confirmar se “round to 10,000 sats” no segmento 22 inclui todos os múltiplos de 10.000 sats, como diz a tradução, ou apenas as saídas cuja maior unidade redonda é 10.000 sats. O segmento 18 distingue essas duas contagens.
