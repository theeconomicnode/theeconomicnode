# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1cb8fc7553f0c9d84de611cd76c82b1e543587f120de4354b07bc905f53b9b03`; 40543 tokens in, 7848 out; about $0.08.

## Verdict

Only after the fixes below. The Korean needs to distinguish spending frequency from the amount of bitcoin moved, preserve the scope of the non-blind-test disclosure, and clarify several references in the methods and revision log.

## Findings

- **F1** (major, segment 1): “더 움직이고 … 덜 움직인다” can make both halves of the headline sound like comparisons of the amount moved. In context, the first half is about how often small coins move; the second is about the amount of bitcoin moved overall.  
  Proposed fix: 작은 비트코인 코인은 더 자주 움직이고, 전체적으로 움직이는 비트코인 양은 줄었습니다
- **F2** (major, segment 2): “코인이 오래된 탓인 몫은 미해결입니다” makes the share itself sound unresolved. The unresolved question is how much of the decline is explained simply by the coins being older.  
  Proposed fix: 비트코인 전체의 지출은 줄었지만, 그 감소분 중 얼마가 단지 코인이 오래되었기 때문인지는 아직 밝혀지지 않았습니다.
- **F3** (major, segment 4): “더 움직이고 … 덜 움직인다” leaves the headline's two measures indistinguishable: frequency for small coins and amount for bitcoin overall.  
  Proposed fix: 작은 비트코인 코인은 더 자주 움직이고, 전체적으로 움직이는 비트코인 양은 줄었습니다
- **F4** (critical, segment 12): “거의 전량에 해당했지만” implies the annual amount was below the total. “About their whole value” gives an approximate comparison, not a one-sided bound.  
  Proposed fix: <b>비트코인 전체는 덜 지출됩니다:</b> 기존 코인에서 해마다 지출된 비트코인 양은 2016–17년에는 그 코인들에 담긴 비트코인 총량과 거의 같았지만, 2023–25년에는 그 총량의 약 삼분의 이로 줄었습니다.
- **F5** (major, segment 38): “두 분기 대신 네 분기를 한 블록으로 묶었다면” can read as making one four-quarter block. The sensitivity check compares ranges calculated using runs of four consecutive quarters with ranges using runs of two.  
  Proposed fix: 범위를 계산할 때 연속된 두 분기씩 묶는 대신 연속된 네 분기씩 묶었다면 하한은 0.042였을 것이고, 결과는 미해결이었을 것입니다.
- **F6** (major, segment 61): “나이만 바뀌었다고 가정합니다” can suggest that the comparison tracks individual coins as they age. The counterfactual changes the stock's age mix while holding the spending frequency at each age fixed.  
  Proposed fix: <b>첫째, 나이 구성의 변화만 반영</b>(둘째 질문, 오래된 코인에 관한 것): 각 나이대의 코인이 2013–16년과 똑같은 빈도로 계속 지출되고, 전체 코인의 나이 구성만 바뀌었다고 가정합니다.
- **F7** (major, segment 73): “음영: 검정 기간” can be read as the time when testing was conducted. The shading marks the periods whose data the test compared.  
  Proposed fix: 음영: 검정에서 비교한 기간.
- **F8** (critical, segment 128): “결과를 미리 모른 채 한 검정이 아닙니다” suggests that the authors already knew the final test result. “Not a blind test” here means that they had seen the main yearly figures before setting the tests, not that they knew the final result.  
  Proposed fix: <b>주요 수치를 미리 본 검정입니다.</b>
- **F9** (critical, segment 131): “비슷한 코인이 더 빨리 지출된 것이 아니라” can read as ruling out faster spending. The English presents the kinds of small coins being created as a possible alternative explanation; it does not rule out faster spending of comparable coins.  
  Proposed fix: 작은 코인에 관한 결과는 비슷한 코인이 더 빨리 지출된 결과라기보다, 어떤 종류의 작은 코인이 새로 만들어지는지에 따른 결과일 수도 있습니다(예를 들어 지갑이 거스름돈을 돌려주는 방식의 변화나 데이터를 담은 코인 때문일 수 있습니다).
- **F10** (major, segment 301): In the quoted shorter headline, “작은 코인은 더 움직이고, 비트코인 전체는 덜 움직인다” can make both comparisons refer to the amount moved rather than distinguishing frequency from amount.  
  Proposed fix: &quot;작은 코인은 더 자주 움직이고, 전체적으로 움직이는 비트코인 양은 줄었다&quot;
- **F11** (major, segment 322): “모든 출력” reads as every transaction output because “출력” is the fixed term for that unit throughout the study. Here “every output” refers to generated results that can be reproduced byte for byte.  
  Proposed fix: 모든 산출물이 바이트 단위까지 동일하게 재생성됩니다.

## Could not verify

- Segment 100: The English leaves it unclear what “more than all the bitcoin ever created” modifies. The Korean attaches it to each starting total, consistent with the technical account in segments 178, 228 and 289.
- Segment 193: The English sentence's attribution of the change from 0.74 to 0.54 cannot be reconciled with the direction described in segments 99, 152 and 274. The Korean follows the sentence as supplied.
- The rendered page, chart images and linked materials were not supplied. The review covers the supplied text, including chart labels and alt text, but not how those elements appear on the live page.
