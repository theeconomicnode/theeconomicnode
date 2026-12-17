# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0b8a92929c6ded2bc0d92403065fb2d12f69a4dee4f36ad20869dc6eb98a0b51`; 41346 tokens in, 8480 out; about $0.08.

## Verdict

Only after the fixes below. The Korean weakens two publication commitments and the assumption behind one sensitivity check, and it makes several methodological and audit references less clear than the English.

## Findings

- **F1** (major, segment 61): “수수료가 오르는 동안” makes rising fees only a time window. The English leaves open that the increase prompted the possible move off-chain.  
  Proposed fix: 수수료가 오르면서 sats로 계산하는 사람들이 소액 지불을 그쪽으로 옮겼을 수 있으며, 그랬다면 온체인에서 비트코인으로 딱 떨어지는 금액의 비율은 낮아집니다.
- **F2** (major, segment 79): “비트코인으로 딱 떨어지는 금액에 대해 같은 결론” narrows “tell the same story” to a conclusion about bitcoin-round amounts alone. The English asks whether changing the bitcoin test would reproduce the broader pattern.  
  Proposed fix: 금액에 따라 판정 기준을 조정하는 비트코인 검정에서도 같은 결과가 나올까요?
- **F3** (critical, segment 105): “주소를 판매하지 않습니다” leaves the categorical “never” implicit in the privacy commitment.  
  Proposed fix: 이메일 주소는 절대 판매하지 않습니다.
- **F4** (critical, segment 115): “추가할 예정입니다” states a plan, whereas “it will be added” commits to publishing the missing effect-size statement in a later version.  
  Proposed fix: 이 연구에 대한 해당 설명은 아직 작성되지 않았으며, 이후 버전에 추가합니다.
- **F5** (critical, segment 257): “출력이 크게 줄었을 가능성” weakens the scenario tested: “emptied the simple group” means leaving the group empty, not merely reducing its output count substantially.  
  Proposed fix: 거래소가 배치 트랜잭션으로 전환하면서 단순 트랜잭션 집단에 출력이 남지 않았을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것
- **F6** (major, segment 272): “검토 폴더” translates the folder name “reviews” instead of preserving the name readers need to locate the review record.  
  Proposed fix: 검토에서 발견한 모든 사항과 각 사항에 대한 우리의 답변은 reviews 폴더에 있습니다.
- **F7** (major, segment 286): “AI 레드팀이 … 각각 답변” can be read as saying that the red team answered the findings. The audit record distinguishes the red team that raised them from the authors who responded.  
  Proposed fix: 완료(2026년 12월 10일): AI 레드팀의 지적 사항 25건에 각각 답변함("연구 자료, 코드, 데이터" 참조)
- **F8** (major, segment 353): “우연 구간과 sats 보정” can be read as listing the chance bands themselves and a sats adjustment. The English lists an adjustment for the chance bands and a separate sats adjustment.  
  Proposed fix: 우연 구간 보정과 sats 보정
- **F9** (major, segment 354): “그 출력” uses the glossary term for Bitcoin transaction outputs, but “its outputs” here refers to the study’s analysis artefacts.  
  Proposed fix: 이 표는 이 페이지나 연구의 분석 산출물에 이미 공개된 결과를 다시 정리한 것입니다.

## Could not verify

- The contents of the linked research materials, review folder, run logs, and public archives were not supplied for comparison.
