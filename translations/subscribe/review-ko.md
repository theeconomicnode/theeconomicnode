# Translation review: /ko/subscribe/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `92898d8e998ef4d9de30f11bc4814a2b6c50050c5615e0870651748d5689a203`; 12172 tokens in, 1192 out; about $0.04.

## Verdict

Yes. The Korean translation is faithful enough to publish as a labelled translation. No critical or major issues were found.

## Findings

None.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [2, 4, 7, 17] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should state that subscribers get one email each Monday and that the podcast reads the published study text aloud.

- **F1** (critical, segment 7): “짧은 이메일을 보냅니다” leaves the number of emails unstated. The English specifies one short email each Monday.  
  Proposed fix: 매주 월요일, 그 주의 새로운 비트코인 연구를 담은 짧은 이메일 한 통을 보냅니다.
- **F2** (major, segment 17): “공개된 본문을 바탕으로” says the audio is based on the public text, which could mean an adaptation. The English says the published study text itself is read aloud.  
  Proposed fix: 발행된 각 연구의 본문을 AI가 생성한 음성으로 낭독합니다. <a href="/podcast/">팟캐스트 소개</a>.

## Minimal-diff review, 2026-12-30

Segments [2, 4] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description does not explicitly promise one email each Monday and narrows the promise about price commentary. Both segments also need to distinguish bitcoin being moved from bitcoin being used in general.

- **F3** (critical, segment 2): “짧은 이메일로” gives the format but omits the explicit promise of one email each Monday.  
  Proposed fix: Replace “짧은 이메일로” with “짧은 이메일 한 통으로”.
- **F4** (critical, segment 2): “가격 전망” means price forecasts, which are narrower than “price views.” “보내지 않습니다” also leaves the categorical “never” implicit.  
  Proposed fix: 가격에 대한 견해나 매매 신호는 일절 보내지 않습니다.
- **F5** (major, segment 2): “비트코인이 어떻게 쓰이고” can read as what bitcoin is used for. The standalone description needs the glossary term and a plain explanation that spending here means moving bitcoin.  
  Proposed fix: Replace “비트코인이 어떻게 쓰이고 수수료가 얼마나 드는지” with “비트코인이 어떻게 지출되는지(즉, 어떻게 옮겨지는지), 수수료가 얼마나 드는지”.
- **F6** (major, segment 4): “덜 쓰이는지” can mean whether bitcoin is used less in general, not whether it is moved less. “쉬운 질문 하나를 검증합니다” also makes the question sound easy to answer and treats the question itself as what is verified.  
  Proposed fix: 각 연구는 비트코인 경제에 관한 간단한 질문 하나에 답하기 위해 검증을 진행합니다. 예를 들어, 비트코인이 예전보다 덜 지출되는지(즉, 덜 옮겨지는지)를 살펴봅니다.

## Minimal-diff review, 2026-12-31

Segments [2, 4, 7, 17] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description omits the one-email limit and narrows the promise about price commentary. Both the description and the body need the glossary wording for bitcoin being spent so readers do not mistake movement for payment.

- **F7** (critical, segment 2): “짧은 이메일로” leaves out the explicit count in “one short email every Monday.”  
  Proposed fix: Replace “짧은 이메일로 알려 드립니다” with “짧은 이메일 한 통으로 알려 드립니다.”
- **F8** (major, segment 2): “비트코인이 어떻게 쓰이고” uses a broad word for use and omits the gloss that distinguishes bitcoin being moved from a payment. The description is reused on its own.  
  Proposed fix: Replace “비트코인이 어떻게 쓰이고” with “비트코인이 어떻게 지출되는지(여기서 ‘지출’은 비트코인이 옮겨졌다는 뜻이며, 반드시 지불을 뜻하지는 않습니다)와”.
- **F9** (critical, segment 2): “가격 전망” means price forecasts or outlooks, narrowing the promise not to send any views on price.  
  Proposed fix: 가격에 대한 견해나 매매 신호는 절대 보내지 않습니다.
- **F10** (major, segment 4): “비트코인이 예전보다 덜 쓰이는지” asks about general use rather than whether bitcoin is spent less. It also omits the first-use gloss in the body.  
  Proposed fix: Replace “비트코인이 예전보다 덜 쓰이는지” with “비트코인이 예전보다 덜 지출되는지”. After the sentence, add “여기서 ‘지출된다’는 말은 비트코인이 옮겨졌다는 뜻이며, 반드시 누군가에게 지불되었다는 뜻은 아닙니다.”
- **F11** (major, segment 4): “쉬운 질문 하나를 검증합니다” can imply that the question is easy to answer and that the question itself is being validated. The English says each study puts one straightforward question to an empirical test.  
  Proposed fix: Replace “비트코인 경제에 관한 쉬운 질문 하나를 검증합니다” with “비트코인 경제에 관한 간단한 질문 하나를 실증적으로 살펴봅니다.”
