# Translation review: /tr/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `95f3d599dfbcd1b859499e18f09250fc7b4f879833df1439f0f16c355301ce6a`; 23691 tokens in, 6013 out; about $0.05.

## Verdict

Only after the fixes below. The count-turnover definition describes a different calculation from the English formula, two methodological limitations are misstated, and three inline formulas need to be restored verbatim.

## Findings

- **F1** (major, segment 18): “Geçmişin ardışık dilimleri” suggests that the sampled stretches follow one another. The English says that stretches of history are resampled; it does not require those stretches to be adjacent to one another.  
  Proposed fix: Çalışmalarımızda bu, geçmiş verilerden alınan kesintisiz zaman dilimlerinin yeniden örneklenmesiyle elde edilen, verilerle tutarlı değerler aralığıdır. Gerçek değerin bu aralıkta olma olasılığının yüzde 95 olduğu anlamına gelmez.
- **F2** (critical, segment 50): “Öncekinin damgasından” points to the immediately preceding block. The English limitation concerns timestamps being out of block order and does not restrict the comparison to adjacent blocks.  
  Proposed fix: Zaman damgalarını madenciler belirler. Blok sıralamasında daha sonra gelen bir bloğun zaman damgası, daha önce gelen bir bloğunkinden yaklaşık iki saate kadar daha erken olabilir. Bu fark iki haftaya kıyasla küçüktür. Bu ölçü blokların geliş hızını gösterir; ne kadar dolu olduklarını değil.
- **F3** (major, segment 89): “100.000.000” and “10.000” localize separators inside protected inline code. The formula must match the English verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F4** (critical, segment 101): “Sonuç yıllar üzerinden ortalaması alınır” tells readers to average the resulting ratios across years. The English formula in segment 103 instead puts the mean of the yearly daily averages in the denominator.  
  Proposed fix: Her yıl için banttaki harcanmamış coinlerin günlük sayısının ortalaması alınır. Yıl başına tüketilen coin sayısı, bu yıllık ortalamaların ortalamasına bölünür.
- **F5** (major, segment 142): “Şansa karşı bir kontrol” reads like a safeguard against chance. The English describes checking whether chance could account for the result.  
  Proposed fix: “(şansa karşı bir kontrol)” yerine “(rastlantının sonucu açıklayıp açıklayamayacağını değerlendirmek için)” yazın.
- **F6** (major, segment 188): “1.000 sats” changes the separator inside protected inline code. The formula must match the English verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F7** (major, segment 200): In “10.000 sats altındaki coinler geçemez,” the bare “geçemez” can read as ‘cannot go above 10,000 sats.’ The English says that coins below that amount cannot qualify as round.  
  Proposed fix: Tutarı 10.000 sats'ın altında olan coinler yuvarlak sayılmaz.
- **F8** (major, segment 202): “10.000 sats” changes the separator inside protected inline code. The formula must match the English verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>

## Could not verify

- The rendered page was not provided, so I could not verify that the separately translated accessibility labels are applied or that the letter navigation and copy-citation controls work.
