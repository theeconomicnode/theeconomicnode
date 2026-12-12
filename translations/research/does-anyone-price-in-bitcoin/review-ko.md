# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `fa911b7e92a985e272015c2d6adb118a83cb9369d962038d2460c7b6792ab9ae`; 37037 tokens in, 8509 out; about $0.08.

## Verdict

Only after the fixes below. The translation preserves the main comparison, but several passages need to distinguish annual from pooled results, identify what the chance correction applies to, and avoid overstating what the evidence establishes.

## Findings

- **F1** (critical, segment 6): “2025년과 2026년의 현재까지 집계분을 보면” can be read as a pooled result for the two years. The English says the comparison holds in 2025 and separately in the available part of 2026.  
  Proposed fix: 단순 트랜잭션에 속한 100달러 미만 출력을 2025년 전체와 2026년 현재까지의 기간으로 각각 집계하면, 두 기간 모두 달러로 딱 떨어지는 출력의 추정 비율(우연에 의한 몫을 뺀 값)이 정확히 10,000 sats의 배수인 출력의 비율보다 높습니다. 그러나 1,000 sats의 배수인 출력의 비율보다 높지는 않습니다.
- **F2** (critical, segment 58): “달러로 딱 떨어지는 금액(우연에 의한 몫을 뺀 값)” attaches the chance correction to monetary amounts. The blue bars show a corrected share of outputs, not corrected amounts.  
  Proposed fix: 파란색은 달러로 딱 떨어지는 출력의 비율(우연에 의한 몫을 뺀 값)이고, 주황색은 금액이 정확히 10,000 sats의 배수인 출력의 비율입니다.
- **F3** (major, segment 63): “물건의 가격을 매기는 수단” describes money as a tool for setting prices. The hypothesis is that people eventually express prices in that money, the distinction at the center of the study.  
  Proposed fix: 먼저 사람들이 그 화폐로 저축하고, 다음으로 그 화폐로 지출하며, 그 뒤에야 그 화폐를 단위로 가격을 매긴다는 것입니다.
- **F4** (critical, segment 78): “증가 시점은 토큰 프로토콜과 맞아떨어지지만” suggests a close or exact match. “The timing fits” says only that the timing is consistent with the possible explanation.  
  Proposed fix: 증가 시점은 토큰 프로토콜이 영향을 미쳤을 가능성과 부합하지만, 이 데이터로는 어느 출력이 토큰 프로토콜과 관련됐는지 식별할 수 없습니다.
- **F5** (critical, segment 114): In “소식을 보내기 위해서만 우리를 대신해,” the exclusivity applies to the purpose of processing. The English explicitly says Buttondown processes the addresses solely on the project's behalf.  
  Proposed fix: Buttondown은 오직 저희를 대신해서만 이메일 주소를 처리하며, 그 목적은 소식을 보내는 것입니다.
- **F6** (critical, segment 157): “비율에서 0.01%를 … 0.1%를 뺌” can be read as reducing each share by a relative percentage. The adjustment subtracts a fixed baseline from the share, in percentage points.  
  Proposed fix: 10,000 sats 기준 비율에서 0.01퍼센트포인트를, 1,000 sats 기준 비율에서 0.1퍼센트포인트를 뺌
- **F7** (major, segment 197): “그보다 큰 간격을 기준으로 삼아 그 간격의 정확한 배수만 셀 때” makes the English “or above” into an explicit exact-multiple rule for larger grids. The supplied protocol results report only the 10,000-sat and 1,000-sat levels.  
  Proposed fix: 달러 우위는 비트코인으로 딱 떨어지는지를 10,000 sats 이상의 단위에서 판정할 때에만 유지됩니다. 1,000 sats 결과는 대표 수치 옆에 밝히며, 감소는 유지됩니다.

## Could not verify

- Segment 197: The supplied text does not establish what “or above” is intended to cover beyond the tested 10,000-sat level.
