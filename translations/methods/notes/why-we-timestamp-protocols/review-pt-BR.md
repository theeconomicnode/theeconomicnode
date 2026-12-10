# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `fa5de56eb3f90da2510b0ba2a1eec77a761c711f65693a91f3b17b8fe45fdf07`; translation sha256 `be7642df56303c8d7a174c6acda6cb125ed6fa8b5a3ecdc72f2f69e8ac98a357`; 4946 tokens in, 6506 out; about $0.07.

## Verdict

Only after the fixes below. The most consequential errors change the timestamp’s upper bound into wording that can imply the file stopped existing at that point. The translation also narrows some timing conditions and uses inconsistent wording for the repeated title.

## Findings

- **F1** (minor, segment 2): “Fixados por escrito” adds the idea that the tests were fixed, whereas this sentence says they were written down. “Antes de examinar” also leaves the examiner dangling after a passive clause whose subject is “os testes”.  
  Proposed fix: Por que os testes de cada estudo são registrados por escrito e carimbados no Bitcoin antes que os dados de confirmação sejam examinados
- **F2** (minor, segment 2): “O que isso prova ou não” blurs the two questions the English explicitly promises to answer: what it proves and what it does not prove.  
  Proposed fix: e o que isso prova e o que não prova.
- **F3** (minor, segment 4): “Aplicamos carimbo de tempo aos nossos testes” departs from the glossary verb “carimbar” and makes this repetition of the title differ from segment 1.  
  Proposed fix: Por que carimbamos nossos testes antes de ver os resultados
- **F4** (minor, segment 7): “Uma explicação de método” reads as an explanation of a method, rather than identifying the kind of explanation the note provides.  
  Proposed fix: <b>Nota metodológica: uma explicação metodológica, não um achado empírico.</b>
- **F5** (major, segment 9): “Parecer mais forte” means looking stronger. “Look strongest” says the selected window, threshold or comparison group makes the pattern look as strong as possible.  
  Proposed fix: escolher a janela, o limiar ou o grupo de comparação que faz um padrão parecer o mais forte possível.
- **F6** (minor, segment 9): “Depois que os resultados estão visíveis” is an unnatural tense shift in this conditional and blurs the sequence of the results becoming visible and the tests being chosen.  
  Proposed fix: Se os testes forem escolhidos depois que os resultados já estiverem visíveis,
- **F7** (major, segment 10): “Antes de examinar” makes the implicit subject of “fixar” the examiner too. The English requires the rules to be fixed before the data is examined, without specifying who examines it.  
  Proposed fix: fixar as hipóteses, as definições, os testes e as regras de aprovação ou reprovação antes que os dados de confirmação sejam examinados.
- **F8** (critical, segment 23): “O arquivo existia no máximo até aquele bloco” can mean the file existed only up to that block. “Existed no later than that block” sets a latest point by which it already existed, not an endpoint for its existence.  
  Proposed fix: que o arquivo já existia, no mais tardar, quando aquele bloco foi registrado.
- **F9** (minor, segment 25): “Mostra” leaves out the specific action in “prints”: the command writes the fingerprint to its output.  
  Proposed fix: O primeiro exibe a impressão digital na saída do comando;
- **F10** (critical, segment 27): “Existia até uma certa data” can imply the document ceased to exist by that date, rather than that it already existed by a given time. “Data” also narrows “time” to a calendar date, and “não poderiam existir” loses the retrospective sense of “could not have existed”.  
  Proposed fix: Prova que, em determinado momento, esta versão exata do documento já existia. Se não era possível que os resultados do estudo tivessem existido antes desse momento, os testes foram fixados antes dos resultados.
- **F11** (minor, segment 27): “Mudanças silenciosas” and “depois do fato” are literal renderings that obscure the point: an alteration made afterward without notice becomes detectable.  
  Proposed fix: Também torna visíveis as alterações feitas sem aviso: um protocolo editado a posteriori deixa de corresponder à sua prova.
- **F12** (major, segment 29): “Esse registro é nosso” can read as a statement of ownership. “Our own record” is a limitation about who keeps the log: the project itself.  
  Proposed fix: mas esse é um registro que nós mesmos mantemos.
- **F13** (major, segment 33): “Antes de examinar” and “depois de ver” leave dangling implicit subjects and invite a reading tied to a particular person’s actions. The English states both timing conditions without specifying who examined or saw the results.  
  Proposed fix: Uma correção é uma nova emenda, datada e com seu próprio carimbo de tempo, feita antes que os resultados de confirmação sejam examinados. Qualquer mudança feita depois que os resultados tiverem sido vistos é registrada
- **F14** (minor, segment 33): “Reclassificada” states a change of classification, while “relabelled” specifically says the label applied to the affected analysis changes.  
  Proposed fix: e a análise afetada passa a receber o rótulo de exploratória.
- **F15** (critical, segment 35): Both instances of “antes de examinarmos” narrow the timing claim to the authors’ own examination. The English leaves the examiner unspecified, both for the initial protocols and for the amendment.  
  Proposed fix: <b>Feito:</b> os protocolos de confirmação dos nossos primeiros estudos foram redigidos e carimbados em dezembro de 2026, antes que os respectivos dados de confirmação fossem examinados. Um protocolo já precisou de uma emenda, que foi redigida como arquivo separado e carimbada à parte, também antes que qualquer resultado de confirmação fosse examinado.
- **F16** (minor, segment 36): “Conferir um protocolo com sua prova” does not clearly say that the protocol is checked against the proof, and “os testes que ele deveria passar” lacks the preposition used with “passar” in this sense.  
  Proposed fix: conferir se um protocolo corresponde à sua prova, nem comparar um resultado publicado com os testes em que esse resultado deveria passar.
- **F17** (minor, segment 36): “Uma declaração sobre se” is a calque that makes it harder to read what the statement must report.  
  Proposed fix: uma declaração que informe se o protocolo foi seguido à risca e liste eventuais desvios.
- **F18** (minor, segment 37): “Veja … para o percurso completo” is a literal rendering that obscures that the linked page explains the full path each study follows.  
  Proposed fix: Para conhecer todo o percurso que cada estudo segue, veja <a href="/methods/">como funcionam nossos métodos</a>.
- **F19** (minor, segment 40): “Explicação de método” reads as an explanation of a method rather than a label identifying the explanation as methodological.  
  Proposed fix: <span class="badge b-methods-note">Nota metodológica</span> Explicação metodológica, não um achado empírico
- **F20** (major, segment 43): “Editor” can identify the person who edited the note. “Publisher” identifies the party responsible for publishing it.  
  Proposed fix: Responsável pela publicação
- **F21** (major, segment 46): “Código da nota” can include code associated with the note, such as its source. “Code in the note” limits the licence statement to code contained in the note.  
  Proposed fix: Texto <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; código incluído na nota, MIT. <a href="/licence/">Detalhes</a>
- **F22** (minor, segment 50): The bracketed title uses “aplicamos carimbo de tempo” instead of the glossary verb “carimbar” and does not match the translated title in segment 1.  
  Proposed fix: [Por que carimbamos nossos testes antes de ver os resultados]

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included in the supplied segments, so their text, order and preservation in the translation could not be checked.
