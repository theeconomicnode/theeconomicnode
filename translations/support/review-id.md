# Translation review: /id/support/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ac6cc4f7a0f4e9aca2d2b9dc3566fddc3a21ff5dda0bdf0a5a9f2dc2fbbf0315`; 12531 tokens in, 1855 out; about $0.02.

## Verdict

Only after the fixes below. The standalone description should explain Lightning without relying on the unexplained term “rantai,” and the payment instructions should clearly identify the Bitcoin blockchain and the Stripe-hosted checkout.

## Findings

- **F1** (major, segment 2): “Lightning (jaringan di luar rantai)” introduces “rantai” without saying what it refers to or explaining that Lightning is a Bitcoin payment network. The gloss does not make sense on its own to a reader unfamiliar with Bitcoin.  
  Proposed fix: Dukung riset independen tentang ekonomi Bitcoin lewat kartu, bitcoin, atau Lightning, jaringan pembayaran bitcoin yang tidak mencatat setiap pembayaran langsung di rantai blok (blockchain). Tanpa keanggotaan atau akses khusus.
- **F2** (major, segment 11): “Pembayaran aman di-host oleh Stripe” makes the payment itself sound like what Stripe hosts. The English says Stripe hosts the secure checkout, not merely that it handles the payment.  
  Proposed fix: Stripe menyediakan halaman pembayaran yang aman dan mengirimkan tanda terima Anda. Kontribusi bulanan dapat dihentikan kapan saja.
- **F3** (major, segment 12): “Di rantai” does not identify the Bitcoin blockchain in the heading that distinguishes a direct Bitcoin transfer from a Lightning payment. The first use in the page body needs the glossary’s “rantai blok (blockchain).”  
  Proposed fix: Bitcoin <span>— di rantai blok (blockchain)</span>

## Could not verify

- Whether segment 2 is visible in the page body or used only as metadata. If it is metadata-only, segment 16 also needs a brief gloss at the first visible use of “Lightning.”
