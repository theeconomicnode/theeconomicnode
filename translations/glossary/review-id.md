# Translation review: /id/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `da8a67a86215e3bad0a08949116c24ba441a871ffeaa4e291e9cce09095881c5`; 23092 tokens in, 7851 out; about $0.06.

## Verdict

Only after the fixes below. Several definitions leave the calculation or the direction of a comparison unclear, three inline formulas were changed, and a repeated study title shifts a finding about miners’ actions into a claim about their motives.

## Findings

- **F1** (major, segment 2): “Arti ukuran Bitcoin” reads as the meaning of Bitcoin’s size, rather than the meaning of the project’s measures for studying Bitcoin.  
  Proposed fix: Arti metrik Bitcoin dan istilah utama yang kami gunakan, dalam bahasa sederhana, beserta rincian cara kami menghitungnya, keterbatasannya, dan cara mengutip setiap entri.
- **F2** (major, segment 46): “Dari cap waktu blok pertama hingga blok terakhir” specifies a timestamp for the first endpoint but not the last. The denominator is the elapsed time between the two recorded timestamps, not the time until the last block arrives.  
  Proposed fix: Untuk satu periode kesulitan lengkap berisi 2.016 blok: 2.015 selang antarblok dibagi jumlah hari antara cap waktu blok pertama dan cap waktu blok terakhir.
- **F3** (major, segment 72): “Kata dasar” is the Indonesian grammatical term for base words. The label means basic vocabulary, as in the filter “Kosakata dasar.”  
  Proposed fix: Kosakata dasar · Didefinisikan dalam teks studi
- **F4** (critical, segment 89): “100.000.000” and “10.000” localize numeric literals inside protected inline code, making the divisor and class boundaries ambiguous under the formula’s original notation.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F5** (critical, segment 120): “Tidak ada tanda mereka bertindak karena godaan itu” reports no sign of a motive for miners’ actions. The English reports no sign that miners acted on the opportunity.  
  Proposed fix: [Pengaturan ulang tingkat kesulitan penambangan Bitcoin menggoda para penambang. Tidak ada tanda mereka memanfaatkan peluang itu]
- **F6** (critical, segment 133): “Bertindak karena godaan itu” turns the absence of signs that miners acted on the opportunity into an absence of signs about their motive.  
  Proposed fix: [Pengaturan ulang tingkat kesulitan penambangan Bitcoin menggoda para penambang. Tidak ada tanda mereka memanfaatkan peluang itu]
- **F7** (major, segment 142): “Dikurangi garis lurus melalui lima hari sebelumnya” does not identify the fitted value being subtracted, and “angka yang sama” suggests subtracting an identical number rather than repeating the calculation for a mid-period day.  
  Proposed fix: Logaritma natural dari waktu yang dibutuhkan untuk menghasilkan 144 blok terakhir, dikurangi nilai untuk hari terakhir dari garis lurus yang dipasang pada data lima hari sebelumnya. Hasilnya lalu dikurangi dengan nilai yang dihitung dengan cara serupa untuk satu hari di tengah periode, untuk memeriksa apakah perlambatan itu bisa muncul secara kebetulan.
- **F8** (critical, segment 148): “Bertindak karena godaan itu” turns the absence of signs that miners acted on the opportunity into an absence of signs about their motive.  
  Proposed fix: [Pengaturan ulang tingkat kesulitan penambangan Bitcoin menggoda para penambang. Tidak ada tanda mereka memanfaatkan peluang itu]
- **F9** (critical, segment 154): “Didorong maju” can be read as moving the recorded time earlier, as when a scheduled time is dimajukan. The measure concerns a shift toward a later timestamp.  
  Proposed fix: Seberapa jauh waktu yang tercatat pada blok terakhir digeser ke waktu yang lebih akhir daripada waktu yang akan tercatat tanpa pergeseran itu.
- **F10** (major, segment 156): “Selisih antara blok” does not name the time gap, and “angka yang sama” suggests the same numerical value rather than a separately calculated comparison for the other blocks.  
  Proposed fix: Diukur dalam detik per periode, dengan membandingkan selang waktu antara blok terakhir dan blok-blok tetangganya dengan selang waktu yang dihitung dengan cara yang sama untuk blok-blok lain dalam periode itu.
- **F11** (critical, segment 162): “Bertindak karena godaan itu” turns the absence of signs that miners acted on the opportunity into an absence of signs about their motive.  
  Proposed fix: [Pengaturan ulang tingkat kesulitan penambangan Bitcoin menggoda para penambang. Tidak ada tanda mereka memanfaatkan peluang itu]
- **F12** (critical, segment 188): The protected inline-code operand “1,000 sats” was changed to “1.000 sats,” which can be read as a different number in the formula’s original notation.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F13** (critical, segment 202): The protected inline-code operand “10,000 sats” was changed to “10.000 sats,” which can be read as a different number in the formula’s original notation.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F14** (major, segment 212): “Di atas apa yang akan diberikan oleh kebetulan” can read as a claim that the observed share exceeds chance, rather than defining the measure as the share after subtracting the chance estimate.  
  Proposed fix: Proporsi koin yang jumlahnya mendekati angka bulat dalam dolar, setelah dikurangi proporsi yang diperkirakan akan memenuhi kriteria itu secara kebetulan.
- **F15** (major, segment 226): “Kata dasar” names a grammatical category rather than the basic-vocabulary category shown in the filter.  
  Proposed fix: Kosakata dasar · Didefinisikan dalam teks studi
- **F16** (major, segment 237): “Angka jumlah bulat utama kami memakai transaksi ini” blurs the distinction between round amounts themselves and the main statistics calculated about them.  
  Proposed fix: Transaksi nonkonsolidasi dengan satu atau dua output. Statistik utama kami tentang jumlah bulat dihitung menggunakan transaksi jenis ini.
- **F17** (major, segment 239): “Batch memiliki sepuluh output atau lebih” leaves it unclear whether the threshold applies to one transaction or to a batch of several transactions.  
  Proposed fix: Transaksi batch memiliki sepuluh output atau lebih dan dilaporkan secara terpisah.
- **F18** (major, segment 261): “Ukuran hasil yang kami putuskan, sebelum pengujian, cukup besar untuk diperhatikan” can be read as saying that the authors decide the size of the result, rather than deciding in advance what size would be large enough to matter.  
  Proposed fix: Besaran hasil yang, menurut keputusan kami sebelum pengujian, cukup besar untuk dianggap penting.
- **F19** (major, segment 263): “Menyingkirkan suatu efek” can mean removing the effect itself. The English means that the result rules out the possibility of an effect at the relevant size.  
  Proposed fix: Dituliskan dalam protokol yang dibekukan sebelum pengujian konfirmasi dijalankan. Suatu hasil &quot;mengesampingkan kemungkinan adanya&quot; suatu efek jika seluruh intervalnya berada di bawah ambang itu.
- **F20** (critical, segment 267): “Bertindak karena godaan itu” turns the absence of signs that miners acted on the opportunity into an absence of signs about their motive.  
  Proposed fix: [Pengaturan ulang tingkat kesulitan penambangan Bitcoin menggoda para penambang. Tidak ada tanda mereka memanfaatkan peluang itu]
- **F21** (major, segment 298): “Belum terselesaikan, dan disingkirkan” can read as a pending test and a discarded result. The labels describe what the test evidence leaves undetermined or allows the authors to rule out.  
  Proposed fix: Didukung, belum dapat ditentukan, dan dapat dikesampingkan<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F22** (major, segment 299): “Belum terselesaikan, dan disingkirkan” repeats the misleading labels in the accessible link text.  
  Proposed fix: Tautan ke Didukung, belum dapat ditentukan, dan dapat dikesampingkan
- **F23** (major, segment 303): “Lolos aturan” can suggest getting around a rule rather than meeting it, and “sebelum penjalanan” does not clearly identify the test run. “Data tidak dapat menyelesaikannya” and “Disingkirkan” obscure that the latter two labels describe what the evidence can establish, not how a test or result was handled.  
  Proposed fix: Didukung: hasilnya memenuhi aturan yang kami tuliskan sebelum pengujian dijalankan. Belum dapat ditentukan: rentangnya terlalu lebar atau melintasi ambang, sehingga data tidak memberikan jawaban yang pasti. Dapat dikesampingkan: seluruh rentang berada di bawah ambang efek terkecil yang berarti.
- **F24** (major, segment 305): “Belum terselesaikan” suggests that something remains to be completed, while “data tidak cukup untuk menarik kesimpulan” can imply that no conclusion of any kind is possible. The English says the authors could not determine whether the effect was present.  
  Proposed fix: Belum dapat ditentukan bukan berarti tidak ada efek. Artinya, kami tidak dapat menentukannya dari data yang ada.

## Could not verify

- Live behavior was not available from the segments, including whether letter navigation is presented as indexing English or Indonesian headings and whether the citation buttons copy the displayed citation data.
