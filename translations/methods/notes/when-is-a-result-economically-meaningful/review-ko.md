# Translation review: /ko/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `595404e67ef04a391c5d480df598f6be3f828a92168ecd8710d14199922ce0d3`; 8454 tokens in, 4315 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish what a test measures from what its result supports, preserve the scope of a failed test, and retain the qualification about readers choosing a different threshold.

## Findings

- **F1** (major, segment 14): “검출 능력은 설계와 검정 대상에 따라 달라지므로” uses “검정 대상,” which can mean the group or object being tested. The English says detection capability depends on the particular outcome being measured as well as on the design.  
  Proposed fix: 검출 능력은 설계와 어떤 결과 지표를 검정하는지에 따라 달라지므로
- **F2** (critical, segment 20): “이 검정의 결과는 ‘뒷받침되지 않음’으로 보고합니다” can be read as saying the measured reduction itself was unsupported. What lacked support was a reduction of at least half, not the observed reduction of at most 47.2%.  
  Proposed fix: 큰 효과이고 기준에 가깝지만, 기준은 50%였으므로 이 검정에서는 회전율이 절반 이상 감소한다는 것이 뒷받침되지 않았다고 보고합니다.
- **F3** (major, segment 24): “검정에서 효과가 확인되지 않았더라도” makes the hypothetical failure sound like a failure to find any effect. The English refers to failure on the test, which can include finding an effect that falls short of the pre-set bar.  
  Proposed fix: 검정 결과가 기준에 미치지 못했더라도 그 결과는 판단에 도움이 되었을 것이라고 적고 있습니다.
- **F4** (critical, segment 29): “독자가 다른 기준값을 선호하는 것도 충분히 합리적입니다” gives a categorical endorsement. The English says that a reader may reasonably prefer a different threshold.  
  Proposed fix: 독자가 다른 기준값을 선호하는 것이 합리적일 수도 있습니다.

## Could not verify

- Segment 19: The English does not unambiguously establish whether “about” applies only to 54 or to all three fitted ratios.
- Segments 10 and 15: The supplied material does not establish whether “how our methods work” and “why we timestamp our tests” are official page titles subject to the bilingual citation rule or descriptive link labels.
