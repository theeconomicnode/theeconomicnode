# Translation review: /tr/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `6943c6a976862af285bba3f6b6cee025824bd79936ab89cebe5420a8ff2cf6b4`; 39276 tokens in, 9028 out; about $0.08.

## Verdict

Only after the fixes below. The search description drops the main qualification, and several passages obscure what was measured, what was compared, or what the corrected data show.

## Findings

- **F1** (major, segment 1): “Küçük parçalar” does not identify the pieces as bitcoin when the title appears on its own. “Harcanıyor” also replaces the source’s broader wording about movement.  
  Proposed fix: Küçük bitcoin parçaları daha sık hareket ediyor; bitcoin genelinde ise hareket azaldı
- **F2** (critical, segment 2): “Nedeni belirsiz” says the cause is unknown. The English leaves a narrower question unresolved: how much of the slowdown is attributable to the coins being older. “Parçalar” also fails to name bitcoin pieces explicitly in this standalone description.  
  Proposed fix: Küçük bitcoin parçaları (0,01 BTC'nin altındakiler), 2013–16'da aynı yaştaki bitcoin parçalarının harcandığından daha sık harcanıyor. Bitcoin genelinde ise harcama azaldı; bu düşüşün ne kadarının yalnızca parçaların yaşlanmasından kaynaklandığı henüz belirlenemedi.
- **F3** (major, segment 26): “Başlangıç referans dönemi” introduces an unexplained label. The standalone alt text does not identify the years used for the age-matched comparison, although segment 25 supplies them.  
  Proposed fix: 2014–2026 çizgi grafiği: bitcoin parçalarının tutarına göre, parça başına yıllık harcama sayısının 2013–16'daki aynı yaştaki parçalara kıyasla farkı. 0,01 BTC'nin altındaki parçalarda fark 2018'den itibaren sıfırın üzerinde ve 2023–25'te yaklaşık +0,18; daha büyük parçalarda sıfıra yakın veya sıfırın altında.
- **F4** (major, segment 31): “Başlangıç referans dönemi” introduces the same unexplained label in the second copy of the alt text.  
  Proposed fix: 2014–2026 çizgi grafiği: bitcoin parçalarının tutarına göre, parça başına yıllık harcama sayısının 2013–16'daki aynı yaştaki parçalara kıyasla farkı. 0,01 BTC'nin altındaki parçalarda fark 2018'den itibaren sıfırın üzerinde ve 2023–25'te yaklaşık +0,18; daha büyük parçalarda sıfıra yakın veya sıfırın altında.
- **F5** (critical, segment 38): “Diğer iki büyüklük sınıfından yüksek olanınkinin” can make the comparator sound like the class with the larger bitcoin amounts. The +0.22 is a gap against the higher of the two other classes’ age-adjusted results, per coin per year.  
  Proposed fix: Küçük coin'ler ile diğer tutar grupları arasındaki fark, son çalıştırmadan önce belirlediğimiz eşiği geçti (küçük coin'lerde, aynı yaş için 2013–16'ya kıyasla yıllık ek harcama sayısı, diğer iki tutar grubundaki karşılık gelen değerlerin yüksek olanını coin başına yılda +0,22 aştı; aralık +0,14 ile +0,33).
- **F6** (major, segment 63): “Mevcut coin'lerden ... bu coin'lerdeki” can make a standalone chart subtitle sound as though it refers to different cryptoassets, rather than separate pieces of bitcoin. That obscures the denominator.  
  Proposed fix: Mevcut bitcoin parçalarından yılda harcanan miktarın bu parçalardaki toplam bitcoin miktarına oranı, 2012–2026
- **F7** (major, segment 121): “Soldan sağa coin'ler yaşlanır” can read as the same coins aging over time. The horizontal axis instead groups coins by age; each line represents a separate period.  
  Proposed fix: Soldan sağa doğru bitcoin parçalarının yaş grupları en gençten en yaşlıya sıralanır; çizginin daha aşağıda olması, parçalardaki bitcoin'in daha küçük bir payının harcandığını gösterir.
- **F8** (critical, segment 177): “2009'da yapılan harcamaları hiç düşmedi” does not clearly say that the loader failed to subtract those spends from the stock totals. It can be read as saying that its spending never fell.  
  Proposed fix: Sürüm 2.1: dondurulmuş yükleyici, 2009'da yapılan harcamaları stok toplamlarından hiç çıkarmadı; bu nedenle 2010'dan itibaren yayımlanan her stok toplamı, zaten harcanmış 352.633 BTC içeriyor ve ihraç takvimine göre o tarihe kadar oluşturulmuş olması gereken bitcoin miktarını aşıyor.
- **F9** (major, segment 181): “2'lik bloklar” leaves the unit of the bootstrap block implicit on a page that also discusses Bitcoin blocks. “Aynı tohumlu döngü içinde çekiyor” also obscures that the same seeded loop resamples the additional period.  
  Proposed fix: <b>Aralıklar nasıl okunur:</b> çeyrekler, her blok 2 çeyrek içerecek şekilde, dairesel kayan blok bootstrap yöntemiyle yeniden örneklenir; 2.000 yeniden örnekleme yapılır ve yüzdelik aralıklar hesaplanır. Ana kod, 2020–22 dönemindeki çeyrekleri de aynı rastgelelik tohumuyla başlatılan döngüde yeniden örnekler (harici incelemenin 3. bulgusu); yalnızca belirtilen üç dönemi yeniden örnekleyen kontrol, v1 aralıklarını 0,01'den az değiştirdi.
- **F10** (critical, segment 181): “Ve bu çözülmemiş okunurdu” obscures the sensitivity result: with four-quarter blocks, H3 would be classified as unresolved, not narrowly supported.  
  Proposed fix: H3 blok uzunluğuna bağlıdır: (a) koşulunun alt sınırı bir çeyreklik bloklarla 0,063, dondurulmuş kuraldaki iki çeyreklik bloklarla 0,052 ve dört çeyreklik bloklarla 0,042'dir. Dört çeyreklik bloklar kullanılsaydı H3 hakkında sonuca varılamazdı; (b) koşulunun alt sınırı ise 0,135 ile 0,140 arasında kalır.
- **F11** (critical, segment 227): “2009'da yapılan harcamaları hiç düşmediğini” repeats the ambiguous wording about the loader error. The disclosure needs to state what was never deducted and from what.  
  Proposed fix: Dondurulmuş yükleyicinin 2009'da yapılan harcamaları stok toplamlarından hiç çıkarmadığını; bu nedenle 2010'dan itibaren yayımlanan her stok toplamının, zaten harcanmış 352.633 BTC (2.887 çıktı) içerdiğini ve ihraç takvimine göre o tarihe kadar oluşturulmuş olması gereken bitcoin miktarını aştığını
- **F12** (major, segment 253): “Çıktısıyla birlikte yükleyicisi düzeltilmiş bir eşlik çalıştırması” describes a run, not the companion data and results available to download. Segment 227 explicitly identifies both artifacts.  
  Proposed fix: yükleyici düzeltilerek elde edilen ek veri seti (2009'da yapılan harcamalar stok toplamlarından çıkarıldı; sürüm 2.1) ve bu veri setiyle üretilen sonuçlar

## Could not verify

- Segment 100 does not state the reference date for “all the bitcoin ever created.” Segments 177, 182 and 227 point to cumulative issuance as of each stock date, but that timing is not explicit in segment 100.
- The segment list does not identify which charts are shared and which are page-only, or show how the translated labels fit in the rendered charts.
