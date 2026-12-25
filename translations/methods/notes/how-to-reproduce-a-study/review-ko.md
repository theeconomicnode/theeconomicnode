# Translation review: /ko/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `060ca152935cfac142afafa6a14f62f613383dd593ef343dfea2191db09ba862`; 15672 tokens in, 4954 out; about $0.08.

## Verdict

Only after the fixes below. The title and heading turn a question about how to check the numbers into a yes-or-no question, two passages change the strength of the English claims, and the recommended citation omits the original English title.

## Findings

- **F1** (major, segment 1): “직접 확인할 수 있을까요?” asks whether readers can check the numbers. The English title asks how they can do it.  
  Proposed fix: 우리가 발표한 수치를 직접 확인하려면 어떻게 해야 합니까?
- **F2** (major, segment 4): “직접 확인할 수 있을까요?” repeats the yes-or-no question instead of asking how to check the numbers.  
  Proposed fix: 우리가 발표한 수치를 직접 확인하려면 어떻게 해야 합니까?
- **F3** (major, segment 6): In the bracketed study title, “아니면 모두 달러일까요?” can read as asking whether the things themselves are dollars. The comparison is between prices set in bitcoin and prices set in dollars.  
  Proposed fix: [비트코인으로 가격이 매겨진 것이 있습니까, 아니면 모든 가격이 달러로 매겨져 있습니까?]
- **F4** (major, segment 8): “우리의 연구가 아니며” can be read as disclaiming authorship. The English distinguishes the guide from the project's studies.  
  Proposed fix: 이 페이지는 우리가 발표하는 개별 연구에 해당하지 않으며, 새로운 발견을 보고하지 않습니다.
- **F5** (major, segment 9): “아니면 모두 달러일까요?” leaves it unclear in Korean whether “모두” refers to the things or their prices. The English asks whether all prices are in dollars.  
  Proposed fix: [비트코인으로 가격이 매겨진 것이 있습니까, 아니면 모든 가격이 달러로 매겨져 있습니까?]
- **F6** (critical, segment 29): “일주일 안에 발견됩니다” states detection as a plain assertion. The English gives the hypothetical consequence if a published chart were to stop rebuilding.  
  Proposed fix: 공개된 차트가 더 이상 다시 만들어지지 않는 일이 생긴다면, 그 문제는 일주일 안에 발견될 것입니다.
- **F7** (critical, segment 33): “확인됩니다” upgrades “shows” to “is confirmed.” The English describes what reproduction shows without using confirmation language.  
  Proposed fix: 연구를 재현하는 것은 공개된 결과가 공개된 데이터와 코드에서 나온다는 점을 보여 줍니다.
- **F8** (major, segment 34): “아니면 모두 달러일까요?” can be read as asking whether the things are dollars, rather than whether all prices are set in dollars.  
  Proposed fix: [비트코인으로 가격이 매겨진 것이 있습니까, 아니면 모든 가격이 달러로 매겨져 있습니까?]
- **F9** (major, segment 49): The recommended citation replaces “How can you check our numbers yourself?” with “우리 숫자를 직접 확인할 수 있을까요?”. The original English title must remain, followed by the Korean translation in square brackets.  
  Proposed fix: The Economic Node (2026). How can you check our numbers yourself? [우리가 발표한 수치를 직접 확인하려면 어떻게 해야 합니까?]. 안내서. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- The command block and sample output referred to in segments 20–24 were not supplied.
- The linked Bitcoin pricing study’s published Korean title was not supplied separately, so its exact match to the bracketed title could not be checked.
