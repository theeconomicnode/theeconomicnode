# Translation review: /tr/contact/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d5e9f2713eb0723a835927f25e036bdd7f0412bd922a28335e8ddfde61f83ee8`; 12228 tokens in, 3684 out; about $0.03.

## Verdict

Only after the fixes below. The translation obscures two disclosures about research funding and independence and changes the scope of several contact options and exclusions.

## Findings

- **F1** (major, segment 2): “Ücretli araştırma işi” can read as a paid research job rather than research that readers can commission. “Basın soruları” narrows media inquiries to questions from the press.  
  Proposed fix: Yayımlanmış bir çalışma veya o çalışmanın verileri, ücretli araştırma hizmetleri, araştırma finansmanı ya da medyadan gelen sorular ve talepler için The Economic Node ile iletişime geçin.
- **F2** (critical, segment 6): “Bugün kim öder” can read as asking who pays on this particular day. “Araştırma kendi kaynaklarıyla yürütülüyor” says the research is conducted using its own resources, without explicitly disclosing that it is self-funded.  
  Proposed fix: <b>Araştırmayı şu anda kim finanse ediyor:</b> Araştırma kendi kaynaklarımızla finanse ediliyor. Hiç kimse bir sonuç için ödeme yapmadı.
- **F3** (critical, segment 14): “Asla denetlemezler” says funders never oversee or inspect the work. The English says they never control the method, the findings or the decision to publish.  
  Proposed fix: Fon sağlayanlar bir soru önerebilir; ancak yöntemi, bulguları ya da bir çalışmanın yayımlanıp yayımlanmayacağını hiçbir zaman onlar belirlemez.
- **F4** (major, segment 15): “Basın soruları” suggests questions from the press rather than inquiries from media more broadly.  
  Proposed fix: Medyadan gelen sorular ve talepler
- **F5** (major, segment 16): “Basın görüşmeleri” can be read as press interviews only, narrowing the offer to take part in media discussions.  
  Proposed fix: Bitcoin, para, ekonomi ve The Economic Node’un araştırma bulguları hakkında görüşmek isteyen medya mensupları bize ulaşabilir.
- **F6** (major, segment 19): “Yardımcı olamadıklarımız” can read as referring to people the project was unable to help in the past, rather than topics it cannot help with.  
  Proposed fix: Yardımcı olamayacağımız konular
- **F7** (major, segment 22): “Şirketlerin incelemeleri veya onayları” can read as reviews or approvals issued by companies. The English excludes reviewing or endorsing the listed products, tokens or companies.  
  Proposed fix: Ürünleri, tokenları ya da şirketleri incelemek veya bunları tavsiye etmek.

## Could not verify

- Whether “Bizimle Çalışın” in segment 18 matches the Turkish title of the linked page; the destination page was not supplied.

## Minimal-diff review, 2026-12-28

Segments [18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 18 should make clear that the service tests whether a claim or measure withstands scrutiny, and the page link should include its Turkish title.

- **F8** (major, segment 18): “Güvendiğiniz bir iddianın ya da ölçütün ayakta kalıp kalmadığını” reads as whether a trusted claim or measure survives or remains in force. The English means testing whether a claim or measure the reader uses as a basis is sound.  
  Proposed fix: esas aldığınız bir iddianın ya da ölçütün sağlam olup olmadığını sınayabilir
- **F9** (major, segment 18): The link label “Work With Us” is English-only, leaving Turkish readers without a clear label for the page and omitting the bracketed translation required for references to the site's own pages. Use “Bizimle çalışın,” as in segment 17.  
  Proposed fix: <a href="/work-with-us/">Work With Us [Bizimle çalışın]</a>
