# Translation review: /id/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `df84536492b633ee435334ab548c9abeec4216ab7d80843d7af69cc3ba8679fa`; 7719 tokens in, 6863 out; about $0.04.

## Verdict

Publish as a labelled translation only after the fixes below. The translation blurs what the evidence establishes versus what it might suggest, makes critical review sound like rebuttal, and changes parts of the investment disclaimer and verification commitments.

## Findings

- **F1** (major, segment 4): “Menjalankan ekonomi Bitcoin empiris” sounds like operating an economy. The English describes conducting empirical research in Bitcoin economics.  
  Proposed fix: The Economic Node melakukan riset empiris di bidang ekonomi Bitcoin: studi tentang Bitcoin sebagai sistem moneter dan ekonomi berdasarkan sejarah, struktur, dan perilakunya yang dapat diamati.
- **F2** (critical, segment 7): “Ditetapkan oleh bukti Bitcoin” can sound like the evidence sets or stipulates something, while “disarankannya bagi ekonomi” sounds like advice for the economy. The English distinguishes what the evidence establishes from what it might imply for economics as a discipline.  
  Proposed fix: Bitcoin adalah instrumennya; implikasinya bisa lebih luas. Setiap studi memisahkan tiga hal: apa yang dapat dipastikan berdasarkan bukti dari Bitcoin, apa yang mungkin diisyaratkan oleh bukti itu bagi ilmu ekonomi secara lebih luas, dan apa yang masih memerlukan bukti dari sistem moneter lain sebelum dapat kami nyatakan.
- **F3** (major, segment 9): “Orang asing” is readily read as foreign nationals. “Strangers” means people who do not know one another. “Bank menyimpan rekeningnya” also suggests storing accounts rather than maintaining them.  
  Proposed fix: Uang adalah salah satu cara tertua bagi manusia untuk berkoordinasi dengan orang yang tidak mereka kenal, dan biasanya bertumpu pada otoritas pusat: bank sentral menerbitkan uang, bank mengelola rekening, dan para ekonom mempelajari uang melalui survei, sampel, dan statistik resmi.
- **F4** (major, segment 9): “Tanpa ada yang memimpin” says no one leads, rather than no one being in charge. “Berstempel waktu” also departs from the fixed term “cap waktu” used in segment 27.  
  Proposed fix: Sejak 2009, Bitcoin memungkinkan orang di seluruh dunia berkoordinasi soal uang tanpa ada pihak yang memegang kendali, dan setiap transaksi di buku besarnya bersifat publik, diberi cap waktu, dan dapat diperiksa dari full node milik kami sendiri.
- **F5** (major, segment 10): In “pada catatan yang lengkap, bukan sampel, dan diamati, bukan dilaporkan sendiri,” the observed-versus-self-reported contrast can attach to the record. In English it is the behavior that is observed rather than self-reported.  
  Proposed fix: Itulah yang menjadikan Bitcoin salah satu dari sedikit tempat yang memungkinkan perilaku ekonomi diukur dengan presisi seperti ini: pengukuran didasarkan pada catatan lengkap, bukan pada sampel, dan perilaku itu diamati, bukan dilaporkan sendiri oleh orang yang bersangkutan.
- **F6** (major, segment 10): “Apa artinya bagi uang itu sendiri” can be read as what this means for money or how it affects money. The English asks what observing that behavior reveals about money.  
  Proposed fix: Ini kesempatan langka untuk melihat bagaimana orang menabung, membelanjakan, dan mengatur uang ketika tidak ada otoritas pusat yang menetapkan aturan, serta apa yang dapat dipahami tentang uang itu sendiri dari perilaku tersebut.
- **F7** (critical, segment 15): “Disanggah” can imply that the reviewers rebutted the tests. The English describes adversarial scrutiny without saying the tests were refuted.  
  Proposed fix: <b>Metode yang dapat diperiksa</b><span>Uji ditetapkan sebelum pengujian konfirmasi dijalankan, lalu ditelaah secara kritis oleh peninjau AI yang terpisah untuk mencari kelemahannya.</span>
- **F8** (critical, segment 17): “Hasil disanggah” can imply that the results were rebutted. The English says they are subjected to challenge, not that the challenge overturns them.  
  Proposed fix: hasil ditelaah secara kritis untuk mencari kelemahannya
- **F9** (major, segment 17): “Standar bukti tetap menuntut” is a literal calque that leaves it unclear what the standard demands. The condition is that the evidentiary standard must remain stringent.  
  Proposed fix: tetapi hanya jika standar bukti tetap ketat
- **F10** (major, segment 19): “Apa yang bukan kami” reads as “what is not us.” The heading introduces activities and roles the project disclaims.  
  Proposed fix: Yang tidak kami lakukan
- **F11** (critical, segment 22): “Menahan apa pun” means restraining or withholding something. In the investment disclaimer, “hold” means continuing to own what one already holds.  
  Proposed fix: <b>Bukan nasihat investasi.</b> Tidak ada satu pun di sini yang merupakan rekomendasi untuk membeli, menjual, atau mempertahankan kepemilikan atas apa pun.
- **F12** (major, segment 24): “Pendiri dan Direktur Riset” can refer to two people in Indonesian. The English assigns question selection, publication approval, accountability and design decisions to one person holding both roles.  
  Proposed fix: Use “Pendiri sekaligus Direktur Riset kami” in the first sentence and “Pendiri sekaligus Direktur Riset” in the sentence about design decisions.
- **F13** (major, segment 24): In “model yang digunakan secara persis,” “secara persis” appears to describe how the models were used. The disclosure is about identifying exactly which models were used.  
  Proposed fix: Materi riset setiap studi menyebutkan dengan tepat model apa saja yang digunakan.
- **F14** (critical, segment 27): “Sebelum proses konfirmasinya” blurs the distinction between the confirming run and the wider confirmation process. “Cap waktunya muncul” can also be read as when the timestamp appeared to readers rather than when the protocol was timestamped. The record compares the timing of the timestamp with the confirming run.  
  Proposed fix: <b>Uji ditetapkan sebelum dijalankan.</b> Protokol setiap studi ditetapkan sebelum pengujian konfirmasi dijalankan dan diterbitkan bersama studi. Jika protokol juga diberi cap waktu di Bitcoin, buktinya menunjukkan kapan cap waktu itu diberikan; <a href="/methods/timestamps/">catatan cap waktu</a> mencantumkan setiap protokol yang telah kami bekukan dan apakah protokol itu diberi cap waktu sebelum atau sesudah pengujian konfirmasi dijalankan.
- **F15** (major, segment 29): “Hasil nihil” and “yang nihil” omit “(null)” from the fixed result label. Without it, readers may take “nihil” to mean that no result was obtained rather than that a null result was obtained and published.  
  Proposed fix: <b>Hasil nihil (null) diterbitkan.</b> <a href="/research/">Daftar riset</a> mencantumkan setiap hasil, termasuk hasil nihil (null), hasil yang lebih sempit, dan hasil yang tidak konklusif.
- **F16** (critical, segment 31): “Setelah diunggah” makes uploading the trigger for showing the DOI. The English makes completed deposit in the archive the trigger, not merely uploading files.  
  Proposed fix: DOI suatu studi dicantumkan pada halaman studi tersebut setelah pengarsipannya di Zenodo selesai.
- **F17** (major, segment 33): “Dipimpin oleh Pendiri dan Direktur Riset” can imply two leaders. The English attributes both leadership roles and the stated experience to one person.  
  Proposed fix: Proyek ini dipimpin oleh Pendiri sekaligus Direktur Risetnya, yang memiliki pengalaman
- **F18** (major, segment 33): “Penjaminan kredit” refers to guaranteeing loans. Credit underwriting refers to assessing credit risk and eligibility, not providing a guarantee.  
  Proposed fix: latar belakang di bidang penjualan, operasional, dan penilaian kelayakan kredit di lembaga keuangan besar
- **F19** (major, segment 35): “Produk keuangan, bursa, kustodian, atau analitik” uses terms for an exchange and a custodian, rather than for the exchange and custody product categories. In particular, a custodian is a provider, not the service it provides.  
  Proposed fix: The Economic Node tidak menjual produk di bidang keuangan, pertukaran, kustodi, atau analitik yang ditelitinya.
- **F20** (critical, segment 35): “Dukungan tanpa syarat” says the support comes with no conditions at all. “Unrestricted support” refers to support without restrictions on how it may be used.  
  Proposed fix: Proyek ini menyambut dukungan tanpa pembatasan penggunaan, hibah riset, dan pendanaan institusional.
- **F21** (major, segment 36): “Potongan data khusus … dari ukuran-ukurannya” is a calque that obscures what is offered: a custom extract or maintained feed drawn from the project's metrics for the organization's own use.  
  Proposed fix: Proyek ini juga dapat menyiapkan data dari metriknya sesuai kebutuhan suatu organisasi untuk digunakan sendiri oleh organisasi tersebut, baik berupa hasil ekstraksi satu kali maupun umpan data yang dikelola secara berkelanjutan dan didokumentasikan.

## Could not verify

- Segment 33: The English phrase “early-stage investor in Bitcoin and technology companies” can refer either to investment in Bitcoin itself and in technology companies, or to investment in Bitcoin companies and technology companies. The translation chooses the latter; the supplied text does not settle the intended reading.
