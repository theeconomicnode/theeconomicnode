# Translation review: /es/podcast/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a40d035375478429ff6016cfa370075159e103844b53e905241c5360da1a9981`; 16383 tokens in, 3968 out; about $0.04.

## Verdict

Only after the fixes below. The Spanish needs to preserve the fee-share comparison, the study period and narrowing gap, and the authority of the written version. It also needs to restore the $50 example and clarify two technical terms for general readers.

## Findings

- **F1** (critical, segment 6): “La versión de referencia” does not clearly say that the written page takes precedence over the audio. The English explicitly identifies the written page as authoritative.  
  Proposed fix: La versión escrita de la página es la que prevalece, y la pronunciación puede ser imperfecta.
- **F2** (critical, segment 12): “Cargan con muchas más comisiones que valor” can be read as saying that the fees exceed the coins’ face value, or that the coins incur more individual fees. The English compares the coins’ share of total fees with their share of total value. This first use of “monedas” also lacks the required gloss.  
  Proposed fix: Replace the bracketed translation with: [En Bitcoin, las monedas pequeñas (porciones individuales de bitcoin de bajo importe) representan una proporción mucho mayor del total de las comisiones que del valor total]
- **F3** (major, segment 13): “Bloqueos con más claves” can suggest that the coins are blocked or frozen, rather than protected by a mechanism configured with more keys. “Más grandes” also leaves the dimension of size unclear in the standalone title.  
  Proposed fix: Replace the bracketed translation with: [¿Las monedas de bitcoin de mayor importe tienen mecanismos de protección configurados con más claves?]
- **F4** (major, segment 14): “Se gastó bitcoin” is the first use of “spent,” but it lacks the required gloss. In ordinary Spanish it can be read as spending bitcoin on purchases, rather than moving it on the blockchain, with or without a payment.  
  Proposed fix: Replace the bracketed translation with: [Pasada una hora, ¿se gastó bitcoin (es decir, se movió en la cadena de bloques, no necesariamente como pago) más a menudo de lo habitual?]
- **F5** (critical, segment 15): The Spanish title omits “like $50,” the concrete example of a round dollar figure.  
  Proposed fix: Replace the bracketed translation with: [¿Coinciden los importes en bitcoin con cifras redondas en dólares estadounidenses, como 50 dólares?]
- **F6** (critical, segment 18): “Las monedas grandes se gastaron más, pero menos en los últimos tiempos” omits the 2014–25 period and does not identify the coins as bitcoin. It also suggests that spending of larger coins itself fell, rather than that the gap between larger and smaller coins narrowed.  
  Proposed fix: Replace the bracketed translation with: [En el período 2014–25, las monedas de bitcoin de mayor importe se gastaron más que las de menor importe, pero la diferencia se redujo hacia el final del período]

## Could not verify

- The supplied titles do not specify the exact spending measure behind “were spent more” in segment 18 or “spent more or less” in segment 19.

## Minimal-diff review, 2026-12-28

Segments [12, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Both podcast entries need Spanish titles that faithfully reproduce the linked English titles.

- **F7** (critical, segment 12): The link replaces the required English title, “Would new Bitcoin signatures cost more than tiny coins hold?”, with Spanish. The bracketed text, “En Bitcoin, las monedas pequeñas cargan con muchas más comisiones que valor”, belongs to a different study and turns a conditional question into an assertion about fees.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [¿Costarían las nuevas firmas de Bitcoin más que el valor contenido en las monedas de bitcoin muy pequeñas?]
- **F8** (critical, segment 16): The Spanish title, “¿Coinciden los importes de Bitcoin con cifras redondas en dólares?”, omits the example “like $50”. The number appears in the retained English title but not in its translation.  
  Proposed fix: [¿Coinciden los importes de Bitcoin con cifras redondas en dólares, como $50?]

## Minimal-diff review, 2026-12-29

Segments [12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 12 is faithful enough to publish as a labelled translation.

None.
