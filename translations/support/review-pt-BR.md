# Translation review: /pt/support/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e8ac8762f5275906b04e2bc567a6f7965e6b1981aba71e8965109958b6525bc2`; 12510 tokens in, 2035 out; about $0.02.

## Verdict

Only after the fixes below. The translation should state clearly that contributions do not confer membership, distinguish the card payment schedules from the card itself, and make the two Bitcoin payment options understandable in the page body.

## Findings

- **F1** (major, segment 2): “Sem associação” can mean there is no affiliation or no association as an organization. The English says that contributing does not confer membership or special access.  
  Proposed fix: Replace “Sem associação nem acesso especial.” with “Contribuir não dá direito a se tornar membro nem a ter acesso especial.”
- **F2** (major, segment 5): In “Cartão — mensal ou único”, the masculine adjectives read as descriptions of the card. They refer to the frequency of the contribution, not to a type of card.  
  Proposed fix: Cartão <span>— contribuição mensal ou única</span>
- **F3** (major, segment 11): “Pagamento seguro hospedado pela Stripe” says that Stripe hosts the payment itself. The English identifies the secure checkout as what Stripe hosts.  
  Proposed fix: Página segura de pagamento hospedada pela Stripe, que envia o seu recibo. Uma contribuição mensal pode ser interrompida a qualquer momento.
- **F4** (major, segment 12): “on-chain” is left untranslated and unexplained in the heading. It identifies which Bitcoin payment option this is, and the glossary specifies “na cadeia”.  
  Proposed fix: Bitcoin <span>— na cadeia (blockchain)</span>
- **F5** (major, segment 16): “Lightning” is unexplained at its first use in the page body. The gloss in the separate description does not help readers who encounter the payment options directly on the page.  
  Proposed fix: Bitcoin <span>— Lightning (rede para pagamentos rápidos em bitcoin)</span>
- **F6** (major, segment 20): “Não há associação” can be read as saying that no association exists or that there is no affiliation. The English says that contributors are not given membership or special access.  
  Proposed fix: Replace “Não há associação nem acesso especial.” with “As contribuições não dão direito a se tornar membro nem a ter acesso especial.”

## Could not verify

- The exact currency charged for the card amounts in segments 8 and 10: the English uses only “$”, with no currency code or checkout details in the supplied material.
