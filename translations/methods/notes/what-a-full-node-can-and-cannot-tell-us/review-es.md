# Translation review: /es/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `0314aec67b586ac4a92d7f9a1555ff5f5a3e7ccef8b264e9f95b514daed335a4`; 6516 tokens in, 3206 out; about $0.02.

## Verdict

Only after the fixes below. The title and description should make clear whose records the note covers and what the studies label. The text should also distinguish transaction change from currency exchange and make clear that the proxy label applies to the measure, not the study.

## Findings

- **F1** (major, segment 1): “Los registros de Bitcoin” omits “own,” which identifies the records as Bitcoin’s own rather than records about Bitcoin from other sources.  
  Proposed fix: Lo que los propios registros de Bitcoin pueden y no pueden decirnos
- **F2** (major, segment 2): “Cómo lo etiquetan nuestros estudios” leaves the object vague and omits the explicit statement that the studies label each kind of evidence.  
  Proposed fix: Lo que un nodo completo de Bitcoin registra con exactitud, lo que solo se puede inferir y lo que nunca puede observar, y cómo nuestros estudios etiquetan cada tipo de evidencia.
- **F3** (major, segment 20): “El cambio” can be read as currency exchange. Here “change” means the funds returned to the sender as a transaction output.  
  Proposed fix: Replace “El cambio” with “El cambio que recibe quien envía los fondos”.
- **F4** (major, segment 23): After “un estudio usa una medida”, the unstated subject of “se etiqueta como <b>proxy</b>” can be read as the study. The label applies to the measure.  
  Proposed fix: Cuando un estudio usa una medida de este tipo, la etiqueta como <b>proxy</b>: una medida indirecta usada para inferir un comportamiento económico, separada de lo que se observó directamente.

## Could not verify

- Segment 35: The English does not make clear whether “it” in “the machine it runs on” refers to the full node or the data extraction process. The Spanish leaves the same referent unstated.
