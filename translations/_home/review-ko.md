# Translation review: /ko/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `dd21bd244379ceeee99cba25ea6fdc94278ff3cd236cdb8f319fcc7523709df0`; 11597 tokens in, 2199 out; about $0.05.

## Verdict

Only after the fixes below. Segment 4 narrows the opening claim about money, misstates who controls Bitcoin and what miners do, and blurs the distinctions between transaction confirmation, on-chain movement and payment.

## Findings

- **F1** (major, segment 4): “그 움직임의 상당 부분” limits what is hard to observe to the movement of money. The English refers more broadly to how money functions.  
  Proposed fix: 돈은 보통 은행과 중앙은행을 거쳐 움직이며, 돈이 어떻게 기능하는지는 상당 부분 관찰하기 어렵습니다.
- **F2** (major, segment 4): “책임자가 없는” suggests that nobody is responsible or accountable. “No one in charge” is about the absence of a central authority.  
  Proposed fix: 비트코인은 중앙에서 시스템을 통제하는 주체가 없는 화폐 시스템입니다.
- **F3** (critical, segment 4): “확정된 모든 거래” can imply irreversible finality, whereas the English refers to blockchain confirmation. “거래” also loses the glossary distinction between a protocol transaction and an economic trade.  
  Proposed fix: 비트코인의 공개 원장에는 2009년부터 블록에 포함되어 확인된 모든 트랜잭션이 기록되어 있습니다.
- **F4** (major, segment 4): “비트코인은 쓰이는가” asks whether bitcoin is used in general, not whether it is moved. It also omits the required first-use explanation that spending does not necessarily mean paying someone.  
  Proposed fix: 비트코인은 지출됩니까, 아니면 사람들이 저축해 둡니까? 여기서 ‘지출되다’는 비트코인이 옮겨졌다는 뜻이며, 반드시 누군가에게 지불했다는 뜻은 아닙니다.
- **F5** (major, segment 4): “결제 비용” can read as the cost of checking out or settling a purchase. The English asks what it costs to make a payment, for which the glossary specifies “지불”.  
  Proposed fix: 네트워크에 남은 공간이 줄어들면 지불에 드는 비용은 얼마입니까?
- **F6** (major, segment 4): “네트워크를 운영하는 채굴자” can suggest that miners run or administer the network. The English says they keep it running, not that they are in charge of it.  
  Proposed fix: 네트워크가 계속 작동하도록 하는 채굴자들은 규칙을 어기면 이득을 볼 상황에서도 규칙을 지킵니까?

## Could not verify

Nothing listed.
