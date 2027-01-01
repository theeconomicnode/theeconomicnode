# Translation review: /tr/subscribe/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c059e5104066bcb1ff3fb03676afcdc7adc17f4a68eaf54bf53e798caa5fc945`; 12327 tokens in, 736 out; about $0.03.

## Verdict

Yes. The Turkish translation is faithful enough to publish as a labelled translation. No critical or major issues were found.

## Findings

None.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [2, 4, 7, 17] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Publish as a labelled translation only after the fixes below. The revisions clarify the role of each finding, distinguish emailing from posting, and make clear that the published study text is what the AI-generated voice reads.

- **F1** (major, segment 4): In “Parayı Bitcoin üzerinden anlamak, her seferinde bir bulgu,” the detached phrase “her seferinde bir bulgu” does not clearly convey that each finding is one step toward understanding money.  
  Proposed fix: Bitcoin üzerinden parayı anlamak: her bulguyla bir adım daha.
- **F2** (major, segment 4): “E-postayı ve paylaşımları yalnızca İngilizce gönderiyoruz” says that both emails and posts are sent, losing the distinction between sending emails and publishing posts.  
  Proposed fix: E-postalarımızı yalnızca İngilizce gönderiyor, paylaşımlarımızı da yalnızca İngilizce yayımlıyoruz.
- **F3** (major, segment 17): “Yayımlanmış metninden yapay zekâ tarafından üretilmiş bir sesle” can make the published text sound like the source used to generate the voice. In English, it is the text that the AI-generated voice reads aloud.  
  Proposed fix: Her çalışmanın yayımlanmış metni, yapay zekânın ürettiği bir sesle okunur. <a href="/podcast/">Podcast hakkında</a>.

## Minimal-diff review, 2026-12-30

Segments [2, 4] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description drops the promise never to send trading signals, and both the description and the body need to distinguish bitcoin moved on the blockchain from bitcoin used for a payment.

- **F4** (critical, segment 2): “Fiyat görüşü yok” omits trading signals and replaces “We never send” with a statement of absence rather than an explicit commitment about what the newsletter sends.  
  Proposed fix: Fiyatlara ilişkin görüş veya alım satım sinyali asla göndermeyiz.
- **F5** (major, segment 2): In this standalone description, “bitcoin'in nasıl harcandığı” can be read as referring only to payments. The required first-use gloss is missing.  
  Proposed fix: bitcoin'in nasıl harcandığı (yani, ödeme olsun ya da olmasın, blokzincir üzerinde nasıl aktarıldığı)
- **F6** (major, segment 2): “Ücretlerin maliyeti” can suggest a separate cost associated with the fees rather than how much the fees themselves are.  
  Proposed fix: ücretlerin ne kadar tuttuğu
- **F7** (major, segment 4): At the first use in the page body, “daha az harcanıp harcanmadığı” lacks the gloss distinguishing movement on the blockchain from payment. Readers who do not see the standalone description could infer that the study measures payments.  
  Proposed fix: After the sentence ending “tek bir sade soruyu sınar,” add: Burada “harcanmak”, bitcoin'in blokzincir üzerinde aktarılması demektir; bu aktarımın bir ödeme olması gerekmez.

## Minimal-diff review, 2026-12-31

Segments [2, 4, 17] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description omits the promise never to send trading signals, and both the standalone description and the body need to clarify that spending means moving bitcoin, not necessarily making a payment.

- **F8** (critical, segment 2): “Fiyat görüşü yok” omits trading signals and does not preserve the explicit promise never to send either kind of content.  
  Proposed fix: Fiyata ilişkin görüş ya da alım satım sinyali hiçbir zaman göndermeyiz.
- **F9** (major, segment 2): “bitcoin'in nasıl harcandığı” can suggest purchases or payments. The standalone description omits the required first-use gloss that explains what is measured.  
  Proposed fix: Replace “bitcoin'in nasıl harcandığı” with “bitcoin'in nasıl harcandığı (yani ödeme olsun ya da olmasın, Bitcoin ağında nasıl aktarıldığı)”.
- **F10** (major, segment 4): “bitcoin'in eskisinden daha az harcanıp harcanmadığı” lacks the first-use gloss in the body, so readers may take the example to be about payments rather than movements of bitcoin.  
  Proposed fix: After the sentence ending in “sınar”, add: “Burada harcanmak, Bitcoin ağında aktarılmak demektir; bu aktarımın ödeme olması gerekmez.”
