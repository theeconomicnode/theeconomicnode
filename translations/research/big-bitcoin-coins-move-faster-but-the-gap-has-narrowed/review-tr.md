# Translation review: /tr/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7014b7c030a24949750d20b7c0efc2ae6e21c422885ec3541bef6d7425dc3cda`; 38943 tokens in, 9509 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish differences in turnover from differences in coin size, identify the bands being compared in the fitted ratios, and preserve the exact scope of the held-out data, coverage dates, and literature search. The authors should also clarify what “outside review” means in segment 242 before publication.

## Findings

- **F1** (major, segment 12): “sekiz boyutun tamamından tek bir doğru geçirdiğimizde” suggests that the line passes through every observed value. The comparison uses one line fitted to the data for all eight bands.  
  Proposed fix: sekiz boyut bandının verilerinin tümüne tek bir doğru uydurduğumuzda
- **F2** (major, segment 21): “güçlü bir boyut farkı” reads as a difference in the sizes themselves. The heading refers to a persistent difference in activity between sizes.  
  Proposed fix: Koin boyutlarına göre devir hızı her yıl belirgin biçimde farklıydı
- **F3** (critical, segment 54): “Boyut farkı 2022'den sonra daraldı” can be read as saying that the coin sizes themselves became closer. The chart shows that their turnover rates became closer.  
  Proposed fix: Boyut bantları arasındaki devir hızı farkı 2022'den sonra daraldı
- **F4** (major, segment 98): “en büyük–en küçük oran” does not identify what is largest and smallest. The fitted ratio compares the turnover rates at the largest and smallest coin-size bands, not the highest and lowest rates seen in the chart.  
  Proposed fix: uyum doğrusuna göre en büyük boyut bandının devir hızının en küçük bandınkine oranı
- **F5** (major, segment 107): “en büyük–en küçük oran” leaves the endpoints of this standalone statistic unclear. They are the largest and smallest coin-size bands, not the maximum and minimum across periods.  
  Proposed fix: Uyum doğrusuna göre en büyük boyut bandının devir hızının en küçük bandınkine oranı: 2014–19'da 54×, 2020–22'de 38×, 2023–25'te 6,5×.
- **F6** (major, segment 108): “en büyük–en küçük oran” does not identify what is largest and smallest. The fitted ratio compares the turnover rates at the largest and smallest coin-size bands.  
  Proposed fix: uyum doğrusuna göre en büyük boyut bandının devir hızının en küçük bandınkine oranı
- **F7** (major, segment 117): “en büyük–en küçük oran” leaves the endpoints of this standalone statistic unclear. They are the largest and smallest coin-size bands.  
  Proposed fix: Uyum doğrusuna göre en büyük boyut bandının devir hızının en küçük bandınkine oranı: 54×, 38×, 6,5×.
- **F8** (critical, segment 125): “Yalnızca son dönem” adds an exclusive claim about the other periods. The English identifies the 2026 data as held out without making that additional claim in this description.  
  Proposed fix: 2026'nın 8 Aralık'a kadarki verileri teste kadar ayrı tutuldu.
- **F9** (critical, segment 128): “Yalnızca son dönem” adds an exclusive claim about the other periods. The English identifies the 2026 data as held out without making that additional claim in this description.  
  Proposed fix: 2026'nın 8 Aralık'a kadarki verileri teste kadar ayrı tutuldu.
- **F10** (critical, segment 133): “8 Aralık 2026'ya kadar” leaves room to read December 8 as an excluded endpoint. “Through December 8” explicitly includes that day.  
  Proposed fix: Bu, 2023–25 örüntüsünün 8 Aralık 2026 günü de dâhil olmak üzere sürdüğüyle uyumludur; ancak tamamlanmamış tek bir yıl, örüntünün sürdüğünü ortaya koymaya yetmez.
- **F11** (major, segment 144): “büyük banknotlar” can refer to physically large notes. Here the comparison is about banknotes of high denomination, which is the basis for the analogy with bitcoin coin sizes.  
  Proposed fix: yüksek kupürlü banknotların yaygın olarak birikim amacıyla tutulduğunu
- **F12** (major, segment 163): “Hiçbir adres, işlem veya sahip tespit edilmez” can imply that the analysis does not detect any transactions. The disclosure is that no individual address or transaction is identified and no holder is identified.  
  Proposed fix: Hiçbir adres veya işlem tek tek belirtilmez; hiçbir sahibin kimliği belirlenmez.
- **F13** (critical, segment 183): “en büyük–en küçük oran” does not name the size-band endpoints and can be confused with the separate “maks/min” statistic. “Üstel değeri” also leaves the exponential operation less precise than the explicit English “exp”.  
  Proposed fix: H2 uyum doğrusuna göre en büyük boyut bandının devir hızının en küçük bandınkine oranı (b1–b8 boyunca devir hızının doğal logaritmasına uydurulan doğrunun eğimi için exp(7 × eğim))
- **F14** (critical, segment 199): “2014–2025 boyunca ... 39,1 idi” can be read as saying that the ratio stayed at 39.1 throughout the period. The figure is for the period taken as a whole, not for each year.  
  Proposed fix: 2014–2025 dönemi bir bütün olarak alındığında b8 devir hızının b1 devir hızına oranı 39,1'di (27,0–56,5, ay bootstrap); sekiz bant için Spearman ρ 1,00'dı.
- **F15** (critical, segment 200): “en büyük–en küçük devir hızı oranı” can be read as the ratio of the maximum and minimum turnover rates. The first statistic compares fitted rates at the largest and smallest size bands; “maks ÷ min” then compares those ratios across periods.  
  Proposed fix: Uyum doğrusuna göre en büyük boyut bandının devir hızının en küçük bandınkine oranı 53,9 (2014–19), 38,5 (2020–22) ve 6,5 (2023–25) idi; bu dönemsel oranların en büyüğünün en küçüğüne oranı 8,3'tü (5,9–11,3).
- **F16** (critical, segment 231): “en büyük–en küçük oran” leaves the fitted ratio’s endpoints implicit, even though the test separately takes a maximum and a minimum across periods. “Üstel değeri” should also retain the explicit exp operation.  
  Proposed fix: H2 döneme bağımlılık: uyum doğrusuna göre en büyük boyut bandının devir hızının en küçük bandınkine oranı (b1–b8 boyunca devir hızının doğal logaritmasına uydurulan doğrunun eğimi için exp(7 × eğim)) dönemler arasında en az 2 kat farklıdır (ölçüt: dönemsel oranların en büyüğünün en küçüğüne bölümü için %95 aralığının alt sınırı).
- **F17** (major, segment 240): “10.000 BTC veya daha büyük oluşturulmuş koinlerin harcanan miktar” is grammatically broken and obscures what is known exactly. It is the monthly bitcoin value spent from coins created with at least 10,000 BTC, not the number of those coins.  
  Proposed fix: oluşturulduklarında 10.000 BTC veya daha yüksek tutara sahip olan koinlerden harcanan bitcoin miktarı her ay için kesin olarak bilinir
- **F18** (critical, segment 242): “harici inceleme” resolves the ambiguous “outside review” as an external review, which can imply that an outside reviewer performed the check. The English may instead mean that the check was outside the scope of the review. That distinction affects the review disclosure.  
  Proposed fix: If the check was outside the scope of the review: <b>Sınırların çalıştırma sonrası kontrolü (inceleme kapsamı dışında):</b> If the check was part of an external review: <b>Sınırların çalıştırma sonrası kontrolü (harici inceleme kapsamında):</b>
- **F19** (critical, segment 242): “yalnızca Kasım'a kadar” may exclude November. The English says the figures could be aligned through November, including that month.  
  Proposed fix: 2026 için 10.000+ BTC rakamları kesim tarihiyle yalnızca kasım ayı sonuna kadar uyumlu hâle getirilebildi; bu nedenle sayfada bu koinler için 2026 payı veya yaşı gösterilmez.
- **F20** (critical, segment 243): “2025'e kadar” and “Kasım 2026'ya kadar” leave both endpoints ambiguous. The English includes all of 2025 for the cohort records used in the analysis and includes November 2026 for the grid check.  
  Proposed fix: 10.000+ BTC kohort kayıtları: 0–979.718 arasındaki bloklar; kayıtlar 2025 sonuna kadar, gün sonu ızgarası kontrolü içinse Kasım 2026 sonuna kadar kullanıldı.
- **F21** (major, segment 246): “ln devir hızındaki değişim” leaves it unclear whether the logarithm is taken before or after calculating the change. The analysis decomposes the change in log turnover.  
  Proposed fix: Devir hızının doğal logaritmasındaki değişim, harcamadaki değişim ve stoktaki değişim olmak üzere iki bileşene ayrıldı.
- **F22** (major, segment 248): “aynı ortalamaların oranı” says the averages are the same. The English says the calculation is the same, but uses coin counts in place of sats.  
  Proposed fix: <b>Sayı devir hızı (keşif amaçlı):</b> Ortalamaların oranı aynı yöntemle, sats yerine koin sayıları kullanılarak hesaplanır.
- **F23** (major, segment 298): “devir hızı ölçen bir çalışma bulamadık” makes the object of the search a study. The English says the authors did not find the specified measurement in the work they reviewed, regardless of publication type.  
  Proposed fix: İncelediğimiz kaynaklarda, Bitcoin'in tarihi boyunca her koin boyutu için o boyut bandının stokuna göre hesaplanan bir devir hızı ölçümü bulamadık.
- **F24** (major, segment 299): “harcanmamış koin kümesini tek bir anda betimledi” places the act of describing at one moment. The cited work describes a snapshot of the unspent coin set at one point in time.  
  Proposed fix: <a href="https://discovery.ucl.ac.uk/id/eprint/10063357/1/utxo_analysis-v2.pdf">Delgado-Segura ve ortak yazarları</a> belirli bir andaki harcanmamış koin kümesini betimledi
- **F25** (critical, segment 299): “ücretli erişimli panolar aranmadı” can mean the authors did not look for paywalled dashboards. The stated limitation is that they did not search the contents of those dashboards.  
  Proposed fix: ücretli erişimli panoların içeriği taranmadı.

## Could not verify

- Segment 242 does not establish whether “outside review” means outside the scope of the review or as part of an external review. The authors need to confirm which wording is intended.
- The supplied segments allow comparison of the chart text and HTML, but not verification of how the charts, alternative text, and links appear on the rendered page.
