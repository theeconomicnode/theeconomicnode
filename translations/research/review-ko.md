# Translation review: /ko/research/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4fc63d2e315c63517f248203f06938d271157c78f18bbad1c7c637ca99a128ae`; 12579 tokens in, 5540 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes what the register says it publishes, risks presenting tested findings as validated, and misstates where methods notes disclose whether they include supporting materials.

## Findings

- **F1** (major, segment 2): In the standalone description, “트랜잭션 비용” leaves a technical loanword unexplained where the English “transaction costs” is accessible to a general reader.  
  Proposed fix: 트랜잭션(비트코인 이동 등을 기록하는 단위)에 드는 비용
- **F2** (major, segment 4): “어느 것도 다른 연구를 필요로 하지 않습니다” reads as a claim that the studies do not rely on one another, rather than telling readers they can read any study without first reading the others.  
  Proposed fix: 어느 연구든 다른 연구를 먼저 읽지 않고 이해할 수 있습니다.
- **F3** (major, segment 4): “기대보다 적게 나온 결과” can mean that fewer results were produced or that a measured value was lower than expected. The English says the studies found less than the authors expected.  
  Proposed fix: 최신순으로 나열하며, 발견이 없었거나 발견한 내용이 예상에 못 미친 경우에도 결과를 함께 싣습니다.
- **F4** (major, segment 6): “현재 버전이 적혀” suggests that the study page states the version, rather than hosting the current version of the study itself.  
  Proposed fix: 각 연구의 페이지에는 해당 연구의 현재 버전이 실려 있으며, 정정 사항은 아래에 나열되어 있습니다.
- **F5** (critical, segment 8): “프로토콜에 따라 검증한 ... 발견” can be read as findings that were validated. The English says they were tested against the protocol, without saying they passed.  
  Proposed fix: 직접 얻은 실증적 발견으로, 분석 실행 전에 확정한 프로토콜을 기준으로 점검했습니다.
- **F6** (major, segment 21): “검증 내용” can mean a description of what was checked. The English says the study supplies the tests themselves, alongside the rules for deciding whether they pass or fail.  
  Proposed fix: 테스트와 통과 여부를 판정하는 규칙, 그리고 이 테스트와 규칙을 언제 확정했는지 보여 주는 증거를 담습니다.
- **F7** (major, segment 23): “집계한 데이터 세트와 모든 차트와 표를 다시 만들어 내는 코드” can be read as a single deliverable: code that rebuilds the datasets as well as the charts and tables. The English lists the aggregate datasets separately and says the code rebuilds every chart and table.  
  Proposed fix: <b>데이터와 코드.</b> 집계 데이터 세트를 제공하며, 모든 차트와 표를 다시 만드는 코드도 제공합니다.
- **F8** (major, segment 26): “공개 자료와 대조하고” leaves unstated what is checked and reads as though the notes do the checking. The English says the notes themselves are checked against public sources.  
  Proposed fix: 방법론 노트는 발견을 보고하는 대신 절차를 설명합니다. 노트의 내용은 공개 자료와 대조해 확인하며, 노트는 공개 전에 승인을 받습니다.
- **F9** (critical, segment 26): “노트 자체에 있다고 밝힌 경우” makes the note the place where the materials are said to be. In the English, the note itself is where their inclusion must be disclosed.  
  Proposed fix: 프로토콜, 데이터 또는 코드는 노트 자체에서 제공한다고 명시한 경우에만 포함됩니다.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 8, 10, 12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should clarify which below-expectation results are listed and how the pre-set protocol was used to test findings.

- **F10** (major, segment 4): “기대보다 적게 나온 결과” can be read as meaning that fewer results came out than expected. In the English, “less than we expected” describes what the studies found, not how many results they produced.  
  Proposed fix: 아무것도 발견하지 못했거나 발견한 바가 예상에 못 미친 결과도 함께 실려 있습니다.
- **F11** (major, segment 8): “프로토콜에 따라 점검한” says the check followed the protocol, but does not say that the findings were tested against the criteria set in it before the run.  
  Proposed fix: 실행 전에 확정한 프로토콜의 기준으로 검증한 독자적인 실증 발견입니다.
