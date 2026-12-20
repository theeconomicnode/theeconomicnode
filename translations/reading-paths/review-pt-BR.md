# Translation review: /pt/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `2fa43ff77a403fa451acfaaad2fcdbcf30370aac72031e2359d31b8312977d61`; 13734 tokens in, 6278 out; about $0.05.

## Verdict

Only after the fixes below. The translation weakens two explicit limits on what the studies can show and makes some questions and findings easier to misread, especially where the English refers to amounts recorded on Bitcoin rather than to bitcoin’s market price.

## Findings

- **F1** (critical, segment 2): “O que não mostram” says what the studies do not show, but the English says what they cannot show.  
  Proposed fix: Primeira vez? Comece por uma pergunta simples sobre dinheiro, como «O bitcoin é gasto ou guardado?», e veja o que nossos estudos descobriram e o que não podem mostrar.
- **F2** (major, segment 8): “A cadeia do Bitcoin” is an unclear literal rendering of “the chain.” The filter label does not clearly identify Bitcoin’s public record as its subject.  
  Proposed fix: O que o registro público do Bitcoin mostra
- **F3** (major, segment 15): “Podem se aproveitar das regras” can be read as asking whether miners may make ordinary use of the rules to their advantage. “Can miners game” asks whether they can manipulate how the rules work to their advantage.  
  Proposed fix: <a href="#miners">Os mineradores conseguem manipular o funcionamento das regras do Bitcoin em benefício próprio?</a>
- **F4** (major, segment 16): “Em que divisa” can suggest foreign currency specifically. The question is about which currency the amounts are set in, including the possibility of bitcoin itself.  
  Proposed fix: <a href="#dollars">Em que moeda são definidos os valores registrados na rede do Bitcoin?</a>
- **F5** (critical, segment 20): “Não vemos pessoas” states what the researchers do not observe; “We can’t see people” explicitly says the record does not let them observe people.  
  Proposed fix: O registro só nos permite observar as moedas, não as pessoas: vemos com que frequência as moedas se movem e qual é o tamanho delas.
- **F6** (major, segment 33): “Em que divisa” can suggest foreign currency specifically, narrowing a standalone question that also admits bitcoin as an answer.  
  Proposed fix: Em que moeda são definidos os valores registrados na rede do Bitcoin?
- **F7** (major, segment 37): In “o achado e os limites dele,” “dele” can refer to “o achado.” The English points to the study’s finding and the study’s limitations.  
  Proposed fix: O achado e as limitações do estudo estão resumidos em <a href="#spent">O bitcoin é gasto ou guardado?</a>.
- **F8** (major, segment 38): In the standalone title, “os valores do Bitcoin” can mean bitcoin’s market prices rather than amounts recorded on its network. “Divisas” can also suggest foreign currencies specifically.  
  Proposed fix: [Em quais moedas são redondos os valores registrados na rede do Bitcoin?]
- **F9** (major, segment 39): “Valores do Bitcoin” can be read as bitcoin market prices, obscuring what the US$ 10.000 cutoff and the count per 100 apply to: amounts recorded on the Bitcoin network.  
  Proposed fix: Entre os valores abaixo de US$ 10.000 registrados na rede do Bitcoin, a frequência de valores redondos em dólares americanos supera a esperada ao acaso em cerca de 2,7 a cada 100. Esse excesso se concentra principalmente abaixo de US$ 3.000; o euro, o yuan, o iene e a libra deixam pouco ou nenhum vestígio.
- **F10** (major, segment 41): “Em que divisa essa pessoa pensa” can narrow the limitation to foreign currencies. The English says the data cannot show what currency the sender thinks in at all.  
  Proposed fix: em que moeda essa pessoa pensa
- **F11** (major, segment 51): “Os limites dele” can point to the finding rather than to the study. The English directs readers to a summary of the study’s finding and limitations.  
  Proposed fix: O achado e as limitações do estudo estão resumidos em <a href="#spent">O bitcoin é gasto ou guardado?</a>.
- **F12** (major, segment 53): “Podem se aproveitar das regras” can describe ordinary use of the rules for advantage, without the manipulation implied by “game.”  
  Proposed fix: Os mineradores conseguem manipular o funcionamento das regras do Bitcoin em benefício próprio?
- **F13** (major, segment 55): “O reajuste de dificuldade do Bitcoin” omits “mining,” leaving readers of the standalone title to guess what difficulty is being adjusted.  
  Proposed fix: [O reajuste da dificuldade de mineração do Bitcoin é uma tentação para os mineradores. Não há sinal de que cedam a ela]
- **F14** (major, segment 61): “Os limites dele” can point to the finding rather than to the study. The English directs readers to a summary of the study’s finding and limitations.  
  Proposed fix: O achado e as limitações do estudo estão resumidos em <a href="#fees">As taxas são justas para quem usa bitcoin em pequena escala?</a>.

## Could not verify

Nothing listed.
