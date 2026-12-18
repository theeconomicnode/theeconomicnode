# Translation review: /ja/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `813379b1c164877c621fa7b14913616776ae6aa53d1a7081d8e8e8d49dcd59db`; 8970 tokens in, 3282 out; about $0.03.

## Verdict

Only after the fix below. The translation otherwise preserves the distinction between what the node records, what must be inferred, and what requires outside evidence.

## Findings

- **F1** (critical, segment 16): 「ただし、その時刻は正確ではありません」 states categorically that the timestamp is inaccurate. The English says that Bitcoin's rules constrain the timestamp without ensuring that it is exact.  
  Proposed fix: ただし、これらのルールはタイムスタンプが正確な時刻を示すことまでは保証しません。

## Could not verify

- Segment 35: The English does not make clear whether “it” in “the machine it runs on” refers to the full node or the data extraction process. 「それ」 in the translation can be read as referring to the latter.
