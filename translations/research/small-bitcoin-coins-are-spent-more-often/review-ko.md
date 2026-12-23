# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4f0433aa800721e80457ebe2c090ed7176171c52a9223a552f2a0b3dd799fe11`; 14011 tokens in, 7086 out; about $0.10.

Segments reviewed this round: [1, 2, 24, 25, 30, 70, 84, 120, 125, 152, 172, 240, 241, 246, 247, 252, 303, 304] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to distinguish turnover from time to spend, avoid specifying a narrower adjustment than the English names, and clarify several descriptions of the evidence and methods.

## Findings

- **F1** (major, segment 70): In “아무도 그렇게 하기로 선택하지 않아도,” it is unclear whether “그렇게” refers to losing the coins or to their getting older. The English says that lost coins continue to get older without anyone choosing for that to happen.  
  Proposed fix: 둔화와 관련해서는, 분실된 코인이 생성된 뒤 경과한 시간은 누구의 선택과도 무관하게 늘어납니다. 또한 2013–16년을 기준으로 비교하면 그 시기의 지출 양상이 기준에 반영됩니다.
- **F2** (major, segment 84): “생성 후 몇 달이 지난 때” reads as a point reached after several months. “Its later months” refers to a span of months later in the same first year.  
  Proposed fix: 코인 생성 후 첫 일 년을 보면, 지출 시점이 처음 몇 주에서 그보다 뒤의 몇 달로 옮겨 갔습니까?
- **F3** (major, segment 120): “코인의 나이 구성을 고정했을 때” specifies that the fixed mix was the age mix. The English says only “fixed-mix” here, so the translation makes the reported adjustment more specific than the source does.  
  Proposed fix: 구성을 고정했을 때
- **F4** (major, segment 120): “가치 기준 지출 속도” can be read as how quickly bitcoin was spent, rather than as value-based turnover. This affects the interpretation of both unresolved value results.  
  Proposed fix: Replace both instances of “가치 기준 지출 속도” with “가치 기준 회전율”.
- **F5** (major, segment 120): “구간 시작점 근사” can mean that the bin start itself was approximated. “A bin-start proxy” says that the first run used the bin start as a stand-in.  
  Proposed fix: 구간 시작점을 대리값으로 사용한 첫 번째 실행은 정확한 분기 시작 시점의 데이터를 바탕으로 한 수정 기록으로 대체되었으며, 둘 다 공개되어 있습니다.
- **F6** (major, segment 125): “스톡 합계” leaves unclear what was not checked against issuance and can evoke securities rather than the total bitcoin balance in unspent outputs.  
  Proposed fix: 미사용 출력에 담긴 비트코인의 총량은 각 분기 시작 시점까지의 누적 발행량과 대조하지 않았습니다.
- **F7** (major, segment 172): In the standalone heading, “가치 기준 지출 속도” can be read as elapsed time to spending. “Value velocity” names a turnover measure, not a time-to-spend measure.  
  Proposed fix: 기간별 비트코인 회전율(가치 기준, 정확한 분기 시작 시점 적용)
- **F8** (major, segment 304): “트랜잭션이 작은 코인을 지출하는지” makes the transaction sound like the party making an expenditure. Here “spend” identifies what happens to the coins in a transaction, not an economic outlay.  
  Proposed fix: 이들을 구분하려면 어떤 종류의 트랜잭션에서 작은 코인이 지출되는지와 수수료 상황을 살펴봐야 하고, 여기서 사용하지 않은 이후 기간도 필요합니다.
- **F16@r1@r2** (major, segment 101): The Korean title in brackets, “큰 코인이 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다”, omits the study period. The date survives only in the English half of the bilingual citation.  
  Proposed fix: [2014–25년에 비트코인이 많이 담긴 코인은 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다]
- **F17@r1@r2** (major, segment 105): The Korean title in brackets again drops “2014–25” from the cited title, leaving Korean readers without the period in the translated label.  
  Proposed fix: [2014–25년에 비트코인이 많이 담긴 코인은 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다]

## Could not verify

- Segment 120: The excerpts do not establish which components the fixed-mix calculation held constant.
