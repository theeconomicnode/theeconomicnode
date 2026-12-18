# Translation review: /id/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ea27f2cfa676963dcbbee86842154231d8bb677c147fc70eec1ea8941dad509f`; 26663 tokens in, 9501 out; about $0.07.

## Verdict

Only after the fixes below. The summary omits what was tested about mining pools, and several passages change or obscure the claim strength, the quantities being compared, or the rules for interpreting the tests.

## Findings

- **F1** (critical, segment 2): “Keterisian dan pool” drops “concentration,” so the summary no longer identifies the unresolved mining-pool question.  
  Proposed fix: Keterisian blok dan konsentrasi pool penambangan: belum terjawab.
- **F2** (critical, segment 68): “Kalaupun ada perbedaan, responsnya lebih lemah” can read as saying that any real difference must be a weaker response. The English describes the direction of the estimates without ruling out a stronger response.  
  Proposed fix: Pada kedua cara pengukuran, estimasi mengarah ke kebalikan dari prediksi pembatasan: kalaupun estimasi itu menunjukkan suatu kecenderungan, arahnya adalah respons yang lebih lemah ketika penambangan lebih terkonsentrasi.
- **F3** (major, segment 91): “Dengan menghitung hasil dalam dua skenario pengelompokan blok” adds a method to this limitation and describes the scenarios as block grouping rather than as ways of handling uncertain attribution.  
  Proposed fix: Kami menetapkan batas untuk ketidakpastian itu alih-alih menebak.
- **F4** (major, segment 101): “Dua skenario pengelompokan blok” can be mistaken for two ways of grouping blocks into periods or samples. The scenarios differ in how blocks are attributed to miners.  
  Proposed fix: dengan dua skenario atribusi blok kepada penambang
- **F5** (major, segment 107): “Blok datang lebih lambat” introduces a comparison into the condition. Blocks can be coming more slowly than before without coming slowly, which is the condition in the English.  
  Proposed fix: Jika Anda mengirim bitcoin ketika blok sudah beberapa waktu datang dengan laju rendah, perkirakan bahwa Anda akan membayar lebih, terutama jika Anda biasanya membayar biaya minimum.
- **F6** (major, segment 112): “Blok ditemukan secara kebetulan” can suggest that blocks are found accidentally. The English says that block discovery is random, with its pace governed by mining power.  
  Proposed fix: Penemuan blok bersifat acak, dengan laju yang ditentukan oleh besarnya daya komputasi yang digunakan untuk menambang.
- **F7** (major, segment 135): “Hingga tinggi 979.892” does not use the fixed term for block height, and “diambil Bitcoin Core atas bobot blok” obscures that the fee-rate percentiles are calculated by weight within each block.  
  Proposed fix: Dari statistik per blok untuk setiap blok hingga tinggi blok 979.892 (persentil tarif biaya dari getblockstats, yang dihitung Bitcoin Core berdasarkan bobot di dalam setiap blok tanpa menyertakan coinbase; bobot blok; tag coinbase),
- **F8** (major, segment 135): “Interaksi konsentrasi atas rentang interkuartil HHI” does not make clear that the reported interaction is evaluated for an increase in concentration equal to the HHI interquartile range.  
  Proposed fix: H3 interaksi konsentrasi untuk kenaikan HHI sebesar rentang interkuartilnya, sebagai proporsi dari |kemiringan|:
- **F9** (major, segment 137): “Hasil ujung murah (H1b), hipotesis yang ditetapkan sebelumnya” makes the result itself a hypothesis. The conclusion is qualified by a supported result from a comparison specified in advance.  
  Proposed fix: dan kesimpulannya menyatakan hubungan tersebut dengan satu kualifikasi: hasil untuk segmen bertarif rendah (H1b), yang didukung oleh pengujian atas perbandingan yang telah ditetapkan sebelumnya.
- **F10** (critical, segment 140): “Interval selisih kemiringan menurut keterisian relatif” attaches “relative” to fullness. It is the slope contrast, not the fullness measure, that is expressed relative to the reference slope.  
  Proposed fix: interval untuk selisih kemiringan antara periode yang lebih penuh dan yang lebih longgar, dinyatakan sebagai proporsi dari nilai absolut kemiringan tarif biaya median
- **F11** (major, segment 140): “Sampel minimum yang memenuhi syarat” can mean a minimum sample that itself qualifies, rather than a minimum required number of eligible observations.  
  Proposed fix: jumlah minimum observasi yang memenuhi syarat
- **F12** (critical, segment 152): “Selisih antara” leaves the subtraction order implicit and can be read as an unsigned difference. The English explicitly defines the signed contrast as fuller minus slacker.  
  Proposed fix: Kemiringan periode yang lebih penuh dikurangi kemiringan periode yang lebih longgar, sebagai proporsi dari kemiringan tarif biaya median: -49% (-144% hingga +14%).
- **F13** (major, segment 153): “Perubahan kemiringan atas rentang interkuartil konsentrasi” obscures what the reported percentages refer to: a change in slope for an increase in concentration equal to its interquartile range.  
  Proposed fix: Perubahan kemiringan untuk kenaikan konsentrasi sebesar rentang interkuartilnya, dinyatakan sebagai proporsi dari kemiringan:
- **F14** (major, segment 167): “Perubahan kemiringan atas rentang interkuartil HHI” does not clearly specify the size of the increase used to evaluate H3.  
  Proposed fix: H3: perubahan kemiringan untuk kenaikan HHI sebesar rentang interkuartilnya, dinyatakan sebagai proporsi dari |kemiringan|, untuk setiap batas konsentrasi (nilai negatif searah dengan prediksi pembatasan).
- **F15** (major, segment 186): “Dua skenario pengelompokan blok” can be mistaken for two ways of grouping blocks into periods or samples. The scenarios differ in how blocks are attributed to miners.  
  Proposed fix: dengan dua skenario atribusi blok kepada penambang

## Could not verify

- Segment 87 does not state an explicit unit for the approximate −1 to +1 uncertainty range; the translation also leaves the unit unstated.
- The rendered charts and linked pages were not supplied, so chart-to-caption agreement and the official titles of linked pages could not be checked.
