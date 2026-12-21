# Translation review: /ko/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `18b3eb78e97a9fea46fe02c1daf9a99ae68753e609a5e4869e253daa165abad5`; 12144 tokens in, 3151 out; about $0.03.

## Verdict

Only after the fixes below. The standalone description needs a plain-language gloss, and the register needs clearer wording for the evidence it uses to identify protocols and document when they were fixed.

## Findings

- **F1** (major, segment 2): In the standalone description, “트랜잭션 비용” leaves an unexplained technical loanword where the English uses the ordinary term “transaction costs.”  
  Proposed fix: 트랜잭션(거래) 비용
- **F2** (major, segment 21): “비트코인에 찍은 타임스탬프” can read as a mark placed on bitcoin itself, rather than a timestamp recorded on the Bitcoin blockchain. That distinction matters because the timestamp is evidence of when the protocol was fixed.  
  Proposed fix: 분석을 실행하기 전에 비트코인 블록체인에 기록한 타임스탬프가 있으면 그것을, 없으면 저희 내부 기록을 제시하며, 어느 쪽인지 연구에 밝힙니다.
- **F3** (major, segment 29): “프로토콜의 지문” is a literal rendering that does not let a general reader identify what the ledger records: a digital value that identifies the protocol.  
  Proposed fix: 저희의 공개 프로토콜 원장에는 저희가 동결한 각 프로토콜을 식별하는 값(디지털 지문)과 실제 날짜, 그리고 비트코인 블록체인에 타임스탬프를 기록한 시점이 분석 실행 전이었는지 후였는지가 적혀 있습니다.

## Could not verify

Nothing listed.
