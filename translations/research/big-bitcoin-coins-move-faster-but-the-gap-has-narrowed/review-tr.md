# Translation review: /tr/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `36fc934f32422a6679ab68b7e8064d48d620a385ba1ece520355ab7df551530b`; 37693 tokens in, 12078 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs corrections to the periods attached to the headline figures, the interpretation of several tests and limitations, and the scope of the holdout and disclosure statements.

## Findings

- **F1** (critical, segment 2): “Fark 2023–25'te yaklaşık 54 kattan 6,5 kata düştü” can place the whole decline within 2023–25. The 54-fold figure is the earlier baseline; 6.5-fold is the figure for 2023–25.  
  Proposed fix: Bitcoin koininin boyutu, ne sıklıkla hareket ettiğini öngörür mü? Büyük koinlerin devir hızı 2014–2025'te çok daha yüksekti; daha önce yaklaşık 54 kat olan fark, 2023–25 döneminde 6,5 kata indi.
- **F2** (major, segment 18): “Her koini sekiz boyut bandına ayırdık” reads as though each coin was divided into eight bands. Each qualifying coin was assigned to one band.  
  Proposed fix: Bu nedenle 1.000 sats veya daha büyük her koini, 1.000–10.000 sats aralığından 100 BTC veya daha büyük koinlere kadar uzanan sekiz boyut bandından birine yerleştirdik.
- **F3** (major, segment 22): “Anlamlı olan en küçük fark” can be read as a statistical-significance threshold. The English describes the smallest difference the authors decided would matter.  
  Proposed fix: Bu, dikkate değer sayılacak en küçük fark olarak önceden belirlediğimiz 2 katlık eşiğin hâlâ üzerindedir.
- **F4** (major, segment 49): “Her koyu adım” does not clearly identify a step from one shade to the next darker shade. The instruction is that successive darkening steps represent roughly the same multiplicative increase.  
  Proposed fix: Renk skalasında her bir koyulaşma adımı, devir hızında yaklaşık aynı katsayıyla artışa karşılık gelir.
- **F5** (major, segment 53): “Anlamlı diye belirlediğimiz” can make the twofold threshold sound like a statistical-significance criterion, particularly after the discussion of sensitivity to particular months.  
  Proposed fix: Bu, dikkate değer bir fark için önceden belirlediğimiz 2 katlık eşiğin çok üzerindedir.
- **F6** (critical, segment 78): “Bunun büyük bir kısmı … kaynaklandı” presents rapid spending as a causal explanation of the busy period. The English says that very large coins spent soon after creation made up a large part of the observed activity.  
  Proposed fix: Oluşturulduktan kısa süre sonra harcanan çok büyük koinler, bu hareketliliğin önemli bir bölümünü oluşturdu.
- **F7** (critical, segment 78): “Harcananlar ortalama 0,7 gündür vardı” reads as an elapsed duration up to the present. The 0.7 days is the mean age of the qualifying coins at the time they were spent.  
  Proposed fix: Harcanan bu koinlerin harcandıkları andaki yaşı ortalama 0,7 gündü. Bu, her koine eşit ağırlık verilen basit bir ortalamadır; dolayısıyla kaç koinin bir gün içinde harcandığını göstermez.
- **F8** (major, segment 78): “Kendi cüzdanları arasındaki” narrows the untested comparison to movements between distinct wallets. The English refers more broadly to internal movement in exchanges' and custodians' wallets.  
  Proposed fix: Çok büyük koinlerin hızla hareket etmesi, <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> ve diğerlerinin borsaların ve saklama kuruluşlarının cüzdanlarında gözlemlediğini anlattığı kurum içi aktarımlara benzeyebilir. Bunu sınamadık ve zincir, bu koinleri kimin hareket ettirdiğini gösteremez.
- **F9** (major, segment 93): “Koinlerin kendi varlıkları” reads as assets owned by the coins. The quantity that is hard to determine is how much these briefly held coins contribute to the bitcoin stock used in the rate calculation.  
  Proposed fix: Saatler içinde yeniden harcanan koinlerin elde tutulan bitcoin miktarına katkısını, zaman bilgisi hafta ve ay düzeyinde olan kayıtlardan kesin olarak belirlemek zordur.
- **F10** (critical, segment 93): “Kanıtlayamaz” frames the limitation as an inability to prove the claim. The English says the data are insufficient to establish the at-least-half attribution, not merely that they fall short of proof.  
  Proposed fix: Yani bu koinler harcanan bitcoin'in yarısından fazlasını oluşturdu, ancak veriler, o dönemin harcama hızının en az yarısının bu koinlere dayandığını ortaya koymaya yetmez.
- **F11** (critical, segment 122): “Örüntüyü yeniden sınamaktan çok” leaves room for the check to count as a fresh test of the pattern. The English says the check shows no return to the busy period rather than testing the pattern afresh.  
  Proposed fix: Bu kontrolü geçmek kolaydı: 2023–25 düzeyi zaten eşiğin çok altındaydı. Dolayısıyla kontrol, örüntüyü yeniden sınamaz; yoğun döneme geri dönülmediğini gösterir.
- **F12** (critical, segment 125): After the list of all four periods, “bu veriler teste kadar ayrı tutuldu” can refer to the whole list. Only the 2026 data were held out.  
  Proposed fix: 100 BTC veya daha büyük koinlerin yıllık devir hızının lolipop grafiği: 2014-19'da 43,7, 2020-22'de 74,4, 2023-25'te 16,8 ve 2026'nın 8 Aralık'a kadarki bölümünde 18,0. Yalnızca 2026 verileri teste kadar ayrı tutuldu.
- **F13** (critical, segment 128): After the list of all four periods, “bu veriler teste kadar ayrı tutuldu” can refer to the whole list. Only the 2026 data were held out.  
  Proposed fix: 100 BTC veya daha büyük koinlerin yıllık devir hızının lolipop grafiği: 2014-19'da 43,7, 2020-22'de 74,4, 2023-25'te 16,8 ve 2026'nın 8 Aralık'a kadarki bölümünde 18,0. Yalnızca 2026 verileri teste kadar ayrı tutuldu.
- **F14** (critical, segment 133): “Örüntünün kalıcı olduğunu” changes persistence through the observed period into permanence. The limitation is that one incomplete year cannot establish that the pattern continued.  
  Proposed fix: Bu, 2023–25 örüntüsünün 8 Aralık 2026'ya kadar sürmüş olmasıyla uyumludur; ancak tamamlanmamış tek bir yıl, örüntünün sürdüğünü ortaya koymaya yetmez.
- **F15** (major, segment 141): “Toplu işlemler” can mean processing several transactions together, rather than batching several sends into a single transaction. “Koin seçimi ve para üstü varsayılanları” also leaves it unclear that defaults apply to both coin selection and change.  
  Proposed fix: Cüzdanların koin seçimi ve para üstü için kullandığı varsayılan ayarlar, birden çok gönderimin tek işlemde toplanması, birleştirme (çok sayıda küçük koinin tek koinde toplanması) ve sabit bitcoin bantları arasında tutarları kaydıran fiyat hareketleri de aynı etkiyi yaratabilir.
- **F16** (major, segment 159): “Zorunlu değil” answers whether spending is required. “Not necessarily” answers whether big holders spending follows from the finding.  
  Proposed fix: Bu, mutlaka büyük koin sahiplerinin harcama yaptığı anlamına gelmez.
- **F17** (critical, segment 161): “Kanıtlayamaz” makes the limitation about proof. The English says the data do not establish that the busy period rested on these coins.  
  Proposed fix: Dolayısıyla veriler, yoğun dönemin bu koinlere dayandığını ortaya koymaya yetmez.
- **F18** (critical, segment 163): “Tek tek belirlenmez” qualifies the disclosure as a ban on identifying addresses, transactions or holders one by one. The English gives an unqualified statement that none is identified.  
  Proposed fix: Hayır. Yalnızca boyut bandına göre günlük toplamlar yayımlanır. Hiçbir adres, işlem veya koin sahibi tespit edilmez.
- **F19** (critical, segment 165): “Herhangi bir düzeltme” narrows the versioning commitment to corrections. The English applies it to any revision.  
  Proposed fix: Yapılacak her değişiklik, bu sürüm korunarak, tarih belirtilen yeni bir sürüm olarak yayımlanır.
- **F20** (major, segment 197): “Yapıya göre düzeltilmiş” leaves the adjustment variable unspecified in this standalone finding. The adjustment is for transaction construction.  
  Proposed fix: İşlem yapısına göre düzeltilmiş yaş farkı, 2014–2022'de 9,63 kattan 2023–2025'te 1,98 kata daraldı (oran 0,21; %95 aralığı 0,15–0,30).
- **F21** (critical, segment 228): “B8 ile b1 devir hızı oranı” does not explicitly identify the numerator and denominator. Reversing them changes whether the threshold is met.  
  Proposed fix: H1 2014–2025'te devir hızının boyuta göre artışı: b8'in devir hızının b1'in devir hızına bölümüne ait %95 aralığının alt sınırı ≥ 2 ve Spearman ρ ≥ 0,7
- **F22** (critical, segment 240): “Harcaması aya göre kesindir” can be read as saying the month of spending is known exactly. The contrast in the English is between exact monthly spending amounts and stock known only within bounds.  
  Proposed fix: Oluşturulduklarında tutarı 10.000 BTC veya üzerinde olan koinlerden her ay ne kadar bitcoin harcandığı kesin olarak bilinir. Bu koinlerin stoku ise yalnızca alt ve üst sınırlar içinde belirlenebilir; çünkü tam zincir kayıtları oluşturulma zamanını 1.000 blokluk bir aralık, harcanma zamanını ise ay düzeyinde kaydeder.
- **F23** (critical, segment 244): “31,9'a karşı 44,7” presents 44.7 as the figure being compared with 31.9, even though this heading is about the earlier, lower figure of 31.9.  
  Proposed fix: <b>Önceki tam zincir hesabı neden daha düşük bir değer verdi (44,7 yerine 31,9):</b>
- **F24** (critical, segment 248): “44,70'e karşı 44,57” and “1,14'e karşı 1,03” leave the method attached to each value unclear and can be read as putting the simple averages in the place of the study's ratios of means.  
  Proposed fix: <b>Değer devir hızı V:</b> 2014–2025'te banttan harcanan toplam sats önce 12'ye, ardından bandın on iki yıllık ortalama günlük stok değerlerinin ortalamasına bölünür. Bu, ortalamaların oranıdır; aşağıdaki tablodaki yıllık oranların basit ortalaması değildir. b8 için ortalamaların oranı 44,70, yıllık oranların basit ortalaması 44,57'dir; b1 için bu değerler sırasıyla 1,14 ve 1,03'tür.
- **F25** (critical, segment 250): “Blok 979.414'te ihraç edilen toplam bitcoin miktarı” can refer to bitcoin issued in that block alone. The denominator is cumulative issuance as of that block height.  
  Proposed fix: T0: Yeniden kurulan stok, 979.414 blok yüksekliğine kadar ihraç edilmiş toplam bitcoin miktarının %99,9'u ile %100'ü arasında olmalı ve hiçbir bantta hiçbir gün negatif stok olmamalı; aksi hâlde test durdurulur. Test geçildi (%99,9996).
- **F26** (major, segment 283): “Önceden sabitlenen anlamlı etki: 2 katı” can be read as a statistical-significance threshold. The English specifies the effect size chosen in advance as meaningful.  
  Proposed fix: Dikkate değer sayılacak etki büyüklüğü önceden 2 kat olarak belirlendi.

## Could not verify

- The rendered page, including chart graphics, any table cells not included in the supplied segments, and how alternate text is displayed.
- The contents or availability of linked pages, files, and archived copies.
