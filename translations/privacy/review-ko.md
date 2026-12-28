# Translation review: /ko/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `071a302ada9e3d47f2eb43470f9ed5f4c4e8642759001a2460ddef0fe8b47eb5`; 14288 tokens in, 5270 out; about $0.04.

## Verdict

Only after the fixes below. The Korean version changes several privacy disclosures, including when subscribers receive email, how correspondence is used, and which companies the research may identify.

## Findings

- **F1** (major, segment 2): The standalone description’s list, “수집하는 것(아주 적습니다), 처리하는 곳, … 쓰는 방식입니다,” does not clearly say that the page explains what information is collected and who processes that same information. “처리하는 곳” can read as where processing takes place.  
  Proposed fix: The Economic Node가 독자, 구독자, 연락해 온 사람들에 관해 수집하는 정보는 매우 적습니다. 어떤 정보를 수집하는지, 누가 그 정보를 처리하는지, The Economic Node의 YouTube 앱이 Google 데이터를 어떻게 사용하는지 설명합니다.
- **F2** (major, segment 4): “익명의 방문 횟수” can read as a count of anonymous visits rather than a visit count collected anonymously. “사람들이 보낸 메시지” also drops the restriction to messages sent to The Economic Node.  
  Proposed fix: 우리는 가능한 한 적은 정보만 수집합니다. 수집하는 정보는 익명으로 집계한 방문 횟수, 구독자의 이메일 주소, 우리를 후원하기 위해 지불한 내역, 사람들이 우리에게 보낸 메시지입니다.
- **F3** (critical, segment 10): “번역이 없으면 Google의 기계 번역을 안내합니다” makes the machine-translation notice automatic. In English, the notice may appear whether it offers a reviewed translation or, in its absence, a machine translation.  
  Proposed fix: 브라우저에서 사용하는 언어가 우리가 번역을 제공하는 언어 중 하나라면, 영어 페이지에 짧은 안내문이 표시될 수 있습니다. 이 안내문은 우리가 검토한 번역을 안내하고, 해당 번역이 없으면 Google의 기계 번역을 안내합니다.
- **F4** (critical, segment 14): “새 발표가 있는 주” can mean a week with a new announcement or presentation. The email-use restriction is to weeks in which a new publication comes out.  
  Proposed fix: 이메일 주소는 새 발행물이 나오는 주에 주 1회 이메일을 보내는 데만 사용합니다.
- **F5** (major, segment 14): “어떤 페이지에서 구독했는지” omits “of our pages,” and “그 사이트의 이름” has no clear referent when the reader came via one of The Economic Node’s posts.  
  Proposed fix: 가입할 때 우리 사이트의 어느 페이지에서 구독했는지 기록합니다. 다른 사이트나 우리 게시물을 통해 들어오셨다면 유입 출처가 된 사이트의 이름도 기록합니다. 이는 어떤 경로로 독자가 오는지 알기 위한 것이며, 이 정보는 합계로만 확인합니다.
- **F6** (major, segment 16): “Lightning(라이트닝 네트워크)” gives a Korean rendering of the name but does not explain what this payment option is at first use.  
  Proposed fix: 비트코인이나 Lightning(비트코인 지불에 쓰이는 네트워크)으로 지불할 때는 본인의 지갑에서 지불 페이지에 표시된 주소로 보냅니다.
- **F7** (critical, segment 16): “우리에게 편지를 보내시면” suggests sending a letter, narrowing the stated purpose for which the contribution data can be used to reply. The English applies when the contributor writes to The Economic Node, not just when they send a letter.  
  Proposed fix: 이 정보는 후원을 관리하고, 법이 요구하는 기록을 보관하고, 우리에게 메시지를 보내시면 답변하는 데만 사용합니다.
- **F8** (major, segment 16): “후원 옵션이 열리고 선택된 횟수” can read as counting only cases in which an option was both opened and selected, rather than counting openings and selections.  
  Proposed fix: 우리 페이지에서는 후원 옵션을 연 횟수와 선택한 횟수를 합계로만 집계합니다.
- **F9** (critical, segment 18): The two separate restrictions in “답하는 용도로만 쓰며 … 처리하는 용도로만 씁니다” can imply that, for a challenge, the message and address are used for handling the challenge instead of replying. The source allows replying and, for a challenge, also handling it as described on the challenge page.  
  Proposed fix: <a href="mailto:research@theeconomicnode.com">research@theeconomicnode.com</a>으로 이메일을 보내시면 메시지와 주소는 답변에만 사용합니다. 다만 우리 연구에 대한 이의 제기인 경우에는 <a href="/challenge/">이의 제기 페이지</a>에서 설명한 대로 이의 제기를 처리하는 데에도 사용합니다.
- **F10** (critical, segment 20): “민간 기업” means private-sector companies and can include “상장 기업.” The English distinguishes privately held companies, which are never identified, from publicly traded companies, which may be named based on their own public disclosures.  
  Proposed fix: 개인이나 비상장 기업을 특정하지 않으며, 누구의 미공개 주소도 식별하지 않습니다. 상장 기업은 해당 기업이 직접 공개한 정보를 바탕으로 이름을 밝힐 수 있습니다.
- **F11** (major, segment 22): “발표된 연구” omits “our,” so the app’s stated purpose could include uploading summaries of other organizations’ research.  
  Proposed fix: 우리는 ‘The Economic Node publisher’라는 작은 앱을 운영합니다. 이 앱은 YouTube Data API를 사용해 우리가 발표한 연구를 요약한 영상을 우리 YouTube 채널에 올립니다.
- **F12** (major, segment 24): “접근 자격 정보” can mean information about eligibility for access, rather than the credential used to authenticate access. This obscures what Google data the app handles.  
  Proposed fix: 이 앱이 다루는 Google 데이터는 우리 채널에 접근할 때 사용하는 인증 정보뿐입니다. 이 인증 정보는 암호화해 비밀로 보관하며, 우리 영상을 업로드하는 데만 사용합니다.
- **F13** (major, segment 28): “편지를 보내십시오” suggests a postal letter even though the contact given for access, correction, and deletion requests is an email address.  
  Proposed fix: 구독 정보나 보내신 이메일 등 우리가 보관하는 본인 관련 정보를 확인하거나 정정 또는 삭제하려면 <a href="mailto:research@theeconomicnode.com">research@theeconomicnode.com</a>으로 이메일을 보내 주십시오.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [18, 20, 22] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 20 needs to preserve which companies the privacy policy covers and make clear that The Economic Node is the party that may name a public company.

- **F14** (critical, segment 20): “비상장 기업” and “상장 기업” make stock-exchange listing the dividing line. The English distinguishes private from public companies; a company can be public without being listed.  
  Proposed fix: Replace “비상장 기업” with “주식이 일반에 공개되지 않은 기업” and “상장 기업” with “주식이 일반에 공개된 기업”.
- **F15** (critical, segment 20): “상장 기업은 스스로 공개한 정보에 근거해 이름을 밝힐 수 있습니다” reads as permission for the company to disclose its own name. The English says The Economic Node may name the company based on that company's own public disclosures.  
  Proposed fix: 주식이 일반에 공개된 기업의 경우, 우리는 해당 기업이 직접 공개한 정보를 근거로 그 기업의 이름을 밝힐 수 있습니다.
