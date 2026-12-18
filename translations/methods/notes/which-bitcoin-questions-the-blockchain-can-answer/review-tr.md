# Translation review: /tr/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2c9fae8afed8590fe6ba853b2ec77583a799fd6d97d5998279c4eaf457ede421`; 10311 tokens in, 4004 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to restore the scope of the public record in the description and clarify how questions are classified, which data the studies use, and why fee bidding requires outside data.

## Findings

- **F1** (major, segment 2): “Bitcoin kaydının” omits that the record is public. “Zincir üstü iddialara uygulanışı” also loses the promise to explain how the reader can apply the framework to any on-chain claim.  
  Proposed fix: Bitcoin'in herkese açık kaydının hangi soruları yanıtlayabildiğini ve hangilerini yanıtlayamadığını gösteren dört kategorili bir çerçeve. Bu çerçeveyi bir çalışma tasarlamadan önce nasıl kullandığımızı ve zincir üstü herhangi bir iddiaya nasıl uygulayabileceğinizi açıklıyoruz.
- **F2** (major, segment 5): “Dört sınır türünden birine göre sınıflandırırız” makes one of the types sound like the criterion used for classification. The English says the question is assigned to one of the four types.  
  Proposed fix: Bir çalışma tasarlamadan önce, çalışmanın sorusunu dört sınır türünden birine yerleştiririz; bu dört türe birlikte gözlemlenebilirlik sınırı diyoruz.
- **F3** (major, segment 33): “Çalışmanın ayıklanmış verisinde” suggests that the data was cleaned or filtered. The limitation is that the required data is not in the extract used for the study, regardless of how that extract was prepared.  
  Proposed fix: Replace “çalışmanın ayıklanmış verisinde bulunmayan veriye” with “çalışma için çıkarılan veri kümesinde yer almayan verilere”.
- **F4** (major, segment 34): “Hangi ayıklanmış veriye” suggests identifying a cleaned or filtered dataset. The English says to identify the particular data extract the result rests on.  
  Proposed fix: Replace “bir sonucun hangi ayıklanmış veriye dayandığını belirtiriz” with “bir sonucun, çıkarılan veri kümelerinden hangisine dayandığını belirtiriz”.
- **F5** (major, segment 37): “Ücret teklifleri başka bir örnektir” names the bids themselves rather than the bidding process. This blurs the distinction between the fees recorded on-chain and the preceding bidding activity that requires archived data to study.  
  Proposed fix: İşlem ücreti teklif etme süreci de buna bir örnektir.

## Could not verify

Nothing listed.
