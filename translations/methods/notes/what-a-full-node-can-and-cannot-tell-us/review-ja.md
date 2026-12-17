# Translation review: /ja/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7247ae22cf067b933aae1e6e4f6a65b8a4957c93083e32178181a1535c460bb4`; 8972 tokens in, 3031 out; about $0.02.

## Verdict

Only after the fix below. The translation preserves the numerical result but weakens what the study says it verified before running its tests.

## Findings

- **F1** (critical, segment 14): 「発行量と照合しました」 says that the reconstructed stock was checked against issuance. The English says the check verified that they matched, with the degree of agreement quantified in the next sentence as 99.9996%.  
  Proposed fix: どの検定も実行する前に、再構成したストックがプロトコルによるビットコインの発行量とほぼ一致することを確認しました。

## Could not verify

- Segment 35: The English does not establish whether “the machine it runs on” refers to the machine running the full node or the machine running the data-extraction process.
