# Translation review: /ko/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9cf86e7c074c5323f45090cd91cc9ecfc60a599815699716f58a148f694d1d0b`; 16813 tokens in, 5436 out; about $0.09.

## Verdict

Only after the fixes below. The title should distinguish quoting from citing, the example findings should preserve exactly what was measured, and the ready-to-copy citation should retain the publication’s English title.

## Findings

- **F1** (major, segment 1): “우리 연구를 어떻게 인용하나요?” collapses two actions—quoting a study’s wording and citing the study as a source—into the single term “인용.”  
  Proposed fix: 우리 연구 중 한 편의 문구를 그대로 옮기거나 그 연구를 출처로 밝히려면 어떻게 해야 합니까?
- **F2** (major, segment 4): The heading “우리 연구를 어떻게 인용하나요?” does not distinguish direct quotation from citing the study as a source.  
  Proposed fix: 우리 연구 중 한 편의 문구를 그대로 옮기거나 그 연구를 출처로 밝히려면 어떻게 해야 합니까?
- **F3** (major, segment 9): “같은 단서까지 그대로입니다” can read as “even the same clues are intact.” The English says that readers can find the same qualifications that govern how the results should be read.  
  Proposed fix: 연구 전체와 그 데이터, 번호가 붙은 각 발견에 인용 표기가 제공되므로, 독자는 여러분이 읽은 것과 같은 버전과 수치, 그리고 결과에 붙은 제한 사항을 확인할 수 있습니다.
- **F4** (major, segment 10): “같은 곳에서 <b>RIS</b> 파일을 내려받으세요” omits “instead.” The RIS download replaces the copy-and-paste procedure for users of the named tools; it is not an extra step.  
  Proposed fix: Zotero, Mendeley, EndNote를 쓰시나요? 그렇다면 인용 표기를 복사하는 대신 같은 곳에서 <b>RIS</b> 파일을 내려받으세요.
- **F5** (critical, segment 25): “비트코인 단위 반올림의 감소” reads as a decline in the act of rounding amounts. The finding concerns how often the recorded amounts were already round in bitcoin units, not whether anyone rounded them.  
  Proposed fix: 그 연구에서 비트코인 단위로 표시했을 때 금액이 딱 떨어지는 경우가 줄었다는 점은 번호가 붙은 발견 중 하나이며, <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">이 발견으로 바로 연결되는 링크</a>가 있습니다.
- **F6** (major, segment 33): “데이터 다운로드” can mean the act of downloading or a download link. Here the English lists what is archived: the downloadable data itself.  
  Proposed fix: “데이터 다운로드”를 “다운로드용 데이터”로 바꿉니다.
- **F7** (major, segment 35): “10,000 sats 단위보다 … 1,000 sats 단위보다” leaves the comparison implicit and does not gloss “sats” at first use. Readers need to know that the study compares how often output amounts are round in dollars with how often they are exact multiples of each stated sat amount.  
  Proposed fix: <b>단서를 빼먹기.</b> 이 연구에서 소액 출력의 금액은 10,000 sats의 배수인 경우보다 달러로 표시했을 때 딱 떨어지는 경우가 더 많았습니다. 다만 1,000 sats의 배수인 경우와 비교하면 달러로 표시했을 때 딱 떨어지는 경우가 더 많지는 않았습니다. sat 하나는 비트코인의 일억분의 일입니다. 앞부분만 인용하면 결과의 일부가 뒤집힙니다.
- **F8** (major, segment 55): “우리 연구를 어떻게 인용하나요?” replaces the publication’s exact English title in a ready-to-copy citation. The glossary requires the English title followed by the Korean translation in square brackets.  
  Proposed fix: The Economic Node (2026). How do you quote or cite one of our studies? [우리 연구 중 한 편의 문구를 그대로 옮기거나 그 연구를 출처로 밝히려면 어떻게 해야 합니까?]. 안내서. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The exact heading displayed for “Cite this study” on the Korean study page is not supplied, so the references in segments 5, 10, and 15 could not be checked against it.
- The BibTeX and dataset entries, Python example, and sample output introduced in segments 18, 22, and 28–29 are not included in the supplied material.

## Minimal-diff review, 2026-12-28

Segments [19, 25, 35] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 19 should make clear that a citation to an older version will not silently point to the newer version’s data.

- **F9** (major, segment 19): “예전 인용이 조용히 새 숫자를 가리키는” is a literal rendering that obscures the point. After the sentence lists the numbers in the citation key, “새 숫자” can be read as new digits in that key rather than updated figures in the study. “조용히” means that the change would go unnoticed, not that it would be quiet.  
  Proposed fix: 이후 버전에는 다른 키가 부여되므로, 이전 버전을 가리키던 인용이 아무 표시 없이 새 버전의 수치를 가리키는 일은 없습니다.

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 19 misidentifies what the study number refers to and obscures why version-specific citation keys matter.

- **F10** (critical, segment 19): “1과 v16은 버전 1.6을 뜻합니다” says that both parts of the key denote version 1.6. In the English, 1 is the study number; only v16 denotes the version.  
  Proposed fix: 키에는 연구 번호와 버전이 들어 있습니다. 1은 연구 번호이고, v16은 버전 1.6을 뜻합니다.
- **F11** (major, segment 19): “옛 참조가 조용히 새 수치를 가리키는” reads like a generic cross-reference acting quietly. The point is that an existing citation will not start pointing to new figures without any indication.  
  Proposed fix: 따라서 이후 버전에는 다른 키가 부여되며, 기존 참고문헌 표기가 아무런 표시 없이 새 수치를 가리키는 일은 없습니다.
