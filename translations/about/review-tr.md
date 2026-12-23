# Translation review: /tr/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `dc58430d244d3d77c6a9275e7f49fed0e8b3c894e02eeac7ed05d7e8f3749c7b`; 15292 tokens in, 6574 out; about $0.10.

## Verdict

Only after the fixes below. The translation should clarify which checks each study actually underwent and when its protocol was fixed, distinguish investment in Bitcoin itself from investment in technology companies, and keep the condition on AI-assisted research within the authors’ stated judgment.

## Findings

- **F1** (major, segment 16): “Gerçekten aldığı kontrolleri” does not clearly convey that each study lists the checks actually performed on it, rather than checks that were merely planned or available.  
  Proposed fix: Her çalışmada, o çalışmaya fiilen uygulanan kontroller listelenir.
- **F2** (major, segment 18): “Zincir üstü araştırma” uses an unexplained term at first use and departs from the glossary’s “zincir üzerinde.” A general reader may not know what kind of research the ten-plus years refer to.  
  Proposed fix: blokzincir (zincir) üzerindeki kayıtlara dayalı araştırmalarda on yılı aşkın deneyimi
- **F3** (major, segment 18): “Bitcoin ile teknoloji şirketlerinde erken aşama yatırımcısı” can be read as investment in Bitcoin companies and technology companies. The English distinguishes investment in Bitcoin itself from investment in technology companies.  
  Proposed fix: Bitcoin'e erken dönemde ve teknoloji şirketlerine erken aşamalarında yatırım yapma deneyimi
- **F4** (major, segment 24): “Doğrulama çalıştırması” is an opaque calque, and the later “çalıştırmadan önce mi yoksa sonra mı” does not clearly identify which run the timestamp is compared with. The reference point is the study’s confirming analysis.  
  Proposed fix: <b>Testler doğrulama analizinden önce belirlenir.</b> Her çalışmanın protokolü, doğrulama analizi yürütülmeden önce kesinleştirilir ve çalışmayla birlikte yayımlanır. Protokole ayrıca Bitcoin üzerinde zaman damgası vurulmuşsa, kanıt damganın ne zaman vurulduğunu gösterir; <a href="/methods/timestamps/">zaman damgası kaydı</a>, dondurduğumuz her protokolü listeler ve zaman damgasının doğrulama analizinden önce mi yoksa sonra mı vurulduğunu belirtir. <a href="/methods/">Yöntemlerimiz</a>, bir zaman damgasının nasıl doğrulanacağını açıklar.
- **F5** (major, segment 26): “Kesin bir sonuca varılamayan sonuçlar” paraphrases the formal result type “inconclusive” instead of using the fixed label “sonuçsuz.” Readers should be able to match the category named here to the one in the research register.  
  Proposed fix: <a href="/research/">Araştırma kaydı</a>, “sıfır sonuç (null)”, “daha dar” ve “sonuçsuz” olarak sınıflandırılanlar da dahil olmak üzere her sonucu listeler.
- **F6** (major, segment 31): “Alışılmış zincir üstü analitik” is an opaque calque. In particular, “analitik” on its own does not clearly name the practice of analyzing data recorded on the blockchain.  
  Proposed fix: <b>Zincir üzerindeki verilerin geleneksel analizi değil.</b>
- **F7** (major, segment 35): “Coin'leri” lacks the required first-use gloss. Without it, readers may take the word to mean currencies or whole bitcoins rather than separate pieces of bitcoin of any size.  
  Proposed fix: Kayıt, coin'leri (her biri ayrı bir bitcoin parçasıdır), tutarları, ücretleri ve zamanlamayı gösterir; kişileri ya da onların gerekçelerini göstermez.
- **F8** (major, segment 44): “Doğrulama çalıştırmasından” again obscures the stage before which the tests are fixed. The English refers to running the analysis intended to check the result.  
  Proposed fix: <b>Kontrol edilebilir yöntemler</b><span>Testler doğrulama analizi yürütülmeden önce belirlenir; ardından ayrı yapay zekâ inceleme sistemleri bu testleri sorgular.</span>
- **F9** (critical, segment 46): “Düşünüyoruz; ancak bu yalnızca … mümkündür” puts the evidence condition outside “we think” and states it as an unqualified necessity. The English presents the possibility and its condition together as the authors’ judgment.  
  Proposed fix: Yapay zekânın, ancak kanıt standardı yüksek kalırsa, iddialı ampirik araştırmayı çok daha küçük bir ölçekte mümkün kılabileceğini düşünüyoruz:

## Could not verify

- In segment 24, “verify one” most naturally refers to a timestamp, as the translation assumes. Without the linked methods text, it is not possible to rule out that it refers to the proof instead.
