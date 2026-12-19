# Translation review: /tr/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9d076f42b613806ca2068cce4063c4318f5980cfebc41b352c2a84295ab0874a`; 9376 tokens in, 4389 out; about $0.03.

## Verdict

Only after the fixes below. The spreadsheet instructions must clearly call for three separate totals, and the translation must preserve what the chance correction applies to and what the 10,000-sat figure measures.

## Findings

- **F1** (major, segment 10): “sütunlarını toplayın” can be read as adding the three columns together. The next step requires a separate total for each column.  
  Proposed fix: <code>n</code>, <code>usd_near</code> ve <code>usd_bg</code> sütunlarının her biri için ayrı bir toplam hesaplayın.
- **F2** (critical, segment 11): “tesadüfe göre düzeltildikten sonra dolar cinsinden yuvarlak olanlarının payı” makes the correction sound as though it is applied to the outputs before classifying them as round. The formula corrects the aggregate share, not individual outputs.  
  Proposed fix: %3,9 bulmanız gerekir: bu, söz konusu çıktılar arasında dolar cinsinden yuvarlak tutarlı olanların rastlantı etkisine göre düzeltilmiş payıdır ve çalışmada verilen oran da budur.
- **F3** (major, segment 19): “dosyalara doğrudan erişilir” describes how the data is accessed but omits that the data is supplied as plain files.  
  Proposed fix: Veriler <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a> kapsamında dosya olarak yayımlanır; API anahtarı veya kayıt gerekmez.
- **F4** (critical, segment 27): “%2,0'ı 10.000 sats'a yuvarlaktı” can be read as saying the outputs were rounded to 10,000 sats. The figure counts outputs whose amounts were multiples of 10,000 sats, as defined in segment 23.  
  Proposed fix: ve %2,0'ının tutarı 10.000 sats'ın katıydı.

## Could not verify

- The standalone Python, DuckDB and R examples referenced in the text were not included in the supplied segments.
