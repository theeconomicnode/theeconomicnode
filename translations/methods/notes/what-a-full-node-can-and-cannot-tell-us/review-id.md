# Translation review: /id/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ed576af103ca63a0209f650bd2d5aedb9a36291c0c9bea661d43a851f5a1946d`; 8163 tokens in, 2087 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to restore the distinction between types of evidence and individual pieces of evidence, distinguish inferences about who holds or moves bitcoin from conclusions generally, and avoid narrowing the hardware disclosure beyond what the English says.

## Findings

- **F1** (major, segment 2): “cara kami melabeli tiap bukti” says that the authors label each piece of evidence. The English says that the studies label each kind of evidence.  
  Proposed fix: serta cara studi kami memberi label pada setiap jenis bukti.
- **F2** (major, segment 19): “setiap kesimpulan adalah asumsi” says that every conclusion is an assumption. The English applies this caveat specifically to inferences about who holds or moves bitcoin.  
  Proposed fix: dan setiap inferensi semacam itu merupakan asumsi yang bisa keliru:
- **F3** (major, segment 35): “mesin tempat ekstraksi itu berjalan” explicitly identifies the machine as the one running data extraction. The English does not resolve whether the machine runs the extraction or the full node.  
  Proposed fix: dan sama sekali tidak menjelaskan mesin yang digunakan.

## Could not verify

- In segment 35, the supplied English does not establish whether the final “it” refers to the full node or to the data extraction.
