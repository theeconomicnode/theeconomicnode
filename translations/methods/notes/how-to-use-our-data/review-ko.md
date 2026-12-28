# Translation review: /ko/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a97513abeadcd297d95e1fd7da30b4149954ffd570e1c43ac04d014910b6933d`; 16643 tokens in, 4892 out; about $0.08.

## Verdict

Only after the fixes below. The Korean needs to make clear what can be downloaded, how to calculate the example result, and what the 3.9% measures. It also needs first-use definitions for two Bitcoin terms and the original English title in the citation.

## Findings

- **F1** (major, segment 1): In the standalone title, “연구 뒤에 있는 숫자” is a literal rendering of “numbers behind a study.” It does not clearly identify the numbers as the data the study is based on.  
  Proposed fix: 연구의 바탕이 된 수치를 내려받을 수 있습니까?
- **F2** (major, segment 2): In the standalone description, “비트코인 연구 뒤에 있는 숫자” obscures the connection between the numbers and the study, and “몇 줄로” does not tell a reader what the lines are.  
  Proposed fix: 비트코인 연구의 바탕이 된 수치를 직접 살펴보세요. 데이터를 내려받아 몇 줄의 코드로 발표된 발견을 재현하고, 자신이 궁금한 점도 이 데이터로 살펴볼 수 있습니다.
- **F3** (major, segment 4): “연구 뒤에 있는 숫자” does not clearly tell readers that the heading refers to the data underlying the study.  
  Proposed fix: 연구의 바탕이 된 수치를 내려받을 수 있습니까?
- **F4** (critical, segment 6): “세 열을 더하고” can instruct readers to add the three columns together. The calculation requires a separate total for each column before those totals are used to obtain 3.9%.  
  Proposed fix: 스프레드시트에서 소액에 해당하는 2025년 행을 골라 세 열의 값을 열별로 합산한 뒤 간단한 계산을 한 번 하면 3.9%가 나옵니다. 연구에서 보고한 수치와 같습니다.
- **F5** (major, segment 9): “연구 뒤에 있는 숫자” does not clearly name the study’s underlying data, and “자신만의 질문을 시험해 보고” sounds like testing the wording of a question rather than using the data to investigate it.  
  Proposed fix: 연구의 바탕이 된 수치를 직접 살펴보거나, 자신이 궁금한 점을 그 데이터로 알아보고 싶으십니까?
- **F6** (critical, segment 13): “딱 떨어지는 금액이었던 것” makes 3.9% sound like the share with exactly round dollar values. Here, roundness is a classification that includes values near round dollar amounts, with an adjustment for chance. This is also the first use of “코인,” but the required gloss is missing.  
  Proposed fix: (<code>usd_near</code>에서 <code>usd_bg</code>의 절반을 뺀 값)을 <code>n</code>으로 나눕니다. 3.9%가 나와야 합니다. 이는 이 코인들(코인은 금액과 관계없이 비트코인 한 조각을 뜻합니다) 가운데 달러 기준으로 딱 떨어지는 금액으로 분류된 코인의 비율에서 우연에 따른 비중을 뺀 값이며, 연구에서 보고한 수치입니다.
- **F7** (major, segment 25): “10,000 sats” is the first use of “sats,” but the unit is not defined. Readers unfamiliar with Bitcoin cannot tell what the multiples refer to.  
  Proposed fix: 두 배수 설명 앞에 다음 문장을 넣습니다: “sats는 sat의 복수형이며, sat는 비트코인의 일억분의 일입니다.”
- **F8** (major, segment 26): “그런 값에 가까워지기 때문에” suggests that amounts move closer to a round value. The source says some amounts happen to be near a round value, not that their values change.  
  Proposed fix: 일부 금액이 우연히 그런 값에 가깝게 나타나므로 순비중은 <code>(usd_near − usd_bg / 2) / n</code>입니다.
- **F9** (major, segment 62): The citation replaces the English title with “연구 뒤에 있는 숫자를 내려받을 수 있나요?” instead of retaining the exact English title and adding the Korean translation in square brackets.  
  Proposed fix: The Economic Node (2026). Can you download the numbers behind a study? [연구의 바탕이 된 수치를 내려받을 수 있습니까?]. 안내서. https://theeconomicnode.com/methods/notes/how-to-use-our-data/

## Could not verify

- Segment 44: The cited study’s Korean heading was not supplied, so I could not verify that “보여 주지 않는 것” matches it exactly.
