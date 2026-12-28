# Translation review: /ko/questions/bitcoin-spent-less/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6b7b89464bcfd5b3ba426f529911e4794ad6743b129bad7fc9a4b0d82d126b9f`; 11953 tokens in, 3677 out; about $0.03.

## Verdict

Only after the fixes below. Restore and check the missing end of the English description before publication. The Korean also needs to distinguish on-chain movement from payment, describe the limited scope of the finding without implying a narrow margin, and make the 2016–2017 comparison unambiguous.

## Findings

- **F1** (major, segment 1): In the standalone title, “덜 지출되나요?” reads as a question about spending money. Here “spent” means moved, whether or not a payment took place.  
  Proposed fix: 비트코인은 예전보다 덜 지출(이동)됩니까?
- **F2** (major, segment 2): The standalone description opens with “작은 코인” without saying that these are separate pieces of bitcoin with small amounts, and “지출되었습니다” can be read as payment rather than movement.  
  Proposed fix: 최근에는 작은 코인(비트코인의 개별 조각 중 금액이 작은 것)이 2013년부터 2016년까지 같은 나이였던 작은 코인보다 조금 더 자주 지출되었습니다(여기서 지출은 옮겨졌다는 뜻입니다).
- **F3** (critical, segment 2): The English ends at “was,” but “지출된 비율은 더 작았습니다” supplies a complete finding. The missing ending could contain a comparison or qualification that the Korean does not carry.  
  Proposed fix: 영문 끝부분을 복원한 뒤 둘째 문장을 완성하십시오. 확인 전에는 “그러나 매년 당시 존재하던 비트코인 전체 중 더 작은 비율이 …”까지만 옮길 수 있습니다.
- **F4** (major, segment 5): The repeated heading “덜 지출되나요?” has the same payment reading as the page title. Use the same wording in both places.  
  Proposed fix: 비트코인은 예전보다 덜 지출(이동)됩니까?
- **F5** (critical, segment 8): “근소한 결과” suggests a small margin or a result that barely met a threshold. “A narrow result” limits the scope of the finding.  
  Proposed fix: 조금 더 자주 지출되었습니다. 이 결과가 적용되는 범위는 제한적입니다.
- **F6** (critical, segment 8): “2016년부터 2017년보다” can be parsed as “from 2016 onward, lower than in 2017.” The comparison is with the corresponding share for the full 2016–2017 period.  
  Proposed fix: 매년 각 분기 초에 존재하던 비트코인 가운데 지출된 비율은 2016년부터 2017년까지의 해당 비율보다 낮았습니다.
- **F7** (major, segment 13): In the translated study title, “더 많이 지출되나요” invites a reading specifically about a larger amount of bitcoin. The English leaves “more or less” open to amount or frequency.  
  Proposed fix: 연구 <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [비트코인은 예전보다 더 지출됩니까, 아니면 덜 지출됩니까?]를 바탕으로 작성했습니다. 2026년 12월 13일.

## Could not verify

- The missing end of the English description in segment 2, including whether it specifies a comparison or qualification.
- The official Korean title used on the linked study page; that page’s translation was not supplied.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The standalone description needs to identify Bitcoin and explain what spending means here. The comparison periods and the wording of the commissioned-analysis offer also need clarification.

- **F8** (major, segment 2): On its own, “작은 코인” does not identify Bitcoin, and “지출되었습니다” can sound like money was paid to someone. The description cannot rely on the definitions in the page body.  
  Proposed fix: Use “작은 코인(비트코인의 개별 조각)” at first mention and “지출되었습니다(옮겨졌다는 뜻입니다)” for “were spent.”
- **F9** (major, segment 2): “2013년부터 2016년까지의 같은 나이의 작은 코인” can read as coins that date from 2013 to 2016. Those years are the earlier period in which spending frequency was measured.  
  Proposed fix: 나이가 같은 작은 코인(비트코인의 개별 조각)끼리 비교하면, 최근에는 2013년부터 2016년까지보다 조금 더 자주 지출되었습니다(옮겨졌다는 뜻입니다).
- **F10** (major, segment 8): “2013년부터 2016년까지의 같은 나이의 작은 코인” attaches the years to the coins rather than clearly comparing how often same-age small coins were spent during the two periods.  
  Proposed fix: Replace the first clause through “지출되었으며” with “나이가 같은 작은 코인끼리 비교하면, 2023년부터 2025년까지는 2013년부터 2016년까지보다 조금 더 자주 지출되었으며”.
- **F11** (major, segment 13): “확인해 보고 싶으신가요?” can sound like an invitation for readers to check for themselves. The English asks whether they want the test done for them. “데이터를 다르게 나눈 방식” also puts the emphasis on the way of dividing the data rather than on the resulting selection of data.  
  Proposed fix: 다른 기간을 대상으로 하거나 다른 기준으로 나눈 데이터를 사용해 다시 확인해 드릴까요?
- **F12** (major, segment 14): “비트코인의 공개 블록체인에 대해” makes the blockchain itself the topic of the analyses. In the English, the public blockchain is the data source for answering each question.  
  Proposed fix: 비트코인의 공개 블록체인 데이터를 사용해 질문 하나를 다루는 분석을 해 드립니다.
- **F13** (major, segment 14): “짧은 방법 설명” promises a brief explanation rather than naming the methods note as a deliverable alongside the data and code.  
  Proposed fix: 짧은 방법론 노트, 데이터, 코드를 함께 드립니다.
