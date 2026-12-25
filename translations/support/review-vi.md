# Translation review: /vi/support/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `039d9267afad131a1608ed6b6835de814cb7e114e717477d5d2f76ea65dff07e`; 12566 tokens in, 2135 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish the publication from the act of publishing, make clear what Stripe hosts, and explain the two Bitcoin payment options where they appear on the page.

## Findings

- **F1** (major, segment 4): “hỗ trợ việc công bố” means the contributions support the act of publishing, rather than the publication itself.  
  Proposed fix: Các khoản đóng góp hỗ trợ ấn phẩm này và không ảnh hưởng đến các phát hiện của nghiên cứu.
- **F2** (major, segment 11): “Thanh toán an toàn do Stripe lưu trữ” reads as though Stripe stores the payment. The English says Stripe hosts the checkout page.  
  Proposed fix: Trang thanh toán an toàn nằm trên hệ thống của Stripe. Stripe gửi biên nhận cho bạn. Có thể dừng khoản đóng góp hằng tháng bất kỳ lúc nào.
- **F3** (major, segment 12): “trên chuỗi” is not glossed at first use. A reader unfamiliar with Bitcoin cannot tell what “chuỗi” refers to or how this option differs from Lightning.  
  Proposed fix: Bitcoin <span>— trên chuỗi (giao dịch được ghi trực tiếp vào sổ cái Bitcoin)</span>
- **F4** (major, segment 16): “Lightning” is explained in the page description but not at its first use in the visible page text. Readers who arrive without seeing the description are given only the name of the payment network.  
  Proposed fix: Bitcoin <span>— Lightning (mạng thanh toán nhanh bằng bitcoin)</span>

## Could not verify

Nothing listed.
