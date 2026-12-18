# Translation review: /tr/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `571d37f1e8f40b1fce1ebd2af8d6f91108f8c541af3192fe9f5a431b2ccd783f`; 8803 tokens in, 4502 out; about $0.03.

## Verdict

Only after the fixes below. The translation should preserve the distinction between batching and payment, keep the limits on what the data can show, and state clearly which outputs the reported shares count.

## Findings

- **F1** (major, segment 2): “Toplu ödeme” names a kind of payment rather than the practice of putting multiple outputs in one transaction. The description needs to name the practice, not label the outputs as payments.  
  Proposed fix: Zincir üzerindeki çıktılar neden ödeme değildir? Para üstü, ödemelerin toplu işlenmesi, birleştirme ve kendine aktarımlar Bitcoin ölçümlerini nasıl çarpıtır ve çalışmalarımız bunları nasıl ele alır?
- **F2** (major, segment 15): “Saklama hesaplarının içinde” can suggest accounts used specifically for storage rather than accounts held with a custodian. “Bunlara ilişkin hesaplaşmayı sağlayan” also obscures that the transactions settle the payments.  
  Proposed fix: Bazı ödemeler ise hiç zincir üzerinde gerçekleşmez: Lightning üzerinden veya bir saklama hizmeti sağlayıcısı nezdinde tutulan hesaplarda yapılan ödemeler, yalnızca bu ödemeleri fonlayan ya da bunların mutabakatını gerçekleştiren işlemler aracılığıyla görülebilir.
- **F3** (major, segment 24): “Dolar tutarları için toplu yapılan daha fazla para çekme” makes the dollar amounts sound like the reason for batching. The alternative explanation is simply that more withdrawals in dollar-denominated amounts were batched.  
  Proposed fix: Dolar karşılığı yuvarlak olan çıktıların artması, daha fazla kişinin dolar cinsinden tutar seçtiği ya da yalnızca dolar cinsinden tutarlarda daha çok para çekme işleminin toplu olarak işlendiği anlamına gelebilir.
- **F4** (critical, segment 29): “Dolar payını da bitcoin payını da kaydırabileceğini” can be read as saying change can shift both shares together. The English says it can shift either share.  
  Proposed fix: Bu nedenle çalışma, para üstü dahil her çıktıyı sayar ve para üstünün dolar payını ya da bitcoin payını değiştirebileceğini, verilerin ise para üstünü diğer çıktılardan ayıramadığını açıkça belirtir.
- **F5** (major, segment 33): “Hangi çıktı grubunu kapsadıklarını” limits the reporting rule to groups of outputs. The English says headline numbers identify their population; outputs are the example, not a restriction.  
  Proposed fix: Öne çıkarılan sayılar için hangi grubu kapsadıkları belirtilir; örneğin, “basit işlemlerde değeri 100 doların altında olan çıktılar”.
- **F6** (critical, segment 35): “Dolar cinsinden seçilen tutarlarla tutarlı” can be read as agreement with a set of amounts already known to have been chosen in dollars. The English says the count is consistent with the interpretation that the amounts were chosen in dollars.  
  Proposed fix: Davranışa ilişkin yorumlar (“tutarların dolar cinsinden seçilmiş olmasıyla uyumlu”) yorum olarak belirtilir ve sayılanlardan ayrı tutulur.
- **F7** (major, segment 37): “Her biçimin çıktılar içindeki payını” leaves the numerator as the transaction shape itself. The script reports the proportion of all outputs that belong to transactions of each shape.  
  Proposed fix: Aşağıdaki betik yalnızca Python'un standart kütüphanesini kullanır ve her işlem biçimi için, o biçime ait çıktıların tüm çıktılar içindeki payını ve o biçime ait çıktılardan 10.000 sats tutarının tam katı olanların payını yazdırır:

## Could not verify

- The table's data rows and the Python script body were not included in the supplied segments.
