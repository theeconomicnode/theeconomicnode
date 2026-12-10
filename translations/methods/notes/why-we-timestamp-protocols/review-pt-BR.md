# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `578ea68750fd27bd93be943b9a091751e03eeb4cff84499749d725d92d52b92e`; 6767 tokens in, 4952 out; about $0.03.

## Verdict

Only after the fixes below. The main issue is the update’s description of how readers can verify the study materials: the English says to check them against Bitcoin, not that the files themselves can be found on Bitcoin.

## Findings

- **F1** (minor, segment 2): “São escritos” can mean that the tests are drafted; “are written down” specifically says they are documented in writing.  
  Proposed fix: são registrados por escrito e carimbados no Bitcoin
- **F2** (minor, segment 9): “Parecer o mais forte possível” introduces an absolute-sounding maximum. “Look strongest” compares how the pattern looks under the available choices of window, threshold or comparison group.  
  Proposed fix: escolher a janela, o limiar ou o grupo de comparação em que o padrão parece mais forte.
- **F3** (minor, segment 10): “Norte-americano” commonly means U.S. in Brazilian Portuguese but can also refer to North America more broadly. “US public registry” identifies the country explicitly.  
  Proposed fix: o registro público dos Estados Unidos ClinicalTrials.gov foi aberto em 2000 [1]
- **F4** (minor, segment 15): “Correção para testes múltiplos” names the standard adjustment but leaves implicit that it is applied because several tests are run together.  
  Proposed fix: os testes, os limiares e a correção aplicada ao realizar vários testes em conjunto;
- **F5** (minor, segment 29): “Um registro que nós mesmos mantemos” says who maintains the log rather than explicitly identifying it as the project’s own record, as “that log is our own record” does.  
  Proposed fix: mas esse é um registro do próprio projeto.
- **F6** (minor, segment 38): “(“Alguém define preços em bitcoin?”)” uses parentheses and quotation marks. The glossary requires square brackets for the translated title of a cited project page.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Alguém define preços em bitcoin?]
- **F7** (minor, segment 38): “Para que” frames public verification as the purpose of publishing the materials. Here, “so anyone can” states what their publication now makes possible.  
  Proposed fix: de modo que qualquer pessoa pode
- **F8** (major, segment 38): “Verificá-los no Bitcoin” can suggest that the protocol, amendment and proof files are themselves on Bitcoin. “Check them against Bitcoin” makes Bitcoin the independent reference for verification.  
  Proposed fix: conferi-los usando os registros da blockchain do Bitcoin.
- **F9** (minor, segment 40): “Lei de Modernização da Food and Drug Administration dos EUA, de 1997” translates the formal name of the Act, which is not given a Portuguese form in the glossary.  
  Proposed fix: O registro foi criado nos termos da lei dos EUA intitulada Food and Drug Administration Modernization Act of 1997.
- **F10** (minor, segment 54): “Com todas as publicações” can describe publication or listing together. The English says the note is listed in the same register as every other publication.  
  Proposed fix: Listada no <a href="/research/#methods-notes">registro de pesquisas</a>, assim como todas as demais publicações

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included, so their exact preservation cannot be checked.
- Segment 9 does not specify whether “output size” means the amount of bitcoin in an output or its serialized size. The translation preserves that ambiguity.
