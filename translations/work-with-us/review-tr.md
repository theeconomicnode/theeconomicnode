# Translation review: /tr/work-with-us/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-27; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `deceb24166eef115c0edce6519c21ebe6fb852760eb62f11d73760eed8a9afbe`; 18239 tokens in, 9914 out; about $0.07.

## Verdict

Only after the fixes below. The translation changes when a client’s work can be published, obscures what some service tiers deliver, and makes a reported share sound like a count.

## Findings

- **F1** (major, segment 2): In the standalone description, “Herkese açık blokzincirden ... sipariş edin” makes the blockchain sound like the party taking the order, rather than the source of the evidence.  
  Proposed fix: Herkese açık blokzincir verilerine dayanan özgün bir inceleme yaptırın.
- **F2** (major, segment 5): “Uygun olduğu ve kapsamda kararlaştırıldığı yerde” reads like a reference to a place and obscures the two conditions for using confidential data. “Zincir üstü” also replaces the glossary term and leaves the first use of “zincir” unexplained.  
  Proposed fix: Soruyu, zincir (Bitcoin blokzinciri) üzerindeki kanıtlara dayanarak inceleriz. Uygun olduğunda ve bu konuda çalışma kapsamında anlaşmaya varıldığında, size ait gizli verileri de kullanırız.
- **F3** (major, segment 6): “Kopyalayıp kopyalamayacağımızı” promises a choice about copying, not about replicating an analysis. “Ölçü” can also be read as a unit or dimension rather than an analytical measure.  
  Proposed fix: Sorularınızı elinizdeki verilerle, ölçütlerle veya yayımlanmış analizlerle de inceleyebilir ve dayanak oluşturan kanıtların neyi destekleyebileceğini söyleyebiliriz. Dayanak oluşturan veri veya yönteme erişilemiyorsa yazılı kapsam, yeniden oluşturma, analizi tekrarlama veya sonucu yayımlandığı biçimiyle değerlendirme seçeneklerinden hangisinin uygulanacağını belirtir.
- **F4** (major, segment 8): “Zincir üstü etkinlik” can suggest activity built on top of the blockchain rather than activity recorded on it. The glossary distinguishes the latter as “zincir üzerinde.”  
  Proposed fix: Zincir üzerindeki etkinliği inceleriz.
- **F5** (major, segment 11): “Bir soruyu inceleyin” tells the client to investigate the question. This heading names a service The Economic Node provides.  
  Proposed fix: Bir soruyu inceleme
- **F6** (major, segment 12): “Harcanma” is unexplained at first use and can be read as spending on purchases. “Kapsamda kararlaştırıldığı yerde” also obscures that other data are used only if agreed in the scope.  
  Proposed fix: Bitcoin ekonomisiyle ilgili, örneğin ücretler, bitcoin’in harcanması (zincir üzerinde taşınması; bu mutlaka bir ödeme değildir), arz veya piyasa yapısı hakkında bir soruyu ele alan özgün bir çalışma. Zincir üzerindeki kanıtları kullanırız; çalışma kapsamında kararlaştırılmışsa başka verileri de kullanırız.
- **F7** (major, segment 13): “Bir iddiayı veya hipotezi sınayın” tells the client to run the test, rather than naming the service.  
  Proposed fix: Bir iddiayı veya hipotezi sınama
- **F8** (major, segment 14): “Zincir üzerinde yaptığımız ... analiz” can place the analysis itself on the blockchain rather than identify the blockchain as its object. “Kanıtın ... neyi kaçırdığı” obscures gaps in the evidence, and “kapsamda kararlaştırıldığı yerde” makes the condition for using other data unclear.  
  Proposed fix: İddianızı veya hipotezinizi zincire ilişkin kendi analizimizle ve çalışma kapsamında kararlaştırılmışsa başka verilerle sınarız. Kanıtların neyi desteklediğini, nelerin kanıtlarda yer almadığını veya kanıtlarla nelerin gösterilemeyeceğini size söyleriz.
- **F9** (major, segment 17): “Gözlemlediğimizi çıkarım yaptığımızdan ayrı tutarız” can mean separating observations from what we infer from, rather than separating observations from the conclusions we draw.  
  Proposed fix: Gözlemlerimizi çıkarımlarımızdan ayrı tutar, blokzincirin hangi durumlarda yanıt veremediğini belirtiriz.
- **F10** (major, segment 22): “Tek bir yöntemle” drops the requirement that the method be stated. “Dar sınırlı bir ölçü kümesi” does not clearly convey that the set of analytical measures is tightly bounded.  
  Proposed fix: Açıkça tanımlanmış tek bir soruyu, açıkça belirttiğimiz tek bir yöntemle ve sınırları kesin olarak belirlenmiş bir dizi ölçütle yanıtlarız. Bu yaklaşımı kısa bir yöntem notunda açıklarız.
- **F11** (major, segment 25): “Zorluk sıfırlaması” can mean resetting the difficulty to zero or to its initial setting. The question refers to the network readjusting mining difficulty.  
  Proposed fix: <span class="who">Araştırmacı</span>“Madencilik zorluğu yeniden ayarlanmadan önce madenciler yavaşlıyor mu?”
- **F12** (major, segment 33): “Coin’lerinin ... kilitleri kullanma olasılığı” frames coins as users of locks rather than items on which locks are observed. The first-use gloss “bitcoin’in ayrı birer parçasının” is also hard to parse.  
  Proposed fix: <span class="who">Şirket</span>“Daha yüksek tutarlı Bitcoin coin’lerinde (bitcoin’in ayrı parçalarında) birden çok anahtarlı kilit görülme olasılığı daha mı yüksek ve bu ilişki nasıl değişti?”
- **F13** (major, segment 38): “Kapsamlı veri hazırlığı veya yeniden oluşturma” leaves unclear what is reconstructed and whether the reconstruction is substantial. “Daha ayrıntılı” describes the amount of detail rather than how involved the methods and testing are.  
  Proposed fix: Verilerin kapsamlı biçimde hazırlanmasını veya yeniden oluşturulmasını, birbirine bağlı birkaç analiz aşamasını ya da daha karmaşık yöntemler ve testler gerektiren bir soru.
- **F14** (major, segment 42): “Geçmişte kaç yılda” can ask how many years the process took, rather than in how many individual past years fees would have sufficed. “Azaltmayı karşılardı” also leaves unclear that fees would cover the revenue lost from the cut, not the cut itself.  
  Proposed fix: Geçmiş yılların kaçında ücretler, blok sübvansiyonundaki bir sonraki düşüşten doğacak gelir kaybını karşılamaya yeterdi?
- **F15** (major, segment 43): “En çok ödemeyi yaptı” can be read as making the most payments, rather than paying the most in fees for inclusion in a block.  
  Proposed fix: <span class="who">Geliştirici</span>“2017’den beri Bitcoin’in bloklarını hangi tür işlemler doldurdu ve bloklara girmek için en fazla ücret hangi işlem türleri için ödendi?”
- **F16** (major, segment 45): “Sipariş edilmiş bir araştırma sorusundan örnek” makes the question itself sound commissioned, or the example sound like an excerpt from a question. The commission is for research that addresses the question.  
  Proposed fix: Örnek rapor · sipariş üzerine yürütülen bir araştırmada ele alınabilecek bir soru örneği
- **F17** (major, segment 46): “Coin’lerinin ... anahtar düzenlemeleri kullanma olasılığı” treats coins as users of key arrangements. The question concerns arrangements observed on coins of different sizes.  
  Proposed fix: <strong>“Daha yüksek tutarlı Bitcoin coin’lerinde daha karmaşık anahtar düzenlemelerine rastlanma olasılığı daha mı yüksek ve bu ilişki zaman içinde nasıl değişiyor?”</strong>
- **F18** (major, segment 47): “Toplam varlıkları” and “insanların veya kurumların varlıklarını” can refer to all assets. The contrast is between individual coins and the owners’ aggregate bitcoin holdings.  
  Proposed fix: Çalışma, coin sahiplerini veya bu kişilerin ya da kurumların toplam bitcoin varlıklarını değil, tek tek coin’leri harcandıkları anda (yani zincir üzerinde taşındıklarında; bu mutlaka bir ödeme değildir) inceler. Bu nedenle insanların veya kurumların bitcoin varlıklarını nasıl güvence altına aldığını doğrudan ölçmek yerine, coin tutarı ile kilitleme düzenlemeleri arasındaki gözlemlenebilir ilişkiyi inceler.
- **F19** (critical, segment 49): “Çoklu anahtarlı kilitler ... arttı” makes the finding sound like an increase in the number of locks. What rose and then levelled off was the share of coins with such a lock, by coin size.  
  Proposed fix: Coin’lerin bitcoin cinsinden tutarı arttıkça, birden çok anahtarlı kilit görülen coin’lerin oranı yaklaşık 1 bitcoin’e kadar yükseldi, ardından yatay seyretti.
- **F20** (major, segment 54): “Veri çıktıları” suggests outputs generated by the analysis, not extracts from the data supplied with the report.  
  Proposed fix: Yazılı bir rapor, destekleyici kod ve kapsamda kararlaştırılan, verilerden alınmış kesitler ile veri kaynakları.
- **F21** (major, segment 56): “Yetkili sürüm” does not clearly tell a Turkish reader which version governs if the report and its translation differ.  
  Proposed fix: İngilizce rapor esas alınır.
- **F22** (critical, segment 60): “Rapor sizi hiçbir zaman anmaz” promises that the report will never mention the client at all. The English promises that the report will never name the client.  
  Proposed fix: Bu ad yayımlanmaz, raporda adınız hiçbir zaman belirtilmez ve siz de dahil hiç kimse vardığımız sonucu değiştiremez.
- **F23** (critical, segment 63): In “sonucu daha erken alıntılar veya kamuya açık biçimde kullanırsa,” the public condition applies only to use. This makes even a private citation sound like a trigger for immediate publication.  
  Proposed fix: Müşteri sonuca daha erken bir tarihte kamuya açık biçimde atıfta bulunur veya sonucu kamuya açık biçimde kullanırsa çalışmayı hemen yayımlarız.
- **F24** (critical, segment 63): “Çalışmadan alıntı yaptığınızı kamuya açık biçimde söylerseniz” requires a public statement that a citation was made. The English, read with the preceding publication rule, makes the public citation itself sufficient.  
  Proposed fix: Çalışmayı sipariş ettiğinizi kamuya açık biçimde belirtir veya çalışmaya kamuya açık biçimde atıfta bulunursanız, çalışmayla bağlantınızı gizli tutamayız.
- **F25** (major, segment 64): “Özel müşteri verisi,” “rapor ve bulguları özel kalır” and “özel veri” use a word that can mean special or specific. The publication route depends on confidentiality.  
  Proposed fix: Use “<strong>Gizli müşteri verileriyle yapılan araştırma.</strong>” for the heading, “rapor ve bulgular gizli kalır” for the confidentiality statement, and “Gizli müşteri verileriyle yapılan işlerin kapsamı ve fiyatı ayrıca belirlenir.” for the final sentence.
- **F26** (major, segment 67): “Danışmanlık çalışmaları özeldir” can describe the work as special or bespoke without saying that it is private.  
  Proposed fix: Danışmanlık çalışmaları gizli yürütülür, kapsamları ayrı belirlenir ve kendi şartlarına tabidir.
- **F27** (major, segment 69): “Bağımsız bir araştırmadır” presents The Economic Node as a single study, not an independent research project that publishes studies.  
  Proposed fix: <strong>Biz kimiz.</strong> The Economic Node, Bitcoin’i ekonomik bir sistem olarak inceleyen bağımsız bir araştırma projesidir.
- **F28** (major, segment 74): “Zincir üstü etkinliği veya ilişkiyi” can suggest a layer built on top of the blockchain. “Ölçüleri” can be read as dimensions or units, rather than the analytical measures agreed with the client.  
  Proposed fix: İş başlamadan önce <strong>soruyu</strong>, zincir üzerindeki hangi etkinliği veya ilişkiyi inceleyeceğimizi, <strong>dönemi</strong>, <strong>ölçütleri</strong>, yöntemi ve size nelerin teslim edileceğini yazılı olarak kararlaştırırız.
- **F29** (critical, segment 74): “Esasen farklı” suggests that a question needs a separate scope only if it is fundamentally different. The English requires a separate scope for any difference material to the work.  
  Proposed fix: Kayda değer ölçüde farklı bir soru ayrı bir kapsam gerektirir.
- **F30** (major, segment 87): “Veri çıktıları” names generated outputs rather than extracts from the data, changing what the comparison table says is included.  
  Proposed fix: Verilerden alınmış kesitler, kaynaklar ve sağlama toplamları
- **F31** (major, segment 95): “Zincir üstü analiz” can sound like analysis performed on the network or on a layer above it. The table row describes analysis of evidence on the blockchain.  
  Proposed fix: Zincir üzerindeki verilerin analizi
- **F32** (major, segment 96): “Dar sınırlı bir ölçü kümesi” does not clearly identify a tightly bounded set of analytical measures; “ölçü” can refer to dimensions or units.  
  Proposed fix: Tanımlanmış tek bir soru, açıkça belirtilmiş tek bir yöntem ve sınırları kesin olarak belirlenmiş bir dizi ölçüt

## Could not verify

Nothing listed.
