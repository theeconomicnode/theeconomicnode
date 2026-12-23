# Translation review: /ko/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c0a94f9bcf3689862a348d8b43b24edf713dc59cbe03cfd41ece6ddb3cbb1ae9`; 15670 tokens in, 3524 out; about $0.07.

## Verdict

Only after the fixes below. The title and opening heading ask whether readers can check the numbers rather than how to do it, the citation omits the English title, and two passages change the strength of the source claims.

## Findings

- **F1** (major, segment 1): “직접 확인할 수 있을까요?” asks whether readers can check the numbers themselves. The English title asks how to do so.  
  Proposed fix: 저희가 제시한 수치를 직접 확인하는 방법은 무엇입니까?
- **F2** (major, segment 4): “직접 확인할 수 있을까요?” turns the opening heading from a question about the procedure into a yes-or-no question.  
  Proposed fix: 저희가 제시한 수치를 직접 확인하는 방법은 무엇입니까?
- **F3** (major, segment 8): “우리의 연구가 아니며” can read as a denial that the work is ours. The English instead distinguishes this guide from the project's publications classified as studies.  
  Proposed fix: 이 페이지는 저희가 발행하는 연구에 해당하지 않으며 새로운 발견을 보고하지 않습니다.
- **F4** (critical, segment 29): “더 이상 다시 만들어지지 않는 공개 차트는 일주일 안에 발견됩니다” presents detection as a plain statement. The English states what would happen if a published chart stopped rebuilding.  
  Proposed fix: 주간 실행이 실패하면 일일 감사에서 표시됩니다. 따라서 공개된 차트가 더 이상 재구성되지 않는다면 그 문제는 일주일 안에 발견될 것입니다.
- **F5** (critical, segment 33): “나온다는 것이 확인됩니다” says the relationship is confirmed. The English uses “shows,” not “confirms,” when describing what reproduction demonstrates.  
  Proposed fix: 연구를 재현하는 것은 공개된 결과가 그 연구의 공개 데이터와 코드에서 나온다는 것을 보여 줍니다.
- **F6** (major, segment 49): The citation replaces “How can you check our numbers yourself?” with a Korean-only title. The glossary requires the exact English title followed by the Korean translation in square brackets.  
  Proposed fix: The Economic Node (2026). How can you check our numbers yourself? [저희가 제시한 수치를 직접 확인하는 방법은 무엇입니까?]. 안내서. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- Whether the bracketed Korean titles for the linked study and notes match the titles on those pages; the destination pages were not supplied.
- Whether the script and sample terminal output introduced in segments 20–21 were preserved; neither block was supplied.
