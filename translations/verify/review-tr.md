# Translation review: /tr/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b5994c3b6ffe4bb7d0f4d1afbf197f5f78d29ec9b9a7d9d86ff4b65623b13a8b`; 12701 tokens in, 2155 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish verification of the signed list from comparison of a file’s fingerprint, and to clarify how older copies are verified and when readers should report a failed check.

## Findings

- **F1** (major, segment 7): “her dosyanın SHA-256 parmak iziyle birlikte bir listesi olan” does not clearly say that there is one list containing every file and its fingerprint. “bu listenin imzamız olan” is grammatically broken and obscures what the signature file contains.  
  Proposed fix: Her çalışmanın araştırma materyallerinde, tüm dosyaları SHA-256 parmak izleriyle birlikte listeleyen <code>SHA256SUMS</code> dosyası ve bu listeye attığımız imzayı içeren <code>SHA256SUMS.sig</code> dosyası bulunur.
- **F2** (critical, segment 7): “Parmak izi doğrulanan bir listede” can be read as saying that the list’s fingerprint is verified. The English says that the file’s fingerprint appears on a list whose signature verifies.  
  Proposed fix: Parmak izi, imzası doğrulanmış bir listede yer alan dosya bizden değiştirilmeden gelmiştir.
- **F3** (major, segment 12): “önceki anahtara karşı kontrol edilir” says that the copy is checked against the previous key, but does not clearly convey that the older signature verifies with that key.  
  Proposed fix: Bu tarihten önce imzalanmış bir kopya (örneğin Zenodo'da arşivlenmiş bir kopya) önceki anahtarla doğrulanır: aşağıdaki komutta <a href="/retired_signers" download>retired_signers</a> dosyasını <code>allowed_signers</code> yerine kullanın.
- **F4** (major, segment 18): Immediately after “yeniden indirin,” the phrase “yine de başarısız olursa” can mean that the download fails. The instruction is to contact the project if the downloaded copy still fails verification.  
  Proposed fix: Dosyayı bu sitedeki çalışmanın araştırma materyalleri sayfasından yeniden indirin. Kontrol yine başarısız olursa lütfen <a href="/contact/">bize bildirin</a>.

## Could not verify

- The standalone command blocks introduced in segments 14 and 15 were not supplied, so their transcription and placement could not be checked.

## Minimal-diff review, 2026-12-28

Segments [7] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 7 should clearly distinguish the list of files and their fingerprints from the separate file containing the signature of that list.

- **F5** (major, segment 7): “her dosyanın SHA-256 parmak iziyle birlikte tek bir listesi” can read as a separate list for each file rather than one list that pairs every file with its own fingerprint. The singular “dosyasını” after the two names also leaves the distinction between the list file and its signature file unclear.  
  Proposed fix: Her çalışmanın araştırma materyalleri, her dosyayı kendi SHA-256 parmak iziyle birlikte listeleyen <code>SHA256SUMS</code> dosyasını ve bu listeyi imzalamak için kullandığımız imzayı içeren <code>SHA256SUMS.sig</code> dosyasını içerir.
