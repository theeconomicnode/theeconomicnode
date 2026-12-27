# Translation review: /ko/licence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a2448a731353bdfde1abdeb092097f5fbab18adb33292e457bf9f3b46aafb8a4`; 12172 tokens in, 2846 out; about $0.03.

## Verdict

Only after the fixes below. The Korean needs to state the reuse permissions and license requirements more clearly, particularly what must stay with code copies, what CC0 means for datasets, and what the licenses do not authorize.

## Findings

- **F1** (major, segment 2): “연구를 재사용하는 방법입니다” presents the page as instructions for reusing the research, rather than stating the terms under which reuse is permitted. The standalone description should make that distinction clear.  
  Proposed fix: The Economic Node의 연구는 다음 라이선스에 따라 재사용할 수 있습니다. 글과 차트에는 CC BY 4.0, 코드에는 MIT, 데이터셋에는 CC0 1.0이 적용됩니다.
- **F2** (major, segment 4): “그 위에 발전시킬 수 있습니다” is an unnatural calque that does not clearly tell readers they may use the research as a basis for new work.  
  Proposed fix: 상업적 목적이라도 비용 없이 연구를 복사하거나 공유할 수 있고, 이를 바탕으로 새로운 작업을 할 수도 있습니다.
- **F3** (major, segment 13): “코드의 상당 부분을 복사할 때 … 함께 두십시오” frames the instruction around the act of copying without clearly saying that the notice must remain with the resulting copies.  
  Proposed fix: 코드의 상당 부분이 포함된 사본에는 저작권 및 라이선스 고지를 함께 남겨 두십시오.
- **F4** (major, segment 15): “퍼블릭 도메인 헌정” uses a word ordinarily associated with dedicating a work to someone, not with placing it in the public domain.  
  Proposed fix: <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0 Universal (퍼블릭 도메인에 기증)</a>
- **F5** (major, segment 16): “인용은 환영하지만” can be read as welcoming quotation of the data rather than asking users to cite the dataset.  
  Proposed fix: 요구 사항은 없습니다. 출처를 밝혀 주시면 감사하지만, 의무는 아닙니다.
- **F6** (major, segment 20): “당신의 우리 작업 사용” is machine-like and obscures the second prohibition: do not imply that The Economic Node endorses your use of its work.  
  Proposed fix: 저희가 귀하를 지지한다거나, 귀하가 저희 연구를 이용하는 것을 저희가 지지한다는 인상을 주지 마십시오.
- **F7** (major, segment 21): “이 라이선스” can be read as referring only to CC BY 4.0, the license named in the preceding attribution example. The English heading covers all the licenses on the page.  
  Proposed fix: 이들 라이선스가 다루지 않는 사항
- **F8** (major, segment 22): “외부의 데이터나 이미지” does not clearly identify the material as third-party material, and “각자의 약관을 따릅니다” leaves unclear whose terms apply. The English says the material retains its original terms.  
  Proposed fix: <b>제3자 자료.</b> 연구에 제3자의 데이터나 이미지가 쓰인 경우 연구의 데이터 노트에 출처를 밝히며, 해당 자료에는 원래의 이용 조건이 그대로 적용됩니다.
- **F9** (major, segment 23): “이 라이선스는 본인의 브랜드로 쓸 수 있는 허락을 주지 않습니다” can sound as if the restriction applies to only one license and leaves unstated what cannot be used as the reader’s own branding.  
  Proposed fix: 이들 라이선스는 그 이름이나 디자인을 자신의 브랜드로 사용할 권한을 부여하지 않습니다.

## Could not verify

Nothing listed.
