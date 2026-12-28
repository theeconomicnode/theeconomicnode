# Translation review: /pt/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a8e44fe68ed04fb52a765a724a882de29093ce8cf96b1877f11d778df604d3c5`; 14168 tokens in, 3286 out; about $0.03.

## Verdict

A tradução só deve ser publicada como tradução identificada depois das correções abaixo. A descrição atribui o aplicativo ao YouTube, e alguns trechos deixam ambíguos o uso de dados pessoais e o alcance das garantias de privacidade.

## Findings

- **F1** (major, segment 2): Na descrição, «o app do YouTube» dá a entender que o aplicativo pertence ao YouTube. O original diz que é um aplicativo do The Economic Node usado para publicar no YouTube. Além disso, «correspondentes», sem o contexto da página, pode ser entendido como uma equipe de jornalistas, não como as pessoas que escrevem ao projeto.  
  Proposed fix: O que o The Economic Node coleta sobre leitores, assinantes e pessoas que nos escrevem (muito pouco), quem processa esses dados e como nosso app de publicação no YouTube usa dados do Google.
- **F2** (major, segment 7): «O site não define cookies» pode ser entendido como uma afirmação sobre a configuração dos cookies, não como a garantia de que o site não grava cookies no navegador.  
  Proposed fix: Você não precisa de uma conta, e o site não grava cookies no seu navegador.
- **F3** (major, segment 9): «Nenhum cookie é definido» não comunica claramente que tocar em uma resposta não grava nenhum cookie no navegador.  
  Proposed fix: Nenhum cookie é gravado no seu navegador, o palpite não é vinculado ao seu endereço de e-mail caso você assine, e vemos apenas os totais.
- **F4** (major, segment 10): Em «no seu próprio armazenamento local, não em um cookie, e nunca enviado a nós», não fica claro o que nunca é enviado. A garantia do original se refere à informação sobre o idioma.  
  Proposed fix: Se você lê uma das nossas páginas traduzidas, o navegador guarda a informação sobre o idioma no próprio armazenamento local, sem usar um cookie nem nos enviar essa informação. Assim, os links para páginas que traduzimos abrem nesse idioma.
- **F5** (major, segment 10): «Um dos que traduzimos» não indica se o idioma do navegador é um idioma de origem ou de destino. O original condiciona o aviso à existência de traduções para esse idioma entre as oferecidas pelo projeto.  
  Proposed fix: Se traduzimos para o idioma do seu navegador, uma página em inglês pode mostrar um breve aviso oferecendo a nossa tradução revisada ou, quando não houver uma tradução revisada, uma tradução automática do Google.
- **F6** (major, segment 14): «Usamos apenas para enviar» deixa implícito o que é usado. Pode ser entendido como uma restrição ao uso da Buttondown, mas a frase do original limita o uso do endereço de e-mail.  
  Proposed fix: Usamos seu endereço de e-mail apenas para enviar um e-mail por semana, nas semanas em que há uma nova publicação.
- **F7** (major, segment 16): «Lightning (pagamentos rápidos em bitcoin)» apresenta Lightning como um nome genérico para pagamentos rápidos, e não como a rede pela qual o pagamento pode ser enviado.  
  Proposed fix: Um pagamento em bitcoin ou pela rede Lightning (usada para pagamentos rápidos em bitcoin) vai da sua própria carteira para o endereço mostrado na página de pagamento.
- **F8** (major, segment 16): «Nenhuma associação […] acompanha uma contribuição» não deixa claro que contribuir não torna ninguém membro do projeto. «Associação» pode ser entendida como uma organização ou um vínculo genérico.  
  Proposed fix: Nunca publicamos quem nos apoia, e contribuir não torna você membro do projeto nem dá acesso especial.
- **F9** (critical, segment 20): «Empresas privadas» pode incluir empresas de capital aberto que não são estatais. Isso altera o alcance da garantia de não identificação e a sobrepõe à exceção da mesma frase. O contraste no original é entre empresas de capital fechado e de capital aberto.  
  Proposed fix: Nunca identificamos pessoas físicas, empresas de capital fechado nem endereços não publicados de ninguém; empresas de capital aberto podem ser nomeadas a partir das suas próprias divulgações públicas.
- **F10** (major, segment 24): «Não faz login de visitantes» pode ser lido como uma afirmação de que o app não entra em contas em nome dos visitantes. O original diz que o aplicativo não oferece login para visitantes.  
  Proposed fix: O app não oferece login para visitantes e não coleta, armazena nem compartilha dados sobre nenhum usuário do YouTube ou do Google.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [20] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 20 broadens the privacy promise by dropping the qualifier in “private individuals.”

- **F11** (critical, segment 20): “Pessoas físicas” covers all natural persons, while the English says “private individuals.” The translation therefore makes a broader promise about whom the studies never identify.  
  Proposed fix: Nunca identificamos particulares, empresas de capital fechado nem endereços não publicados de ninguém;
