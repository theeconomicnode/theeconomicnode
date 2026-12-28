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

Only after the fixes below. Segment 18 needs to state clearly what the research would test and identify the linked page by its Turkish label.

- **F8** (major, segment 18): “Güvendiğiniz bir iddianın ya da ölçütün ayakta kalıp kalmadığını” shifts practical reliance to trust and makes the test sound like a question of whether the claim or measure survives, rather than whether it withstands scrutiny.  
  Proposed fix: esas aldığınız bir iddianın ya da ölçütün sağlam olup olmadığını sınayabilir
- **F9** (major, segment 18): The link text “Work With Us” gives only the English page title. A Turkish reader cannot match it to the reviewed label “Bizimle çalışın”; the glossary requires the Turkish title in brackets when naming one of the site's pages.  
  Proposed fix: <a href="/work-with-us/">Work With Us [Bizimle çalışın]</a> sayfasında

## Minimal-diff review, 2026-12-28

Segments [14, 18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 14 needs to clarify which kinds of funding proposals are invited and preserve the full restriction on funder control. Segment 18 needs clearer wording for testing a claim or measure and the Turkish title alongside the English page name.

- **F10** (major, segment 14): In “Kısıtsız araştırma desteği, kurumsal finansman ve hibe önerileri,” “önerileri” can read as applying only to grants, although the English invites proposals for all three kinds of support. “Kurumsal finansman” can also be read as corporate finance rather than funding from institutions.  
  Proposed fix: Kullanımına kısıtlama getirilmeyen araştırma desteği, kurumlardan sağlanan finansman ve hibeler için öneriler.
- **F11** (critical, segment 14): “Asla belirleyemezler” says funders cannot determine the method, findings or publication decision. The English rules out funder control, not just the power to make the final determination.  
  Proposed fix: Fon sağlayanlar bir soru önerebilir; ancak yöntem, bulgular veya bir çalışmanın yayımlanıp yayımlanmayacağı hiçbir zaman fon sağlayanların kontrolünde değildir.
- **F12** (major, segment 18): “Güvendiğiniz bir iddianın ya da ölçütün ayakta kalıp kalmadığını” substitutes trust for reliance and uses a literal metaphor that obscures what is being tested: whether the claim or measure is valid under scrutiny.  
  Proposed fix: esas aldığınız bir iddianın ya da ölçütün geçerliliğini sınayabilir
- **F13** (major, segment 18): The link says only “Work With Us,” omitting the required bracketed Turkish title and making the page name inconsistent with the nearby heading “Bizimle çalışın.”  
  Proposed fix: <a href="/work-with-us/">Work With Us [Bizimle çalışın]</a>
