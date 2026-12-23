# Translation review: /tr/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8e9d6c3d57a56d0e3cb828fc38c1946b397d4a6acb11d2995f445cd81e400b1d`; 15769 tokens in, 4804 out; about $0.08.

## Verdict

Only after the fixes below. The translation changes a limitation on what reproduction can establish, turns a conditional assurance into a flat statement, and misstates the pricing comparison in the cited study title.

## Findings

- **F1** (major, segment 2): The standalone description turns the guide’s description of what it explains into a command («yeniden oluşturup karşılaştırın»). «Körü körüne» also adds a reproachful tone to «take our numbers on trust».  
  Proposed fix: Sayılarımızı kontrol etmeden kabul etmek zorunda değilsiniz: Bu rehber, bir Bitcoin çalışmasının her tablosunu ve grafiğini, çalışmanın yayımlanmış verilerini ve kodunu kullanarak nasıl yeniden oluşturup yayımlananlarla karşılaştırabileceğinizi gösterir.
- **F2** (major, segment 5): «Sayılarımıza öylece güvenmeyin: yeniden kurun» leaves it unclear what the reader is to rebuild. «Kurmak» does not naturally mean reproducing numerical results here.  
  Proposed fix: Sayılarımıza güvenmekle yetinmeyin: onları yeniden üretin.
- **F3** (major, segment 6): «Yoksa her şey dolar mı?» asks whether everything is dollars, rather than whether everything is priced in dollars.  
  Proposed fix: Replace only the bracketed title with «[Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]». Keep the English link unchanged.
- **F4** (major, segment 9): The bracketed study title again omits the pricing relationship in «yoksa her şey dolar mı?».  
  Proposed fix: Replace only the bracketed title with «[Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]». Keep the English link unchanged.
- **F5** (major, segment 10): «Bir çalışmanın nasıl kurulduğunu» suggests how a study was set up or designed. Here the guide is explaining how readers can see how the study was put together from its materials without running anything.  
  Proposed fix: Bir çalışmanın nasıl oluşturulduğunu görmek için hiçbir şey çalıştırmanız gerekmez:
- **F6** (major, segment 15): «Dışarıdaki bir araştırmacı» can read as a researcher who is physically elsewhere. The English distinguishes researchers outside the project from its own researchers.  
  Proposed fix: Bu en güçlü kontroldür ve bu kontrolü yalnızca proje dışından bir araştırmacı yapabilir.
- **F7** (major, segment 29): «Bu yalnızca okurun seçebileceği bir şey değildir» can mean that the reader is not the only one entitled to choose. The point is that the check is not merely an option offered to readers: the project also runs it automatically.  
  Proposed fix: Bu kontrol, okurlara sunulan bir seçenekten ibaret değildir.
- **F8** (critical, segment 29): «En geç bir hafta içinde yakalanır» turns the hypothetical «would be caught» into a flat assurance. The English specifies what would happen if a published chart stopped rebuilding.  
  Proposed fix: Böylece yayımlanmış bir grafik artık yeniden oluşturulamasaydı, sorun en geç bir hafta içinde tespit edilirdi.
- **F9** (critical, segment 33): «Verinin blokzincirden çıkarılmasının doğru olduğunu» can mean that extracting the data was the right thing to do. The limitation is that reproduction does not establish whether the extraction was performed correctly.  
  Proposed fix: Verinin blokzincirden doğru biçimde çıkarıldığını ya da çalışmanın yorumunun doğru olduğunu göstermez.
- **F10** (major, segment 34): The bracketed title repeats «yoksa her şey dolar mı?», which drops the distinction between being dollars and being priced in dollars.  
  Proposed fix: Replace only the bracketed title with «[Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]». Keep the English link unchanged.
- **F11** (major, segment 49): The recommended citation replaces the publication’s English title with its Turkish translation. The glossary requires the exact English title followed by the translation in square brackets.  
  Proposed fix: The Economic Node (2026). How can you check our numbers yourself? [Sayılarımızı kendiniz nasıl kontrol edebilirsiniz?]. Rehber. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- The official titles of the linked notes in segments 10 and 26 are not supplied separately from the descriptive link text, so exact title matching could not be verified.
