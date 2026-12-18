# Translation review: /tr/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `655d789af0508dae0a82dd36f03562bd2a55c6b91776f01c641806e1f043c9b7`; 8413 tokens in, 3342 out; about $0.03.

## Verdict

Only after the fixes below. The translation presents inference as knowledge in the description and obscures which fee bids are absent from the blockchain, how off-chain payments are visible, and how the example table groups amounts in dollars.

## Findings

- **F1** (critical, segment 2): “neyin ancak çıkarımla bilindiği” says what is known through inference. The English says what can only be inferred, without presenting the inference as established knowledge.  
  Proposed fix: neler hakkında ancak çıkarım yapılabileceği
- **F2** (critical, segment 17): “değiştirilen” can mean bids that were modified. The stated limitation concerns bids that were replaced by other bids or were never confirmed.  
  Proposed fix: Geçmiş kuyruklar ile yerini başka tekliflere bırakan ya da hiç onaylanmayan ücret teklifleri blokzincirde yer almaz.
- **F3** (major, segment 28): “emanet hesaplarda” can be read as referring to escrow accounts rather than accounts held by a custodian. “sonuçlandıran” also obscures that the visible transactions settle the off-chain payments, rather than merely completing them.  
  Proposed fix: <b>Zincir dışı ödemeler.</b> Lightning üzerinden veya borsa gibi saklama hizmeti sunan platformlardaki hesaplar üzerinden yapılan ödemeler, yalnızca bu ödemeleri fonlayan ya da bunların zincir üzerinde mutabakatını sağlayan işlemler aracılığıyla görünür.
- **F4** (major, segment 33): “dolar boyut sınıfı” does not clearly identify the table’s third grouping variable: the size class of the amount expressed in dollars.  
  Proposed fix: UTC günü, işlem biçimi ve dolar cinsinden tutar sınıfının her birleşimi için bir satır vardır

## Could not verify

Nothing listed.
