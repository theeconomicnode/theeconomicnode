# Translation review: /tr/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6f799baf3a29a78b23f5c59ff4c4907ae734862c1656daa953f7c8b530c216a1`; 8363 tokens in, 6802 out; about $0.04.

## Verdict

Only after the fixes below. The translation blurs the distinction between what the node records and what can only be inferred, and it changes or obscures several limitations, disclosures, and data definitions.

## Findings

- **F1** (major, segment 1): “Neyi söyler, neyi söylemez” describes what the records do and do not say, rather than what they can and cannot tell us.  
  Proposed fix: Bitcoin'in kendi kayıtları bize neyi söyleyebilir, neyi söyleyemez
- **F2** (critical, segment 2): “Neyin yalnızca çıkarılabildiği” can mean what can merely be extracted from the records. The English distinguishes what can only be inferred from what is recorded directly.  
  Proposed fix: Bir Bitcoin tam düğümünün neleri tam olarak kaydettiği, nelerin ancak çıkarım yoluyla anlaşılabileceği, düğümün neleri hiçbir zaman gözlemleyemeyeceği ve çalışmalarımızın her kanıt türünü nasıl etiketlediği.
- **F3** (major, segment 4): “Neyi söyler, neyi söylemez” loses the distinction between what the records can and cannot tell us.  
  Proposed fix: Bitcoin'in kendi kayıtları bize neyi söyleyebilir, neyi söyleyemez
- **F4** (critical, segment 5): “Ondan yalnızca neyin çıkarılabileceğini” puts the restriction on what can be extracted, rather than on how the evidence can be obtained: by inference only.  
  Proposed fix: Bu not, düğümün neleri tam olarak kaydettiğini, nelerin ancak düğüm verilerinden çıkarım yoluyla anlaşılabileceğini ve düğümün neleri hiçbir zaman göremeyeceğini açıklar.
- **F5** (major, segment 11): “Betik türü” replaces the fixed technical term “script,” which the glossary requires to remain unchanged.  
  Proposed fix: (script türü)
- **F6** (critical, segment 14): “Şimdiye kadar oluşturulmuş her çıktıdan harcanmış her çıktıyı çıkarmak” reads as subtracting each spent output from each created output, using outputs up to the present. The English describes a set difference as of the block being examined.  
  Proposed fix: En açık örnek coin stokudur: herhangi bir blok itibarıyla, o ana kadar oluşturulmuş çıktılar kümesinden o ana kadar harcanmış çıktılar çıkarıldığında, her birinin yaşı ve büyüklüğüyle birlikte harcanmamış coinlerin tam kümesi elde edilir.
- **F7** (critical, segment 16): “Önceki on bir bloğun medyanı” does not specify that the median is taken over timestamps. “Ancak kesin değildir” can also be read as qualifying the rules rather than the timestamp.  
  Proposed fix: Bitcoin'in kuralları zaman damgasını belirli sınırlar içinde tutar (zaman damgası önceki on bir bloğun zaman damgalarının medyanından daha geç ve ağın saatinden en fazla iki saat ileride olmalıdır), ancak bu sınırlar zaman damgasını kesin kılmaz.
- **F8** (major, segment 17): “Onay bekleyen işlemleri (mempool)” drops “its” and can imply that a node sees all pending transactions, rather than those in its own mempool.  
  Proposed fix: Bir düğüm, kendi mempool'undaki onay bekleyen işlemleri yalnızca onay bekledikleri sürece görür ve bunların geçmişini tutmaz.
- **F9** (critical, segment 18): “Yalnızca neyin çıkarılabildiği” does not clearly say that inference is the only way to obtain this kind of evidence.  
  Proposed fix: Ancak çıkarım yoluyla anlaşılabilecekler
- **F10** (major, segment 20): “Bir işlem ne zaman ödeme değildir” replaces the English title of the linked publication. The glossary requires the English title followed by the Turkish title in square brackets.  
  Proposed fix: (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [Bir işlem ne zaman ödeme değildir?]).
- **F11** (critical, segment 21): “Kimseyi tanımlamaya da çalışmayız” says the authors do not try to describe or define anyone. The disclosure is that they do not try to establish anyone's identity.  
  Proposed fix: Çalışmalarımız coinleri ve işlemleri ele alır, kişileri asla ele almaz; kimsenin kimliğini belirlemeye de çalışmayız.
- **F12** (major, segment 23): “Ekonomik bir davranışı çıkarmak” does not clearly express that the proxy is used to draw an inference about economic behavior.  
  Proposed fix: Bir çalışma bu türden bir ölçü kullandığında, bu ölçü <b>vekil ölçü</b> olarak etiketlenir: ekonomik davranış hakkında çıkarım yapmak için kullanılan ve doğrudan gözlemlenenlerden ayrı tutulan dolaylı bir ölçüdür.
- **F13** (major, segment 25): “Kimse bitcoin ile fiyatlandırıyor mu?” can suggest using bitcoin as a means of payment. The cited title asks whether prices are denominated in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Bitcoin cinsinden fiyat belirleyen var mı?]
- **F14** (critical, segment 26): “Bu not” makes the disclosure apply specifically to this methods note. The English says “the article” in a paragraph about the studies and does not explicitly identify it as this note.  
  Proposed fix: Makale, bir vekil ölçüyü veya dışarıdan elde edilen bir sonucu hiçbir zaman doğrudan gözlemlenmiş bir bulgu gibi sunmaz.
- **F15** (major, segment 28): “Borsalar gibi emanet hesapların içinde” makes exchanges themselves examples of accounts. The example is payments within accounts held by custodial services such as exchanges.  
  Proposed fix: Lightning üzerinden veya fonların bir hizmet sağlayıcı tarafından saklandığı hesaplarda (örneğin borsa hesaplarında) yapılan ödemeler, yalnızca bu ödemeleri fonlayan ya da bunların hesaplaşmasını sağlayan işlemler aracılığıyla görülebilir.
- **F16** (critical, segment 31): “Etraflarından tahmin yürütmek” obscures the disclosure that the authors state these limitations rather than trying to work around them with estimates.  
  Proposed fix: Bunlar çaba eksikliği değil, verinin sınırlılıklarıdır; bu yüzden bunları tahminlerle aşmaya çalışmak yerine açıkça belirtiriz.
- **F17** (major, segment 33): “Kimse bitcoin ile fiyatlandırıyor mu?” can suggest payment in bitcoin rather than setting prices denominated in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Bitcoin cinsinden fiyat belirleyen var mı?]
- **F18** (critical, segment 33): “Her UTC günü, işlem biçimi ve dolar boyut sınıfı için bir satır” can be read as a separate row for each dimension. The table has one row per combination, and the size class refers to monetary amounts in dollars.  
  Proposed fix: Çalışmanın günlük tablosunda UTC günü, işlem biçimi ve dolar cinsinden tutar sınıfının her birleşimi için bir satır vardır.
- **F19** (major, segment 48): The Turkish title in brackets, “neyi söyler, neyi söylemez,” loses the distinction between what the records can and cannot tell us.  
  Proposed fix: [Bitcoin'in kendi kayıtları bize neyi söyleyebilir, neyi söyleyemez]

## Could not verify

- Segment 26: The supplied English does not establish whether “the article” refers to this note or to a study article. The proposed wording leaves that reference open.
