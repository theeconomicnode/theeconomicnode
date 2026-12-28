# Translation review: /tr/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `efd38752bc530d5638eea9b141b5f5e3ef39636e519741e2092160fda0ccfa6e`; 15776 tokens in, 3651 out; about $0.07.

## Verdict

Only after the fixes below. The translation conveys the guide’s main procedure and limitations, but it changes the search description’s tone, obscures the linked study’s question, turns a hypothetical safeguard into a categorical statement, and omits the English title from the citation.

## Findings

- **F1** (major, segment 2): “Körü körüne” suggests gullibility rather than simply accepting the numbers without checking them. “Yeniden oluşturup karşılaştırın” turns a standalone description of what the guide explains into a direct instruction.  
  Proposed fix: Sayılarımızı kontrol etmeden doğru kabul etmek zorunda değilsiniz: Bu rehber, bir Bitcoin çalışmasının her tablosunu ve grafiğini o çalışmanın yayımlanmış verileri ve koduyla nasıl yeniden oluşturup yayımlananlarla karşılaştırabileceğinizi gösterir.
- **F2** (major, segment 5): “Sayılarımıza … yeniden kurun” is not intelligible Turkish for reproducing numerical results: “kurmak” suggests setting something up rather than generating the numbers again.  
  Proposed fix: Sayılarımıza güvenmekle yetinmeyin: onları yeniden üretin.
- **F3** (major, segment 6): “Yoksa her şey dolar mı?” can read as asking whether everything is dollars or is about dollars. The study title asks whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F4** (major, segment 9): “Körü körüne güvenmek” characterizes the reader’s trust as blind. The English says only that readers need not accept the numbers without checking them.  
  Proposed fix: Sayılarımızı kontrol etmeden doğru kabul etmek zorunda değilsiniz.
- **F5** (major, segment 9): “Yoksa her şey dolar mı?” leaves the dollar side of the linked study’s question unclear: it is about what prices are expressed in.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F6** (major, segment 10): “Komutunu çalıştırmaktan çekinmeyen” describes readers who are willing to try, not readers who are comfortable running commands. This changes the guidance about who the guide is for.  
  Proposed fix: <b>Bu rehber, birkaç bilgisayar komutunu rahatça çalıştırabilen okurlar içindir.</b>
- **F7** (major, segment 18): “Araştırma materyalleri bölümünden bağlantılıdır” does not clearly tell readers that the links to the files are in that section of each study’s page.  
  Proposed fix: Her çalışmanın materyalleri çalışmayla birlikte yayımlanır. Bu materyallere, çalışmanın sayfasındaki araştırma materyalleri bölümünde yer alan bağlantılardan ulaşabilirsiniz:
- **F8** (critical, segment 29): “Yeniden oluşturulması durmuş … en geç bir hafta içinde yakalanır” makes detection within a week a categorical statement. The English describes what would happen if a published chart stopped rebuilding.  
  Proposed fix: Böylece, yayımlanmış bir grafik artık yeniden oluşturulamasa, sorun en geç bir hafta içinde tespit edilirdi.
- **F9** (major, segment 34): “Yoksa her şey dolar mı?” obscures the linked study’s question about whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F10** (major, segment 49): The citation replaces “How can you check our numbers yourself?” with the Turkish title. The citation rule requires the exact English title followed by the Turkish title in square brackets.  
  Proposed fix: The Economic Node (2026). How can you check our numbers yourself? [Sayılarımızı kendiniz nasıl kontrol edebilirsiniz?]. Rehber. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- Whether the supplied link labels match the official titles and established Turkish title translations on the destination pages.
- The script and terminal output introduced in segments 20 and 21 were not included.

## Minimal-diff review, 2026-12-28

Segments [29] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 29 needs to distinguish the automatic check from the reader’s option, identify what the check compares, and preserve the one-week detection claim as a standing conditional.

- **F11** (major, segment 29): “Bu yalnızca okurun seçebileceği bir şey değildir” reads as though the point is who can choose to run the check. The English contrasts the reader’s optional check with the automatic check that runs regardless.  
  Proposed fix: Bu kontrol, okurun isterse yapabileceği bir işlemden ibaret değildir.
- **F12** (major, segment 29): “Boş bir klasörde” says the folder is empty but does not say a fresh folder is used for each run.  
  Proposed fix: Kontrol, her çalıştırmada yeni oluşturulan bir klasörde ve ağ erişimi olmadan çalışır.
- **F13** (major, segment 29): “Çıktı klasörlerinin tüm içeriğini” can suggest several distinct output folders. The English refers to the entire output folder, compared in both directions between its published and rebuilt versions.  
  Proposed fix: Çıktı klasörünün yayımlanmış ve yeniden oluşturulmuş sürümlerini, tüm içeriklerini kapsayacak biçimde iki yönde karşılaştırır:
- **F14** (critical, segment 29): “Yeniden oluşturulması durmuş yayımlanmış bir grafik bir hafta içinde yakalanırdı” can read as a past hypothetical about catching a chart. The English says that under the current checks, if a published chart stopped rebuilding, the problem would be detected within a week.  
  Proposed fix: Böylece, yayımlanmış bir grafik artık yeniden oluşturulamaz hâle gelirse bu durum bir hafta içinde saptanır.
