# Translation review: /tr/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ab30f5f6442cca9dca2d423cc2df20cde11c2c6ea26320fc0eaa4fe7778c11c5`; 9469 tokens in, 6001 out; about $0.04.

## Verdict

Only after the fixes below. The translation misstates what is being compared in one example, blurs what the dollar-rounding result measures, and makes several instructions about how to use and check the study less precise.

## Findings

- **F1** (major, segment 1): “Çalışmalarımız hakkında” refers to the studies generally and leaves out that readers can choose any individual study.  
  Proposed fix: Çalışmalarımızdan herhangi biri hakkında bir yapay zekâyla sohbet edin
- **F2** (major, segment 2): “Bir Bitcoin çalışmasını size göre anlattırın” and the rest of the description omit that the reader does these activities with an AI.  
  Proposed fix: Bir yapay zekâdan Bitcoin üzerine bir çalışmayı istediğiniz biçimde açıklamasını isteyin, sorular sorun, çalışmanın verilerini inceleyin ve kendi keşiflerinizi yapmaya çalışın. Bunları yaparken yanıtların çalışmaya sadık kalmasını sağlayın.
- **F3** (major, segment 4): “Çalışmalarımız hakkında” again omits that readers can choose any individual study.  
  Proposed fix: Çalışmalarımızdan herhangi biri hakkında bir yapay zekâyla sohbet edin
- **F4** (major, segment 5): “Kendi sözlerinizle anlattırın” tells readers to have the assistant use their own wording. The English says to have the assistant explain the study in terms that suit the reader.  
  Proposed fix: Asistandan çalışmayı size uygun bir dille açıklamasını isteyin
- **F5** (major, segment 9): “Bitcoin'e yeni başlayan biri gibi anlat” asks the assistant to explain as if it were the beginner. In English, the reader is the beginner.  
  Proposed fix: "Bunu Bitcoin konusunda yeniymişim gibi anlat."
- **F6** (critical, segment 10): “Tutarların dolar cinsinden yuvarlak olması” takes it for granted that the amounts are round in dollars. The English asks why it matters whether they are round or not.  
  Proposed fix: "Tutarların dolar cinsinden yuvarlak olup olmaması neden önemli?"
- **F7** (major, segment 12): “Başka bir yılı, başka bir ödeme büyüklüğünü ya da başka bir sayım biçimini aramasını” makes the year, payment size and counting method things to search for. They are examples of what to examine or vary in a new analysis.  
  Proposed fix: Asistandan, örneğin başka bir yılı, farklı büyüklükteki ödemeleri ya da başka bir sayım biçimini ele alarak çalışmanın sınamadığı bir şeyi araştırmasını isteyin.
- **F8** (major, segment 17): The cited study title “Does anyone price in bitcoin?” is kept in English, but the required bracketed Turkish translation is missing.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Bitcoin cinsinden fiyat belirleyen var mı?] çalışmasının dosyası <a href="/research/does-anyone-price-in-bitcoin/ai-context.md">does-anyone-price-in-bitcoin/ai-context.md</a> adresindedir.
- **F9** (major, segment 18): The switch from direct commands to “kendi akıl yürütmesini kendisine ait olarak işaretle” and “dosyayı açamıyorsa bunu söyle” makes it sound as if the reasoning or the inability to open the file belongs to someone other than the assistant being addressed.  
  Proposed fix: <b>Asistan için kurallar:</b> yalnızca yayımlanmış sayıları kullan; bir bulguyu belirtirken bulgunun kimlik kodunu ver; kanıt etiketlerini birbirinden ayrı tut; kendi akıl yürütmenin sana ait olduğunu belirt; dosyayı açamıyorsan bunu söyle; finansal tavsiye verme.
- **F10** (major, segment 22): “Öngörüye ve karar kurallarına karşı sınanmış” suggests testing in opposition to the prediction and rules. They are the basis for the test, and both were specified before it was run.  
  Proposed fix: <b>Doğrulayıcı</b>, bir bulgunun doğrulama testi yapılmadan önce belirlenmiş bir öngörü ve karar kuralları esas alınarak sınandığı anlamına gelir.
- **F11** (critical, segment 34): “2017 sayılarının 2025 ile nasıl karşılaştığını” pairs the 2017 figures with the year 2025 itself, and “karşılaştığını” means ‘encountered,’ not ‘were compared.’ The comparison is between the figures for the two years.  
  Proposed fix: "Yıllık verileri yükle ve 2017 yılındaki sayılarla 2025 yılındaki sayıları karşılaştırıp sonucu bana göster."
- **F12** (critical, segment 36): “Dolar yuvarlama sonucu” reads as the result of rounding dollar amounts, rather than the study result about amounts that are round when expressed in dollars.  
  Proposed fix: "Dolar cinsinden yuvarlak tutarlara ilişkin sonuç, fiyatların dolar cinsinden belirlendiğini neden göstermiyor?"
- **F13** (major, segment 39): “Sorular, örneğin tahminler, tavsiyeler” lists forecasts and advice as if they were questions. The warning is about requests for forecasts or advice, and about questions concerning people's actual intentions.  
  Proposed fix: Asistanın boşluğu kendi tahminleriyle doldurma olasılığı, çalışmanın ötesine geçmesini isteyen sorularda en yüksektir. Örneğin asistandan öngörüde bulunmasını veya tavsiye vermesini istemek ya da insanların "gerçekte" neyi amaçladığını sormak bu kapsama girer. Dosya, asistana bu tahminlerin kendisine ait olduğunu belirtmesini söyler; bunu yapıp yapmadığını kontrol edin.
- **F14** (critical, segment 50): “Çalışma haklıdır” can read as a claim that the study is scientifically correct. The English point is that the published study is authoritative about what the authors actually said, not that its conclusions cannot be wrong.  
  Proposed fix: Bir asistan bize çalışmada yer almayan bir ifadeyi atfederse çalışma sayfasını esas alın.
- **F15** (major, segment 63): The citation omits the required bracketed Turkish translation of “Chat with an AI about any of our studies” and leaves the publication type as “Methods note” rather than using the glossary label.  
  Proposed fix: The Economic Node (2026). Chat with an AI about any of our studies [Çalışmalarımızdan herhangi biri hakkında bir yapay zekâyla sohbet edin]. Yöntem notu. https://theeconomicnode.com/methods/notes/asking-an-ai-about-a-study/

## Could not verify

- The Python script and the example answer referred to in segments 43–46 were not supplied, so the code and example text could not be compared.
