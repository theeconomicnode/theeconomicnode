# Translation review: /id/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `340145fd0ad64766677169c71560d8191329385031b9172c01bf1489da974b61`; 26567 tokens in, 11593 out; about $0.08.

## Verdict

Hanya dapat diterbitkan sebagai terjemahan berlabel setelah perbaikan di bawah ini. Beberapa bagian mengaburkan besaran yang diukur, aturan pengujian, atau batas kesimpulan yang dapat ditarik dari data.

## Findings

- **F1** (major, segment 2): Dalam deskripsi yang dibaca tersendiri, “saat blok lebih lambat” tidak jelas merujuk pada laju kedatangan blok, dan “paling besar di ujung murah” tidak menyebutkan apa yang berubah paling besar atau bagian pasar mana yang dimaksud.  
  Proposed fix: Pada 2016–2024, tarif biaya Bitcoin naik saat blok datang lebih lambat dan turun saat blok datang lebih cepat. Perubahannya paling besar di segmen pasar dengan tarif biaya terendah. Pertanyaan tentang keterisian blok dan konsentrasi pool belum terjawab.
- **F2** (major, segment 19): “Penambang sebagian besar mengambil transaksi” dapat dibaca sebagai pernyataan tentang berapa banyak transaksi yang diambil, bukan tentang transaksi mana yang biasanya dipilih. Kriterianya adalah biaya per satuan ruang, bukan biaya total.  
  Proposed fix: Kapasitas setiap blok terbatas, dan penambang biasanya memilih transaksi yang membayar biaya tertinggi per satuan ruang yang digunakan, yaitu <b>tarif biaya</b>
- **F3** (critical, segment 19): “Seperseratus juta bitcoin” dapat dibaca sebagai seperseratus dari satu juta bitcoin. Sumber menyatakan satu bagian dari seratus juta bagian dalam satu bitcoin.  
  Proposed fix: (diukur dalam sats per satuan ruang blok; satu sat adalah satu dari seratus juta bagian yang sama dalam satu bitcoin)
- **F4** (critical, segment 68): “Responsnya cenderung lebih lemah, bukan lebih kuat” dapat dibaca sebagai kesimpulan tentang arah respons. “If anything” membatasi pernyataan itu pada arah yang ditunjukkan estimasi, sementara respons yang lebih kuat masih tercakup dalam rentang ukuran pertama.  
  Proposed fix: Dalam kedua skenario, arah estimasinya berlawanan dengan prediksi pembatasan: kalaupun ada perbedaan, estimasinya mengarah pada respons yang lebih lemah ketika penambangan lebih terkonsentrasi.
- **F5** (critical, segment 87): “Tidak menghitungnya sebagai bukti yang mendukung ataupun menyangkal hubungan itu” mempersempit pembatasan sumber ke satu hubungan tertentu. Sumber melaporkan kedua tahun secara deskriptif dan tidak memasukkannya sebagai bukti ke arah mana pun.  
  Proposed fix: Kami melaporkan kedua tahun ini secara terpisah sebagai deskripsi dan tidak memasukkannya sebagai bukti ke arah mana pun.
- **F6** (major, segment 91): “Menggambarkan ketidakpastian itu” tidak menyampaikan bahwa metode tersebut menetapkan batas bersyarat, bukan sekadar memberikan dua gambaran.  
  Proposed fix: Alih-alih menebak, kami menggunakan dua skenario pengelompokan blok untuk menetapkan batas bersyarat atas ketidakpastian itu.
- **F7** (major, segment 101): “Di bawah dua skenario penetapan, yang membuat pertanyaan itu belum terselesaikan” tidak menjelaskan apa yang ditetapkan dan dapat membuat pembaca mengira bahwa penggunaan dua skenario itu sendiri menyebabkan pertanyaan tidak terjawab. Sumber menyatakan bahwa hasil pengujiannya tidak menyelesaikan pertanyaan.  
  Proposed fix: dan menguji, dalam dua skenario pengelompokan blok, satu prediksi operasional dari pembatasan kapasitas: respons yang lebih kuat ketika konsentrasi pool lebih tinggi. Hasil pengujian itu belum menjawab pertanyaan tersebut.
- **F8** (major, segment 104): “Batas bawah biaya mengikat” dapat terdengar seperti aturan yang wajib dipatuhi. Dalam konteks ini, “binds” berarti batas bawah itu sedang membatasi seberapa jauh biaya dapat turun.  
  Proposed fix: Ketika batas bawah menahan biaya agar tidak turun lebih jauh, berapa banyak ruang blok yang tidak terpakai, dan siapa yang membayar di atas batas bawah itu?
- **F9** (critical, segment 116): “Bukti yang mendukung ataupun menyangkal hubungan itu” mempersempit “evidence either way” ke satu hubungan yang tidak ditetapkan dalam kalimat sumber. Kedua tahun itu ditampilkan terpisah dan tidak dihitung sebagai bukti ke arah mana pun.  
  Proposed fix: Kami menampilkan kedua tahun itu secara terpisah dan tidak memasukkannya sebagai bukti ke arah mana pun.
- **F10** (major, segment 120): “Dengan pelaksana dan aturannya sendiri” dapat dibaca sebagai penunjukan orang atau lembaga. “Runner” merujuk pada skrip yang menjalankan pengujian.  
  Proposed fix: Pengujian pada periode-periode 2027 akan memakai skrip dan aturan tersendiri yang ditetapkan sebelum data dari periode-periode itu dilihat. Pengujian tersebut akan diterbitkan sebagai versi baru bertanggal, sementara versi ini tetap disimpan.
- **F11** (critical, segment 135): “Δlog biaya<sub>q</sub>” dapat dibaca sebagai perubahan log biaya total. Besaran di ruas kiri adalah perubahan log tarif biaya pada persentil q, sebagaimana didefinisikan sebelum persamaan.  
  Proposed fix: Untuk periode yang berurutan, Δlog(tarif biaya<sub>q</sub>) = a + b·Δlog(blok/hari) + c·(imbal hasil logaritmik harga BTC) dengan OLS, 2016–2024 (241 pasangan).
- **F12** (major, segment 135): “H1 kemiringan median” dan “kemiringan median +0,00” dapat dibaca sebagai median dari sejumlah kemiringan. Median yang dimaksud adalah tarif biaya yang digunakan untuk mengestimasi kemiringan regresi.  
  Proposed fix: H1: kemiringan regresi untuk tarif biaya median -2,89; 2025–26 (batas bawah biaya, deskriptif, 26 pasangan): kemiringan regresi untuk tarif biaya median +0,00.
- **F13** (critical, segment 137): “Hasil ujung murah yang didukung dan ditetapkan sebelumnya” menyiratkan bahwa hasilnya sudah ditentukan. Yang ditetapkan sebelumnya adalah hipotesis yang diuji; hasil pengujian mendukungnya.  
  Proposed fix: dan kesimpulannya mencakup hubungan itu, dengan keterangan bahwa responsnya lebih kuat di segmen bertarif rendah, sesuai dengan hipotesis H1b yang telah ditetapkan sebelumnya dan didukung oleh hasil pengujian.
- **F14** (major, segment 140): “Pembagian keterisian yang tetap” tidak jelas merujuk pada pengelompokan periode menurut keterisian. “Interval murah-dikurangi-mahal dan keterisian relatif” juga dapat dibaca sebagai selisih tarif, bukan selisih kemiringan, dan tidak jelas bahwa kedua besaran memiliki interval.  
  Proposed fix: Yang baru dalam pengujian akhir adalah interval bootstrap, pengelompokan periode menurut keterisian dengan ambang tetap, interval untuk selisih kemiringan antara segmen bertarif rendah dan tinggi, interval untuk selisih kemiringan relatif menurut keterisian, serta uji sensitivitas.
- **F15** (major, segment 144): “Bagian dari kemiringan median” dapat dibaca sebagai proporsi dari median beberapa kemiringan. Acuan yang dimaksud adalah kemiringan regresi untuk tarif biaya median.  
  Proposed fix: H2 dan H3 dinyatakan sebagai proporsi dari kemiringan regresi untuk tarif biaya median.
- **F16** (critical, segment 145): “Tidak berarti model telah memperhitungkan” hanya mengatakan bahwa pengendalian tidak dapat disimpulkan. Sumber secara tegas mengatakan bahwa penggunaan imbal hasil harga tidak mengendalikan pengaruh faktor-faktor tersebut.  
  Proposed fix: Penggunaan imbal hasil harga bitcoin pada periode kedua tidak mengendalikan pengaruh permintaan transaksi, volatilitas, atau perubahan rezim.
- **F17** (critical, segment 146): “Aturan penarikan tidak terdefinisi 2,5% dari protokol” tidak menjelaskan bahwa 2,5% adalah ambang dalam aturan protokol untuk sampel ulang yang tidak terdefinisi. “Tidak berpangkat penuh” juga mengaburkan bahwa audit memeriksa rank matriks regresi.  
  Proposed fix: Audit yang mengulang 2.000 pengambilan sampel ulang (beserta variasi panjang blok bootstrap dan definisi keterisian) tidak menemukan sampel ulang yang tidak terdefinisi atau yang matriks regresinya tidak memiliki rank penuh. Karena itu, aturan protokol dengan ambang 2,5% untuk sampel ulang yang tidak terdefinisi tidak terpicu, dan tidak ada klasifikasi yang berubah.
- **F18** (major, segment 152): “Kemiringan periode yang lebih penuh dikurangi yang lebih longgar” tidak jelas menyatakan bahwa kedua besaran yang dikurangkan adalah kemiringan. “Kemiringan median” juga mengaburkan acuan pembaginya.  
  Proposed fix: Selisih antara kemiringan pada periode yang lebih penuh dan kemiringan pada periode yang lebih longgar, sebagai proporsi dari kemiringan regresi untuk tarif biaya median: -49% (-144% hingga +14%).
- **F19** (critical, segment 164): “Dibagi pada median” dapat dibaca sebagai operasi pembagian. Median pangsa blok penuh adalah ambang untuk mengelompokkan periode, bukan penyebut. Penyebutnya adalah nilai mutlak kemiringan regresi untuk tarif biaya median.  
  Proposed fix: H2: selisih kemiringan regresi antara periode yang lebih penuh dan periode yang lebih longgar, sebagai proporsi dari nilai mutlak kemiringan regresi untuk tarif biaya median. Periode dikelompokkan dengan ambang median pangsa blok penuh dalam jendela pengujian (blok dihitung penuh jika bobotnya ≥ 3.998.000 WU). Didukung jika batas atas ≤ −25%; kelas lainnya ditetapkan dalam protokol.
- **F20** (major, segment 172): “Kemiringan median” dapat terbaca sebagai median dari beberapa kemiringan. “Selisih keterisian ... (absolut)” juga dapat terbaca sebagai selisih tingkat keterisian atau nilai mutlak, padahal rentangnya adalah selisih kemiringan dalam satuan asalnya.  
  Proposed fix: kemiringan regresi untuk tarif biaya median -3,56 hingga -2,22; selisih kemiringan antara kelompok keterisian -2,82 hingga 0,01 (dalam satuan kemiringan, bukan sebagai proporsi)
- **F21** (critical, segment 172): “Penyebut kemiringan” menyiratkan bahwa penyebut dalam rumus kemiringan dianggap tetap. Yang dianggap tetap adalah kemiringan yang digunakan sebagai penyebut dalam perhitungan hasil konsentrasi.  
  Proposed fix: rentang konsentrasi dihitung dengan menganggap kemiringan yang digunakan sebagai penyebut bernilai tetap.
- **F22** (major, segment 174): “Pasokan × tahun terpusat” tidak jelas menyatakan bahwa tahun adalah variabel yang dipusatkan sebelum dibentuk interaksi dengan pasokan.  
  Proposed fix: <b>Konsentrasi dengan penyesuaian waktu</b> (menambahkan interaksi antara pasokan dan variabel tahun yang dipusatkan, karena konsentrasi naik seiring waktu)
- **F23** (major, segment 175): “Kemiringan median” mengaburkan bahwa median merujuk pada tarif biaya, dan “murah dikurangi mahal” dapat terbaca sebagai pengurangan tarif, bukan pengurangan kemiringan regresi.  
  Proposed fix: kemiringan regresi untuk tarif biaya median -2,41 hingga -3,11; selisih kemiringan antara segmen bertarif rendah dan tinggi -3,55 hingga -4,41; selisih kemiringan menurut keterisian sebagai bagian dari nilai mutlak kemiringan regresi untuk tarif biaya median -29% hingga -68%
- **F24** (major, segment 185): “Kemiringan median kami sebesar 2,9” dapat dibaca sebagai median beberapa kemiringan. Angka yang dibandingkan dengan hasil Buterin adalah kemiringan regresi untuk tarif biaya median.  
  Proposed fix: Kemiringan regresi kami untuk tarif biaya median, sebesar 2,9 (setara dengan elastisitas sekitar 0,35), lebih curam daripada rentang itu
- **F25** (major, segment 186): “Di bawah dua skenario penetapan, yang membuat pertanyaan itu belum terselesaikan” tidak menjelaskan apa yang ditetapkan dan dapat mengatribusikan ketidakpastian pada penggunaan dua skenario itu sendiri, bukan pada hasil pengujian.  
  Proposed fix: dan menguji, dalam dua skenario pengelompokan blok, satu prediksi operasional dari pembatasan kapasitas: respons yang lebih kuat ketika konsentrasi pool lebih tinggi. Hasil pengujian itu belum menjawab pertanyaan tersebut.

## Could not verify

- Label sumbu yang tampil pada grafik sebar tidak dapat diperiksa tanpa grafiknya. Segmen 38 menyebut perubahan pada kedua sumbu, sedangkan segmen 44 menyebut besarannya tanpa kata “perubahan”; masing-masing terjemahan mengikuti teks Inggrisnya.
- Redaksi Inggris pada segmen 167 tidak menentukan dengan tegas apakah kategori “not supported” mencakup kombinasi satu batas yang berlawanan arah dan satu batas tanpa interaksi material. Protokol lengkap tidak disertakan.
