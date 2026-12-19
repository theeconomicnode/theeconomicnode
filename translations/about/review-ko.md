# Translation review: /ko/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `38d938b5a1ce5126bcfd1cb5b25b07350ef1eefdb1f8653daf07d9b799013942`; 7969 tokens in, 4806 out; about $0.03.

## Verdict

Only after the fixes below. The most consequential issue is that the Korean attributes the distinction between observation and self-reporting to Bitcoin itself rather than to its transaction record.

## Findings

- **F1** (critical, segment 10): In '비트코인은 … 가운데 하나이며, 자기 보고가 아닌 관찰에 근거합니다,' Bitcoin remains the subject of '관찰에 근거합니다.' The English says that the transaction record is observed rather than self-reported, not that Bitcoin itself is based on observation.  
  Proposed fix: 그래서 비트코인은 확인된 모든 트랜잭션이 표본이 아닌 완전한 공개 기록에 남아 있는 몇 안 되는 화폐 시스템 가운데 하나입니다. 이 기록은 자기 보고가 아닌 관찰에 근거합니다.
- **F2** (major, segment 10): '사람이나 그 이유' leaves '그 이유' without a clear referent. The English specifically says the record does not show the people behind the transactions or their reasons for acting.  
  Proposed fix: 이 기록에는 코인, 금액, 수수료, 시점이 나타나지만, 누가 트랜잭션을 했는지나 왜 했는지는 나타나지 않습니다.
- **F3** (major, segment 16): In '검토, 저희의 답변과 함께 공개됩니다,' '검토' can mean the act of reviewing. The English says that the reviews themselves are made public alongside the study and the authors’ responses.  
  Proposed fix: <b>열린 결과물</b><span>각 연구는 분석 코드, 집계 데이터, 검토 내용, 그리고 검토에 대한 저희의 답변과 함께 공개됩니다.</span>
- **F4** (major, segment 24): '사용한 모델이 정확히 기재되어 있습니다' puts the emphasis on accurate reporting. The English specifically promises that the research materials identify the exact models used.  
  Proposed fix: 각 연구의 연구 자료에는 사용한 모델의 정확한 명칭이 명시되어 있습니다.
- **F5** (major, segment 33): '비트코인 및 기술 기업에 대한' can be read as referring to Bitcoin companies and technology companies. The English lists Bitcoin itself and technology companies as investment targets, a distinction also made in segment 34.  
  Proposed fix: 그리고 비트코인에 초기부터 투자하고 기술 기업에도 초기 단계에 투자한 경험
- **F6** (major, segment 36): '발표된 측정 지표' drops 'its.' The English limits the one-off extracts to measures published by The Economic Node, not published measures in general.  
  Proposed fix: 조직이 자체적으로 사용할 수 있도록 The Economic Node가 공개한 측정 지표에서 일회성으로 데이터를 추출해 제공하는 일

## Could not verify

- Segment 27: The referent of 'one' in 'explain how to verify one' is not explicit in the English. It could refer to a timestamp or to the proof for an individual protocol.
