# Translation review: /id/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `85fab310f5a4d5458747fb6ecf0ee91ef2fa6748a0f0888df9611202b6a3c3c6`; 30194 tokens in, 9239 out; about $0.08.

## Verdict

Layak diterbitkan sebagai terjemahan hanya setelah perbaikan di bawah ini. Deskripsi menghilangkan unsur konsentrasi penambangan, dan beberapa bagian mengaburkan arah estimasi, ukuran statistik, atau aturan pengujian.

## Findings

- **F1** (major, segment 1): Tanpa penanda waktu, «Saat blok bitcoin datang lebih lambat, biaya lebih tinggi» dapat dibaca sebagai kaidah umum. Judul Inggris menyatakan temuan untuk periode yang telah diteliti.  
  Proposed fix: Dalam periode studi, biaya lebih tinggi saat blok Bitcoin muncul lebih jarang
- **F2** (critical, segment 2): «Keterisian dan pool» menghilangkan konsentrasi penambangan dan tidak menyebutkan apa yang terisi. «Di ujung murah» juga tidak menjelaskan kelompok mana yang mengalami perubahan terbesar.  
  Proposed fix: Pada 2016–2024, tarif biaya Bitcoin naik saat blok datang lebih lambat dan turun saat blok datang lebih cepat. Perubahan terbesar terjadi pada transaksi dengan tarif terendah. Belum diketahui apakah blok yang penuh atau penambangan yang terkonsentrasi pada sedikit pool memperkuat respons tersebut.
- **F3** (major, segment 4): «Saat blok bitcoin datang lebih lambat, biaya lebih tinggi» tidak mempertahankan cakupan waktu lampau pada pernyataan temuan.  
  Proposed fix: Dalam periode studi, biaya lebih tinggi saat blok Bitcoin muncul lebih jarang
- **F4** (major, segment 8): «Tarif biaya yang umum» dapat berarti tarif yang paling sering dikenakan, bukan tarif tipikal yang dimaksud sumber.  
  Proposed fix: Ganti «tarif biaya yang umum» dengan «tarif biaya tipikal».
- **F5** (major, segment 11): «Tarif biaya yang umum» dapat membuat pembaca mengira bahwa kenaikan sekitar 36% merujuk pada tarif yang paling sering muncul.  
  Proposed fix: Ganti «tarif biaya yang umum» dengan «tarif biaya tipikal».
- **F6** (major, segment 12): «Di ujung murah pasar» dan «di ujung mahal» tidak menjelaskan secara wajar, dalam ringkasan yang dapat dikutip terpisah, bahwa perbandingannya menurut tingkat tarif biaya transaksi.  
  Proposed fix: <b>Tarif biaya transaksi termurah berubah paling besar:</b> tarif biaya sekitar 79% lebih tinggi pada kelompok bertarif terendah (<dfn>interval 95%</dfn>: 46% hingga 104%) dan sekitar 16% lebih tinggi pada kelompok bertarif tertinggi (<dfn>interval 95%</dfn>: 8% hingga 24%).
- **F7** (major, segment 19): Dalam definisi tarif biaya, «sat per satuan ruang blok» mengganti label satuan «sats», yang menurut glosarium harus dipertahankan.  
  Proposed fix: Ganti «diukur dalam sat per satuan ruang blok» dengan «diukur dalam sats per satuan ruang blok».
- **F8** (major, segment 22): «Periode kesulitan dua minggu» dapat dibaca sebagai masa ketika penambangan sulit, bukan selang antara dua penyesuaian tingkat kesulitan penambangan.  
  Proposed fix: Jumlah blok per hari pada setiap periode dua minggu antara penyesuaian tingkat kesulitan penambangan, 2016–2024
- **F9** (major, segment 23): «Periode kesulitan» tidak jelas jika teks alternatif dibaca sendiri, dan «periode berkisar dari sekitar 104 hingga 175 blok per hari» mengaitkan rentang itu dengan periode, bukan jumlah blok per hari.  
  Proposed fix: Pasokan blok Bitcoin dan tarif biaya: grafik garis jumlah blok per hari pada setiap periode dua minggu antara penyesuaian tingkat kesulitan penambangan, dari 2016 hingga 2024. Laju blok berkisar dari sekitar 104 hingga 175 blok per hari, dengan target 144 blok per hari.
- **F10** (major, segment 25): «Periode kesulitan» tidak jelas jika teks alternatif dibaca sendiri, dan «periode berkisar dari sekitar 104 hingga 175 blok per hari» mengaitkan rentang itu dengan periode, bukan jumlah blok per hari.  
  Proposed fix: Pasokan blok Bitcoin dan tarif biaya: grafik garis jumlah blok per hari pada setiap periode dua minggu antara penyesuaian tingkat kesulitan penambangan, dari 2016 hingga 2024. Laju blok berkisar dari sekitar 104 hingga 175 blok per hari, dengan target 144 blok per hari.
- **F11** (major, segment 30): «Bagaimana tarif biaya yang umum berubah» dapat dibaca sebagai perubahan tarif yang paling sering dikenakan, bukan perubahan tarif tipikal.  
  Proposed fix: Ganti «bagaimana tarif biaya yang umum berubah» dengan «bagaimana tarif biaya tipikal berubah».
- **F12** (major, segment 34): «241 pasangan periode kesulitan berturut-turut» tidak menjelaskan kepada pembaca teks alternatif apa yang membatasi tiap periode.  
  Proposed fix: Ganti «241 pasangan periode kesulitan berturut-turut» dengan «241 pasangan periode berturut-turut yang masing-masing dibatasi oleh penyesuaian tingkat kesulitan penambangan».
- **F13** (major, segment 40): «241 pasangan periode kesulitan berturut-turut» tidak menjelaskan kepada pembaca teks alternatif apa yang membatasi tiap periode.  
  Proposed fix: Ganti «241 pasangan periode kesulitan berturut-turut» dengan «241 pasangan periode berturut-turut yang masing-masing dibatasi oleh penyesuaian tingkat kesulitan penambangan».
- **F14** (major, segment 46): Frasa harfiah «blok yang lebih lambat berjalan bersama biaya yang lebih tinggi» mengaburkan hubungan yang terlihat di grafik: blok datang lebih jarang dan biaya lebih tinggi.  
  Proposed fix: Titik-titik membentuk pola yang menanjak dari kiri bawah ke kanan atas: laju kedatangan blok yang lebih rendah berkaitan dengan biaya yang lebih tinggi.
- **F15** (major, segment 52): «Ujung murah pasar biaya naik paling besar» tidak jelas sebagai judul grafik yang berdiri sendiri: yang naik paling besar adalah tarif pada kelompok bertarif terendah, bukan bagian pasarnya.  
  Proposed fix: Kenaikan tarif biaya terbesar terjadi pada kelompok bertarif terendah
- **F16** (major, segment 53): «Seberapa lebih tinggi» dan «tiga titik pasar biaya» mengaburkan apa yang dibandingkan dalam grafik.  
  Proposed fix: Besarnya kenaikan tarif biaya saat blok datang 10% lebih lambat, pada tiga tingkat tarif di pasar biaya transaksi, 2016–2024
- **F17** (major, segment 54): Dalam teks alternatif, «sepersepuluh termurah» dan «sepersepuluh termahal» tidak menyebutkan apa yang dibagi menjadi sepersepuluh. Pembaca dapat mengiranya sebagai sepersepuluh dari jumlah transaksi, bukan dari ruang blok.  
  Proposed fix: Pasokan blok Bitcoin dan tarif biaya: diagram titik dengan interval 95% yang menunjukkan besarnya kenaikan tarif biaya saat blok datang 10% lebih lambat. Untuk sepersepuluh ruang blok dengan tarif terendah: +79% (46% hingga 104%); untuk tarif median: +36% (21% hingga 46%); untuk sepersepuluh ruang blok dengan tarif tertinggi: +16% (8% hingga 24%).
- **F18** (major, segment 58): Dalam teks alternatif, «sepersepuluh termurah» dan «sepersepuluh termahal» tidak menyebutkan apa yang dibagi menjadi sepersepuluh. Pembaca dapat mengiranya sebagai sepersepuluh dari jumlah transaksi, bukan dari ruang blok.  
  Proposed fix: Pasokan blok Bitcoin dan tarif biaya: diagram titik dengan interval 95% yang menunjukkan besarnya kenaikan tarif biaya saat blok datang 10% lebih lambat. Untuk sepersepuluh ruang blok dengan tarif terendah: +79% (46% hingga 104%); untuk tarif median: +36% (21% hingga 46%); untuk sepersepuluh ruang blok dengan tarif tertinggi: +16% (8% hingga 24%).
- **F19** (critical, segment 68): «Kalaupun ada perbedaan, responsnya lebih lemah» menyatakan bahwa jika ada perbedaan, arahnya pasti lebih lemah. Sumber hanya menyatakan arah kedua estimasi; salah satu interval masih mencakup respons yang lebih kuat.  
  Proposed fix: Kedua estimasi mengarah pada respons yang lebih lemah ketika penambangan lebih terkonsentrasi, berlawanan dengan prediksi pembatasan ruang.
- **F20** (major, segment 91): «Dengan menghitung hasil dalam dua skenario pengelompokan blok» menambahkan cara penghitungan yang tidak dinyatakan dalam kalimat sumber. «Pengelompokan blok» juga dapat dikira sebagai pembagian blok menurut keterisian, bukan penetapan blok ke penambang.  
  Proposed fix: Kami menetapkan batas untuk ketidakpastian itu, bukan menebak pool mana yang menemukan blok-blok tersebut.
- **F21** (major, segment 101): «Dua skenario pengelompokan blok» dapat terbaca sebagai dua cara membagi blok ke dalam kelompok analisis. Yang divariasikan adalah penetapan blok yang pool-nya tidak diketahui kepada penambang.  
  Proposed fix: Ganti «dalam dua skenario pengelompokan blok» dengan «dengan dua skenario penetapan blok yang pool-nya tidak diketahui kepada penambang».
- **F22** (major, segment 107): «Belakangan» dapat menunjuk ke waktu menjelang saat ini, bukan ke laju blok pada periode studi. «Paling besar untuk transaksi termurah» juga dapat terbaca sebagai tarif tertinggi, bukan selisih tarif terbesar.  
  Proposed fix: Pada tahun-tahun yang diteliti, tarif biaya lebih tinggi saat blok datang lebih lambat, dengan selisih terbesar pada transaksi termurah.
- **F23** (major, segment 111): «Dalam sat per virtual byte» mengganti label satuan «sats», yang menurut glosarium harus dipertahankan.  
  Proposed fix: Ganti «dalam sat per virtual byte» dengan «dalam sats per virtual byte».
- **F24** (major, segment 113): «Blok ditemukan secara kebetulan» dapat menyiratkan bahwa blok ditemukan tanpa sengaja. Sumber menyatakan bahwa penemuan blok bersifat acak dan lajunya bergantung pada daya komputasi.  
  Proposed fix: Penemuan blok bersifat acak, dengan laju yang ditentukan oleh besarnya daya komputasi yang digunakan untuk menambang.
- **F25** (major, segment 136): «Hasil ujung murah (H1b), hipotesis yang ditetapkan sebelumnya» menyamakan hasil empiris yang membatasi kesimpulan dengan hipotesis yang diuji.  
  Proposed fix: Kalimat tentang keterisian dihapus karena H2 tidak didukung. Kesimpulannya tetap mengenai hubungan tersebut, dengan satu kualifikasi yang didukung oleh hasil uji H1b yang telah ditetapkan sebelumnya: respons lebih kuat pada kelompok bertarif terendah.
- **F26** (critical, segment 139): «Interval selisih kemiringan menurut keterisian relatif» membuat «relatif» menerangkan keterisian. Yang dinyatakan secara relatif adalah selisih kemiringan, dengan nilai mutlak kemiringan untuk tarif biaya median sebagai penyebut.  
  Proposed fix: Ganti «interval selisih kemiringan menurut keterisian relatif» dengan «interval selisih kemiringan menurut keterisian, yang dinyatakan sebagai bagian dari nilai mutlak kemiringan untuk tarif biaya median».
- **F27** (major, segment 151): «Kemiringan periode yang lebih penuh dikurangi periode yang lebih longgar» tidak menyebutkan bahwa yang dikurangkan adalah dua kemiringan. «Kemiringan median» juga dapat dibaca sebagai median dari sejumlah kemiringan.  
  Proposed fix: Selisih antara kemiringan untuk periode yang lebih penuh dan kemiringan untuk periode yang lebih longgar, sebagai bagian dari kemiringan untuk tarif biaya median: -49% (-144% sampai +14%).
- **F28** (major, segment 163): «Periode dikelompokkan pada median» tidak jelas menyatakan bahwa median pangsa blok penuh adalah ambang yang membagi periode menjadi dua kelompok.  
  Proposed fix: H2: kemiringan(lebih penuh) − kemiringan(lebih longgar) sebagai bagian dari |kemiringan untuk tarif biaya median|. Periode dibagi menjadi dua kelompok dengan median pangsa blok penuh dalam jendela pengujian sebagai ambang (sebuah blok dihitung penuh jika bobotnya ≥ 3.998.000 WU). Didukung jika batas atas ≤ −25%; kelas lain ditetapkan dalam protokol.
- **F29** (major, segment 185): «Dua skenario pengelompokan blok» dapat terbaca sebagai dua cara membagi blok ke dalam kelompok analisis. Yang divariasikan adalah penetapan blok yang pool-nya tidak diketahui kepada penambang.  
  Proposed fix: Ganti «dalam dua skenario pengelompokan blok» dengan «dengan dua skenario penetapan blok yang pool-nya tidak diketahui kepada penambang».

## Could not verify

- Materi yang diberikan tidak menyertakan metadata untuk memeriksa grafik mana yang hanya tampil pada halaman studi dan tidak digunakan secara terpisah.
