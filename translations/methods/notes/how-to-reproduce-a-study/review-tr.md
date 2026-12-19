# Translation review: /tr/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4114ff8e2906526f67b5b51a150a88b19c11b331882e4635536bf8939d27d992`; 8550 tokens in, 2386 out; about $0.02.

## Verdict

Only after the fixes below. The Turkish translation should not be published as a labelled translation until it makes the scope of reproduction and the automatic comparison explicit, clearly identifies where readers can find the materials, and restores the English title of the linked guide.

## Findings

- **F1** (major, segment 2): "Bitcoin çalışmasının tablo ve grafiklerini" does not explicitly preserve "every table and chart" and reads as if it refers to a particular study rather than a Bitcoin study in general.  
  Proposed fix: Rakamlarımızı doğrulamadan kabul etmeniz gerekmez: Bitcoin üzerine bir çalışmanın her tablosunu ve her grafiğini yayımlanmış veri ve koddan nasıl yeniden oluşturup yayımlananlarla karşılaştırabileceğinizi anlatıyoruz.
- **F2** (major, segment 8): "materyaller sayfası kodunu, verisini ve yayımlanmış çıktılarını bağlar" can be read as saying the page connects the materials to one another, rather than that it provides links readers can follow.  
  Proposed fix: Her çalışmanın materyaller sayfasında çalışmanın koduna, verisine ve yayımlanmış çıktılarına bağlantılar bulunur.
- **F3** (major, segment 8): The link text "bir çalışma hakkında yapay zekâyla sohbet etmek" replaces the English title of a cited in-house page instead of retaining it and adding the Turkish translation in brackets.  
  Proposed fix: (bkz. <a href="/methods/notes/asking-an-ai-about-a-study/">chatting with an AI about a study</a> [bir çalışma hakkında yapay zekâyla sohbet etmek])
- **F4** (major, segment 16): "araştırma materyalleri bölümünden bağlantılıdır" leaves it unclear that readers can find links to the materials in that section of each study's page.  
  Proposed fix: Her çalışmanın materyalleri çalışmayla birlikte yayımlanır. Bu materyallere, çalışmanın sayfasındaki araştırma materyalleri bölümündeki bağlantılardan erişilebilir: kod <code>code/</code> içinde, veri <code>data/</code> içinde, yayımlanmış çıktılar <code>outputs/</code> içinde, protokol ve zaman damgası kanıtı ise <code>protocol/</code> içindedir.
- **F5** (major, segment 27): "Tam çıktılar klasörünü" can read as the name of a folder for "complete outputs" rather than stating that the automatic comparison covers the entire contents of the output folders.  
  Proposed fix: Kontrol, çıktı klasörlerinin tüm içeriğini iki yönde karşılaştırır: eksik, fazladan veya değişmiş tek bir dosya bile kontrolün başarısız olmasına neden olur.

## Could not verify

- The script and the sample output referred to in segments 18–20 were not supplied, so the quoted messages could be checked against the English text but not against the script's actual output.
