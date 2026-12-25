# Translation review: /id/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ffc52a1e6a48182e564e4adbf823b34882c9cfb7748982cdb883d0eda79e15d5`; 12626 tokens in, 3060 out; about $0.03.

## Verdict

Only after the fixes below. The translation preserves the security disclosure, but several instructions could mislead readers about which key to use, how to interpret the verification results, or when to report a failure.

## Findings

- **F1** (major, segment 2): In the standalone description, “kunci penandatanganan publik kami” can be read as a key used to sign publicly. The reader uses the public key to verify the signature, not to sign.  
  Proposed fix: Cara memastikan bahwa berkas data, kode, atau protokol suatu studi benar-benar berasal dari The Economic Node dan belum diubah, dengan menggunakan kunci publik kami untuk memverifikasi tanda tangan.
- **F2** (major, segment 4): “Memeriksa salinan … terhadap tanda tangan kami” reads like an instruction to compare the copy directly with the signature, rather than to use the signature to check the copy.  
  Proposed fix: Anda dapat menggunakan tanda tangan kami untuk memeriksa apakah salinan yang Anda temukan di mana pun telah diubah.
- **F3** (major, segment 9): “Kunci polosnya” does not tell readers what distinguishes the second download from the first: it contains just the public key, not the key in the format used by the check below.  
  Proposed fix: Unduh <a href="/allowed_signers" download>allowed_signers</a> (kunci dalam format yang digunakan untuk pemeriksaan di bawah) atau <a href="/signing-key.pub" download>signing-key.pub</a>, yang hanya berisi kunci publik. Sidik jarinya adalah:
- **F4** (major, segment 12): “Diperiksa terhadap kunci sebelumnya” says the older copy is checked against the previous key but does not clearly convey that the previous key works for verifying signatures made before that date.  
  Proposed fix: Salinan yang ditandatangani sebelum tanggal itu, misalnya salinan yang diarsipkan di Zenodo, dapat diverifikasi dengan kunci sebelumnya: gunakan <a href="/retired_signers" download>retired_signers</a> sebagai pengganti <code>allowed_signers</code> dalam perintah di bawah.
- **F5** (major, segment 14): “Yang ada bersama macOS, Linux, dan Windows” does not clearly say that the required tool comes with the named operating systems, so readers may think they need to obtain it separately.  
  Proposed fix: Anda hanya memerlukan <code>ssh-keygen</code> yang disertakan dalam macOS, Linux, serta Windows 10 atau versi Windows yang lebih baru.
- **F6** (major, segment 16): “Mencetak” can suggest a physical printout, and “setiap berkas … menampilkan” makes the file itself sound like the source of the status. The fingerprint and status are outputs of the check.  
  Proposed fix: Di macOS, gunakan <code>shasum -a 256 -c --ignore-missing SHA256SUMS</code>; di Windows, <code>certutil -hashfile &lt;file&gt; SHA256</code> menampilkan sidik jari berkas untuk dibandingkan dengan baris yang sesuai dalam daftar. Hasil pemeriksaan untuk setiap berkas yang Anda unduh seharusnya menunjukkan <code>OK</code>.
- **F7** (major, segment 18): After “Unduh lagi,” the phrase “jika masih gagal” can refer to the download failing again. The English asks readers to report a file that still fails verification after being downloaded again.  
  Proposed fix: Unduh lagi berkas itu dari halaman materi studi di situs ini. Jika berkas yang diunduh ulang masih gagal dalam pemeriksaan, mohon <a href="/contact/">beri tahu kami</a>.

## Could not verify

- The command blocks introduced in segments 14 and 15 were not included, so their preservation could not be checked.
