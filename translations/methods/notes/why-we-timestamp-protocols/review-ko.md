# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a00f87b1fef4d9d4edc97e6d4f9f9fe3dab018926a68375a41c08ba2f504a90c`; 9396 tokens in, 3991 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between what a timestamp fixes and what it proves, and state the timing requirements for amendments and the limits of the late proof without ambiguity.

## Findings

- **F1** (major, segment 10): “재현되지 않자” presents widespread adoption of pre-registration as a direct or immediate response to replication failures. The English says it happened after those failures, without specifying how soon or asserting a direct causal link.  
  Proposed fix: 발표된 결과 중 다수가 재현되지 않은 뒤, 심리학 분야에서는 사전 등록이 널리 도입되었습니다.
- **F2** (major, segment 29): “우리가 실제로 어떻게 행동했는지까지 증명하지는 않습니다” says the timestamp does not prove how the researchers behaved. The English sentence makes a different distinction: the timestamp fixes the document but does not constrain the researchers’ behavior.  
  Proposed fix: 타임스탬프는 문서를 고정할 뿐, 우리의 행동을 제약하지는 않습니다.
- **F3** (critical, segment 33): In “확인 결과를 살펴보기 전에 … 새 수정안을 작성하고, 그 수정안에 별도의 타임스탬프를 찍습니다,” the deadline can be read as applying only to drafting. The English requires the dated amendment, with its own timestamp, to be in place before the confirming results are examined.  
  Proposed fix: 수정할 때는 날짜를 명시한 새 수정안을 작성하고 별도의 타임스탬프를 찍습니다. 두 절차 모두 확인 결과를 살펴보기 전에 마칩니다.
- **F4** (critical, segment 37): “실행 후 비트코인 타임스탬프를 찍은 날짜” identifies the cutoff as the date the researchers performed the timestamping step. The English limits the claim to the later date attested by the proof; starting the timestamping process and having it attested in a Bitcoin block need not occur on the same date.  
  Proposed fix: 그 증명은 프로토콜이 늦어도 증명이 가리키는 실행 후 날짜에는 이미 존재했다는 것만 보여 줍니다.

## Could not verify

- The two OpenTimestamps command lines referred to in segments 24–25 were not included, so their preservation could not be checked.
