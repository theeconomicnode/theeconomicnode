# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `578ea68750fd27bd93be943b9a091751e03eeb4cff84499749d725d92d52b92e`; 6767 tokens in, 4500 out; about $0.03.

## Verdict

Only after the fixes below. The main publication issue is segment 38: readers should understand that they can verify the released materials against Bitcoin’s blockchain, not that the materials themselves are available on-chain. The other fixes restore smaller distinctions and apply the glossary’s citation convention.

## Findings

- **F1** (minor, segment 2): “São escritos” conveys that the tests are written, but “are written down” emphasizes that they are put on record before the confirming data is examined.  
  Proposed fix: “os testes de cada estudo são registrados por escrito e carimbados no Bitcoin”
- **F2** (minor, segment 9): “O mais forte possível” shifts “look strongest” from a comparison among the available choices to a claim about the strongest appearance possible.  
  Proposed fix: “escolher a janela, o limiar ou o grupo de comparação em que o padrão parece mais forte”
- **F3** (minor, segment 10): “Norte-americano” can refer to North America generally; “US public registry” names the country specifically.  
  Proposed fix: “o registro público dos EUA ClinicalTrials.gov foi aberto em 2000 [1]”
- **F4** (minor, segment 15): “A correção para testes múltiplos” gives the technical label but leaves implicit the source’s explanation that the correction accounts for running several tests together.  
  Proposed fix: “os testes, os limiares e a correção por executar vários testes em conjunto;”
- **F5** (minor, segment 29): “Um registro que nós mesmos mantemos” describes who maintains the log. “Our own record” explicitly identifies it as the project’s own account, which is the point of the limitation.  
  Proposed fix: “mas esse registro é nosso.”
- **F6** (minor, segment 34): “O que não fizemos” leaves implicit that the inaction is only up to the present, as in “what we haven't” under the scope of “so far.”  
  Proposed fix: O que fizemos até agora e o que ainda não fizemos
- **F7** (minor, segment 38): “(“Alguém define preços em bitcoin?”)” uses parentheses and quotation marks. The glossary requires square brackets around the translation of a cited title from the project’s own site.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Alguém define preços em bitcoin?]
- **F8** (major, segment 38): “Para que qualquer pessoa possa verificá-los no Bitcoin” makes public verification sound like the purpose of publication rather than its consequence. “No Bitcoin” can also imply that the released files are on-chain, whereas “against Bitcoin” makes the blockchain the reference for verification.  
  Proposed fix: “com seu protocolo de confirmação, sua emenda e os dois arquivos de prova. Assim, qualquer pessoa pode verificá-los usando a blockchain do Bitcoin como referência.”
- **F9** (minor, segment 40): “Lei de Modernização da Food and Drug Administration dos EUA, de 1997” translates part of the statute’s official name, which has no prescribed Portuguese form in the glossary.  
  Proposed fix: O registro foi criado nos termos da lei dos EUA intitulada Food and Drug Administration Modernization Act of 1997.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24 and 25 were not included, so their text and order could not be checked.
- The supplied text does not establish whether “output size” in segment 9 means the amount of bitcoin in an output or its size in bytes. “Tamanho de saída” does not resolve that ambiguity.
