# Translation review: /id/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `41732972d1629e83dfbc85f24a47572148aeed712a40a52a23903cab07727ebd`; 23133 tokens in, 5833 out; about $0.05.

## Verdict

Only after the fixes below. Three formulas alter protected inline code, and the wording of several definitions blurs the distinction between an effect being ruled out, a result being unresolved, and an effect being absent.

## Findings

- **F1** (critical, segment 89): The inline formula changes `100,000,000` and both instances of `10,000` to period-grouped forms. Indonesian number formatting applies to prose, not to the protected formula containing the conversion factor and class boundaries.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F2** (major, segment 186): “Koin yang jumlahnya dibagi 1.000 sats tidak menyisakan sisa” can be read as saying that dividing a coin's amount by 1,000 sats always leaves no remainder. The English selects only coins for which the division leaves no remainder.  
  Proposed fix: Koin yang jumlahnya habis dibagi 1.000 sats.
- **F3** (critical, segment 188): The protected inline formula changes the divisor from `1,000 sats` to `1.000 sats`, which can be read as one sat in the formula's original notation.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F4** (major, segment 200): “Koin yang jumlahnya dibagi 10.000 sats tidak menyisakan sisa” can be read as saying that division by 10,000 sats always leaves no remainder, rather than selecting only coins whose amounts are exactly divisible by 10,000 sats.  
  Proposed fix: Koin yang jumlahnya habis dibagi 10.000 sats. Koin di bawah 10.000 sats tidak bisa lolos.
- **F5** (critical, segment 202): The protected inline formula changes the divisor from `10,000 sats` to `10.000 sats`, which can be read as ten sats in the formula's original notation.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F6** (critical, segment 263): “Mengesampingkan kemungkinan adanya” can imply ruling out the existence of an effect altogether. The English defines what is ruled out by reference to the minimum effect size, not to whether any effect exists.  
  Proposed fix: Dituliskan dalam protokol yang dibekukan sebelum pengujian konfirmasi dijalankan. Suatu hasil &quot;mengesampingkan&quot; suatu efek jika seluruh intervalnya tetap di bawah ambang tersebut.
- **F7** (critical, segment 298): “Dapat dikesampingkan” means “can be ruled out.” The English label “ruled out” names a result already reached, not a possibility.  
  Proposed fix: Didukung, belum dapat ditentukan, dan dikesampingkan<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F8** (major, segment 299): The standalone link label repeats “dapat dikesampingkan,” referring to a possible exclusion rather than the actual result category.  
  Proposed fix: Tautan ke Didukung, belum dapat ditentukan, dan dikesampingkan
- **F9** (critical, segment 303): “Dapat dikesampingkan” makes the outcome sound merely possible even when the entire interval meets the stated rule. “Ruled out” is the outcome assigned in that case.  
  Proposed fix: Dikesampingkan: seluruh rentang tetap di bawah efek terkecil yang berarti.
- **F10** (critical, segment 305): “Kami tidak dapat memastikannya” can mean that the authors reached a tentative determination but could not be certain. “We could not tell” says they could not determine the answer.  
  Proposed fix: Belum dapat ditentukan tidak sama dengan tidak ada efek. Artinya, kami tidak dapat menentukannya dari data yang ada.
- **F11** (major, segment 314): “Apa yang dibayar” asks what was paid, rather than what rate was paid for block space. It can be read as asking about the form or total amount of the payment.  
  Proposed fix: Tarif yang dibayar untuk ruang dalam blok oleh sepersepuluh transaksi termurah, transaksi di posisi tengah, atau sepersepuluh transaksi termahal, selama periode dua minggu.
- **F12** (major, segment 316): The construction “nilai tengah, dari blok-blok …, dari tarif biaya setiap blok” obscures what the median is taken over. The English takes one fee rate at the chosen percentile from each eligible block, then takes the median of those rates.  
  Proposed fix: Untuk satu periode kesulitan dan satu persentil (ke-10, ke-50, atau ke-90), kami mengambil tarif biaya pada persentil tersebut dari setiap blok dalam periode itu yang berisi setidaknya dua transaksi, lalu mengambil median dari tarif-tarif tersebut. Tarif biaya dinyatakan dalam sats per virtual byte, yaitu satuan ruang dalam blok.

## Could not verify

Nothing listed.
