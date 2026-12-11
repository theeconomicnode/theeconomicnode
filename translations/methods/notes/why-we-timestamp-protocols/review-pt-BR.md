# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `502817384014b47fa200b9e73be03e16880c86a6270ad001ca185fc39a469a93`; 6764 tokens in, 4603 out; about $0.03.

## Verdict

Only after the fixes below. The translation preserves the findings and their qualifiers, but several phrases should be tightened to match the English, and the statutory name should be left in English.

## Findings

- **F1** (minor, segment 2): “São escritos” can mean that the tests are drafted. “Written down” specifically says that the tests are put on record.  
  Proposed fix: “São registrados por escrito e carimbados no Bitcoin”
- **F2** (minor, segment 9): “Em que o padrão parece mais forte” describes where the pattern looks strongest. The English explicitly says that the choice of window, threshold or comparison group makes it look strongest.  
  Proposed fix: “Escolher a janela, o limiar ou o grupo de comparação que faz um padrão parecer mais forte do que pareceria com as outras opções.”
- **F3** (minor, segment 15): “A correção por executar vários testes em conjunto” is awkward and can be read as saying that running the tests together is how the correction is made. The correction is for running multiple tests at once.  
  Proposed fix: “Os testes, os limiares e a correção para a aplicação de vários testes de uma só vez;”
- **F4** (minor, segment 29): “Esse registro é nosso” can indicate ownership alone. “Our own record” emphasizes that the project itself keeps the log, which is the point of the caveat.  
  Proposed fix: “Mas somos nós mesmos que mantemos esse registro.”
- **F5** (minor, segment 40): “Lei de Modernização da Food and Drug Administration dos EUA, de 1997” partially translates the statute’s proper name instead of retaining it in English.  
  Proposed fix: “O registro foi criado nos termos da lei dos EUA Food and Drug Administration Modernization Act of 1997.”

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their preservation could not be checked.
- In segment 9, the English does not specify whether “output size” means the value of an output or its size in bytes. “Tamanho de saída” leaves that distinction open.
